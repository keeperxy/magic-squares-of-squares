# A shared side cannot take a twentieth of both exponents

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $x=p^kq^\ell$ be one of the two largest coefficient corners of
a primitive magic square of nine distinct positive squares, with
$p,q$ distinct primes. Suppose both occur in the gcd on one side.
Use the following order for the roots,
$$
      \begin{pmatrix}x&y_t&t\\ B&e&C\\ E&F&D\end{pmatrix},
      \qquad G=(x,t)=p^gq^h,\qquad 0<g<k,\quad 0<h<\ell .
$$
The strict inequalities follow from the
[full-power exclusion](../full-double-support/).
The other two lines at $x$ are primitive.

**Theorem.** At every height,
$$
                 \boxed{\min(g/k,h/\ell)<1/20 .}
$$
The proof uses the [local lower bound](small-support.md)
$$
                M=\gcd(G,x/G)>20\,000 .                       \tag{1}
$$
After that input, sixteen Laurent polynomials suffice.
They give odd rational integers with a large divisor supported
on $p,q$. The certificate checks polynomial coefficients only.

## 1. Choosing the two parameters

Write $z_t=t$ and let $z_i,z_j$ be $D,E$ in some order.
The corresponding midpoint roots are $y_D=e,\ y_E=B$.
For each of these three lines take
$$
              w_r=(\pm z_r+\sqrt2 y_r)/x,\quad r=t,i,j .
$$
The progression equations give norm $-1$, so changing the sign
of the endpoint inverts $w_r$. Since $0<z_r<\sqrt2x$ we have
$$
                w_r^{\pm1}<\sqrt2+\sqrt3<\sqrt{10} .          \tag{2}
$$
At each prime $r=p,q$, let $n=\operatorname{ord}_r x$,
$s=\operatorname{ord}_r G$ and $w=n-s$.
Above $r$ the two orders of $w_t$ are $\pm w$, by dividing its
progression by $G$. The primitive lines have orders $\pm n$.

Choose the signs of both primitive lines so that their poles over
$q$ agree with that of $w_t$. Their poles over $p$ are then
opposite by the [primitive factorization](README.md#1-proof-of-lemma-1).
Let $i$ be the one matching $w_t$ there as well. At each of the
two poles of $w_t$ we get
$$
 z=(w_t/w_i)^2,\qquad v=w_t^{-2},\qquad d=zv=w_i^{-2},
 \qquad \operatorname{ord} z=2s,\quad
 \operatorname{ord} v=2w .                                    \tag{3}
$$
We normalize the remaining four roots by putting
$$
 (Y_1,Y_2,Y_3,Y_4)=
 \frac{2}{xw_i}\,(\pm z_j,\ \pm\sqrt2 y_j,\ \pm F,\ \pm\sqrt2 C).
$$
The signs here are independent of the ones in $w_r$.
The squares have the same shape in both cases,
$$
              Y_a^2=1+z(c_a+b_a v+c_a v^2)+z^2v^2 .          \tag{4}
$$
The entries in the table are $(2c_a,b_a)$.

| Case | $z_i$ | $a=1$ | $a=2$ | $a=3$ | $a=4$ |
|---|---|---|---|---|---|
| D | $D$ | $(-2,4)$ | $(-2,8)$ | $(-1,1)$ | $(2,-4)$ |
| S | $E$ | $(2,-8)$ | $(2,-4)$ | $(1,-5)$ | $(4,-10)$ |

Indeed $4z_i^2/(xw_i)^2=(1-d)^2$ and $4t^2/(xw_i)^2=z(1-v)^2$.
Use $t^2+E^2=x^2+D^2$ to obtain $Y_1^2$, then $Y_2^2=Y_1^2+4d$,
$2F^2=E^2+D^2$ and $2C^2=t^2+D^2$ for the other three.

Choose all $Y_a$ congruent to $1$ at the selected prime over
$p$. Their reductions at the selected prime over $q$ form a
sign tuple $\eta=(\eta_1,\ldots,\eta_4)$ with $\eta_1=-\eta_2$.
In fact the signed ratio of endpoint to $\sqrt2$ times midpoint
used in $w_j$ is $-1$ modulo the first prime, where $w_j$ has
a zero, and $+1$ modulo the second, where it has a pole.
The relative sign is therefore reversed for $Y_1/Y_2$.
Both choices for each of $\eta_3,\eta_4$ are allowed.

## 2. Rational Laurent forms

For a subset $A\subseteq\{1,2,3,4\}$ put $Y_A=\prod_{a\in A}Y_a$,
$h=|A|$ and $\epsilon_A=(-1)^{|A\cap\{1,3\}|}$.
Here $h$ denotes cardinality locally, independently of the exponent in $G$.
Use only subsets with $\prod_{a\in A}\eta_a=1$. Conjugation in
$\mathbb Q(\sqrt2)$ inverts $z,v$ and sends $Y_A$ to
$\epsilon_A Y_A/d^h$. Hence we can make a rational number
$$
    H=z^{-m}v^{-b}P,\qquad
    P=\sum_{A,i,j} C_{A,i,j}\,z^iv^jY_A
$$
by requiring integer coefficients with
$$
     I=2m-h-i,\qquad J=2b-h-j,\qquad
     C_{A,I,J}=\epsilon_A C_{A,i,j},\qquad
     i,j,I,J\ge0 .                                             \tag{5}
$$
This pairs each term of $H$ with its conjugate.

Outside $p,q$ the $w_r$ are units since $x$ is a unit and their
norms are $-1$. Thus $H$ is integral there. Modulo two we have
$w_r^2\equiv1$ in the ring of integers localized at two, since
$x,z_r$ are odd. Thus $z,v\equiv1$ and all $Y_a\equiv0$.
An odd sum of coefficients for the empty subset ensures $H\ne0$.

## 3. Two simultaneous orders

Let $K=20$. Expand the four square roots in (4) as series of
constant term one. These converge at the chosen primes of (3)
and all coefficients are integral there. Each product $Y_A$ used
in (5) has positive constant sign at both primes, so a **single**
series check applies at both.

For a positive integer $L$ require
$$
\begin{aligned}
 [z^i v^j]P&=0\qquad (0\le j<J_*,\ 0\le i<I_j),\\
 J_*&=\max(2b+2m-1,b+L),\\
 I_j&=\max\{m,\ m+L+b-j,\ m+L+(K-1)(b-j)\}.
\end{aligned}                                                   \tag{6}
$$
This implies $i\ge I_j$ for every surviving term, even for
$j\ge J_*$. Indeed the coefficient of $z^r$ in a product $Y_A$
has degree at most $2r$ in $v$ by (4). Thus $[z^i]P$ has degree
at most $2b+2i$. For $i<m$ this is less than $J_*$, while for
$j\ge J_*$ the bound $I_j=m$ suffices.

Suppose both shares are at least $1/K$, so $w\le(K-1)s$ at
both primes in (3). For $j\le b$ the last bound in (6) gives
$$
                   (i-m)s+(j-b)w\ge Ls .
$$
For $j>b$ use $i\ge m$ and $i+j\ge m+b+L$ to get at least
$L\min(s,w)$ on the same left side. By (3) each term of $H$
therefore has order at least $2L\min(s,w)$ after the expansion
and cancellation in (6). Since $H$ is rational, this proves
$$
                            H\in M^{2L}\mathbb Z .              \tag{7}
$$

## 4. Real bounds and verification

Every root has absolute value below $\sqrt2 x$.
In particular $|Y_a|<4/w_i$. For a single term of $H$ from
$(A,i,j)$ set $u=2(i-m)+h$, $t'=2(j-b)+h$. Removing the
coefficient, its absolute value is at most
$$
      4^h w_t^{\,u-t'}w_i^{-u}
       \le 4^h \sqrt{10^{\,|u|+|u-t'|}}
$$
by (2). Round the square root up, multiply by $|C_{A,i,j}|$
and sum over all terms, including their reflections. Call the
result $B_H$.

Each block of [the data](side-twentieths.txt) begins with the
case, the four signs at $q$ and $m,b,L$. Each following line
gives the digits of $A$ (a dash for the empty set), then $i$,
then $C_{A,i,0},C_{A,i,1},\ldots$ up to the last listed index.
Use (5) to include the reflected term unless the pair is fixed.
All other coefficients are zero.

Run [the verifier](side-twentieths.py) with Python 3.8 or later
from the repository root.

~~~sh
python3 -B research/partial-double-support/side-twentieths.py
~~~

For each subset the verifier multiplies the squares in (4)
and takes the unique formal square root with constant term one
by coefficient comparison. Substituting $z=8u$ permits integer
arithmetic. The indices in (6) are closed under decreasing either
exponent, so truncation is exact. The forms were found by lattice
reduction on the integral kernels of the vanishing conditions
with the columns weighted by real size. No lattice algorithm is
needed to verify them.

The verifier checks all sixteen cases, reflection, parity, (6)
and the strict bound $B_H<20\,000^{2L}$ in each block. Hence
$$
                   0<|H|\le B_H<20\,000^{2L}<M^{2L}
$$
by (1), contradicting (7).
