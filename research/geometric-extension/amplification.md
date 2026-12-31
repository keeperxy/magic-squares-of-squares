# Simultaneous rank gains on isomorphic slope factors

**2026-12-31. AI-generated proposed proof, unrefereed.**
This uses the [relative height theorem](relative.md).
The numerical rank thresholds here apply outside finitely many
grids and a finite set of specified curves. Removing the curves
uses a separate hypothesis below.
The existing [rank 384 theorem](../global-descent/all-heights.md)
applies at every height.

For a primitive proper grid $X_{ij}^2=E+iA+jB$, put
$\lambda_{ij}=-iA-jB$. Consider the two smooth complete curves
over $\mathbf Q$ with function fields
$$
 C:\quad \mathbf Q(X)
    \left(\sqrt{(X-\lambda_{ij})/X}:(i,j)\ne(0,0)\right),
 \qquad
 C^\sharp:\quad\mathbf Q(X)
    \left(\sqrt{X-\lambda_{ij}}:i,j=-1,0,1\right).
$$
The first is the usual slope curve. The second retains the
square class of the scale of the steps. They have genera
$321$ and $769$. The parameter $X=E$ gives rational points
on both. Denote the Jacobians by $J,J^\sharp$.

**Theorem.** Outside finitely many primitive proper grids and
the finitely many horizontal parameter curves failing the
[generic-rank test](exceptions.md#1-a-generic-rank-test-defining-the-curves)
and passing the [genus test](exceptions.md#3-extra-restrictions-for-infinitely-many-rational-grids),
$$
 \boxed{\operatorname{rank}J(\mathbf Q)\ge535,\qquad
        \operatorname{rank}J^\sharp(\mathbf Q)\ge906.}
$$
Under the [curve hypothesis](relative.md#4-rational-grids-and-the-additional-curve-hypothesis)
from Carlson's aiXiv preprint these bounds hold outside
**finitely many primitive proper grids**, with no curve
exceptions left. The [algebraic-parameter version](exceptions.md)
gives bounds $523,894$ with a specified curve exception
independently of this hypothesis.

There is no restriction on the factorization of $E$ or the
reduced slope. The finite exceptions are ineffective here.
No assumption is made on the Gaussian rank, the ranks of
the two T quotients or the two directional ranks.

## 1. Which points are compared

Use the factors
$$
 D_I^\sharp:\quad Y^2=\prod_{a\in I}(X-\lambda_a),
 \qquad |I|=m\ge3 .
$$
Their Jacobians give $J^\sharp$ up to rational isogeny by the
[sign-character decomposition](monodromy.md#1-character-factors).
The even subsets give $J$. In particular isomorphic copies
still contribute separately to the rational rank.
The change $X=AT$ identifies these curves with the corresponding
slope models of [the relative theorem](relative.md), after
dividing the ordinate by $A^{m/2}$. For odd $m$ the same
quadratic twist is used for every subset of that size.

Group subsets of the same size by lattice translation.
For even $m$ allow central reflection as well. Translation
acts by a rational translation of the abscissa, and central
reflection by its negation for even $m$. Also group the
four small axis-parallel boxes with the single full-size box
at $m=4$. Scaling the abscissa by two and the ordinate by
four gives the extra isomorphism. All these identifications
are defined over the slope field on the normalized models.
Each transports a marked point class to the same representative
Jacobian of its family, using the respective value over $X=E$
minus a branch. The branch choices differ only by two-torsion.

Let a family have $k$ copies and common dimension $d$.
A nontrivial integer dependence among its $k$ transported
points modulo torsion places the entire tuple in a flat group
subscheme of relative codimension $d$. Indeed multiply the
relation by the torsion order and use the kernel of the
corresponding sum of homomorphisms to the representative
Jacobian. This sum is surjective on every fiber since at
least one integer coefficient is nonzero. The kernel is smooth
and flat in characteristic zero. Two independent relations
within an elliptic family, or one in each of two such families,
similarly give codimension two by the rank of the coefficient
matrix. The kernels can be taken on the normalized family
even for odd $m$ by the common twist just noted.

By the relative theorem, all families with $d\ge2$ have
their $k$ marked points independent off its exceptional curves
and finitely many grids.
Among **all** elliptic families together there can be at most
one independent relation of the indicated kind.

## 2. Counting copies and the possible single loss

Here are the translation counts just used. A term $n[k]$ means
$n$ families of $k$ copies each.

| $m$ | Families | $\sum k^2$ |
| --- | --- | ---: |
| 3 | $22[1]+20[2]+2[3]+4[4]$ | 184 |
| 4 | $5[1]+38[2]+10[4]+1[5]$ | 342 |
| 5 | $102[1]+12[2]$ | 150 |
| 6 | $4[1]+40[2]$ | 164 |
| 7 | $36[1]$ | 36 |
| 8 | $1[1]+4[2]$ | 17 |
| 9 | $1[1]$ | 1 |

An elementary reproduction, with even-size reflection and
the five-box identification, is as follows.

~~~python
from collections import Counter
from itertools import combinations, product

def shift(cells):
    a, b = map(min, zip(*cells))
    return tuple(sorted((i-a, j-b) for i, j in cells))

def shape(cells):
    key = shift(cells)
    if len(cells) % 2 == 0:
        key = min(key, shift([(-i, -j) for i, j in cells]))
    if key == ((0, 0), (0, 2), (2, 0), (2, 2)):
        key = ((0, 0), (0, 1), (1, 0), (1, 1))
    return key

grid = list(product((-1, 0, 1), repeat=2))
for size in range(3, 10):
    copies = Counter(shape(cells) for cells in combinations(grid, size))
    print(size, Counter(copies.values()), sum(k*k for k in copies.values()))
~~~

Independence in a family of size $k$ gives rank at least $k$
on **each copy**, hence the contribution $k^2$.
A single elliptic relation could cost at most five ranks
in the entire table. If it occurs we can recover more than
this loss on the T families as follows.

Each of the two T families has four copies represented by
labels $0,\pm A,B$ or $0,\pm B,A$. The four classes in the
first are the [moving points](README.md#1-points-and-a-short-relation)
at quartic abscissas $E,-E,B+E,B-E$, up to signs and translations
by two-torsion. The two families are distinct. The relative
theorem also applies with the fixed infinity section of either
T family appended **one at a time**. In the presence of the
single moving relation, a dependence of this extra point on
its four moving points would give a second independent elliptic
relation. Its coefficient on the new factor is nonzero,
ensuring codimension two together with the moving relation
even if both target curves are the same. Therefore each T
family adds one rank per copy to the marked-point ranks
already counted. The gain of eight covers the possible loss
of five. This proves that the sum over the elliptic families
is at least $184+342$ for $J^\sharp$ and at least $342$
over just the quartets for $J$.

## 3. The higher-dimensional factors

For sextets and octics use the stronger existing local bounds.
The [slope calculation at three](../global-descent/slope-rank.md)
gives at least two rational ranks per sextet, hence 168.
On the nine octics the same calculation gives two each and
at least six further ranks on the eight noncentral omissions.
The [central elliptic quotient](../global-descent/central-elliptic.md#consequence-for-the-slope-jacobian)
increases the central contribution to at least three.
This gives at least 25 in total on the octics.
Thus
$$
 \operatorname{rank}J(\mathbf Q)\ge342+168+25=535 .
$$
For the odd sizes $5,7,9$ the simultaneous independence in
§1 gives the contributions $150,36,1$. Including all the
elliptic factors gives
$$
 \operatorname{rank}J^\sharp(\mathbf Q)
 \ge (184+342)+168+25+150+36+1=906 .
$$
If one uses only the geometric independence for the sextets
and octics as well, without the cited local arguments or
central-quotient calculation, the respective bounds are
$342+164+17=523$ and $523+184+150+36+1=894$.

So far the calculation applies off the curves of the relative
theorem. [Specialization on each remaining fixed curve](exceptions.md)
reduces this list to the ones specified in the theorem above.
There is no circular use of the specialization argument. It
uses the counting in §§1–2 and the relative theorem, and the
local rank additions apply on every rational grid.

Off the original exceptional set of the relative theorem
one can also constrain the distribution of these ranks.
For example if both T families have rank at most
four, the two moving groups together cannot have a relation.
Otherwise the fixed-section gain would force at least one T
family to have rank five. Thus in that case both moving groups
have rank four and the fixed section on each side is in their
respective rational spans modulo torsion.
