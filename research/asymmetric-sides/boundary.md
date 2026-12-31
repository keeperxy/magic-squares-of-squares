# A four-row Padé obstruction across the limiting ratio two

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

**Theorem.** There are only finitely many septuples of distinct
positive integers $x,z_1,z_2,z_3,y_1,y_2,y_3$ satisfying
$$
\begin{aligned}
 x^2+z_i^2&=2y_i^2\quad(i=1,2,3),&
 z_1^2+z_2^2&=x^2+z_3^2,\qquad z_3<x,\\
 x&=p^k q^\ell,&
 \gcd(x,z_1)&=p^g,\qquad \gcd(x,z_2)=q^h
\end{aligned}
$$
with $p,q$ distinct primes, $0<g<k$ and $0<h<\ell$.

The new step is an elementary inequality on the two-change branch.
It uses the [common series](../paired-pade/separation.md#2-a-common-power-series)
and four auxiliary forms. The [limiting-ratio theorem](unbounded.md)
and the [finite-share theorem](README.md) supply the remaining
steps, including the reduction to this branch. Their use of
Faltings's and Siegel's theorems means that the finiteness
conclusion in this argument gives no numerical height bound.
The [absolute gcd estimate](seven-bound.md) and
[finite-place estimate](direct-height.md) give an independent
effective proof using the four-row inequality below.

Let $A=p^g$, $B=q^h$, $\rho=2k/g-1$ and
$\sigma=2\ell/h-1$. For every integer $n\ge2$ with
$n\equiv2\pmod4$ put
$$
      d=(7n+2)/4,\qquad
      f_n(\lambda)=\min(2\lambda,4n,8n-\lambda)-2d.
$$
On the two-change branch we prove
$$
             A^{f_n(\rho)}B^{f_n(\sigma)}<2^{116n}.             \tag{1}
$$
In particular, if $n\ge10$ and
$15n/8\le\rho,\sigma\le17n/4$, then
$\log_2(AB)<116n/(n/4-1)$. This contradicts the limiting
regime $AB\to\infty$, $\rho\to\infty$, $\sigma/\rho\to2$
by taking $n$ within two of $\rho/2$. In detail, an infinite
family has a subsequence with $x\to\infty$, since the identities
bound all the other entries in terms of $x$. Label the sides
so $A\ge B$. The limiting-ratio theorem now implies the stated
regime and the two-change orientation. We have
$\rho/n\to2$ and $\sigma/n\to4$, both strictly inside the
required interval after normalization by $n$. This proves
the theorem once (1) is established.

The [explicit large-slope estimate](numerical.md) uses the same
four rows with a smaller common denominator. It gives $A<2^{108}$
for $A\ge B$ and $\rho\ge10000$ in either sign pattern.

## 1. A common local branch

Here are the hypotheses on the coordinates used below. They
are recalled to make the conventions explicit. At a pole of
$t=w_2/w_1$ over each of $p,q$, take the order of $w=w_3$
to be $-k,-\ell$ respectively, with the respective orders
of $t$ equal to $-g,-h$. The two-change orientations give
this choice. The three $w_i$ have norm $-1$ and are units
away from the two primes. More precisely, for
$w_i=(\pm z_i+\sqrt2 y_i)/x$ use the
[two-change orders](../paired-pade/README.md#1-the-two-places).
At the poles of $t$ these are $(-k+g,-k,-k)$ and
$(\ell,\ell-h,-\ell)$ respectively. For $H=w_1+\delta/w_2$,
$$
  \bar H=-\delta t H,\qquad
  (1+t^2)H^2=w^2+w^{-2}+6+2\delta(t+t^{-1}).
$$
Take $\delta,\epsilon\in\{1,-1\}$ so that $tH/w$ reduces to
$\epsilon$ at both poles. Indeed it reduces to a sign by the
identity, and changing $\delta$ changes the sign at just one
pole, since the leading term of $H$ comes from $w_1$ at one
and $\delta/w_2$ at the other.

Set
$$
     X=\delta/t,\quad Z=\delta t/w^2,\quad Y=tH/(\epsilon w),
     \quad U=X^2,\quad C(X)=1+3X+X^2.
$$
Then
$$
  (1+X^2)Y^2=1+2C(X)Z+X^2 Z^2,\quad
  \bar X=X^{-1},\quad\bar Z=Z^{-1},\quad\bar Y=Y/Z.            \tag{2}
$$
At each chosen place write $\nu$ for the order divided by
$g,h$ respectively. Then $\nu(X)=1$, $\nu(Z)=\lambda$
for $\lambda=\rho,\sigma$ respectively. Since $Y$ reduces to
one at both odd primes, with $S(U)=(1+U)^{-1/2}$ we have
$$
           Y=S(U)\big(1+C(X) Z\big)+O(Z^2).                    \tag{3}
$$
The convergent series has coefficients in $\mathbf Z[1/2]$.
Here $O(Z^2)$ denotes a term of order at least $2\lambda$.
At both real embeddings,
$$
          |X|<6,\quad |Z|<36,\quad |Y|<32.
$$
Indeed $t+t^{-1}<6$, $|w|,|1/w|<1+\sqrt2$ and
$\sqrt{t}|H|\le\sqrt8$ as in the paired approximation.
More explicitly $|Y|\le\sqrt8\sqrt{t}/w$ and
$|\bar Y|=|H|w\le\sqrt8 w/\sqrt{t}$.
All three coordinates are integral at every finite place away
from $p,q$.

## 2. Two blocks and a reflected block

In this section $U$ is indeterminate. Put
$$
       M=d-n,\qquad h_0=2n-d,\qquad g_0=3n-d-1,
       \qquad b^*(U)=U^d b(1/U).
$$
We construct four integral polynomial rows $(b,a,l,r)$ with
$$
 \begin{gathered}
   \deg b,\deg a,\deg r\le d,\qquad \deg l<M,\qquad
   r\equiv0\pmod{U^{n+1}},\\
   Sb-a\equiv0\pmod{U^{3n}},\qquad Sb-l\equiv0\pmod{U^n},
      \qquad S b^*-r^*\equiv0\pmod{U^n}.                       \tag{4}
 \end{gathered}
$$
Every polynomial has sum of absolute coefficients at most
$2^{40n}$. The determinant of the four rows is a nonzero
constant times $U^{5n+1}$.

Write $t_k=[U^k]S=(-1)^k\binom{2k}k/4^k$ and
$Q(k)=\prod_{i=1}^d(k-i+1/2)$. For every polynomial $P(k)$
of degree at most $d$ there is a unique polynomial $b$ of
degree at most $d$ satisfying
$$
                [U^k]Sb=t_k P(k)/Q(k)\qquad(k\ge0).           \tag{5}
$$
Indeed the monomial $U^j$ corresponds to
$$
 P_j(k)=(-1)^j\prod_{i=1}^j(k-i+1)\prod_{i=j+1}^d(k-i+1/2)
$$
by the binomial series, including $k<j$ where the result is
zero. These polynomials form a basis by evaluation at
$0,\ldots,d$. The identity
$P_j(d-1/2-k)=P_{d-j}(k)$ shows that the polynomial for
$b^*$ is precisely $P(d-1/2-k)$.

For the four rows choose
$$
 P(k)=4^{h_0}\binom{k-d-1}{g_0}\binom{k-M}{h_0}
          \binom{n-1/2-k}{h_0}\binom{k}{i},\quad i=0,1,2,3.    \tag{6}
$$
The first three binomials have total degree $g_0+2h_0=d-3$.
They make the coefficients of $Sb$ vanish for $d+1\le k<3n$
and $M\le k<n$, and those of $S b^*$ vanish for $M\le k<n$
by reflection. Take $a$ to be the truncation of $Sb$ through
degree $d$, $l$ the truncation through degree $M-1$, and $r$
the reversal at cap $d$ of the truncation of $Sb^*$ through
degree $M-1$. This gives (4), before clearing denominators.

For the determinant, replace columns $a,l$ by $a-Sb,l-Sb$.
At zero the four columns have orders at least $0,3n,n,n+1$.
At those orders the coefficient matrix is, up to nonzero
column factors,
$$
                   \left[\binom{k}i\right]_{\substack{i=0,1,2,3\\
                            k=0,3n,n,n+1/2}}.
$$
For the last column the coefficient comes from index $M-1$
of $S b^*$, which reflects to $n+1/2$. The common factors
in (6) are nonzero at all four points. The matrix is invertible
by interpolation, so the determinant has exact order $5n+1$.
For the degree at infinity instead subtract $S(1/U)b$ from
the last column. Equation (4) makes the resulting degree
at most $d-n$ in the Laurent expansion at infinity. Together
with the degree bound on $l$ this bounds the degree of the
determinant by $4d-2n-1=5n+1$. This proves the monomial claim.

## 3. Integer coefficients with exponential bounds

Let $L=\operatorname{lcm}(1,\ldots,2d)$ and first scale each row by
$d!L$. At $0\le k\le d$, (5) after scaling becomes
$$
       (-1)^d\binom dk\frac{4^{d-k}L}{\binom{2d-2k}{d-k}}P(k).
$$
The central binomial coefficient divides $L$, since each
prime power contributes at most one to its order and only
powers at most $2d$ can contribute. Also $P(k)$ is integral,
since $4^j\binom{m-1/2}j$ is integral for every integer $m$ by
multiplying the series of $(1+U)^m$ and $(1+U)^{-1/2}$.

For $0\le k\le d$, the four binomials in (6) have absolute
values at most $2^{3n},2^{2n},2^{3n},2^{2n}$ respectively.
For negative integer arguments use
$|\binom{-m}j|=\binom{m+j-1}j$ for $m>0$. For the half-integer
argument use $|n-1/2-k|\le n+1$ and bound its falling product
in absolute value by the rising product from $n+1$, giving
$\binom{n+h_0}{h_0}$. Thus $|P(k)|\le2^{12n}$.
The elementary estimate $L\le4^{2d}$ follows by induction
since the lcm through $j$ divides the lcm through $\lceil j/2\rceil$
times $\binom j{\lfloor j/2\rfloor}$. This divisibility follows
by examining prime powers above $\lceil j/2\rceil$ and the
binomial is at most $2^{2\lfloor j/2\rfloor}$.

The scaled coefficients of $a,l$ have size at most $2^{26n}$.
Recover $b$ through degree $d$ by multiplying $a$ by
$\sqrt{1+U}$, then obtain $r$ using $S b^*$ as above.
The series in these two convolutions have coefficients bounded
by one and denominators dividing $4^j$ at index $j$.
The two convolutions increase the bound by at most
$(d+1)^2\le2^{4n}$. An additional common multiplier $4^{2d}$
clears all remaining denominators. Summing the absolute values
over at most $d+1\le2^{2n}$ coefficients gives the asserted
$2^{40n}$ bound. Scaling does not affect the determinant claim.

## 4. Evaluation

For each integral row use
$$
             F=b(U)Y-a(U)-Z\big(C(X)l(U)+r(U)\big).
$$
At least one $F$ is nonzero by the determinant, since $U\ne0$
and the multiplier of $a$ is $-1$. At either chosen place
(3) and (4) give
$$
                 \nu(F)\ge\min(6n,2n+\lambda,2\lambda).
$$
For the conjugate, use (2) to write
$$
 U^d Z^2\bar F
    =Z\big(b^* Y-r^*-C(1/X)l^*\big)-Z^2 a^*.
$$
Because $l^*$ is divisible by $U^{n+1}$,
$\nu(C(1/X)l^*)\ge2n$. Thus (3) and (4) give
$$
            \nu(U^d Z^2\bar F)\ge\min(2n+\lambda,2\lambda).
$$
Adding the bounds and subtracting $2d+2\lambda$ gives
$\nu(F\bar F)\ge f_n(\lambda)$. All other finite places
are integral. At both real embeddings
$$
        |F|\le 2^{40n}36^{2n}\big(32+1+36(55+1)\big)
                              <2^{58n}.
$$
Taking the absolute norm of a nonzero member proves (1).

The [optional PARI/GP check](boundary.gp) tests the moment
reflection, the three order conditions, integrality, coefficient
bound and monomial determinant for $n=2,6,\ldots,42$. The
argument above is uniform. To reproduce the check from the repository
root, run

~~~sh
gp -fq research/asymmetric-sides/boundary.gp
~~~

Each of the eleven lines gives $n,d,5n+1$ and the word `verified`.
