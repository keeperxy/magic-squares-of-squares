# Bounded, nearly equal exponents with arbitrary denominators

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use the [side and diagonal hypotheses](README.md#1-the-three-patterns)
and put
$$
  M=AB,\qquad \rho=\min(2n-1,2m-1),\qquad \Delta=2|n-m|.
$$

**Theorem.** For either ordering and without a sign assumption,
$$
   \rho<1024,\qquad \Delta\le10^{-60}
       \quad\Longrightarrow\quad
   \log_2 M<10^{60},\qquad \log\log x<146 .                     \tag{1}
$$
The last logarithms are natural. The small width and the large
constants simplify the proof. In particular the bound is uniform
for equal exponents even when the reduced denominator tends to
infinity. Together with [the large-exponent estimate](height.md)
it yields effective finiteness for **all** equal rational exponents.

The method keeps two variables in the Laurent polynomial of the
[one-variable argument](runge.md). We impose conditions by weight
on the series at two primes. The resulting auxiliary equation has
bounded degree. Two terms of least order at one prime give a
monomial of small height at **both** primes. On the corresponding
binomial curve the auxiliary equation still gives a nonzero
polynomial in one variable. Removing common factors before
specialization is essential here.

## 1. Two systems of rank four over a rational function field

Suppose, for a contradiction, that
$$
   \eta=10^{-60},\qquad \Delta\le\eta,\quad \rho<1024,
   \qquad L_0=\log_2 M\ge 10^{60},\qquad J=10+\eta L_0.
$$
In particular $J/L_0\le11\eta$. All coefficient estimates below
use base two. The first pattern, agreement of 2 and 3, is
impossible. Indeed [§3 of the sign argument](README.md#3-agreement-of-2-and-3)
gives $k-g\ge 7g/2$ from $p^{7g-2(k-g)}<7$ since the
exponent is integral and $p\ge7$,
so $n-1>3$ and $(n-1)/(m-1)<7/4$, a contradiction.

We describe two base variables $Z,V$ and four functions
$E_0,\ldots,E_3$. The same letters denote the indeterminates
and the quantities evaluated at the grid.

### Case I. Lines 1 and 3 agree

Use $Z=z$, $V=v$, $G$ and the places of
[the quartic construction](runge.md#1-a-quartic-with-two-distinguished-places).
The computation of the orders and the quartic there uses no
equality of exponents. We have
$$
 \begin{gathered}
  (1-Z^2)V^2G^4-(1-6ZV+Z^2V^2)G^2-(1-Z^2)=0,\qquad
  (E_i)=(G^{-1},1,G,G^2),\\
  \tau=2n-1,\qquad \nu=2m-1,\\
  (v_{\mathfrak p}(Z),v_{\mathfrak p}(V))=g(1,\tau),\qquad
  (v_{\mathfrak q}(Z),v_{\mathfrak q}(V))=h(1,\nu).
 \end{gathered}                                                    \tag{2}
$$
At the conjugate places the orders reverse, and $Z,V,G$ are
units elsewhere in $K=\mathbf Q(\sqrt2)$. At both real
embeddings their absolute values and inverses are less than 80.
By (2) and (3) of the sign argument,
$B^2<A^\tau$ and $A^4<(100/41)B^\nu$. This gives
$A^{8-\tau\nu}<(100/41)^2<7$, so $\tau\nu>7$.

### Case II. Lines 1 and 2 agree

Write $r=n-1$, $s=m-1$, so $s>3$ by
[§4 of the sign argument](README.md#4-agreement-of-1-and-2).
Use (1), (2), (4) there with $C$ in (1) there equal to $A$.
Here we write $C=u/B^2$ for its odd integer quotient. Put
$$
 \begin{gathered}
      Z=A/B^2,\qquad V=p^{k-g}/q^{2(\ell-h)},\qquad
      \tau=r,\qquad \nu=s,\\
      y_0^2=(C^2-Z^2)/8,\qquad y_1^2=(9-cV^2)/8,
      \qquad (E_i)=(1,y_0,y_1,y_0y_1),\\
      (v_p(Z),v_p(V))=g(1,\tau),\qquad
      (v_q(Z),v_q(V))=-2h(1,\nu).
 \end{gathered}                                                    \tag{3}
$$
The roots $y_0,y_1$ are rational with denominators dividing
$B^2,q^{2(\ell-h)}$, respectively. Indeed they can be taken
as $v/(2B^2)$ and $Y/q^{2(\ell-h)}$ with the even $v$ and the
integer $Y$ of (1), (4) of the sign argument. Both $C,c$ are
units at $p,q$ by the exact orders there. We have
$$
     1<Z<C<3Z,\qquad V=Z^rB^{2(r-s)}<3,\qquad
               0<|c|V^2<63 .
$$
Thus $V>B^{-\eta}$ and $Z^r<3B^\eta$. In particular
$C,|c|<2^{3J}$.

In **both** cases
$$
       2<\tau,\nu<1025,\qquad |\tau-\nu|\le\eta .              \tag{4}
$$
At each real embedding $Z,V$ and their inverses have absolute
value below $2^{3J}$, and $|E_i|<2^{6J}$. At finite places off
$p,q$ the base variables are units and the $E_i$ are integral.

## 2. A weighted Laurent polynomial

Set $b=128$, $a=\lceil b\tau\rceil$. We seek integers
$f_{ijk}$, not all zero, such that
$$
       F=\sum_{i=-a}^a\sum_{j=-b}^b\sum_{k=0}^3
                           f_{ijk}Z^i V^j E_k                   \tag{5}
$$
has formal weight at least one on each branch specified below.
At a zero use the local variables $Z,V$ with weights $1,\tau$
or $1,\nu$ as appropriate. At a pole use $Z^{-1},V^{-1}$
with the respective positive weights. The formal weight is the
minimum weight of a monomial with nonzero coefficient, with
weight infinity for zero. We kill individual monomials of
weight less than one, including when the weights coincide.

In Case I put $C_0=(1-6ZV+Z^2V^2)/(1-Z^2)$. Take the unique
series $U$ with constant term one satisfying
$U=C_0+V^2/U$. Over $p$ use
$G=\epsilon V^{-1}\sqrt U$ with the actual sign. Over $q$
use both signs of $G=\pm i/\sqrt U$, with $i^2=-1$.
These are [the four branches](runge.md#2-the-branches-used-by-the-point)
written in two variables. At the conjugates use the same rule
with $Z,V,G$ all inverted. Thus we have two real and four
imaginary branches, counting the two imaginary signs by
separating the coefficients of $1,i$.

In Case II the two expansions at $p$ are
$$
 y_0=\pm\frac{C\sqrt2}{4}\sqrt{1-Z^2/C^2},\qquad
 y_1=\pm\frac{3\sqrt2}{4}\sqrt{1-cV^2/9}.
$$
Use the actual signs for one choice of $\sqrt2$ and separate
$1,\sqrt2$ in the coefficients. At $q$ use
$$
 y_0=\pm\frac{Z\sqrt{-2}}4\sqrt{1-C^2/Z^2},\qquad
 y_1=\pm\frac{V\sqrt{-2c}}4\sqrt{1-9/(cV^2)}.
$$
Require each of the four terms indexed by $k$ in (5) to
vanish separately through the indicated weights after stripping
off its constant radical. This works also when the radicals are
dependent. Here again we pay for six sets of conditions.
The series in both cases converge at the stated places with
integral coefficients there, since $p,q\ge7$ and $C,c$ are
units there in Case II.

For a weight $w=\tau$ or $\nu$, the exponents in the local
variables start no lower than $-a-2,-b-2$. Thus the number
of conditions for one set is at most
$$
 \frac{(a+4+w(b+3))^2}{2w}\le \frac{(262w)^2}{2w}.
$$
Indeed after shifting to nonnegative exponents, cover each
lattice point by the unit square above and to its right.
The resulting triangle has the displayed area, and
$a\le128w+2$ by (4). All six sets together have fewer than
$210000\tau$ conditions, whereas (5) has at least
$16ab\ge262144\tau$ coefficients. Both counts are below
$3\cdot10^8$.

Here are coarse bounds on the integer matrix. No series
coefficient of total degree beyond $10^6$ is needed, by the
same triangle estimate. In Case I the coefficient of total
degree $l$ in $U^{j/2}$, $|j|\le2$, has denominator dividing
$2^l$, since $U-1$ is integral and starts in total degree two.
Its absolute value is at most $2\cdot64^l$ by the same disk
estimate as in [the one-variable construction](runge.md#3-an-integral-laurent-polynomial-of-controlled-height),
now on $|Z|,|V|\le1/64$. In Case II, the binomial coefficients
of order $j$ have absolute value at most one and denominator
dividing $4^j$. Clear all denominators with
$(2^8\cdot9 C^2|c|)^{10^6+2}$. This suffices also for the
prefactors in the expansions. In either case the integer
entries are bounded by $2^{10^8 J}$, using
$C,|c|<2^{3J}$ in Case II. The maximal minors of a full set
of independent rows on one more column than the rank now
give a nonzero solution with
$$
                     |f_{ijk}|\le 2^{10^{17}J}.
$$
Choose the columns to include a basis. The bound follows
from the determinant expansion, or take a coordinate vector
if the rank is zero.

## 3. Common factors and specialization

Write $Z^aV^bF=\sum_k P_k(Z,V)E_k$. Take a primitive
integer polynomial $D$ representing the gcd of the nonzero
$P_k$ over $\mathbf Q$, and put $Q_k=P_k/D$. The $Q_k$
have integer coefficients by Gauss's lemma. To retain the
weight conditions divide $F$ by
$$
                   D_0=Z^{-i_0}V^{-j_0}D,
$$
where $(i_0,j_0)$ is **any** exponent pair of a nonzero term
of $D$. In each of the four weight directions $D_0$ has
weight at most zero because its constant coefficient is
nonzero. Formal weights add under multiplication, since
the initial forms are Laurent polynomials over a field.
Thus $F_0=F/D_0$ still has weight at least one in every
required expansion. In particular this is division of
polynomials before any evaluation, valid even if $D$ itself
vanishes at the grid.

The bidegrees of $Q_k$ are at most $(2a,2b)$ and their
coefficients have absolute value at most $2^{10^{26}J}$.
For the latter bound substitute $Z=T$, $V=T^{2a+1}$,
so all coefficients are preserved. The resulting degree is
below $10^8$. The leading coefficient of each nonzero quotient
has absolute value at most $2^{10^{17}J}$, and its roots are
also roots of the corresponding dividend, hence have
absolute value at most $1+2^{10^{17}J}$. Expanding the
linear factors gives the claim.

The exponents of $F_0$ lie between $-3a,3a$ and $-3b,3b$.
Consequently its value at the grid has absolute value below
$2^{10^{27}J}$ at either real embedding. Off $p,q$ it is
integral. In Case I the orders at **both** places over
$p$ are at least $g$, and at both over $q$ at least $h$.
In Case II the orders are at least $g$ at $p$ and $2h$ at
$q$. These follow termwise from the convergent series, whose
coefficients remain integral at the places in question
because the $Q_k$ have integer coefficients. A nonzero
value would imply $L_0\le10^{27}J$, by the norm in Case I
or directly in Case II. This contradicts $J/L_0\le11\eta$.
Thus
$$
                   \sum_{k=0}^3 Q_k(Z,V)E_k=0                  \tag{6}
$$
at the grid.

## 4. Elimination remains nonzero on binomial curves

In Case I take $R(Z,V)$ to be the resultant in $G$ of the
quartic in (2) and $G\sum_k Q_k E_k$, of degree at most
three in $G$. In Case II take $8^4$ times the product of
$\sum_k Q_k E_k$ over both choices of each sign of $y_0,y_1$,
using (3) to eliminate their squares. We have
$$
  R\in\mathbf Z[Z,V],\qquad R(Z,V)=0\ \text{at the grid}.
$$
Its bidegrees are less than $(10^7,10^4)$ and its coefficients
have absolute value at most $2^{10^{28}J}$. Indeed in Case I
expand a determinant of size at most seven with at most
four rows from the $Q_k$ and three from the quartic.
In Case II there are four factors and at most two powers of
each of the quadratics in (3). In both cases each $Q_k$
has fewer than $10^8$ terms.

For any coprime integers $r_0>d>0$ and nonzero $e_1,e_2$
in $K$ in Case I or $\mathbf Q$ in Case II,
$$
                   R(e_1T^d,e_2T^{r_0})\ne0                    \tag{7}
$$
as a polynomial in $T$. Indeed the $Q_k$ cannot all vanish
identically under the substitution. Its kernel is generated
by $V^d-(e_2^d/e_1^{r_0})Z^{r_0}$, as seen by reducing the
degree in $V$ below $d$ and comparing powers of $T$ modulo
$d$. A common factor over $K$ would also give one over
$\mathbf Q$ by adjoining its distinct conjugate if necessary.

In Case I the quartic is irreducible over $K(T)$ by
[the quartic argument](runge.md#1-a-quartic-with-two-distinguished-places).
That proof only uses $r_0>d$, nonzero coefficients and a
real field. Since the second polynomial has degree at most
three and the quartic retains degree four, their resultant
stays nonzero. In Case II the two substituted radicands have
simple roots and different positive degrees $2d,2r_0$.
Neither radicand nor their product is a square, even over
$\overline{\mathbf Q}(T)$, so the four basis elements are
independent. This proves (7), in particular $R\ne0$.

## 5. Two least terms at the larger prime power

Choose the place over the larger of $A,B$ in (2) or (3),
with underlying prime $l$. Put $H=|v_l(Z)|\log_2 l$, writing
$v_l$ for the chosen place. Then
$$
  L_0/2\le H\le2L_0,\qquad v_l(V)/v_l(Z)=w\in\{\tau,\nu\}.
$$
Since $R$ vanishes, two distinct terms attain the least
order there. For their exponent difference $(i,j)$,
$$
                |i+jw|H\le10^{28}J,                            \tag{8}
$$
by the bound on their nonzero integer coefficients. In
particular $|i+jw|<1/2$. Thus $i,j$ have opposite signs
and $|i|>|j|>0$. Write $r_0/d=-i/j$ in lowest terms.
We have $r_0<10^7$, $d<10^4$, and (4), (8) give
$$
   \max(|d\tau-r_0|,|d\nu-r_0|)\le 3\cdot10^{28}J/L_0 .
$$
It follows that $e=V^d/Z^{r_0}$ is of small height. More
explicitly, set
$$
            D_e=p^{|v_p(e)|}q^{|v_q(e)|}
$$
using the places in (2) or (3). Their conjugates in Case I
give the same absolute orders. Thus $D_e e,D_e/e$ are
integral, and $D_e<2^{10^{30}J}$ since each absolute order
times the logarithm of its prime is at most $6\cdot10^{28}J$.
At each real embedding $|e|,|1/e|<2^{10^8 J}$.

Choose $u,v$ with $du+r_0v=1$ and $|u|,|v|\le10^7$.
Putting $\beta=Z^u V^v$ gives
$$
              Z=e^{-v}\beta^d,\qquad V=e^u\beta^{r_0}.
$$
The polynomial
$$
     D_e^{10^{15}} R(e^{-v}T^d,e^u T^{r_0})
$$
is nonzero by (7) and has $\beta$ as a root. Its coefficients
are algebraic integers and at both real embeddings they have
absolute value less than $2^{10^{46}J}$. Indeed no power of
$e$ used in the substitution has absolute exponent above
$10^{15}$, and $R$ has fewer than $10^{11}$ terms.

Finally at the same place used in (8),
$$
     |d(u+vw)-1|=|v(dw-r_0)|<1/2,\qquad
     |v_l(\beta)|\log_2 l> H/(2d)\ge L_0/(4\cdot10^4).
$$
After removing any power of $T$ the constant coefficient
if $\beta$ has positive order, or the leading coefficient
if it has negative order, is divisible at that place to
at least $|v_l(\beta)|$. This follows by evaluating the
polynomial or its reciprocal. Taking the absolute norm
of that nonzero coefficient gives
$L_0/(4\cdot10^4)<2\cdot10^{46}J$, again impossible.
This proves the bound on $M$. Since $n,m<513$,
$\log\log x<\log(513\cdot10^{60}\log2)<146$, proving (1).
