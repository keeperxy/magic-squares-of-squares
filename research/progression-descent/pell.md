# A square-value calculation for even-index Pell numbers

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** This is the main input to the
[corner obstruction](README.md). Only the final modular sieve
uses computation.

Put $q=3+2\sqrt2$ and $V_j=(q^j-q^{-j})/(2\sqrt2)$ for every
integer $j$. Thus $V_0,V_1,V_2,V_3=0,2,12,70$ and
$V_{j+1}=6V_j-V_{j-1}$.

**Theorem.** For integers $m>n>0$ the number
$$
                      1+V_m^2+V_m V_{2n-m}                     \tag{1}
$$
is a square if and only if $|2n-m|=1$.

## 1. The middle range

Write $t=\min(n,m-n)$, and choose $\sigma=\pm1$ so that
$V_{2n-m}=\sigma V_{m-2t}$. Put $M=V_m$, $K=V_{m-2t}$.
The case $K=0$ gives consecutive squares as bounds. For $K=2$
the expression is $(M+\sigma)^2$.

Suppose $K>2$ and $m\le4t$. Then $m\ge2(m-2t)$, so
$M\ge V_{2(m-2t)}>K^2$ by the explicit formula. The expression
is
$$
             (M+\sigma K/2)^2-(K^2/4-1).
$$
It lies strictly between this integer square and the previous one.
It remains to exclude
$$
                 Z^2=1+V_m^2+\sigma V_m V_{m-2t},\qquad
                 m>4t,\quad Z\in\mathbb Z_{>0}.               \tag{2}
$$

With $Q=q^m$, $R=q^t$, $x=R^{-2}$ we have
$$
 Z^2=h^2Q^2+\frac{6-\sigma(R^2+R^{-2})}{8}
                +\frac{1+\sigma R^2}{8Q^2},
 \qquad h=\frac{\sqrt{1+\sigma x}}{2\sqrt2}.                  \tag{3}
$$
In particular $1/3<h<1/2$ and $|Z-hQ|\le R^2/Q$, by division
by $Z+hQ$ and $R>5$.

For $t\le100$ the [unit estimate and finite sieve](sieve.md)
exclude (2). The rest of the argument treats **all** $t>100$.
The reason for the reciprocal approximation below is that $q$
and $q^{-1}$ are conjugate units. A rational approximation with a
long gap in its coefficients can be tested for integrality at
both ends of this gap.

## 2. A bounded number of terms

Set $J=m/(2t)>2$ and $f(X)=(1+\sigma X)^{1/2}=\sum_{j\ge0}a_j X^j$.
We use
$$
 |a_j|\le1,\qquad 4^j a_j\in\mathbb Z,\qquad
 \frac{|a_{j+1}|}{|a_j|}=\frac{j-1/2}{j+1}\quad(j\ge1).
$$
The denominator assertion follows, for $j\ge1$, from
$4^j|\binom{1/2}{j}|=2\binom{2j-2}{j-1}/j$ and the Catalan identity.

First suppose $J<15$. Choose the nearest integer $d$ to $J$,
breaking ties either way, and write $r=m-2dt$. Thus $2\le d\le15$,
$|r|\le t$, and if $d=2$ then $r>0$.
Put $D=4^d$ and $T_b=\sum_{j=0}^b a_j V_{m-2jt}$.
For $b\le d$, $D T_b$ is integral. From (3),
$$
 2\sqrt2(Z-T_b)=
 \sum_{j>b}a_j q^{m-2jt}+\sum_{j=0}^b a_j q^{-m+2jt}+\epsilon,
 \qquad |\epsilon|\le 3q^{2t-m}.                              \tag{4}
$$

If $|r|\le40$ use $b=d-1$. The right side differs from
$a_d q^r$ by at most $7q^{|r|-2t}$, summing two geometric
tails. Thus
$$
                  \alpha=2\sqrt2 D(Z-T_b)-D a_d q^r
$$
is an algebraic integer in $\mathbb Q(\sqrt2)$ with absolute
value at most $7D q^{|r|-2t}$. Its rational coordinate is
$-D a_d(q^r+q^{-r})/2\ne0$. Its conjugate has absolute value
at most $3D q^{|r|}$ by the same approximation to $Z-T_b$.
The product is less than one for $D\le2^{30}$ and $t>100$,
a contradiction.

If $40<|r|\le t$ take $b=d$ for $r>0$, $b=d-1$ otherwise.
The right side of (4) is
$$
             a_d q^{-|r|}+a_{d+\operatorname{sgn} r}q^{|r|-2t}
                       +\epsilon',\qquad
             |\epsilon'|\le 7q^{-2t-|r|}.
$$
Indeed the two omitted tails start at exponents $-2t-|r|$ and
$|r|-4t$, and $2t-m\le-2t-|r|$ since $d\ge3$ for negative $r$.
The first two terms together have absolute value at least
$|a_d|q^{-|r|}/20$. For $|r|=t$ this follows from the displayed
coefficient ratio, and otherwise the second term is at most
$2q^{-2}$ times the first. Since $|a_d|\ge 1/D$, the right
side is nonzero and smaller in absolute value than $1/D$.
This contradicts $D(Z-T_b)\in\mathbb Z$.

## 3. A reciprocal approximant

Now let $J\ge15$, $k=\lfloor4J/7\rfloor\ge8$, $l=k+1$.
Use $F(X)=\sqrt{1-X}$, so that $f(x)=F(-\sigma x)$.
We construct a symmetric Laurent polynomial $P$ of degree $k$
and truncate $P F$ just below degree $l$ to give $A$.
The error $\mathcal E=P F-A$ will satisfy
$$
 \operatorname{ord}_{0}\mathcal E=l+k,\qquad
 \frac{|c_{l+k}|}{2^{k+1}}|X|^{l+k}
 \le |\mathcal E(X)| \le 2\|P\|_1|X|^{l+k}
 \quad (0<|X|\le1/2,\ X\in\mathbb R),                         \tag{5}
$$
where $c_j$ is the coefficient of degree $j$ in $P F$ and
$\|P\|_1$ sums absolute coefficients. The lower estimate is
important because $k$ need not be bounded in terms of $t$.

Put $w(X)=(1-X)^2/X$ and take
$$
 P(X)=\sum_{u=0}^k p_u w(X)^u,\qquad
 p_u=(-1)^u\binom ku
 \frac{(l+k)_u(l-u-1/2)_u}{(3/2)_{2u}},                       \tag{6}
$$
where $(z)_j=z(z+1)\cdots(z+j-1)$ and $(z)_0=1$.
In particular $P(1/X)=P(X)$. For any $j>k$ divide $c_j$ by
the nonzero coefficient of $X^j$ in $F$. The result is
$$
 \sum_{u=0}^k p_u
 \frac{(3/2)_{2u}}{\prod_{i=1}^u(Y_j-B_i)}
 =
 \frac{\prod_{a=l}^{l+k-1}(Y_j-Y_a)}{\prod_{i=1}^k(Y_j-B_i)},
 \quad Y_j=j(j-1/2),\quad B_i=i(i+1/2).                      \tag{7}
$$
For the left side use
$w^u F=X^{-u}(1-X)^{2u+1/2}$ and
$Y_j-B_i=(j+i)(j-i-1/2)$.
For the right side let $N(Y)=\prod_{a=l}^{l+k-1}(Y-Y_a)$.
Its Newton coefficient on $\prod_{i=u+1}^k(Y-B_i)$ is the
divided difference at $B_u,B_{u+1},\ldots,B_k$.
More generally its divided difference at $B_a,\ldots,B_{a+d}$
is
$$
 (-1)^{k-d}\binom kd(l+a+d)_{k-d}(l-a-1/2)_{k-d}.
$$
For $d=0$ factor $B_a-Y_j=(a+j)(a-j+1/2)$.
The induction follows by subtracting consecutive expressions
and dividing by $B_{a+d+1}-B_a=(d+1)(2a+d+3/2)$.
Taking $a=u,d=k-u$ proves (7).
It gives $c_l=\cdots=c_{l+k-1}=0$, $c_{l+k}\ne0$.

For the lower bound in (5), the coefficients of $F$ at $j\ge1$
are
$$
 -\frac1\pi\int_0^1 s^{j-3/2}(1-s)^{1/2}\,ds .
$$
This follows by checking $j=1$ and integrating by parts for the
ratio. Thus with $d\mu=s^{l-3/2}(1-s)^{1/2}ds/\pi$,
symmetry of $P$ gives
$$
 c_{l+i}=-\int_0^1 s^i P(s)\,d\mu\quad (i\ge0),\qquad
 \mathcal E(X)=-X^l\int_0^1 \frac{P(s)}{1-Xs}\,d\mu.
$$
The integrals converge since $l=k+1$. The first $k$ vanishing
moments require at least $k$ sign changes on $(0,1)$, since
multiplication by the monic polynomial on the sign changes
would otherwise give an integrand of constant sign and integral
zero. There are at most $k$ since $w$ is strictly decreasing
there. Write $\xi_i$ for these $k$ sign changes and
$T(s)=\prod_i(s-\xi_i)$. The function
$$
 \frac1{1-Xs}-\frac{X^k T(s)}{(1-Xs)\prod_i(1-X\xi_i)}
$$
is a polynomial in $s$ of degree below $k$ by cancellation at
$1/X$. Thus only the second term contributes in the integral.
Now $P(s)T(s)$ has constant sign, and its integral is
$-c_{l+k}$. Bounding the $k+1$ denominator factors by 2 proves
the lower estimate. The upper one follows by geometric summation
since each $|c_j|\le\|P\|_1$.

## 4. Integer sizes and the contradiction

We record generous bounds
$$
 \|P\|_1\le 2^{11k+3},\qquad
 D_0P,\ D_0 A\in\mathbb Z[X,X^{-1}],\quad D_0 c_{l+k}\in\mathbb Z,
 \qquad 1\le D_0\le 4^{8k+3}.                               \tag{8}
$$
Indeed simplifying factorials in (6) gives
$$
 p_u=(-1)^u 4^u\binom ku
 \frac{\binom{l+k+u-1}u\binom{2l-2}{2u}}
 {(4u+1)\binom{4u}{2u}\binom{l-1}u}.
$$
The numerator has magnitude at most $2^{5k+3l}$ by bounding
each binomial by the sum of its row. Use $\|w^u\|_1\le4^u$
and $k+1\le2^k$ for the first bound of (8).

Let $D_j$ here denote the least common multiple of $1,\ldots,j$.
The integer $(a+1)\binom ab$ divides $D_{a+1}$. Indeed in the
valuation of $(a+1)!/(b!(a-b)!)$ each prime power up to $a+1$
contributes zero or one by the floor formula. Also $D_j\le4^j$.
For $j=2r$ or $2r-1$ use $D_j\mid D_r\binom jr$, since every
prime power strictly between $r$ and $j$ inclusive at the upper
end contributes to the binomial valuation. Use
$\binom{2r}{r}\le2^{2r}$ and
$\binom{2r-1}r\le2^{2r-2}$ and induct.
Thus $D_{4k+1}D_l$ clears all $p_u$. Allowing another
$4^{l+2k}$ clears every coefficient from $F$ through the
order needed for $c_{l+k}$. This gives (8).

Evaluate at $X=-\sigma R^{-2}$, so $X$ is a unit of
$\mathbb Z[\sqrt2]$ with conjugate $1/X$. Consider
$$
 I=Z P(X)-\frac{Q A(X)-Q^{-1}A(1/X)}{2\sqrt2}.
$$
Then $D_0 I$ is a rational integer by (8), symmetry, and
$QX^j=(-\sigma)^j q^{m-2tj}$.
By (3),
$$
 I=\frac{Q\mathcal E(X)}{2\sqrt2}+\mathcal R,\qquad
 |\mathcal R|\le 2\|P\|_1 R^{-2a},
 \qquad a=J-k-1 .
$$
Indeed $|P(X)|\le\|P\|_1 R^{2k}$ and
$|A(1/X)|\le2\|P\|_1 R^{2(l-1)}$. In this estimate one uses
$Q=R^{2J}$.

Put $b=l+k-J=2k+1-J$. Since
$7k/4\le J<7(k+1)/4$, we have
$b\ge k/8$ and $a-b\ge k/4$. The main term in $D_0 I$
has magnitude between
$$
               2^{-k-3} R^{-2b}\quad\text{and}\quad
               D_0\|P\|_1 R^{-2b}
$$
by (5) and $D_0|c_{l+k}|\ge1$.
As $R>2^{200}$ and $D_0\|P\|_1\le2^{27k+9}$, the error is
less than half the lower bound, and the total magnitude is
less than one. This contradicts integrality and proves the
large-$t$ case.
