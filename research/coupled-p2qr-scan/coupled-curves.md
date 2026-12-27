# Coupled Gaussian equations in rational slopes

## Status on 2026-12-27

**Bounded result.** For the 16 matrices marked `false` in
[class_table.h](class_table.h) and all 16 sign and edge patterns per
matrix, every solution with first slope height at most 30 has a zero
offset. This rules out nine distinct entries at these heights. The other
two slopes are unbounded in this calculation. Section 4 gives the search and
the treatment of exceptional fibers. This leaves larger first slopes
and the unrestricted existence question open.

**Correction.** The [audit examples](../independent-2026-audit/lavault-and-prime-support.md#why-the-slope-computations-need-a-separate-check)
identify two errors in the code at `de45dd8`. The rational paths used
$(1+it)/(1+t^2)$ as the phase, and the symbolic paths added imaginary
numerators with different denominators. The old height counts, degree
table, six-point search, genus tables and ten-class finiteness argument
are withdrawn. All five JSON files linked below replace those results.
The previous versions remain in Git. The integer prime scans used the
Gaussian monomials directly. A [separate finiteness argument](../independent-2026-audit/lavault-and-prime-support.md#a-smaller-geometric-argument-for-our-matrices)
concerns primitive squares.

## 1. Normalization and search domain

Take three nonzero Gaussian integers $g_s=a_s+i b_s$, block exponents
$k=(2,1,1)$, index matrix $j$, and center root $e=\prod_s N(g_s)^{k_s}$.
As in [the Gaussian model](rigidity.md), put

$$
 z_c=\prod_s g_s^{k_s+j_{s,c}}\bar g_s^{k_s-j_{s,c}},
 \qquad
 x_c=\frac{z_c^2}{e^2}=\prod_s\rho(t_s)^{2j_{s,c}},
 \qquad
 \rho(t)=\frac{1+it}{1-it}=\frac{(1+it)^2}{1+t^2}.
$$

Here $t_s=b_s/a_s$. We have $N(z_c)=e^2$, so the signed offsets
$e^2 D_c=\operatorname{Im}(z_c^2)$, with $D_c=\operatorname{Im}(x_c)$,
give squares $e^2\pm e^2D_c=(\operatorname{Re}z_c\pm\operatorname{Im}z_c)^2$.
The construction allows composite norms too. Zero or repeated offset
magnitudes force repeated entries. Scaling any generator by a nonzero
integer leaves the normalized equations unchanged.

Use reduced slopes $b/a$ with $a>0$, $|b|\le a$ and height
$\max(a,|b|)=a$. A unit rotation of the generator changes $\rho$ at most
by a sign and preserves this height after reduction. It sends a steep
slope to $-1/t$ and a vertical generator to a real one. Thus this interval
covers all directions for these even exponents. Both endpoints are
counted. Conjugating one generator can change the relative phases,
so both signs are searched independently in each bounded coordinate.

The columns are the two corners followed by the two edges. Fix the
overall sign by $e_0=1$, choose $e_1,e_2,e_3\in\{-1,1\}$, and let
$(s,d)=(2,3)$ or $(3,2)$ according to `swap`. The residuals are

$$
 e_2D_s-D_0-e_1D_1,\qquad e_3D_d-D_0+e_1D_1.
$$

For each column the denominator before cancellation is
$L_c=\prod_s(1+t_s^2)^{2|j_{s,c}|}$. Multiply its numerator by $L/L_c$
before forming the sums, where $L=\prod_s(1+t_s^2)^{2k_s}$ is positive
at every rational triple. For `I2:0000/0101/*001` at $(1,0,1/2)$ the
four $D_c$ are $(0,-24,24,24)/25$. Both equations vanish for
$(e_1,e_2,e_3)=(1,-1,1)$ without a swap. The old first polynomial gave
18. This example has a zero corner.

## 2. Resultants and degrees

[torus_curve.py](torus_curve.py) forms the two polynomials $L$ times
the residuals. Write $t=t_3$. Each quartic has the form

$$
 f(t)=a(1-t^2)^2+b(1-t^2)t+ct^2.
$$

This follows from the real and imaginary parts of $(1\pm it)^4$
and the balanced factor $(1+t^2)^2$. The code checks the coefficient
identities and works with $q(X)=aX^2+bX+c$. For the two equations,

$$
 \operatorname{Res}_t(f_1,f_2)=
 \operatorname{Res}_X(q_1,q_2)^2.
$$

Indeed, over a splitting field each root $\alpha$ contributes
$1-t^2-\alpha t$. The resultant for a pair of such factors is
$-(\alpha-\beta)^2$. There are four pairs, and leading coefficients
give the same powers on both sides. The polynomial identity persists
under specialization with the original degree conventions. It also
applies to the quartics in $t_2$ used in Section 5.

The [degree table](torus_curve_degrees.json) lists total degrees of
**distinct irreducible factors over $\mathbb Q$** of the $t_3$ resultant.
A repeated number means different factors of that degree. Multiplicities
of the factors are omitted. Each line below applies separately to every
listed class. Indices count the 16 retained matrices in file order from
zero, as in the [audit](../independent-2026-audit/lavault-and-prime-support.md#which-16-cases-long-treats).

| Indices | Role | Degree lists and number of patterns |
| --- | --- | --- |
| 0, 1 | CFF | (23) × 16 |
| 2, 4 | ECE | (1, 1, 1, 43) × 8 and (46) × 8 |
| 3, 5 | ECE | (1, 1, 44) × 8 and (1, 45) × 8 |
| 6, 13 | EFE | (1, 2, 2, 2, 39) × 8 and (46) × 8 |
| 7, 14 | EFE | (46) × 16 |
| 8, 15 | EFF | (23) × 16 |
| 9 | EEE | (1, 1, 1, 40) × 8 and (46) × 8 |
| 10 | EEE | (1, 1, 1, 2, 2, 32) × 8 and (46) × 8 |
| 11, 12 | EFC | (44) × 4 and (46) × 12 |

A rational solution must project to a zero of the resultant. Some
projected points may have common roots only over an extension or at
infinity. Low-degree factors matter here. For instance, indices 6 and
13 have lines and conics with rational points away from the grid.

## 3. Direct search through height 20 in all three slopes

[slope_search.py](slope_search.py) precomputes each row's phase powers
scaled by $N(g_s)^{2k_s}$. Their column products give the Gaussian
integers $z_c^2$. A sign pattern is possible only when the two absolute
edge values are $|D_0+D_1|,|D_0-D_1|$ in some order. This filter works
for either sign on the second corner. The script checks the individual
patterns on surviving nonzero tuples and sends every all-nonzero hit to
[the integer verifier](../prime-power-rigidity/targeted_reconstruction.py).

The [height-20 run](slope_search_20.json) used 257 slopes per coordinate,
16,974,593 ordered triples and all 16 matrices. The units of counting
differ for the first two rows.

| Outcome | Count |
| --- | ---: |
| All four offsets zero, counted once per matrix and slope triple | 432 |
| Zero and one positive offset magnitude, counted per matrix, triple and pattern | 60,832 |
| Other pattern hits with a zero offset | 0 |
| Pattern hits with all four offsets nonzero | 0 |

## 4. Exact search with first slope height at most 30

[rational_point_search.py](rational_point_search.py) used all 557 signed
first slopes with height at most 30. The former numerical search omitted
negative first slopes, discarded some factors by degree, skipped failed
root solves and reduced approximations to machine precision. Its point
records did not check rational lifts.

For each pattern the new calculation specializes the resultant square
root in Section 2 at every first slope. SymPy's `ground_roots` extracts
every linear factor over the rationals, with no bound on $t_2$. A zero
polynomial is recorded as a vertical line. For every other projected
point we factor the gcd of the two original specialized equations in
$t_3$ over the rationals. If both equations are identically zero the
fiber is all of $\mathbb Q$. Otherwise each rational root is checked in
the original phase equations. Failed calculations terminate the run.

Only proportional projection polynomials share a root list. Every
pattern gets its own lift calculation. The [point ledger](rational_points.json)
groups identical results afterwards. A `family` represents the exact
same formulas at **every** scanned $t_1$ with $0<|t_1|<1$. The formulas
are used only to compress the output. Expanding the ledger recovered
all 256 raw pattern records.

### The 554 first slopes with $0<|t_1|<1$

Fourteen matrices had no rational projected point here. The other two
each gave points for eight patterns. Define

$$
 A(s)=\left\{s,-1/s,\frac{1+s}{1-s},\frac{s-1}{s+1}\right\}.
$$

For index 6 (`I2:0000/0011/01*0`) the four $t_2$ values are $A(-t_1)$.
For index 13 (`I2:0000/0101/00*1`) they are $A(t_1)$. For both matrices
$t_3$ runs over either the first pair or the last pair of $A(-t_1)$,
according to the pattern. This gives
$2\cdot8\cdot554\cdot4=35{,}456$ projected points counted with matrix
and pattern, and 70,912 rational lifts.

These points are degenerate. Put $U=\rho(t_1)^2$, $V=\rho(t_2)^2$ and
$W=\rho(t_3)^2$. The four transforms in $A(s)$ preserve $\rho(s)^2$
up to sign, so $W=\pm U^{-1}$. For index 6, $V=\pm U^{-1}$ and
$x_0=U^{-2}V^{-1}W^{-1}=\pm1$. For index 13, $V=\pm U$ and
$x_1=U^{-2}VW^{-1}=\pm1$. In each case the other three columns equal
$\pm U^{-2}$. Direct integer evaluation of all 70,912 lifts also gave
one zero corner and one common nonzero magnitude.

### The three first slopes in $G=\{-1,0,1\}$

For these slopes $U=\pm1$. Counting each matrix and pattern separately,
the calculation gave the following cases.

* At 1,800 isolated projected points both remaining slopes are in $G$
  with all three choices of $t_3$ available. All four offsets vanish.
* At 72 further points $t_2\in G$ and every rational $t_3$ works. They
  belong to indices 11 and 12, where the third row is zero at column
  0. Thus $x_0=\pm1$.
* At 144 specializations the resultant vanishes for every $t_2$.
  The program records these vertical lines without enumerating their
  lifts. They occur only in the ECE and EEE matrices.

The last case also forces a zero offset, as follows directly from the
rows. In the EEE matrices one edge has both lower indices zero. In the
ECE matrices write $V=\exp(iq)$ and $W=\exp(ir)$. The corner magnitudes are
$|\sin r|$ and $|\sin(r-q)|$, and one edge has magnitude $|\sin q|$.
A pattern would imply
$\sin^2 r=(\sin(r-q)\pm\sin q)^2$. Subtracting
$\sin^2(r-q)+\sin^2 q$ from both sides gives

$$
 2\sin(r-q)\sin q\,(\cos r\mp1)=0.
$$

Each possibility makes at least one of the three offsets zero. This
settles distinctness on the vertical lines without determining their
rational point sets. Together these cases establish the bounded result
at the start of this note for exactly the 16 matrices under study.

## 5. Sample genera of projected factors

[Eliminating $t_3$](curve_genus.json) and [eliminating $t_2$](curve_genus2.json)
were computed independently for two patterns of `I0:0000/0011/0101`.
Each of the four resultants has one degree-23 factor of multiplicity
four. The origin is a smooth rational point on each factor. This
certifies geometric irreducibility because distinct conjugate components
of a rationally irreducible curve would all pass through any rational
point, making it singular.

| $(e_1,e_2,e_3)$, no swap | Genus in $(t_1,t_2)$ | Genus in $(t_1,t_3)$ |
| --- | ---: | ---: |
| $(1,1,1)$ | 101 | 101 |
| $(1,-1,-1)$ | 85 | 85 |

The [first driver](curve_genus.py) and [second driver](curve_genus2.py)
use Singular `normal.lib` on the homogenized factors. Equal degrees
already give different genera in this sample. Agreement between the two
projections for a given pattern establishes no birational map. No genus
is assigned to the original three-slope locus or to uncomputed patterns.
A general finiteness argument via these projections would also have to
handle exceptional components and fibers.

## Reproduction

Run in this directory with Python and SymPy. The last two commands
also require Singular. The recorded calculations used SymPy 1.14.0
and Singular 4.4.1. Use `--raw` on the point search to emit each
individual finite fiber.

```sh
python3 torus_curve.py --json torus_curve_degrees.json
python3 slope_search.py --bound 20 --json slope_search_20.json
python3 rational_point_search.py --bound 30 --json rational_points.json
python3 curve_genus.py --classes I0:0000/0011/0101 --pattern 1 1 1 0 --pattern 1 -1 -1 0 --json curve_genus.json
python3 curve_genus2.py --classes I0:0000/0011/0101 --pattern 1 1 1 0 --pattern 1 -1 -1 0 --json curve_genus2.json
```
