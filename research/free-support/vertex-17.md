# The exceptional triple via a single elliptic curve over the eighth cyclotomic field

**2026-12-29. AI-generated proposed proof, unrefereed.** This is an
independent check of the exception in [Christian's vertex rank
argument][ranks]. His [proof over the Gaussian field][gaussian]
uses two curves. The proof here uses one curve over a quartic
field, with the same rational parameter in four completions.

**Proposition.** Let $a^2+b^2=n^2$ be a primitive integer triple,
$n>0$ and $ab\ne0$. Suppose there are integers $r,s$ with
$$
      n^2+a^2=34r^2,\qquad 5n^2+8a^2-12na=17s^2 .
$$
Then $(n,a,|b|)=(5,3,4)$. Conversely this triple works with
$r^2=s^2=1$.

At a vertex $U_s=\prod_j Z_j^{s_j}$ of a grid, applying this to
either signed coordinate gives $|K_s|=|a^2-b^2|=7$ in the
exceptional case. The [common divisor theorem](../hadamard/common-parts.md)
then forces the product $L$ of the four outer root gcds to equal
seven, since 3 is a nonsquare modulo 7. Hence the exception is
impossible at every vertex with $|K_s|/L$ nonsquare. The remaining
possibility is excluded by [two separate descents at denominator
five](../vertex-five/). Thus the exceptional triple cannot occur
in a grid, regardless of the center primes.

All finite calculations are in [vertex_17.py](vertex_17.py).
Run `python3 -B research/free-support/vertex_17.py` with Python
3.10 or later. It needs no external libraries, precomputed points
or rank tables.

## 1. Splitting the quartics

The hypotenuse $n$ is odd, so $a$ is odd. The integers
$(n+a)/2,(n-a)/2$ are coprime with square product. Thus
$n=m^2+l^2$, $a=m^2-l^2$, $|b|=2|ml|$ for coprime nonzero
$m,l$ of opposite parity. Put $t=m/l$. The equations become
$$
      m^4+l^4=17r^2,\qquad m^4-6m^2l^2+25l^4=17s^2 .        \tag{1}
$$
Neither $m$ nor $l$ is divisible by 17, and subtraction modulo 17
gives $t^2=4$ there. Choose the sign of $m$ so $t\equiv2\bmod17$.
Neither is divisible by 5 either, since 17 is a nonsquare modulo 5.

Use $K=\mathbf Q(z)$ with $z$ a primitive eighth root of unity,
$\mathrm i=z^2$, and the root sets
$$
       \mathcal D=\{z,z^3,z^5,z^7\},\qquad
       \mathcal C=\{2+\mathrm i,2-\mathrm i,-2+\mathrm i,-2-\mathrm i\}.
$$
For each pair of distinct roots $u,v$ in the **same** set we claim
$$
             \frac{(m-ul)(m-vl)}{(2-u)(2-v)}\in K^{\times 2}.     \tag{2}
$$

Here are details on the field. The power basis is integral of
discriminant 256. Indeed only two could divide its index, and
$1-z$ has Eisenstein polynomial at two. The Minkowski bound
$24/\pi^2<3$ and the principal prime $(1-z)$ of norm two give class
number one. The units modulo squares have dimension two by Dirichlet's
unit theorem. A basis is $z,\epsilon=1+z-z^3=1+\sqrt2$.
The norm to $\mathbf Q(\mathrm i)$ sends $z$ to $-\mathrm i$,
a nonsquare, and $\epsilon$ to $-1$, a square there. The norm to
$\mathbf Q(\sqrt{-2})$ sends $\epsilon$ to $-1$, a nonsquare
in that field. This proves independence. Every conjugate of $z$
is an odd power, and $\epsilon$ goes to itself or $-1/\epsilon$.
Since $-1$ is a square in $K$, conjugation acts trivially on unit
square classes.

For $\mathcal D$ the four factors $m-ul$ are pairwise coprime.
Their differences away from $l$ are supported at two, where the
factors are units by parity. The prime 17 splits completely, and
at each prime above 17 precisely the root reducing to 2 has a factor
of odd order by (1). The same holds for $m=2,l=1$. At every other
prime the orders are even. Thus $(m-ul)/(2-u)$ is a unit times a
square. The four units have the same square class by conjugation,
giving (2).

For $\mathcal C$ work first in $\mathbf Z[\mathrm i]$. Root
differences are supported only at 2 and 5. At two all factors
are again units. At either prime above 5 the only possible repeated
root reduces to zero, excluded by $5\nmid m$. Thus the factors are
pairwise coprime. The same parity argument at 17 and away from 17
shows each ratio is a square up to a Gaussian unit, and all four
Gaussian units are squares in $K$. This proves (2).

At the place $z\equiv3\bmod41$, test (2) on all 42 projective
residues $[m:l]$, allowing zero as a square. The twelve tests leave
$$
                           t\equiv2,\ 16\pmod{41}.                \tag{3}
$$

## 2. A rank bound

Choose $u=z,v=z^3,c=2+\mathrm i,d=-2-\mathrm i$. Put
$f(T)=(T-u)(T-v)(T-c)(T-d)$ and $g=f(2)$. Multiplying two
instances of (2) gives $V^2=g f(t)$ for some $V\in K$. Set
$$
\begin{aligned}
 k&=g(u-c)(u-d), & X&=k(t-v)/(t-u), & Y&=k(u-v)V/(t-u)^2,\\
 A&=g(u-c)(d-v), & B&=g(u-d)(c-v).
\end{aligned}
$$
Direct substitution gives
$$
          E:\quad Y^2=X(X+A)(X+B),\qquad
          \frac{dX}{2Y}=-\frac{dt}{2V}.                          \tag{4}
$$
In ascending powers of $z$, $A=(88,-61,-12,23)$ and
$B=(32,-67,-60,-55)$.

Use [full two-descent](https://math.bu.edu/people/drhast/Notes/Math844-elliptic-curves-notes.pdf#page=118)
over $K$ and over its completions. The homomorphism on points
modulo doubles into pairs of square classes records the first two
of $X,X+A,X+B$. At a zero use the product of the other two in
its place, and at infinity use ones. The third class is the product
of the first two. The map is injective by the halving criterion
for three rational roots.

At any prime not dividing $2AB(A-B)$ the orders are even. Indeed
a negative order of $X$ occurs on all three factors, and otherwise
at most one factor can be nonunit. The same assertion follows
directly at the torsion points with $Y=0$. The following list
contains the entire support of $2AB(A-B)$ in order of use.
$$
  1-z,\quad 1+z+z^3,\quad 1-z-z^3,\quad 2+\mathrm i,\quad
  2-z,\quad 2-z^3,\quad 2+z^3 .
$$
Their norms are $2,9,9,25,17,17,17$. The primes of norms 9 and
25 are prime because $T^4+1$ has no root modulo 3 or 5. The
checker divides out the list and verifies the remaining norms
are one. Together with the two units this leaves nine bits per
coordinate, hence eighteen global bits.

At a completion $F$ above $p$, the image has dimension two if
$p$ is odd and six if $p=2$. In fact $E(F)$ contains the
[additive group of the integers of $F$ up to finite index](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=216).
On the finite quotient the kernel and cokernel of doubling have
equal size. Thus $|E(F)/2E(F)|/|E(F)[2]|$ is one at odd primes
and $2^{[F:\mathbf Q_2]}=16$ at two. Here $|E(F)[2]|=4$.

The following details explain how the checker obtains **exact**
local restrictions using only samples.

1. For a local square class retain the order modulo two. For its
   unit part at odd primes use the residue field square character.
   At $\pi=1-z$ use units modulo $\pi^9$. This suffices by Hensel
   since $v_\pi(2)=4$. As $(\pi^9)=(4\pi)$ two coefficient tuples
   agree modulo $\pi^9$ precisely when they agree modulo 4 and
   the sum of their differences is divisible by 8. Among the 256
   units there are eight squares. Starting with that subgroup, label
   each new coset of the current subgroup by adding a fresh bit,
   giving five bits for units.
2. Start the local image with the torsion classes. Sample $X$ near
   each root, also allowing $X$ of order $-2$ at $\pi$. Admit a
   triple only if its product is a square in the completion. Each
   accepted triple then comes from a point. Once its span reaches
   the known dimension it is the entire image. Failure to reach
   that dimension would abort the calculation.
3. Pull the linear equations of each local image back through
   the square-class map on the eighteen global bits. The successive
   dimensions left by binary elimination are
   $$
                      12,\ 10,\ 8,\ 6,\ 4,\ 3,\ 3 .
   $$
   Thus $\dim E(K)/2E(K)\le3$. The full two-torsion accounts
   for two dimensions, so the Mordell–Weil rank is at most one.

## 3. Comparing four local parameters

Let $P_0$ be the image of $(2,g)$ in (4). At the four places over
41 use the roots $z=905,834,847,776\bmod41^2$, respectively
$3,14,27,38\bmod41$. Each gives good reduction, as
$AB(A-B)$ is a unit. At each $t_0=2,16$ choose one local point
$P_j(t_0)$ in embedding $j$, using $P_0$ at 2. Write $N$ for
its order after reduction and $R$ for the residue
$$
          R=\frac{(-X/Y)([N]P_j(t_0))}{41}\bmod41,
$$
where $-X/Y$ denotes the parameter at infinity, zero there.
Here is the table of $(V\bmod41,N,R)$.

| $z\bmod41$ | $t_0=2$ | $t_0=16$ |
| --- | --- | --- |
| 3 | $(27,6,33)$ | $(11,12,27)$ |
| 14 | $(35,6,32)$ | $(6,18,2)$ |
| 27 | $(23,24,36)$ | $(8,4,4)$ |
| 38 | $(9,18,16)$ | $(2,9,12)$ |

The calculation uses the chord and tangent formulas modulo $41^2$.
At the first vertical chord after reduction, the slope has numerator
a unit and denominator divisible by 41. Its reciprocal $w$ then
gives the new parameter modulo $41^2$. Indeed the new coordinates
start with $w^{-2}$ and $-w^{-3}$, with relative errors divisible
by $w^2$. An exactly vertical chord has $w=0$.

Use the local elliptic logarithm $\log_j$ for $dX/(2Y)$, defined
on the kernel of reduction by formal integration and extended to
all points by division after taking a multiple. It kills torsion.
Since the parameter agrees with this logarithm modulo $41^2$ on
the kernel, we get $\log_j P_j(t_0)/41\equiv R/N\bmod41$.
All the $N$ are units. In particular $P_0$ is nontorsion, so the
rank is one. For any global point $P$ there is a **single**
$q\in\mathbf Q$ with $\log_j P=q\log_j P_0$ in every embedding.

Write $t=t_0+41h$ in (3). The two possible local signs of the
ordinate give signs $\sigma_j\in\{1,-1\}$. By (4),
$$
    \frac{\log_j P}{41}
          \equiv \sigma_j\left(\frac{R_j(t_0)}{N_j(t_0)}
                         -\frac{h}{2V_j(t_0)}\right)\pmod{41}.
$$
Indeed $V_j(t_0)$ is a unit. The branch of $1/(2V)$ therefore
has integral Taylor coefficients, and after integration each
term of degree $k\ge2$ in $t-t_0$ has order at least
$k\,v_{41}(t-t_0)-v_{41}(k)>v_{41}(t-t_0)$.

Divide by $R_j(2)/N_j(2)$ and compare the four squares, so that
no sign choice is needed. Testing the 41 residues of $h$ leaves
none for $t_0=16$ and only zero for $t_0=2$.

Finally suppose $t\ne2$ in the second disk. Two embeddings have
the same sign $\sigma$. Integrate as above and divide the
difference by $t-2$. In both embeddings we would have
$$
      \frac{41(1-\sigma q)}{t-2}
         \equiv\frac{N_j(2)}{2V_j(2)R_j(2)}\pmod{41}.
$$
The four right sides are $37,16,22,18$, all distinct. This is
impossible since the left side is rational and the two signs agree.
Thus $t=2$, and coprimality gives the claimed triple.

## 4. An extra rank-four curve at denominator five

The following calculation records the rank test before applying the
[denominator-five exclusion](../vertex-five/). It gives an independent
check on the marks for this triple.

[Christian's theorem][ranks] attaches forty curves with distinct
$j$-invariants to any proper grid, five to each vertex. It requires
at least 36 to have rational rank at least three, and at least 16
to have rank at least four. These are simultaneous lower bounds.
The [prime numerator theorem][prime] gives a second way to deduce
the counts when the exceptional denominator occurs.

If a vertex has denominator five, the common denominator square
class is 5 and $L=7$. By [the circle lemma][prime] at most one
vertex then has $|K|/L$ square. Hence the other seven already
contribute 28 distinct signed curves of rank at least four. Here
is **one more** on the denominator-five vertex itself.

Take $a_0=-4,n=d=5$ in [the signed curve](../four-prime-endpoints/signed.md#1-statement),
using the nonsquare-denominator scaling from [the vertex theorem][ranks].
The equation is
$$
                Y^2=X(X^2-2840X+2021300).
$$
Four points, found with PARI/GP and checked by substitution, are
$$
        (34,8092),\quad(85,12325),\quad(205,17425),\quad(405,20475).
$$
Their abscissa square classes and the class of $(0,0)$ are
$$
          2\cdot17,\quad5\cdot17,\quad5\cdot41,\quad5,\quad
          17\cdot29\cdot41 .
$$
These are independent by testing the primes $29,2,41,17,5$ in
that order. The abscissa map modulo squares (value $2021300$ at
the origin) factors through the quotient by doubling. The quadratic
factor has negative discriminant, so the two-torsion has dimension
one. The rank is therefore at least four.

Thus **if a denominator-five vertex occurs**, at least 38 of the
forty curves have rank at least three by [the vertex theorem][ranks],
and at least **29** have rank at least four.

[prime]: https://github.com/keeperxy/magic-squares-of-squares/blob/69d703d41f57666ce66d49f87a8855fe82709206/research/hadamard/prime-twists.md
[ranks]: https://github.com/keeperxy/magic-squares-of-squares/blob/e5ca1527492add8939a21201a38fa5c7c235f98f/research/hadamard/vertex-ranks.md
[gaussian]: https://github.com/keeperxy/magic-squares-of-squares/blob/ff75b9b50b7f6d5c457c65e8619e81a30d88bd0e/research/hadamard/vertex-17.md
