# Replaying the family proof in smaller pieces

This is an alternative to building `MSS.Tracks.ConditionalFiniteness`
for the [height argument](../README.md). It uses the same nine
differentials and the same two predicates `RegularFamily` and
`Elimination`. The conclusion to inspect is
[`MagicHeight.Slices.primitive_bound`](GlobalSlices.lean).
We completed this route on 2026-12-29. The [verification record](../verification.md#completed-replay)
includes both final statements and their axiom reports.

The largest individual computations in the original build are the
vanishing checks near five exceptional divisors. We replace those
computations by a proof about the individual coefficients.

## Replay

Follow [Prepare the dependencies](../verification.md#prepare-the-dependencies)
and [The new argument](../verification.md#the-new-argument) first.
Use that **fresh, disposable checkout** of the pinned upstream tree.
The following commands start in its `stage2_pkg` directory. The three
targets below use the original upstream checks. In particular
`CarlsonResCheckCert` still needs substantial memory. The upstream
[measurements][build] for this module report 25.5 GiB. Allow swap
on a smaller machine. The entire replay can take many hours.

~~~bash
export LEAN_NUM_THREADS=1
lake build MSS.Tracks.Finiteness.Jalon8 \
  MSS.Tracks.Finiteness.CarlsonResTab MSS.Tracks.Finiteness.CarlsonInfCheck
lake env python3 -B "$proof_root/low-memory/replay.py" --out "$out"
~~~

The script uses Python 3.10 or later and the Lean executable from
`lake env`. It places generated Lean source under
`$work/proof-partition`. The upstream source files remain unchanged.
The script writes directly to `$work/mss/.lake/build/lib/lean/MSS/Tracks/Finiteness`
for upstream module names, and to `$out` for this directory's modules.
Finish all `lake build` commands first. A further Lake build can
discard these direct compiler outputs or repeat the original checks.

An interrupted run can resume with the same command **if all inputs
and the toolchain are unchanged**. Existing `.olean` files are reused
without checking their timestamps. Use a fresh checkout after edits.
To list pending modules add `--plan`. A positional name such as
`AllSlices`, `AtInfinity` or `CarlsonResRun08` selects a single target
and its dependencies. The default is `GlobalSlices`. Check the type
of the final theorem and read its `#print axioms` report. The expected
list is `[propext, Classical.choice, Quot.sound]`.

The optional [FiniteSearch](FiniteSearch.lean) target takes the
last step from those bounds to the [two decision criteria](../verification.md#an-exact-finite-criterion).
Pass `FiniteSearch` as a positional argument to include it.

## What changes mathematically

**At the five finite centers.** In the chart
$x=x_0+a,\ y=y_0+ab,\ u=b+w$, each polynomial has degree at most
24 in $w$. The required support condition on a monomial $b^i a^j w^m$
is $2j+m\ge48$. For fixed $m$ this says that the coefficient of
$w^m$ is divisible by $a^{\lceil(48-m)/2\rceil}$.
The kernel now checks 25 coefficients for each of five centers
and nine forms.

With $T=2^{189}$, put $b=T$, $a=T^{80}$. The modulus at $m=0$
is $T^{80\cdot24}=2^{362880}$. The original packing uses
$T^{80\cdot1152}=2^{17418240}$. Smaller moduli are sufficient
because the powers of $w$ have already been separated.

* [BlowSlices.lean](BlowSlices.lean) defines the integer calculation.
  [SliceCone.lean](SliceCone.lean) proves the binomial expansion,
  size bound and the implication from divisibility to support.
  The size bound prevents carries from masking a nonzero coefficient.
* [SliceCheck.lean](SliceCheck.lean) recovers the original packed
  criterion from this support and the pinned size checks.
  [AllSlices.lean](AllSlices.lean) proves `BlowChecks` for all centers.
* [GroupSlices.lean](GroupSlices.lean) proves that the inner sums
  over the tables may be shared across the 25 coefficients. It
  groups terms with the same index before multiplying by the
  weight that depends on $m$.

**At infinity.** [InfinityCheck.lean](InfinityCheck.lean) computes
these shared sums modulo $T^{80\cdot42}$, then reduces at the
individual target precisions. It proves that the results imply
the upstream `infMCheck` conditions.
[AtInfinity.lean](AtInfinity.lean) discharges both those conditions
and the original size bounds for all nine forms.

**Other checks.** [partition.py](partition.py) splits the two form
tables `CarlsonUnitData` and `CarlsonMirrorData` into nine cases per
sign. It also splits the intervals in `CarlsonResRun00` through
`CarlsonResRun11` into chunks of at most eight sample points.
Each leaf uses `decide +kernel` and the original `good_run` theorem.
The same exported interval statements cover $1000\le x<6903$.
The generated files and the adapted family proofs use
[Lavault's MIT license](../LICENSE-Lavault).

[build]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/paper/finiteness_unconditional/verification/replay.json#L737-L743
