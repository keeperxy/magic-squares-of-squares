# A strict one-twelfth bound for a side and a diagonal

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Consider a primitive proper grid of nine distinct positive squares.
Suppose one of the two largest coefficient corners has root
$x=PQ$ with $P=p^k$, $Q=q^j$ powers of two distinct primes.
Suppose the progression gcds of an incident side and the incident
diagonal are $A=p^g>1$ and $B=q^h>1$, respectively.

**Theorem.** At every height,
$$
                    \min(g/k,h/j)<1/12 .
$$
If the pair of lines primitive at $p$ has the same relative signs
at both primes, then $g/k<1/12$ independently of $h/j$. For
agreement of the pair primitive at $q$ we get $h/j<1/12$.

## 1. Signs and traces

Number the three incident lines with gcds $A,B,1$ in this order.
The third gcd is one by primitivity and the grid identities.
Let $z_i,y_i$ be the opposite endpoint and midpoint roots.
Write $a_i=z_i^2/x^2$. Then
$$
 x^2+z_i^2=2y_i^2,\qquad
 a_1+a_3=1+a_2,\qquad a_2<1,\quad a_1,a_3<2 .
$$
All roots are odd. Each prime of $x$ is $\pm1\bmod8$ by the
primitive lines, hence at least seven. In fact $q\equiv1\bmod8$
since $z_1^2+z_3^2\equiv0\bmod q$ and $q\nmid z_1z_3$.
Set
$$
       M=AB,\qquad \rho=2k/g-1,\qquad \sigma=2j/h-1 .
$$
We use the side bound $3g\le2k$ from the partial side contributions
lemma in [partial.md](https://github.com/keeperxy/magic-squares-of-squares/blob/6101056faf5845b8a087b61ba11d508fbbcd9243/research/progression-extension/partial.md), which permits the other gcd to
be on the diagonal. Thus $\rho\ge2$ and $\sigma\ge1$.

Put $w_i=(Z_i+\sqrt2 y_i)/x$ for signs $Z_i=\pm z_i$.
These elements are positive of norm $-1$ and changing one sign
inverts that element. At the two places above each prime of $x$,
the orders are opposite, of absolute value the exponent in $x$
less the exponent in the corresponding line gcd. Indeed divide
the midpoint identity by the square of the gcd and factor it.
All other finite orders vanish.

Choose the signs and the two places to make $w_2,w_3$ poles
over $p$, and $w_1$ a zero and $w_3$ a pole over $q$.
The two cases of one agreement are distinguished by a parameter
$\theta$. Write $\theta=0$ when both relative signs change.

| $\theta$ | Orders above $p$ | Orders above $q$ | Agreeing pair |
|---|---|---|---|
| $0$ | $(g-k,-k,-k)$ | $(j,j-h,-j)$ | none |
| $1$ | $(g-k,-k,-k)$ | $(j,h-j,-j)$ | $2,3$ |
| $-1$ | $(k-g,-k,-k)$ | $(j,j-h,-j)$ | $1,3$ |

If $h=j$ the free relative sign of $w_2$ at $q$ may be taken
to agree. Agreement of both pairs is excluded just below.

The primitive pair traces take the form
$$
  \frac{w_2}{w_3}=\frac{u+v\sqrt2}{T},\qquad
  w_1w_3=\frac{u'+v'\sqrt2}{R}.
$$
The denominators are exact by the orders. Here $T=B$ for
agreement of lines 2 and 3, otherwise $T=Q^2/B=B^\sigma$.
Likewise $R=A$ for agreement of lines 1 and 3, otherwise
$R=P^2/A=A^\rho$. We have
$$
       T<u<4T,\quad A^2\mid v,\qquad R<u'<3R,\quad B^2\mid u'.
$$
For the first divisibility use
$$
  2(Z_3 y_2+Z_2 y_3)(Z_3 y_2-Z_2 y_3)
    =x^2(z_3^2-z_2^2)=x^2(x^2-z_1^2).
$$
The plus factor is a $p$-unit by the chosen signs, and the
minus factor times $T/x^2$ is $v$. For the second use
$$
 (2y_1 y_3-Z_1 Z_3)(2y_1 y_3+Z_1 Z_3)
       =x^2(2x^2+z_2^2).
$$
The minus factor is a $q$-unit, and the plus factor times
$R/x^2$ is $u'$. Positivity and distinct roots give the lower
bounds. For the upper bounds use $u/T<\sqrt6+\sqrt2$ and
$u'/R\le1+a_1+a_3<3$. Since $u^2-2v^2=T^2$,
$A^4$ divides one of $(u\pm T)/2$. Therefore
$$
                  A^4<5T/2,\qquad B^2<3R .                 \tag{1}
$$
Taking $T=B,R=A$ simultaneously gives $A^7<75/4$, impossible.
In particular $h=j$ only requires $\theta=1$.

## 2. Bounded intervals even for one agreement

For two changes it suffices to exclude
$2\le\rho\le23$ and $1<\sigma\le23$. We reduce the one-agreement
cases to similarly bounded rectangles using
$$
         G=w_1^2-w_2^{-2}+w_3^{-2},\qquad G+\bar G=6 .
$$
Here the bar denotes conjugation in $\mathbf Q(\sqrt2)$.
The absolute value of the coefficient of $\sqrt2$ in $G$ is
at most $2\sum_i f(a_i)<6$, where
$f(t)=\sqrt{t(1+t)/2}$. Indeed $f$ is increasing and concave,
$a_2<1$ and $a_1+a_3<2$. Thus $0<|N(G)|<63$.

* If $\theta=1$, assume $\rho\le23$. By (1),
  $A^9<(75/4)P^2$, hence $k\ge4g$ and $\rho\ge7$.
  At $p$ the first term of $G$ has unique smallest order
  $-2(k-g)$. At $q$ the second has unique smallest order
  $2(j-h)$ when $j>h$. Using the trace and integrality away
  from $p,q$ gives $Q/B<8(P/A)^2$, also true for $j=h$.
  Thus $B^{\sigma-1}<64A^{44}$. Since $B>2A^4/5$ and $A\ge7$,
  this forces $\sigma<23$.
* If $\theta=-1$, assume $\sigma\le23$. From (1),
  $B^{8-\sigma}<405/2$ and $B\ge17$, giving $\sigma>6$.
  The smallest orders in $G$ are now $2(k-g)$ at $p$ and
  $-2(j-h)$ at $q$, both unique. Hence
  $P/A<8(Q/B)^2$, so $A^{\rho-1}<64B^{44}<64(3A)^{22}$.
  Since $A>B^2/3>96$ and $96^7>64\cdot3^{22}$, we obtain
  $\rho<30$.

In these norm arguments a negative order in $G$ also occurs
in $\bar G=6-G$, while a positive order gives order zero in
$\bar G$. In the first case, for instance, the norm is a nonzero
integer times $(Q/B)^2/(P/A)^4$ when $j>h$.

## 3. Two local branches

Put
$$
 t=w_2/w_1,\quad W=w_1w_2,\quad D=W+1/W,\quad
 X=1/t,\quad Z=t/w_3^2,\quad Y=1/Z .
$$
The following weights are the orders of $(X,Z)$ divided by
$g$ over $p$ and by $h$ over $q$.

| $\theta$ | Over $p$ | Over $q$ |
|---|---|---|
| $0$ | $(1,\rho)$ | $(1,\sigma)$ |
| $1$ | $(1,\rho)$ | $(\sigma,1)$ |
| $-1$ | $(\rho,1)$ | $(1,\sigma)$ |

The order of $W$ is the negative of that of $Z$ over $p$ and
equals that of $Z$ over $q$. Let the two remaining midpoint
roots satisfy $2m_{12}^2=z_1^2+z_2^2$ and $2m_{23}^2=z_2^2+z_3^2$.
Choose an independent sign on each and write
$$
    E=2\sqrt2 m_{12}/x,\quad F=2\sqrt2 m_{23}/x,\qquad
    e=E/w_2,\quad f=F/w_3 .
$$
Since $w_1^2=W/t$, $w_2^2=Wt$ and $w_i^2+w_i^{-2}=2+4a_i$,
$$
       w_3^2+w_3^{-2}-6=(t-t^{-1})(W-W^{-1}).             \tag{2}
$$
With $U=ZW$, $V=Z/W$ and $C=1-4XZ+X^2Z^2$ the trace
and the two midpoint identities yield
$$
\begin{aligned}
   U-V&=A_0=(1-6XZ+X^2Z^2)/(1-X^2),& UV&=Z^2,\\
   ZD&=U+V,& e^2&=((U+V)(1+X^2)-4XZ)/U,\\
   f^2&=C+U+X^2 V .
\end{aligned}
$$
Let $U_0$ be the series of constant term one satisfying
$U_0=A_0+Z^2/U_0$, and $V_0=Z^2/U_0$. Above $p$ we have
$(U,V)=(U_0,V_0)$, while above $q$ we have
$(U,V)=(-V_0,-U_0)$ by the orders. The series are integral
away from two and converge at the given places.

Above $p$ choose the two remaining signs to make $e$ and
$f/\sqrt2$ have constant term one. Above $q$ the series for
$Ze$ and $f$ have constant terms $\epsilon,\delta\in\{\pm1\}$,
since $(Ze)^2=V((U+V)(1+X^2)-4XZ)$. The function
$\texttt{branch}$ in [mixed_common.py](mixed_common.py) constructs
the unit series with signs $+1$ by division and square roots.

## 4. Rational auxiliary functions

In the next formulas $r,l,i$ are integer indices and
$j,k,c$ are bits local to the basis. Conjugation has
$\bar t=1/t$, $\bar Y=1/Y$, $\bar W=1/W$, $\bar D=D$,
$\bar e=e Wt$ and $\bar f=f tY$.
Pair each monomial with its conjugate by adding the two.
If the triple $(r,l,i)$ is fixed use the monomial only once
and take $c=0$. Every column is rational and integral away
from $p,q$. Conjugate triples below carry the sign $(-1)^c$.

### Two changes

Take $t^rY^l D^i e^j f^k(\sqrt2)^c$ with $i\in\{0,1\}$ and
$ij=0$. For bookkeeping use $W^i$ in place of $D^i$ if $j=1$,
so that the conjugate indices are
$$
 (j+k-r,\ k-l,\ i\ \text{if }j=0\text{ else }1-i).
$$
The function $\texttt{basis}(a,b)$ in
[mixed_changes.py](mixed_changes.py) chooses representatives
with $|r|,|r'|\le a$ and $|l|,|l'|\le b$.
Apart from $X^{-r}Z^{-l}$ the extra pole order in $Z$ is $i$
except over $q$ with $j=1$, where it is $1-i$.
For example $ZW e=U_0e$ over $p$, and
$W e=-(Ze)/U_0$ over $q$.

### One agreement

Use $H=ZW^\theta$, which is a unit at the place where $X$
has weight one. Take $t^rH^lW^i e^j f^k(\sqrt2)^c$.
The conjugate indices are
$$
                 (j+k-r,-k-l,j+\theta k-i).
$$
With $b=i+\theta l$, strip off $X^{-r}Z^{-s}$.

| Place | $s$ | Remaining factors |
|---|---|---|
| $p$ | $i-(1-\theta)l$ | $U_0^b e^j(f/\sqrt2)^k(\sqrt2)^{c+k}$ |
| $q$ | $j-i-(1+\theta)l$ | $(-1)^b U_0^{-b}(Ze)^j f^k(\sqrt2)^c$ |

### Changing the two local signs

Write $d=r+l+i$ for two changes and $d=r+i$ for one agreement.
For general signs at $q$ multiply each stored coefficient by
$\epsilon^d\delta^{c+k}$. This preserves the local cancellations.
Indeed every normalized unit series has only even total degrees
by §3. The parities of the Laurent degree and the power of
$\sqrt2$ are $(d,c+k)$ at $p$ and $(d+j,c)$ at $q$.
They agree on both terms of each pair. The additional factor
$\epsilon^j\delta^k$ at $q$ thus gives a common sign for each
coefficient cancellation there too.

## 5. Exact order, residue and size tests

For endpoint weights $(m_x,m_z)$ clear negative exponents by
multiplying by $X^a Z^b$. To prove order at least $n$ in
these weights, set $L=n+a m_x+b m_z$. Substitute
$X=4u s^{m_x},Z=4s^{m_z}$ if $m_x\ge m_z$, putting $u$
on $Z$ instead when $m_z$ is larger. Check vanishing modulo
$s^L$ in both rational coordinates, for
$1\le u\le1+\lfloor(L-1)/\max(m_x,m_z)\rfloor$.
This suffices since the coefficient of $s^d$ is a polynomial
in $u$ of degree at most $\lfloor d/\max(m_x,m_z)\rfloor$.
Thus each required bivariate coefficient vanishes, and linearity
of each monomial weight extends the bound across each interval.
The factors four allow exact integer arithmetic. For two changes
the clearing exponents are $a,b+1$ with $a,b$ from the basis.
For one agreement the checker computes them from the support.

At least one combination in each cell is nonzero. The function
$\texttt{nonzero}$ checks this modulo 3 or 5, including all
sign changes from §4. Neither prime divides $x$ and both are
inert. It takes all triples of norm $-1$ in the quadratic field
modulo the test prime that satisfy the grid identity, and all
choices of remaining midpoint roots. In detail the real
coordinates of the triple square to $a_i$ and the remaining
parameters square to $2(a_1+a_2)$ and $2(a_2+a_3)$, absorbing
the signs from $\bar w_i=-1/w_i$.

For the real estimates put $R_0=3.147>\sqrt2+\sqrt3$ and
$S_0=2.415>1+\sqrt2$. Then $w_1,w_3$ and their inverses are
below $R_0$, and $w_2$ and its inverse are below $S_0$.
Also $|D|<2(\sqrt6+\sqrt2)<7.728$ and
$|E|,|F|<2\sqrt3<3.465$. Put $C_0=3.465^{j+k}1.415^c$.
Use the following bounds on the variable part after removing
the factors $E^j F^k(\sqrt2)^c$ and any $D^i$.

* For two changes use
  $Q_0=R_0^{|r-l|+|2l-k|} S_0^{|r-l-j|}$ and multiply
  $C_0$ by $7.728^i$.
* For one agreement use
  $Q_0=R_0^{|i-r+(\theta-1)l|+|2l+k|}
   S_0^{|r+i+(\theta+1)l-j|}$.

These are obtained by collecting powers of $w_1,w_2,w_3$.
The variable part lies between $1/Q_0$ and $Q_0$ and is
inverted by conjugation. Thus the paired cost is bounded by
$C_0(Q_0+(-1)^c/Q_0)$ and the unpaired cost by $C_0Q_0$.
The checkers round up each rational bound and sum with the
absolute coefficients. Let $C_*$ be the largest resulting cost
in a cell.

## 6. Certificates and finite checks

For two changes [the data](mixed_changes.json) give the endpoints
of the $\rho,\sigma$ intervals, widths $a,b$, required order $n$,
test prime and a list of coefficient vectors. At least one value
is a nonzero integer divisible by $M^n$, so
$M\le N=\lfloor C_*^{1/n}\rfloor$. For upper endpoints $u,v$
of $\rho,\sigma$, (1) gives
$$
               2A^{4+v}<5N^v,\qquad B^{2+u}<3N^u .
$$
When $v=2$ one also has $h\ge2$ because $1<\sigma\le2$.
The checker enumerates all prime powers within these bounds,
then all integer exponents in the given intervals and checks
the two independent divisibilities in §1. None pass both.

For one agreement [the data](mixed_agreement.json) give
$\theta$, endpoints for the weight of $X$ on the first axis
and for the weight of $Z$ on the other, integers $n,d$,
and sparse rows of terms $(r,l,i,j,k,c,\mathrm{coefficient})$.
Use 5 as the residue prime on the interval $1\le\sigma\le2$
and 3 otherwise.

* For $\theta=1$ the orders are at least $nh$ above $q$
  and $-dg$ above $p$. Thus $B^n\le C_* A^d$ and
  $B^{4n-d}\le C_*^4(5/2)^d$.
* For $\theta=-1$ the orders are at least $ng$ above $p$
  and $-dh$ above $q$. Thus $A^n\le C_* B^d$ and
  $A^{2n-d}\le C_*^2 3^d$.

The [checker](mixed_agreement.py) verifies the resulting bound
$B<2^{16}$ or $A<2^{16}$, respectively. It filters by (1)
and the divisibility on the agreeing pair from §1, then applies
(2). In detail let
$$
   t=(u+v\sqrt2)/T_0,\qquad W=(U+V\sqrt2)/(x^2/T_0).
$$
Here $T_0=Aq^{2j-h}$ for $\theta=1$ and
$T_0=p^{2k-g}B$ for $\theta=-1$ by the order table.
The two tests are
$$
       2vV=z_3^2-x^2,\qquad U^2=(x^2/T_0)^2+2V^2 .
$$

Both finite checks use the same elementary enumeration.
For every needed split prime $l$ the function $\texttt{split}$
constructs and verifies a positive element of norm one with
denominator $l$ and orders $\pm1$ above it. Products, inverses
and powers give the required orders, determining the element
up to units. Reduce a positive norm-one representative by
powers of $\omega^2=3+2\sqrt2$ into $[1,\omega^2)$, where
$\omega=1+\sqrt2$. For the traces of §1 and $t$ one then
needs only shifts by $\omega^i$, $i=-4,-2,0,2$, because each
element and its inverse are below $\omega^4$ and the norms
are one. For $w_3$ use $i=-3,-1,1$ since its norm is $-1$
and it and its inverse are below $R_0$.
For each single-prime trace one may fix the orientation by
inversion since the divisibility is unaffected. For $t,w_3$
the orientations agree at both primes. Simultaneous inversion
fixes the orientation at $p$ without loss, and both possibilities
are used at $q$.

## Reproduction

Use Python 3.9 or later with the standard library and assertions
enabled. Keep both JSON files and mixed_common.py alongside.

~~~sh
python3 -B mixed_changes.py
python3 -B mixed_agreement.py
~~~

The final lines give the following counts. The first includes
overlap along cell boundaries.

~~~text
finite 45519 348559 1170 0
finite 1 65536 23 23 2331 170 90418 29 0
finite -1 65536 30 23 39406 67 33429 0 0
~~~
