# Comparable bounded exponents in either order

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use the [side and diagonal hypotheses](README.md#1-the-three-patterns).
Put
$$
  \tau=2n-1,\qquad \nu=2m-1,\qquad
  \rho=\min(\tau,\nu),\qquad \Delta=|\tau-\nu|.
$$

**Theorem.** Without any sign or integrality assumption,
$$
  \rho<1024,\quad \Delta\le\rho/2
       \quad\Longrightarrow\quad
  \log_2(AB)<10^{1000},\qquad \log\log x<2310 .                 \tag{1}
$$
The last logarithms are natural. Together with the
[large-exponent estimate](height.md) this gives
$\log\log x<1943000$ for $\Delta\le\rho/5$ at **all**
exponents. These are upper bounds, leaving smaller values open.

As in [the narrow-band argument](weighted.md), a Laurent
polynomial imposes a relation of bounded degree on two units.
This time the least terms at the two primes may give entirely
different slopes. We obtain a small monomial in **three** units,
using one slope at each prime. The resulting curve has a
[geometric restriction on its factors](sections.md) that makes
a [second Laurent polynomial](polygon.md) possible.

## 1. Size hypotheses and signs

Suppose
$$
       L_0=\log_2(AB)\ge10^{1000},\qquad
       \rho<1024,\qquad 2/3\le\tau/\nu\le3/2.
$$
Lines 2 and 3 cannot agree. Indeed
[the sign argument](README.md#3-agreement-of-2-and-3)
gives $n-1\ge7/2$ since $p^{7g-2(k-g)}<7$, and
$m-1<4(n-1)/7$. This gives
$\tau/\nu>(2(n-1)+1)/(8(n-1)/7+1)\ge8/5$.

Use Case I for agreement of 1 and 3 and Case II for agreement of
1 and 2. In either case, by (2), (3) of the sign argument,
$$
    B^2<A^\tau,\qquad A^4<(100/41)B^\nu .
$$
Consequently $A^{8-\tau\nu}<(100/41)^2<7$, so $\tau\nu>7$.
We have
$$
       2<\tau,\nu<1536,\qquad
       \min(\log_2 A,\log_2 B)>L_0/2000 .                       \tag{2}
$$
In Case II also $\nu>7$ by $m>4$.

Choose the orders of $w_1,w_2,w_3$ to be
$$
    (k-g,k,k),\qquad (\ell,\sigma\ell,-\sigma(\ell-h))
$$
at places of $K=\mathbf Q(\sqrt2)$ over $p,q$ respectively,
with $\sigma=-1$ in Case I and $1$ in Case II.

## 2. Quartics in two units

Put $(j,l)=(3,2)$ in Case I and $(2,3)$ in Case II. Set
$$
        Z=w_1/w_j,\qquad V=1/(Zw_l^2),\qquad G=w_1w_l .
$$
All three are norm-one units off $p,q$, and at both real
embeddings their absolute values and inverses are below 100
by the corner bounds. Multiplying each identity in (3) by
$G^2$ gives the corresponding quartic.
$$
 \begin{array}{ll}
 \mathrm I: &(1-Z^2)(V^2G^2-G^{-2})=1-6ZV+Z^2V^2,\\
 \mathrm{II}: &(1+Z^2)(V^2G^2+G^{-2})=1+6ZV+Z^2V^2 .
 \end{array}                                                      \tag{3}
$$
Indeed $w_1^2=ZVG^2$, $w_j^2=VG^2/Z$ and $w_l^2=1/(ZV)$.
Use the conjugate of the chosen place over $p$ in §1, and
the chosen place over $q$. The orders of $Z,V,G$ are
$$
 \begin{array}{c|rrr}
     & Z&V&G\\ \hline
   p\text{ in both cases} &g&\tau g&-\tau g\\
   q\text{ in Case I}  &h&\nu h&0\\
   q\text{ in Case II} &0&(\nu-1)h&h .
 \end{array}                                                      \tag{4}
$$
Moreover $1+Z^2$ has order $2h$ at $q$ in Case II by (3).

The first quartic is irreducible over $\mathbf Q(Z,V)$
by the specialization argument in
[§4 of the weighted proof](weighted.md#4-elimination-remains-nonzero-on-binomial-curves):
an alleged factorization specializes with unchanged degrees
along $Z=T$, $V=T^r$ for all sufficiently large integers $r$,
contrary to [the one-variable quartic](runge.md#1-a-quartic-with-two-distinguished-places).
For the second put $Y=VG$ and
$C_0=(1+6ZV+Z^2V^2)/(1+Z^2)$. The quartic becomes
$Y^4-C_0Y^2+V^2$. The two polynomials $C_0\pm2V$ in $V$
over $\mathbf Q(Z)$ have simple roots and are relatively prime,
by their discriminants and their difference. Neither one
nor their product is a square. This excludes a root of the
quadratic in $Y^2$. In a factorization into monic quadratics
with nonzero opposite linear coefficients the constant terms
would agree and equal $V$ or $-V$, forcing $C_0+2V$ or
$C_0-2V$ to be a square. This proves irreducibility.

## 3. The first Laurent polynomial

We follow [§§2–4 of the weighted proof](weighted.md#2-a-weighted-laurent-polynomial)
with the following changes. In both cases use
$$
     b=128,\qquad a=\lceil128\tau\rceil,\qquad
     F=\sum_{i=-a}^a\sum_{j=-b}^b\sum_{r=-1}^2
                               f_{ijr} Z^i V^j G^r .             \tag{5}
$$
As before we kill individual monomials of formal weight
less than one in the following branches.

At the place over $p$ the variables $Z,V$ have weights
$1,\tau$. Use $G=\epsilon V^{-1}\sqrt U$ with the actual
sign and $U(0,0)=1$. In Case I take
$U=(1-6ZV+Z^2V^2)/(1-Z^2)+V^2/U$. In Case II take
$U=C_0-V^2/U$. At $q$ in Case I the weights are $1,\nu$
and we use both signs of $G=\pm i/\sqrt U$ with $i^2=-1$.

At $q$ in Case II use $t^2=1+Z^2$ and the variables $t,V$
of weights $1,\nu-1$. The expansion is
$$
         Z=\pm i\sqrt{1-t^2},\qquad G=t/\sqrt U,\qquad
         U=1+6ZV+Z^2V^2-t^4V^2/U,\qquad U(0,0)=1 .
$$
Indeed take the sign of $t$ making $G/t$ reduce to one,
which is possible by (3). Changing this sign just changes
the parameter. Require both rational coordinates in
$\mathbf Q(i)$ to vanish, accounting for either sign of
$Z$. At the conjugates use the same rules after inverting
$Z,V,G$, as both equations (3) are invariant under this
inversion. All these series have only dyadic denominators
and converge in the stated variables.

For a pair of weights $1,w$ on $Z,V$, the count per set
of conditions is at most $(a+4+w(b+3))^2/(2w)$, by the
triangle estimate of the weighted proof. The numerator
before squaring is at most $131(\tau+w)$ by (2).
Thus in Case I the two sets at $p$ and four at $q$ cost
at most
$$
     131^2\left(4\tau+2(\tau+\nu)^2/\nu\right)
                 \le131^2(4+25/3)\tau .
$$
At $q$ in Case II the exponents of $t,V$ start no lower
than $-2,-b-2$. Each set costs at most
$(4+131(\nu-1))^2/(2(\nu-1))\le132^2(\nu-1)/2$.
The total in Case II is at most $(4\cdot131^2+3\cdot132^2)\tau$.
Both totals are below $262144\tau$, a lower bound on the
number of unknowns. Both the row and column counts are
less than $5\cdot10^8$.

The integer matrix after clearing denominators has entries
of absolute value at most $2^{10^8}$. In fact all series
coefficients used have total degree at most $10^6$. At $p$
and at $q$ in Case I the degree $l$ coefficients of $U^{r/2}$
have denominator dividing $2^l$ by the integral recursion and
the order at least two of $U-1$. At $q$ in Case II replacing
$t$ by $2t$ makes $Z$ and its inverse integral series over
$\mathbf Z[i]$. The recursion for $U$ is then integral as
well, with $U-1$ a multiple of $V$. The coefficient of
$t^jV^k$ in $Z^i U^{r/2}$ before this replacement has
denominator dividing $2^j4^k$ by the binomial expansion.
At complex radii
$1/64$ the roots $U$ stay within $1/2$ of one by the same
quadratic estimate as in the weighted proof. The additional
factor $(1-t^2)^{i/2}$ has modulus at most $2^a$. Thus
$2^{a+1}64^l$ bounds the coefficient by Cauchy's estimate.
Clearing with $2^{3\cdot10^6}$ suffices. Maximal minors
give a nonzero $F$ with $|f_{ijr}|\le2^{10^{17}}$.

In Case I remove the common factor from the four coefficients
as in [§3 of the weighted proof](weighted.md#3-common-factors-and-specialization),
normalizing it by a monomial of its support to preserve all
four weight conditions. In Case II keep $F$ itself. In both
cases the resulting coefficients have absolute value below
$2^{10^{27}}$, since the univariate substitution in that
proof gives degree below $2\cdot10^8$. The real absolute
values of the resulting Laurent polynomial at the grid are
below $2^{10^{28}}$. It is integral off $p,q$ and has orders
at least $g,h$ at both places of $p,q$, respectively. Thus
it must vanish by the norm bound and $L_0\ge10^{1000}$.

After clearing the Laurent exponents, eliminate $G$ against
the quartic in (3). As in the weighted proof the resultant
$R(Z,V)$ is nonzero by irreducibility and degree at most
three in $G$ for the auxiliary polynomial. It vanishes at
the grid. Its degrees in $Z,V$ are each below $10^8$ and
its integer coefficients have absolute value below
$2^{10^{32}}$, by expanding a determinant of size at most
seven. In Case I it also satisfies
$$
         R(e_1T^d,e_2T^r)\ne0
             \quad(r>d>0,\ \gcd(r,d)=1,\ e_1,e_2\in K^\times)  \tag{6}
$$
by [the same elimination argument](weighted.md#4-elimination-remains-nonzero-on-binomial-curves).
In Case II we also use the nonzero polynomial
$R(Z,V)R(-Z,V)$ written in $1+Z^2,V$. Its degrees are below
$10^9$ and coefficient absolute values below $2^{10^{34}}$,
by the binomial theorem.

## 4. A rational approximation at each prime

At $p$ use $R$. At $q$ use $R$ in Case I and the polynomial
in $1+Z^2,V$ in Case II. In each instance two terms have
equal least order. By subtracting their exponents we get
$$
   |i+j\omega|\log_2 D\le 10^{34},\qquad |i|,|j|<10^9,
                                                                  \tag{7}
$$
with $(i,j)\ne(0,0)$. Here $(D,\omega)$ is $(A,\tau)$ at
$p$, $(B,\nu)$ at $q$ in Case I, and $(B,(\nu-1)/2)$ at
$q$ in Case II by (4). In the last case the base order
is actually $2h$. Since $\omega>2$ in each case, $i,j$
are nonzero with opposite signs. Replacing the two slopes
by the corresponding $-i/j$ in the formulas for $n,m$
gives rational numbers
$$
      n_0=U/(U-u),\qquad m_0=v/(v-w),
$$
where $0<u<U<10^{10}$, $0<w<v<10^{10}$ and the pairs
$U,u$ and $v,w$ are coprime. They satisfy
$$
     |n-n_0|\log_2 A<10^{35},\qquad
     |m-m_0|\log_2 B<10^{35}.                                   \tag{8}
$$

If $n_0=m_0$ in Case I, (6) already contradicts (2).
Indeed write $2n_0-1=r/d$ in lowest terms and put
$e=V^d/Z^r$. Then $10^9>r>d>0$ and
$D_e=p^{|v_p(e)|}q^{|v_q(e)|}<2^{10^{45}}$ by (8), with
orders as in (4). Both $D_e e,D_e/e$ are integral, and at
both embeddings $|e|,|1/e|<2^{10^{11}}$.
Choose $c_1 d+c_2 r=1$ with $|c_i|<10^9$ and write
$\beta=Z^{c_1}V^{c_2}$. The nonzero polynomial
$$
         D_e^{10^{20}}R(e^{-c_2}T^d,e^{c_1}T^r)
$$
has $\beta$ as a root by (6) and the definitions. Its
coefficients are integral and below $2^{10^{67}}$ at both
embeddings, by the degree and coefficient bounds above.
But $|d(c_1+c_2\tau)-1|=|c_2(d\tau-r)|<1/2$ by (2), (8).
After removing any power of $T$, the nonzero constant
coefficient $a_0$ satisfies $v_p(a_0)\ge v_p(\beta)$, so
$$
   \log_2|N_{K/\mathbf Q}(a_0)|\ge v_p(\beta)\log_2 p
                               >L_0/10^{14},
$$
contradicting its norm bound.

## 5. A small monomial in three units

In the remaining cases use
$$
    T_1=w_1^2,\qquad T_2=w_2^2,\qquad T_3=-w_3^2 .
$$
They satisfy $\sum_i(T_i+T_i^{-1})=6$ and have norm one.
Use the original places over $p,q$ of §1. Write
$$
   a_1=(u,v),\qquad a_2=(U,\sigma v),\qquad
   a_3=(U,-\sigma w),\qquad \Lambda=\sum_i\mathbf Z a_i .
$$
By (8), if $a_i=(a_{ip},a_{iq})$ then
$$
 \begin{aligned}
  \left|v_p(T_i)-\frac{2g}{U-u}a_{ip}\right|\log_2 p&<2\cdot10^{35},\\
  \left|v_q(T_i)-\frac{2h}{v-w}a_{iq}\right|\log_2 q&<2\cdot10^{35}.
 \end{aligned}                                                     \tag{9}
$$
Choose a primitive integer relation $\sum_i\lambda_i a_i=0$
and a vector $b$ with $\sum_i\lambda_i b_i=1$. One can take
$|\lambda_i|<10^{21}$ by the two-by-two minors, and
$|b_i|<10^{43}$ by two applications of Bézout's identity.
Put
$$
       c=\prod_i T_i^{\lambda_i},\qquad d_i=c^{b_i},\qquad
       \chi(a_i)=T_i/d_i .
$$
Then $\chi$ extends to a homomorphism
$\Lambda\to K^\times$ since its values respect the generating
relation. Every value has norm one and is a unit off $p,q$.
The log absolute orders $|v_l(c)|\log_2 l$, $l=p,q$,
are below $10^{58}$ by (9). At both real embeddings
$|c|,|1/c|<2^{10^{23}}$ since $|T_i|,|1/T_i|<10$.

We now have a Laurent polynomial vanishing at $\chi$,
$$
      P=\sum_i(d_i X^{a_i}+d_i^{-1}X^{-a_i})-6,\qquad
      X^z(\chi)=\chi(z) .                                        \tag{10}
$$
An integer multiple of $P$ has algebraic integer coefficients
of absolute value at most $2^{10^{105}}$ at both embeddings.
Indeed clear all denominators using
$(p^{|v_p(c)|}q^{|v_q(c)|})^{10^{43}}$.
For $z=(z_1,z_2)\in\Lambda$, put $B_z=10^{150}(1+\|z\|_\infty)$.
Then
$$
 \begin{aligned}
  |\log_2|\chi(z)||&\le B_z\quad\text{at both real embeddings},\\
  \left|v_p(\chi(z))-\frac{2g}{U-u}z_1\right|\log_2 p&\le B_z,\\
  \left|v_q(\chi(z))-\frac{2h}{v-w}z_2\right|\log_2 q&\le B_z.
 \end{aligned}                                                     \tag{11}
$$
Indeed for a generator the left sides are below $10^{103}$.
To represent $z$ as a combination of the generators, first
reduce the third multiplier to absolute value at most
$|\lambda_3|$ by subtracting a multiple of the relation.
The remaining two are bounded by
$10^{43}(1+\|z\|_\infty)$ by Cramer's rule.

The [polygon argument](polygon.md) applied to (10), (11)
now gives a contradiction. Its one exceptional pattern
$\sigma=-1$, $U=v$, $u=w=U-1$ was already handled in §4,
since then $n_0=m_0$ in Case I. Hence $L_0<10^{1000}$.
As $n,m<769$ this gives
$\log\log x<\log(769\cdot10^{1000}\log 2)<2310$, proving (1).
