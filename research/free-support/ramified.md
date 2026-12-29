# A support inequality from eight ramified quadratic covers

**2026-12-29. Proposed AI-generated proof, unrefereed.** No square
condition on any progression gcd is assumed. The proof uses
the [eight unit forms and their affine branch curves](../four-prime-curves/moving-arithmetic-triples.md).
It does not assume a rank-three relation, or any restrictions on
the Gaussian indices. The conclusion has a computable exceptional
closed set. Finiteness of primitive proper grids in this set uses
[Carlson's low-genus theorem](https://aixiv.online/abs/2612.02329v2)
and Faltings and is ineffective.

## 1. Statement

Use the [signed primitive grid](vertex-norms.md#1-statement) with
phases $Z_j$, $W_j=Z_j^2=R_j+\mathrm iD_j$. In the two triples
$$
          I=(a,b,c),\ \lambda=(1,1,-1),\qquad
          I=(a,b,d),\ \lambda=(1,-1,-1)
$$
take each of the four signs $s$ up to overall reversal. Define
$$
    F_{I,s}=\sum_{j\in I}\lambda_j s_j R_j
       =\sum_{j\in I}\lambda_j s_j Z_j^{2s_j}
       =\sum_{j\in I}\lambda_j s_j Z_j^{-2s_j}.                \tag{1}
$$
The equality holds because $\lambda\cdot D=0$. No value vanishes
on a rational grid since three Gaussian rational unit vectors
summing to zero would have ratios of order three.

For any full sign direction $n$ discard the two forms indexed
by $s=n|_I$ up to sign. Write $r_n$ for the dimension over
$\mathbf F_2$ of the space of relations among the other **six**
values at the grid modulo $\{\pm1\}\mathbf Q^{\times2}$. In
particular $0\le r_n\le6$. For each $p^k\parallel e$ take
the nearest direction $n(p)$ from the signs of the pole orders,
with either choice for a zero index.

**Theorem.** Outside a computable finite union of proper curves
and points, one has
$$
                   \sum_{p\mid e}2^{-r_{n(p)}}\ge 8/3 .         \tag{2}
$$
Consequently, up to finitely many primitive proper grids,

* the eight classes span dimension at least **six** if at most
  five distinct primes divide the center root,
* under the same hypothesis none of the eight values is a
  square up to sign.

Indeed if the total relation dimension is at least three, its
intersection with the kernel of any two coordinate projections
has dimension at least one. With at most five primes this would
give at most $5/2$ in (2). The second assertion requires the
more precise argument of §§5–6. These restrictions complement
[the square axial results](singleton-interpolation.md). They do
not preclude a grid meeting the indicated class conditions.

## 2. Simultaneous cover and local labels

For a fixed relation space take a basis of its binary vectors.
Adjoin square roots of the corresponding products of (1),
multiplying each by the sign giving a rational square at the
grid. There are finitely many choices of such data. The cover
has degree $d=2^{\dim W}$, where $W$ is the relation space,
also geometrically. In fact each of the eight forms has a
simple affine zero along a curve not shared by any other one,
by [the cube-root calculation](../four-prime-curves/moving-arithmetic-triples.md#2-affine-branch-curves).
The cover has a rational lift of the grid. It is allowed to
ramify in the smooth affine locus, in contrast to
[the étale label theorem](full-labels.md).

Work over the resolution with strict curves $C_n$ and conics
of the [signed boundary](axial-boundary.md#2-splitting-on-the-surface).
On $C_n$, consider a nondiscarded form. After possibly using
the other phase sum in (1), exactly one term has a pole.
If its slot is $l$, then
$$
                 F_{I,s}/Z_l^{2n_l}=\lambda_l s_l
                          \quad\text{on } C_n .                \tag{3}
$$
Indeed the remaining terms after division are constants times
squares of $Z_j^{-n_j} Z_l^{-n_l}$ for $j\ne l$. They vanish
also at either end of every incident conic on this strict curve.
To see this at a node use a surviving ordinary homogeneous
phase as frame. The inverse ordinary phases have a factor $E$,
the homogeneous center root. Even if one of $j,l$ is omitted,
the product is a ratio of two linear forms, one vanishing
and the other nonzero at the node. Thus the normalized value
is a unit there too. Its square roots after adjoining constants
are defined over $K=\mathbf Q(\mathrm i)$ since the right side
is $\pm1$.

It follows that each of the $r_n$ independent relations gives
a binary label above $C_n$. More precisely, extend a basis of
the corresponding subspace to a basis of $W$. Its first $r_n$
radicals, normalized by the products in (3), take independent
constant sign choices over $K$. Every combined choice accounts
for exactly $d/2^{r_n}$ sheets, counted with their degrees over
$C_n$. We verify connectedness for each choice below. Match opposite
orientations by complex conjugation. Thus one orbit of choices
takes the fraction $2^{-r_n}$ in either orientation.

Here are details ensuring the incidence and section argument
applies despite the branching. The discarded form has order
two along the strict curve by the inverse phase sum in (1).
Away from the nodes its leading factor, up to a nonzero constant
in a local frame, is
$$
    \sum_{j\in I}\lambda_j/D_j .
$$
For the two triples its zero polynomial in $t=b/a$ is
$t^2+t+1$ or $t^2-t+1$ after clearing denominators. These
have disjoint simple roots away from $0,1,-1,\infty$ in
characteristic zero and in every characteristic $p\ge5$. The
cover of the $t$-line by $C_n$ is unramified there by the
three square-root ratios. After stripping squares, the two
discarded residues therefore have independent geometric square
classes by the valuations at their disjoint simple zeros. The
remaining radicals have independent residue classes according
to the projection of $W$ onto these two coordinates, of rank
$\dim W-r_n$. There are exactly $2^{r_n}$ geometric strict
lifts of degree $d/2^{r_n}$ each.

Thus away from conics there is
at most a single transverse simple branch equation at each
point of $C_n$. After removing squares one can take a basis
with at most one radical branching there, all others units.
At a simple branch the derivative of the branch equation in
$t$ is a unit. Thus the center parameter $E$ remains a local
parameter alongside the new radical. The normalized cover is
smooth there with reduced inverse image of the strict curve.

At every boundary node all the forms are units times squares
in the local fraction field. If the missing slot lies in $I$,
choose the phase sum with a unique ordinary pole when the
two ordinary signs disagree relative to $s$. When they agree
choose the inverse ordinary terms and divide by the exceptional
monomial squared. The other terms divided by that square then
vanish at the node, since they are squares of ratios of a
vanishing to a surviving linear form. If the slot is outside
$I$, the nondiscarded calculation still works. For the discarded
one the remaining unit after dividing by an inverse corner phase
squared is $\pm3/2$, by [the node computation](../four-prime-curves/moving-arithmetic-triples.md#1-splitting-at-one-signed-node).
Thus the cover is étale near the conics. Every conic has $d$
geometric lifts. These computations also give the local charts
at center primes since they split in the Gaussian field, hence
are different from two and three.

## 3. Intersection accounting

Use the oriented graph with a lifted conic represented by an
interval of length two as in [the two-axis construction](intermediate.md#2-a-lifted-graph-and-its-local-orders).
For a lifted vertex $v$ let $d_v$ be its degree over the base
strict curve. Then
$$
              Q(g)=4\sum_v d_v g(v)^2-\sum_I\int_I (g')^2       \tag{4}
$$
is the square of the boundary divisor with these piecewise
linear coefficients. This follows by the same intersection
expansion, since a strict lift meets $16d_v$ conics and has
intersection $4d_v$ with the pulled-back hyperplane by
projection. The constant function one has square $64d$.

The [section inequality and compactness argument](intermediate.md#3-section-inequality)
apply to (4). One may resolve the rest of the normalization
without changing this boundary. In clearing denominators by
traces, use the squarefree monomial basis in the chosen radicals.
Each trace after multiplication by a basis monomial is regular
on the normal affine base by integrality. Multiplying by the
product of the radicands suffices to clear the variable
denominators. The possible extra poles are bounded by a fixed
multiple of the hyperplane and absorbed by the same small shift
as in the section argument. At odd center primes the charts of
§2 give unit radicals or a single simple branch radical integral
over the chart. The prime is away from the nodes in the latter
case, with the original center parameter unchanged. A component
with a fixed label (3) is read using only unit radicals. Thus
the local order estimate holds there as well. At all other
places the cleared polynomial in signed roots and radicals has
bounded denominator and archimedean sizes since the radicands
are fixed polynomials with bounded inputs.

For each prime the chosen lift selects one combined label over
its nearest endpoint. At an interior mark this is the endpoint
of the lifted interval obtained in the node chart, where the
normalized forms in (3) remain units. The orbit of the marked
interval has size at most $4d/2^{r_n}$. In fact the base node
has at most four conjugates, and above each such node only
that fraction of conics has the specified label at the chosen
end. The two orientations of a projective label are matched
by conjugation, also when the leading root is imaginary.

## 4. A function for each prime

Let $t\in[0,1]$ be the exceptional absolute index divided by
the exponent, or one for a full row. Write $z=2^{-r_{n(p)}}$.
Give weight $t$ to every vertex in the selected label over
both orientations of $n(p)$ and zero elsewhere. Interpolate
linearly on all intervals, except that on the orbit of the
marked interval we impose value one at distance $1-t$ from
the selected endpoint, using two linear pieces. A vertex mark
already has value one. Denote the resulting function by $b_p$.

The loss $Q(1)-Q(1-b_p)$ before imposing the extra interval
condition is $(16t+8t^2)dz$. Indeed the selected vertices have
total degree $2dz$, each degree contributing sixteen incident
intervals with other endpoint zero. Per adjusted interval the
additional loss is
$$
             1-t+\frac1{1+t}-\frac{t^2}2 ,
$$
by subtracting the original interpolation energy. Therefore
$$
       Q(1)-Q(1-b_p)
         \le dz\left(4+12t+6t^2+\frac4{1+t}\right)
         \le24dz .                                            \tag{5}
$$
The last expression in parentheses is increasing on $[0,1]$.

Take the pointwise maximum $b$ of the functions $b_p$.
The loss for $b$ is at most the sum of (5). Indeed in the
vertex term of (4) the loss is a positive multiple of
$2b-b^2$, nonnegative and increasing on $[0,1]$. At almost
every point of an interval the derivative of the maximum
comes from one function attaining it. Thus the energy of the
maximum is at most the sum of energies.

If (2) fails, $1-b$ has positive square and nonnegative
vertex values, some positive by (4). It vanishes at all marks.
A small downward constant shift now gives strict separation
as required by §3. Only finitely many combinatorial cases occur
since $r_n\le6$ bounds the number of primes in a violation of
(2). For each fixed pattern include the endpoints of its
closed position intervals in the compactness argument,
retaining the choice of nearest endpoint at a midpoint.
The construction still works there. This proves (2).

## 5. A single square at five primes

Throughout §§5–6 assume at most five distinct primes divide
$e$. Suppose one specified $F$ is square up to sign and take
just that double cover. There is one discarded direction per parity
for this form. These differ in the unused slot. Use two formal
copies with equal weights for each, and two separate labels
from (3) in each of the six other directions. In the discarded
directions the normalized residue has simple zeros by §2,
so there is a single strict lift of degree two.

The [one-axis matrix calculation](axial-boundary.md#4-a-criterion-for-arbitrary-sets-of-full-directions)
now applies with **three** pairs of split directions. Indeed
between adjacent split directions differing at the unused slot,
the single dominant term in (3) agrees and the normalized root
is the same on both sides. Label the two sides accordingly.
When adjacent split directions differ inside the triple, the
two dominant slots are the other two slots of the triple, in
some order. This follows by recording the position where a
triple of signs differs from the designated triple up to reversal.
At the node, the two surviving forms of these dominant slots
have a ratio whose square is a fixed sign, since their offset
multipliers have equal absolute value. Flipping both root signs
of one of them pairs the four nodes with opposite ratios. Thus
two conics give each sign correspondence. When one end is
discarded, the weights on its two copies agree and only the
total incident count matters.

Write $M_0$ for the eight-by-eight all-ones matrix with the
three matched two-by-two blocks replaced by
$\left(\begin{smallmatrix}2&0\\0&2\end{smallmatrix}\right)$.
The normalized square for linear interpolation with endpoint
weights $x,y$ is
$$
      Q/8=-\|x\|^2-\|y\|^2+\tfrac12x^{\mathsf T} M_0 y .
$$
For each prime mark the nearest label, both copies in a
discarded direction. Write $R=(1-t)/(1+t)$ as in
[the interval calculation](intermediate.md#4-a-cost-per-chosen-point).
For nonnegative nearest and opposite endpoint weights $X,Y$
the extra cost in $Q/8$ of forcing a zero on the interval is
at most
$$
           \frac{(X+RY)^2}{4R}\quad\text{on a split label},
        \qquad \frac{(X+RY)^2}{2R}\quad\text{otherwise}.
$$
Indeed the orbit sizes are at most four and eight respectively.
A mark at a vertex has $R=0$ and requires $X=0$, with zero
cost. These bounds are per prime, including when both copies
are marked. Multiple marks on an interval cost at most the sum,
by the same calculation as in the cited proof.

Let $u\ge v$ be the counts of distinct marked labels per side
including formal copies. Thus $u+v\le7$, $u\le6$. Initially
put zero on these labels. With one on each available label,
$A=8-u,B=8-v$, the normalized square is at least
$$
                   -A-B+(AB-v)/2 .                            \tag{6}
$$
This follows by summing the available entries, with a negative
correction possible only at a split pair with a deleted column.

**When $u\le4$**, raise each marked weight used by just one
prime to $R/2$, including both copies where appropriate.
Each such split mark gains at least $3R/4-R^2/4$, since its
available row or column sum is at least three. Cross terms
from the increases are nonnegative. It costs at most $9R/16$,
so the net loss is at most $1/16$. For a discarded mark the
gain on both copies is at least $2(R-R^2/4)$, greater than
the cost $9R/8$ when $R>0$. Each repeated mark, counted per
prime, still costs at most $1/2$.

* For $u+v\le5$ the bound (6) is at least $5/2$. Equality
  in this bound requires $(4,1)$, with at least one mark used
  by just one prime. Indeed at least three distinct labels
  before formal duplication are needed in that case. Thus
  the resulting square is positive.
* For $u+v=6$ the bound (6) is at least one. If a mark is
  repeated, both discarded directions must occur to reach
  six labels, and exactly two primes use the repeated mark.
  Now the starting square is at least two. For $(4,2)$ the
  second side deletes just a discarded direction, so the
  available sum is 24. For $(3,3)$ at most one negative
  correction occurs, also giving at least 24.
* For $u+v=7$ we have $(4,3)$ with both discarded directions
  marked. There is at most one negative correction, so the
  starting square is at least $1/2$. No mark is repeated.

In each case the indicated costs leave positive square.

**When $u=5$**, use $3/2$ on the three available first-side
labels and one on the remaining second-side labels. If $v=0$
the starting square is $13/4$ and the costs are at most $5/2$.
Otherwise there are four distinct first-side marks including
one discarded direction. The only other prime gives $v=1$
or $2$. The available matrix sum is at least 20 for $v=1$
and equals 18 for $v=2$, giving starting square at least $3/4$.
Set all first-side marked weights to $R/2$. Each copy gains
at least $3R/2-R^2/4$ and costs at most $9R/16$, charging one
such cost per copy. When $v=1$ keep the other mark at zero
for cost at most $9/16$. When $v=2$ give both its copies
weight $R/2$. It gains at least $2(9R/8-R^2/4)$ for cost at
most $2R$. Again the result is positive.

**When $u=6$**, all five primes lie on the first side, one
in the discarded direction and four in distinct split labels.
Use weight two on the two available first-side labels and
half the sum of their rows on the second side. Exactly as in
[the six-label calculation](intermediate.md#5-all-patterns-except-three-doubled-directions),
the result is one if the unused labels are in different
directions, zero if they are in the same one. Each second-side
weight is at most $3/2$. Set the marked weights to $R$.
Each copy gains at least $7R/2-R^2$ and costs at most $25R/16$.
Thus only the zero case with every mark at a vertex remains.

At equality the six selected labels have the same linear
coefficient four in the variation of $Q/8$, counting the
discarded mark twice. By the [weight argument](intermediate.md#6-the-limiting-weights),
only masses $1/3$ on the discarded direction and $1/6$ on
each of the four other marks remain. As in §4 and the cited
argument, outside computable proper equations all indices
must therefore be arbitrarily close to full and the masses
arbitrarily close to these values. The five primes occupy
three directions of one parity, both signs occurring in each
of the two split directions.

## 6. Removing the last pattern

Apply [singleton interpolation](singleton-interpolation.md)
with the four-slot parameter $Y$ for the missing direction.
We verify the changes needed for this branched cover.

The double cover remains connected on the geometric generic
fiber. Indeed a simple affine zero of $F$ dominates the parameter
line by [the four-slot argument](../four-prime-curves/moving-arithmetic-triples.md#3-connectedness-on-the-end-fibers).
On this curve the three active phases are monomials up to
constants in a common parameter after a power substitution.
The fourth is not, since its phase difference has coefficient
product three, whereas a monomial would give one. Thus $Y$
is nonconstant there.
This ramification excludes a pullback from the parameter line.
The affine cover given by adjoining the single radical is smooth
on a generic fiber. The branch divisor is reduced at the generic
point of each component by the two independent gradients in
[the cube-root calculation](../four-prime-curves/moving-arithmetic-triples.md#2-affine-branch-curves).
Indeed every zero has that description and the remaining slot
has nonconstant offset along each component. Exclude the images
of singular points of this divisor, of singular points of the
original affine surface and of any vertical
components. Also exclude the critical values of $Y$ restricted
to each horizontal branch curve. This removes only finitely
many computable parameters in characteristic zero. Consequently
the polynomial and integral basis presentations of the
[section argument](singleton-interpolation.md#5-frozen-sections-and-interpolation)
apply with this radical.

The table of [the parameter calculation](singleton-interpolation.md#2-three-lists-of-parameters)
now has degree $d=48$ and five labels of sizes $16,8,8,8,8$,
giving precisely the masses just found. A horizontal component
of the discarded direction has two sheets at every generic
marked point, used together. The split components have constant
sign by (3), so this subdivision into labels is fixed as $Y$
varies. The two orientations of a split label are paired by
complex conjugation, also for imaginary leading signs. This
gives the disjoint opposite-end lists required there.

In [the four-slot end charts](singleton-interpolation.md#4-end-expansions-and-the-missing-points)
the monomials of §2 normalize each radical to the square root
of a unit at the chart origin. Indeed the inverse ordinary phases
and the exceptional homogeneous forms vanish there. The leading
constants are $\pm1$ or $\pm3/2$ up to the rational sign twist.
All are units at the center primes. After a constant field
extension the simple-root expansions are integral outside
two and three and the parameter cover splits without
ramification at both ends. The monomials are Laurent series
with bounded negative exponents in the two parameters since
the normalized remaining variables are units. In a split direction
the chosen sign agrees with the label at the endpoint by (3).
At either orientation exactly half the points in each whole
label come from either omission, since the base has four per
omission and each has the same number of lifts in that label.
Thus the unused omission still gives the full one-end discount
$m=b_{s_*}/2$ at the largest label. All the hypotheses for
[the interpolation and product formula](singleton-interpolation.md#5-frozen-sections-and-interpolation)
hold with these $b_s,d$ and the fixed genus of this cover.
They give the same contradiction outside computable proper
curves and bounded height. This proves §1.
