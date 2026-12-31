# Two partial side shares must differ by a factor greater than 6/5

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** Write $a<b<c<d$ for the four coefficient corner roots
of a primitive magic square of nine distinct positive squares. These
are the four side midpoints in the usual magic order. At $x=c$ or
$d$, suppose
$$
 x=p^kq^\ell,\quad A=\gcd(x,z_1)=p^g,\quad B=\gcd(x,z_2)=q^h,
 \quad 0<g<k,\quad 0<h<\ell
$$
for distinct primes $p,q$ and the two neighboring corner roots
$z_1,z_2$. Put $r=k/g,\ s=\ell/h$. Then
$$
 \boxed{\quad \frac{\max(g/k,h/\ell)}{\min(g/k,h/\ell)}
        =\frac{\max(r,s)}{\min(r,s)}>\frac65 .\quad}             \tag{1}
$$
In particular **equal shares of any size are impossible**. This
result uses only the three lines through $x$ and the primitive
corner facts. There is no upper bound on the two primes, the
exponents or the size of the grid.

The method combines the [sign argument](../side-agreement/),
a [finite residue calculation for unrestricted exponents](../pair-local/),
six pairs of bounds on local orders and a family of
[reciprocal Padé approximants](README.md) of unbounded degree.
The construction with two local variables was inspired by the
[nine-root Laurent argument](https://github.com/keeperxy/magic-squares-of-squares/blob/bbe65030dbc6a426c7478107b20469844f39364d/research/progression-extension/two-sides.md)
of Christian (keeperxy). Here both local expansions use the same
square root, with just seven roots from the grid.

## 1. Orienting the two primes

Exchange sides and primes to assume $r\le s$. Suppose $5s\le6r$.
The pair of inequalities
$$
      A^4<5q^{2\ell}/(2B),\qquad B^4<5p^{2k}/(2A)
$$
from [the pair calculation](../third-pair/README.md#1-signs-at-the-two-primes)
holds before imposing any equality of shares. Indeed the common
divisors $p^{2k}B$ and $q^{2\ell}A$ used there need only the
orders at the aligned prime and the gcd at the other prime.
Multiplying gives $p^{5g-2k}q^{5h-2\ell}<25/4$. Thus $s\ge5/2$,
as otherwise both exponents would be positive integers and
$pq\ge119$. Hence $r>2$ and
$$
           1\le(s-1)/(r-1)\le 7/5 .
$$
The [sign argument](../side-agreement/) forces the order pattern
(1) of the [Padé proof](README.md). This gives its notation and
conclusions through §2. In particular
$$
 M=AB>200000,\quad \lambda=1+\sqrt2,\quad
 \lambda^{-2}<t=w_2/w_1<1,\quad \lambda^{-1}<w=w_3<\lambda .
$$
At the two poles of $t$ we have $v(t)=-b,\ v(w)=-j$, with
$(b,j)=(g,k),(h,\ell)$ respectively. There are common signs
$\delta,\epsilon=\pm1$ such that $tH/(\epsilon w)$ reduces to
one at both poles, where $H=w_1+\delta/w_2$.

## 2. A common power series

Take
$$
 u=w_1,\quad v=\delta w_2,\quad W=\delta\epsilon w,\qquad
 X=u/v,\quad Z=1/(XW^2),\quad Y=(u+1/v)/(XW).
$$
The three elements $u,v,W$ still have norm $-1$. Now
$X=\delta/t$, $Z=\delta t/w^2$ and $Y=tH/(\epsilon w)$.
Equation (3) of the Padé proof becomes
$$
 (1+X^2)Y^2=1+(2+6X+2X^2)Z+X^2Z^2,\quad
 \bar X=X^{-1},\quad \bar Z=Z^{-1},\quad \bar Y=Y/Z .              \tag{2}
$$
The choice of signs is important. At both places the orders of
$X,Z$ are $b,2j-b$, both positive, and $Y$ is given by the same
convergent power series
$$
 \mathcal Y=(1+X^2)^{-1/2}
       \left(1+(2+6X+2X^2)Z+X^2Z^2\right)^{1/2}
       \in\mathbf Z[1/2][[X,Z]]
$$
with constant term one. Put $\rho=2r-1,\ \sigma=2s-1$. Thus a
monomial $X^iZ^j$ has order divided by $b$ equal to $i+\rho j$
or $i+\sigma j$ respectively, where $j$ now denotes a monomial
index.

Consider any integral Laurent form
$$
 F=\sum_{i,j,k} c_{ijk}X^i Z^jY^k,\qquad
 k\in\{0,1\},\quad c_{ijk}=c_{-i,-j-k,k}.
$$
By (2) its value is rational. It is integral away from $p,q$
by the definitions of $u,v,W$, including at 2. For
$\rho,\sigma\in[L_0,L_1]$ a sufficient condition for $M^L\mid F$ is
that in $F(X,Z,\mathcal Y)$ every coefficient with
$$
                     i+\min(L_0 j,L_1 j)<L                              \tag{3}
$$
vanish. All terms left then have order at least $gL$ or $hL$
at the respective places. Checking the two endpoints works for every real
weight in between. The expansion has a finite lower bound on each
index, so (3) is a finite test.

On the real side $|X|\le\lambda^2$, $|X Z|=1/w^2$ lies between
$\lambda^{-2}$ and $\lambda^2$, and
$|Y|/\sqrt{|Z|}=\sqrt t\,|H|\le\sqrt8$. Therefore
$$
 |F|\le \sum_{i,j,k} |c_{ijk}|\,3^k
        \lambda^{|2i-2j-k|+|2j+k|}.                              \tag{4}
$$
The exponent is even. We bound each power $\lambda^{2m}$ above
by the integer $\lambda^{2m}+\lambda^{-2m}$, using the recurrence
$T_0=2,\ T_1=6,\ T_{m+2}=6T_{m+1}-T_m$.

## 3. The six finite intervals

For each line of the table the [forms](forms.json) satisfy (3)
and the integer upper bound from (4) is less than $200000^L$.
Consequently they would all have to vanish at our point.

| $[L_0,L_1]$ for $\rho,\sigma$ | $L$ | Forms | Coefficients tested per form |
|---|---:|---:|---|
| $[3,7]$ | 2 | 2 | 26, 30 |
| $[5,12]$ | 4 | 2 | 102, 102 |
| $[9,17]$ | 5 | 1 | 70 |
| $[12,22]$ | 7 | 1 | 94 |
| $[18,27]$ | 9 | 1 | 108 |
| $[21,33]$ | 10 | 2 | 129, 129 |

To exclude simultaneous zero, reduce $u,v,W$ modulo 5. They are
units because $p,q\equiv\pm1\bmod8$. Enumerate all norm $-1$
triples in $\mathbf F_5[\sqrt2]$ satisfying
$$
                   u_0^2+v_0^2=1+W_0^2 ,
$$
where the subscript denotes the coefficient of 1. This is the
corner identity divided by $x^2$. The triples give 28 distinct
$(X,Z,Y)$ by §2. On every one at least one form in each line of
the table is nonzero. The [checker](bands.py) verifies these
assertions by exact arithmetic. Each record in the data is
$[L_0,L_1,L,\text{forms}]$. Each row $[j,k,i_0,\text{coefficients}]$
of a form lists consecutive coefficients starting at $i_0$
and supplies its conjugates, with a fixed monomial counted once.
To construct the forms we solved the homogeneous linear conditions
(3) on rectangular supports, used lattice reduction weighted by
(4), and kept sets with no common zero modulo 5. Only the displayed
tests on the resulting integers enter the proof.

Since $\sigma\le(6\rho+1)/5$, a row covers the smaller argument
$\rho$ from $L_0$ through $(5L_1-1)/6$. These intervals overlap from
3 through $82/3$, enough for $2\le r\le14$.

## 4. An inequality for each degree

It remains to treat $r\ge14$. For each $d\ge5$ use the two
Padé approximants of [§§3–4](README.md#3-the-auxiliary-numbers).
For the following exponents $K_{d,a}$ the upper bound on the
right of (7) there satisfies
$$
                15D_{d,a}\sum_i R_{d,a,i}36^i
                     \le 200000^{K_{d,a}}.                       \tag{5}
$$

| $d$ | $K_{d,0}$ | $K_{d,1}$ |
|---|---:|---:|
| 5 | $3$ | $7/2$ |
| 6 | $15/4$ | $15/4$ |
| 7 | $17/4$ | $17/4$ |
| 8 | $5$ | $11/2$ |
| 9, 10 | $d-3$ | $d-3$ |
| $d\ge11$ | $(16d-1)/22$ | $(16d-1)/22$ |

For $5\le d<60$, [bounds.py](bounds.py) computes the least common
denominator in (5) directly from (1) of the
[polynomial lemma](polynomials.md). For $d\ge60$ that lemma bounds
the left side by $3600(d+1)5632^d$. The inequality at 60 follows
by taking 22nd powers. Each subsequent step costs less than 6200
on the left and gains $200000^{16/22}>6200$ on the right.

Put
$$
 \begin{aligned}
 l_d&=2d+1/2+\max(K_{d,0},K_{d,1}),\\
 u_d&=4d+1/2-\max(K_{d,0},K_{d,1}-2),\\
 f_d(v)&=\min(v-l_d,u_d-v).
 \end{aligned}
$$
This $f_d$ is the pointwise minimum of the two functions
$L_{d,a}-K_{d,a}$ from the Padé proof. At least one of the two
auxiliary numbers is nonzero. Apply (7) of that proof to it,
use (5) and $M>200000$, and take logarithms to get
$$
                f_d(r)\log A+f_d(s)\log B<0 .                    \tag{6}
$$
The same strict inequality holds for any convex combination of
the $f_d$. In particular no such combination can be nonnegative
at both arguments. This last step allows the shares to vary
independently.

## 5. Interpolating between consecutive degrees

For $d\ge9$ write $c_d=(l_d+u_d)/2=3d+1/2$. The endpoints
are $(3d-5/2,3d+7/2)$ for $d=9,10$, and for $d\ge11$ they are
$$
                   l_d=(30d+5)/11,\qquad u_d=(36d+6)/11 .
$$
In particular
$$
      u_d\ge6l_d/5,\qquad l_{d+1}\le c_d,\qquad u_d\ge c_{d+1}.
$$
Suppose $r\ge l_9=49/2$. Take $d$ with $l_d\le r\le l_{d+1}$.
If $s\le u_d$, equation (6) is already impossible. Otherwise $r$
is on the increasing branch and $s$ on the decreasing branch
of **both** functions $f_d,f_{d+1}$. Choose the convex weights
for which the combination of $l_d,l_{d+1}$ equals $r$. The same
combination of $u_d,u_{d+1}$ is at least $6r/5\ge s$. This gives
zero at $r$ and a nonnegative value at $s$, contradicting (6).

For $d=5,6,7,8$ use the seven weights $i/6$ with $0\le i\le6$.
The interval of nonnegativity of
$(6-i)f_d+i f_{d+1}$ is given by four linear inequalities, one
for each choice of a branch of each minimum. If this interval
is $[a,b]$ it covers $a\le r\le5b/6$ because $r\le s\le6r/5$.
The [rational calculation](bounds.py) intersects the four half
lines and checks that the resulting intervals for $r$ overlap
from 14 through $305/12>49/2$. This proves (1).

Run the three finite certificates from the repository root with
Python 3.9 or newer.

~~~sh
python3 research/pair-local/verify.py
python3 research/paired-pade/bands.py
python3 research/paired-pade/bounds.py
~~~

The general two-prime case with sufficiently unequal shares remains
open. Equal-share specializations also admit separate proofs through
the [reciprocal curves](../third-pair/) for particular exponents.
