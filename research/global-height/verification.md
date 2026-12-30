# Verifying the height bound

The new files use Lean 4.36.0, [Lavault's source tree][mss] at
`5096afc1b46c1eb26b5489617e1581ce94b22da0` and its stage-two manifest.
That manifest pins [the arithmetic library][abc] at
`6b1a33c1a32933e35fb9584b09ac00f74f4eea16`. No local axioms,
`sorry`, or native decision procedures are needed.

## Prepare the dependencies

Start from this directory. The following commands use Bash, Git,
Elan and the mathlib cache. Use a new directory for the external
project. The cache and build products take several gigabytes.

```bash
export proof_root="$PWD"
export work="$(mktemp -d)"
git clone https://github.com/ALavault/mss-finiteness-lean.git "$work/mss"
cd "$work/mss"
git checkout --detach 5096afc1b46c1eb26b5489617e1581ce94b22da0
bash reproduce.sh --verify-hashes-only
cd paper/finiteness_unconditional/stage2_pkg
lake exe cache get
export LEAN_NUM_THREADS=1
lake build MSS.Spec MSS.Tracks.Finiteness.Jalon4 Lib.Pluricanonical.Curve \
  MSS.Tracks.Finiteness.CarlsonChart MSS.Tracks.Finiteness.Regularity9Proj \
  New.GeneralType.BigPairs.Main UnconditionalFiniteness.BridgeMordell
```

## The new argument

Run these commands from the stage-two package. Keep newly compiled
modules separate from both source trees. Put the output directory last
on `LEAN_PATH` so that it cannot hide upstream modules.

```bash
export out="$work/out"
mkdir "$out"
lake env bash -e <<'SH'
export LEAN_PATH="$LEAN_PATH:$out"
for name in OpenLucas SmallEquations GenericLucas RationalHeight \
            CanonicalSurface CurveModel CanonicalCurve TwoCuts HeightInduction GridBound
do
  lean -R "$proof_root" -o "$out/$name.olean" "$proof_root/$name.lean"
done
SH
```

The main declaration in this check is
[`MagicHeight.primitive_bound_of_regular`](GridBound.lean). Its inputs
are the following two properties of **the same family** of symmetric
differentials on the Lucas surface.

- `RegularFamily` gives regularity on the curves in the high-genus argument.
- `Elimination` is the exclusion established by the resultant calculations.

For this theorem Lean should report

```text
'MagicHeight.primitive_bound_of_regular' depends on axioms: [propext, Classical.choice, Quot.sound]
```

There are still two explicit hypotheses in its type. Checking the axiom
list alone cannot discharge them.

## The full statement with the pinned family

Lavault supplies [`regularFamily_pp`][rf] and [`elimination_pp`][elim].
[GlobalBound.lean](GlobalBound.lean) applies the preceding theorem to
them. The following is the direct route. It needs the **large** upstream
kernel computations. [Lavault's build notes][build] report up to
73.6 GiB of RAM even with one worker. On a smaller machine, follow
the [coefficient-by-coefficient replay](low-memory/README.md)
instead of this command block. Both routes use the same height
proof up to and including `GridBound.lean`.

```bash
lake build MSS.Tracks.ConditionalFiniteness
lake env bash -e <<'SH'
export LEAN_PATH="$LEAN_PATH:$out"
lean -R "$proof_root" -o "$out/GlobalBound.olean" "$proof_root/GlobalBound.lean"
SH
```

Read the type of `MagicHeight.primitive_bound` as well as the axiom
report. The only hypotheses about the integer square now are
`sq.IsNonDegenerate` and `Finset.univ.gcd sq.x = 1`.
The logarithm is applied to the largest absolute root, before squaring.

## Completed replay

On 2026-12-29 we completed the [smaller replay](low-memory/README.md)
through [GlobalSlices.lean](low-memory/GlobalSlices.lean). Two x86-64
Linux machines compiled parts of the proof with the same Lean release,
upstream revisions and mathlib manifest. We combined the resulting
`.olean` files for the final import. This included all five finite
centers, the checks at infinity and all twelve resultant intervals.
The first interval used the original `CarlsonResRun00`. The replay
script also offers smaller pieces for that interval. We did not run
a separate build of the direct `GlobalBound.lean` route above.

A second replay completed on 2026-12-30 on one x86-64 Linux host.
It used a fresh checkout at the same pin and Lean 4.36.0, with
[partition.py](low-memory/partition.py) applied to both form tables
and **all twelve** resultant intervals, including `CarlsonResRun00`.
The build resumed from its own outputs and compiled independent
modules in parallel. This run reached both `GlobalSlices` and
[FiniteSearch](low-memory/FiniteSearch.lean). A fresh import of
`FiniteSearch` confirmed the types and reported exactly
`[propext, Classical.choice, Quot.sound]` for `rational_bound`,
`primitive_bound`, `root_bound`, `integer_criterion` and
`rational_criterion` in `MagicHeight.Slices`. The finite search
itself was not evaluated.

To inspect the exported statements after the smaller replay, run

```bash
cat > "$out/Inspect.lean" <<'LEAN'
import GlobalSlices
#check MagicHeight.Slices.rational_bound
#check MagicHeight.Slices.primitive_bound
#print axioms MagicHeight.Slices.rational_bound
#print axioms MagicHeight.Slices.primitive_bound
#print MSS.MagicSquare3x3.IsNonDegenerate
LEAN
lake env bash -c 'LEAN_PATH="$LEAN_PATH:$out" lean "$out/Inspect.lean"'
```

Lean 4.36.0 reported

```text
MagicHeight.Slices.rational_bound (sq : MSS.MagicSquare3x3 ℚ) (hd : sq.IsNonDegenerate) :
  Height.logHeight sq.x < ↑(ack 5 8886)
MagicHeight.Slices.primitive_bound (sq : MSS.MagicSquare3x3 ℤ) (hd : sq.IsNonDegenerate)
  (hp : Finset.univ.gcd sq.x = 1) : Real.log ↑(⨆ i, |sq.x i|) < ↑(ack 5 8886)
'MagicHeight.Slices.rational_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'MagicHeight.Slices.primitive_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The [upstream specification][spec] encodes all eight line sums in the
type of `sq`. Its `IsNonDegenerate` requires pairwise distinct **squares**,
even when some of the roots are negative. The integer theorem additionally
requires the gcd of the roots to be one. Neither final type assumes
regularity, elimination, a prime-support hypothesis or a height bound
on another set of points. This checks the formal deduction using the
pinned libraries. The mathematical interpretation of the imported
statements and the new application still merit independent review.

## An exact finite criterion

After the completed replay, run

```bash
lake env python3 -B "$proof_root/low-memory/replay.py" --out "$out" FiniteSearch
```

[FiniteSearch.lean](low-memory/FiniteSearch.lean) clears the denominators
of a rational grid and divides the integral roots by their gcd.
Since $1<\log 3$, each absolute primitive root is strictly below
$N=3^{A(5,8886)}$. The Boolean function `search` takes $N$ as an argument
and ranges over triples of natural numbers below $N$. With $a,b$ the
squares of the first two indices and $e$ the square of the third,
it checks the entries

$$
 \begin{pmatrix}
 a&3e-a-b&b\\
 e-a+b&e&e+a-b\\
 2e-b&a+b-e&2e-a
 \end{pmatrix}.
$$

Here $e$ denotes the **central entry** in the function `entries`.
Every entry must be nonzero and equal to the square of its integer
square root, and all nine must differ. The proof checks both directions
against the two open problems as defined in [MSS/Spec.lean][spec].
On 2026-12-29 Lean gave

```text
MagicHeight.Slices.integer_criterion : OpenProblem_MSS_Int ↔ search (3 ^ ack 5 8886) = true
MagicHeight.Slices.rational_criterion : OpenProblem_MSS_Rat ↔ search (3 ^ ack 5 8886) = true
'MagicHeight.Slices.integer_criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
'MagicHeight.Slices.rational_criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The check proves the equivalences without evaluating the Boolean at
this bound. The value there remains unknown.

## The separate surface alternative

[SurfaceBound.lean](SurfaceBound.lean) applies the public effective
Bombieri–Lang theorem. It is independent of the two dimension cases
above. The [exceptional-curve argument](exceptional.md) is not part
of this Lean check.

```bash
lake build MSS.Tracks.Finiteness.Jalon1Bridge Statements \
  Theorems.BombieriLang UnconditionalFiniteness.BridgeBL
lake env bash -e <<'SH'
export LEAN_PATH="$LEAN_PATH:$out"
for name in LucasSize SurfaceBound
do
  lean -R "$proof_root" -o "$out/$name.olean" "$proof_root/$name.lean"
done
SH
```

The adapted row permutation and the coefficient checks retain
[Lavault's license](LICENSE-Lavault). The adapted proof in
[TwoCuts.lean](TwoCuts.lean) retains [the Apache 2.0 license](LICENSE-abc)
and [notice](NOTICE-abc) of the arithmetic library. All links below
use fixed revisions.

[spec]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Spec.lean
[mss]: https://github.com/ALavault/mss-finiteness-lean/tree/5096afc1b46c1eb26b5489617e1581ce94b22da0
[abc]: https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16
[rf]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/CarlsonRegFinal.lean#L23
[elim]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/ConditionalFiniteness.lean#L36
[build]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/README_FULL_LEAN.md
