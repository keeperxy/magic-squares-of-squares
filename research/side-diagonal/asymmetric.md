# Asymmetric approximants when the two sides agree

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use the [side and diagonal notation](README.md#1-the-three-patterns).
Suppose 1 and 2 agree, and write
$$
              r=n-1,\qquad s=m-1=r+\theta,\qquad \theta>0.
$$
The [other ordering](two-sides.md) is impossible for $m\ge93$.
In this ordering one of the two leading coefficients may involve
a nonsquare integer. We keep a degree-zero numerator at that
end and move the other approximation to higher degree.

**Theorem.** For $r\ge100$ put $d=\lfloor(r+1)/4\rfloor$.
Then
$$
                    B^{2d-6-2\theta}<2^{17r+55}.                 \tag{1}
$$
In particular if $2r+1\ge1024$ and $2\theta\le(2r+1)/5$,
then $B<2^{205}$, $A<2^{500}$ and $AB<2^{700}$. Neither
exponent needs to be integral. This proof needs only the three
progressions through $x$.

## 1. Two different leading coefficients

Set
$$
      X=A/B^2,\qquad S=L/H^2=X^r B^{-2\theta}.
$$
By [the sign proof, §§2 and 4](README.md#2-two-ratios-and-a-signed-norm)
we have $X>1$, $0<S<3$ and
$$
 y_0^2=\frac{C^2-X^2}{8},\qquad
 y_1^2=\frac{9-cS^2}{8},\qquad X<C<3X,\quad 0<|c|S^2<63 .       \tag{2}
$$
Here $C=u/B^2$ is an odd integer and the signed norm cofactor
$c$ is a nonzero integer. Both are units at $p,q$ by the
exact orders. In detail, $u^2-2v^2=A^2$ with coprime $u,v$
and $v_q(u)=2h$, so $y_0=v/(2B^2)$ is allowed. For $y_1$
use $Y/H^2$ in the signed norm with $K=H$, $J=L$ there.
The order of that norm at $p$ is $2(k-g)$, and $q\nmid Y$.
Thus $y_0,y_1$ belong to $\mathbf Z[1/(pq)]$.

Put $z=X^2/C^2\in(0,1)$, $f(z)=(1-z)^{-1/2}$. At $p$ the
orders of $X,S$ are $g,gr$ and at $q$ they are $-2h,-2hs$.
Choose signs so that at $p$
$$
               \frac{C y_1}{3y_0}=(1-cS^2/9)^{1/2} f(z).
                                                                    \tag{3}
$$
At $q$ the square of $Xy_1/(Sy_0)$ reduces to $c$, so a square
root $\kappa$ of $c$ can be chosen in $\mathbf Q_q$ such that
$$
               \frac{X y_1}{\kappa S y_0}
                        =(1-9/(cS^2))^{1/2} f(1/z).              \tag{4}
$$
All square-root series have constant term one. If $c$ is not
a square, $q$ splits in $\mathbf Q(\kappa)$ and (4) holds
at just one of the two places. We will count only that one.

## 2. The two truncations

For any integer $K\ge2d+1$ there are rational polynomials
$P_K,Q_K$ of degrees $2d$ and at most $K-1$ satisfying
$$
 \begin{aligned}
        P_K(z)f(z)-Q_K(z)&=O(z^{K+d}),\\
        P_K^*(z) f(z)-1&=O(z^{d+1}),
                  \qquad P_K^*(z)=z^{2d}P_K(1/z).
 \end{aligned}                                                     \tag{5}
$$
Write $N=K+d$. We will use the bounds
$$
      \max(\|P_K\|_1,\|Q_K\|_1)\le2^{5N},\qquad
      D_K\le2^{8N}                                                 \tag{6}
$$
for the sums of absolute coefficients and a common positive
denominator. The elementary construction is given in §5.

We need a nonvanishing statement valid also for square $c$.
The first order in (5) is **exactly** $K+d$. To prove this,
use the positive measure $d\mu(x)=dx/(\pi\sqrt{x(1-x)})$
on $(0,1)$, whose $j$th moment is the coefficient of $z^j$
in $f$ by $x=\sin^2 t$. Thus for $k\ge2d$,
$$
                [z^k]P_K f=\int_0^1 x^{k-2d}P_K^*(x)\,d\mu(x).
$$
An extra zero would imply at least $d+1$ distinct sign changes
of $P_K^*$ on $(0,1)$ by orthogonality to degrees $0,\ldots,d$
with the weight $x^{K-2d}d\mu(x)$. Otherwise multiplying by
the product of the linear factors at the sign changes gives
a nonzero function of constant sign in the integral.

But $P_K^*(x)/x^{d+1}$ is a polynomial of degree at most $d-1$
plus
$$
                  x^{-d-1}\sum_{j=0}^d u_j x^j,
                  \qquad \sqrt{1-x}=\sum_{j\ge0}u_jx^j ,
$$
by the second row of (5). Here $u_0=1$, $u_j<0$ for $j\ge1$
and $\sum_{j=1}^d |u_j|<1$. The last inequality follows also
by telescoping $u_j=[x^j](1-x)f(x)$. The $d$th derivative has
strict sign $(-1)^d$ on $(0,1)$ because after normalization
each term with $j\ge1$ has relative size
$|u_j|x^j(d+1-j)_d/(d+1)_d\le |u_j|$, using rising factorials.
This contradicts the sign changes by Rolle's theorem.

Now let $P'_K=P_{K+1}-P_K$ and $Q'_K=Q_{K+1}-Q_K$, with primes
here denoting differences. Their degrees are at most $d-1,K$
respectively, and $P'_K f-Q'_K$ has exact order $K+d$.
Hence $P'_K\ne0$. Also $P'_K(0)\ne0$. Otherwise
$x^{d-1}P'_K(1/x)$ would be a polynomial of degree at most $d-2$
orthogonal to all such polynomials with the positive weight
$x^{K-d+2}d\mu(x)$, by the vanishing coefficients at
$K+1,\ldots,K+d-1$. Consequently
$$
                    P'_K Q'_{K+1}-P'_{K+1}Q'_K
$$
is a nonzero constant times $z^{K+d}$. Its degree is at most
$K+d$, and its order there follows from the exact errors and
$P'_{K+1}(0)\ne0$.

## 3. Estimating a nonzero value

Take the three successive indices
$$
                  K=K_0,K_0+1,K_0+2,\qquad
          K_0=d+\lceil(r-1)/2\rceil .
$$
Here $K_0\ge2d+1$. Define
$$
 F_K=D_K C^{2(K-1)}
       \left(C y_1P_K(z)-
             y_0\left(3Q_K(z)+C\kappa(S/X)z^{2d}\right)\right).
                                                                    \tag{7}
$$
The factor outside the parentheses clears all denominators
away from $p,q$. At least one of these three values is nonzero.
Indeed if all vanished, subtract the expressions inside the
parentheses for consecutive indices. The last term cancels,
so $C y_1 P'_K(z)=3y_0 Q'_K(z)$ at both indices, contrary to
the monomial determinant since $z\ne0$.

For a nonzero choice put
$$
                       E=r-1+4d\le2r .
$$
At every place over $p$ use (3) and the first row of (5).
With the order divided by $g$ the two errors have orders at
least $2r$ and $2K+2d$, both at least $E$. The term containing
$\kappa$ has order at least $E$ on this scale, so $F_K$ has order at
least $gE$, with valuations normalized to give $p$ order one.

At the chosen place over $q$ divide the expression by
$C\kappa y_0(S/X)z^{2d}$ and orders by $2h$.
By (4) and the second row of (5) the orders from the two
errors are at least $2s,2d+2$. The polynomial $Q_K$ gives
order at least
$$
                 s+4d+1-2K\ge2d-4.
$$
All these estimates concern the polynomials multiplied by
$D_K$, so the tail after a missing block is integral at the
respective place. At the other place over $q$, if present,
the analogous quotient is at least integral. Since the divisor
used here has order $-2h(s+4d)$, the average order over $q$
is at least $2h(d-2-s-4d)$. This weaker bound is valid also
when $c$ is square.

Removing the $p,q$-parts from the absolute field norm, then
taking the root of degree $[\mathbf Q(\kappa):\mathbf Q]$,
gives the lower bound
$$
       A^E B^{2(d-2-s-4d)}=X^E B^{2d-6-2\theta}.                \tag{8}
$$
Here and throughout the valuations at finite places refer
to the full cleared value in (7).

## 4. Real size

By (2), $|y_0|\le C$, $|y_1|\le3$ and $|\kappa|S<8$
in every complex embedding. With (6) the absolute value in
parentheses in (7) is at most $2^{5N+4} C^2$. Therefore each
conjugate of $F_K$ has absolute value at most
$$
      2^{13N+4} C^{2K}<2^{17N+4}X^{2K}
                \le 2^{17r+55}X^E .
$$
Indeed $C<3X$, $K+d\le r+3$, and $2K\le r+1+2d+4\le E$.
This proves (1) by (8).
For the numerical consequence $r\ge511.5$ and
$\theta\le r/5+1/10$, so
$$
                 2d-6-2\theta> r/10-7.7 .
$$
Then $\log_2 B<(17r+55)/(r/10-7.7)<205$. Finally
$X^r=S B^{2\theta}<3B^{2\theta}$ gives $\log_2 X<83$,
$A=XB^2<2^{500}$ and $AB=XB^3<2^{700}$.

## 5. Interpolation and denominators

Write $f(z)=\sum_{j\ge0}c_jz^j$, with
$c_j=4^{-j}\binom{2j}j$. Use $t^{\underline i}$ for a falling
factorial and
$$
                     D(t)=(t-1/2)^{\underline{d-1}} .
$$
For $P_K=\sum_{i=0}^{2d}p_i z^i$ the second row of (5)
prescribes $p_{2d-j}=u_j$ for $0\le j\le d$.
The unknown low part $P_{\rm low}=\sum_{i<d}p_i z^i$ has
$$
  [z^k] f(z) P_{\rm low}(z)=c_k\frac{\Phi(k)}{D(k)},\qquad
  \Phi(t)=\sum_{i<d} p_i t^{\underline i}
                         (t-i-1/2)^{\underline{d-1-i}} .
$$
This follows from $c_{k-i}/c_k=k^{\underline i}/
(k-1/2)^{\underline i}$ for $k\ge i$, with zero supplied by
the falling factorial for $0\le k<i$. These $d$ basis
polynomials are independent by triangular evaluation at
$0,\ldots,d-1$.

Determine $\Phi$ of degree at most $d-1$ by interpolation at
$m=K,\ldots,K+d-1$, with values
$$
       \Phi(m)=-D(m)\sum_{i=d}^{2d} p_i
                  \frac{m^{\underline i}}{(m-1/2)^{\underline i}}.
$$
This enforces the missing coefficients in the first row of (5).
Taking $Q_K$ to be the lower truncation through $K-1$ finishes
the construction.

For $k=0,\ldots,d-1$, express $\Phi(k)/D(k)$ by Lagrange
interpolation. The multiplier of the value at $m=K+j$ is,
up to sign,
$$
             \binom{K-k+j-1}j\binom{K-k+d-1}{d-1-j}
$$
before division by $D(k)$. It is integral and at most $2^{2N}$.
In the product
$$
            \frac{D(m)}{D(k)}
            \frac{m^{\underline i}}{(m-1/2)^{\underline i}}        \tag{9}
$$
each ratio loses at most one multiple of each odd prime power
in comparing two progressions of the same length. The first
ratio can only lose a power at most $2d$ because $k<d$.
The second can only lose a power at most $2N$. Also (9) is
integral at two. Thus with $L_j=\operatorname{lcm}(1,\ldots,j)$,
$4^d L_{2d}L_{2N}$ clears the denominators of every
$\Phi(k)/D(k)$, including the $u_j$.
Recover $p_i$ for $i<d$ by convolving
$c_k\Phi(k)/D(k)$ with $u_{i-k}$. This costs at most another
factor $4^d$. A last factor $4^K$ suffices for $Q_K$. Thus
one may take
$$
        D_K=4^{K+2d}L_{2d} L_{2N}
            \le2^{6N+6d}\le2^{8N},
$$
using the [least common multiple bound](newton.md#2-denominators).

For the real estimates, $|D(k)|=(1/2)_k(1/2)_{d-1-k}$
in rising factorial notation. Hence
$$
  |D(m)/D(k)|\le 2^{d-1}\binom m{d-1}\binom{d-1}k
                           \le 2^{N+2d}.
$$
The second ratio of (9) is at most its value at $m=i$,
namely $4^i/\binom{2i}i\le2i+1\le4d+1$. Since
$\sum_{j=0}^d |u_j|<2$, this gives
$|\Phi(k)/D(k)|\le 2d(4d+1)2^{3N+2d}$. Convolution costs
at most another factor two because $|c_j|\le1$.
Consequently
$$
 \|Q_K\|_1\le K\|P_K\|_1
       \le N(2+4d^2(4d+1))2^{3N+2d}
       \le 2^{4N+2d}\le2^{5N}.
$$
Here $N\ge3d\ge75$ gives $22N^4\le2^N$.
This proves (6).
