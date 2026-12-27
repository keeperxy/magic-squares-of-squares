# Separate squares with two exceptional columns

**Proposed proof, 2026-12-27. AI-generated and unrefereed.**

Use the [paired relation](README.md) with $0<M<N$ coprime. A nonfull
prime is a prime of the center root whose row has an intermediate
entry. Assume both kinds of nonfull prime occur. Full primes are
unrestricted throughout. Use the normalization in
[§1 of the aligned proof](aligned.md#1-the-underlying-phase-and-its-denominator)
in either placement. In particular
$$
 d=2/\gcd(N,2),\quad k=N/\gcd(N,2),\quad
 \beta=\prod_{p\ \mathrm{nonfull}}\pi_p^{d b_p},\quad
 L=\beta\bar\beta,\quad \xi=\beta/\bar\beta,\quad q=\xi^2,
$$
where $k b_p$ is the exponent of $p$ in the center root. The $\pi_p$
are oriented so both light phases have poles at $\bar\pi_p$ after
making the coefficients positive. Write
$c_j=\Re q^j$, $s_j=\Im q^j$, $z=c_1$. Thus $z\equiv1\bmod32$.

Here are two consequences of [Long's paired determinants][pairs].

* If the indicator $h$ below is zero, **all nonfull primes are
  $1\bmod8$**, with no bound on their number. If also $N$ is even,
  then $L\equiv1\bmod3$.
* If $h=1$ and there are exactly two nonfull primes, the finiteness
  theorem for a fixed ratio in [Long, §§1–3][pairs] is **effective**
  here. Section 3 gives an elementary bound. The estimates in
  [aligned.md](aligned.md) and [mixed.md](mixed.md) are uniform
  over intervals of ratios.

In an **aligned** placement write $m$ for the corner weight and
$n$ for the edge weight. Set $h=1$ for $n$ odd and $m$ even, and
$h=0$ otherwise.

In a **mixed** placement put the light pair at $a,a+b$ and the
heavy pair at $b,a-b$ by a square symmetry. Use the parameters
$x=\sigma c_N$, $y=\tau c_M$ in Long's quadratic forms, where
$\sigma,\tau\in\{1,-1\}$ are the relative signs within the pairs.
Set $h=1$ in either of the following cases and $h=0$ otherwise.
$$
 N\text{ even},\quad \sigma=-(-1)^{N/2}
 \qquad\text{or}\qquad
 M\text{ even},\quad \tau=(-1)^{M/2}.
$$

## 1. Splitting the mixed determinant

The two forms of value one have matrices
$$
 \frac1u\begin{pmatrix}2(1+x)&1+x\\1+x&1\end{pmatrix},
 \qquad
 \frac1v\begin{pmatrix}1&y-1\\y-1&2(1-y)\end{pmatrix},
 \qquad u=1-x^2,\quad v=1-y^2.
$$
Let $B=v-2u(1-y)$ and $J=v(1+x)+u(1-y)$. Subtracting the forms
and completing the square gives
$$
 W=(B b/a+J)/(s_N s_M),\qquad
 W^2=(1+x-y)^2+4(1+x)(1-y).                                \tag{1}
$$
This is also the [mixed one-row calculation][mixed], with $W$
rescaled. At a pole of $\xi$ the reductions of
$B/(x^2y),J/(x^2y),s_N s_M/(xy)$ are $-2,1,-\sigma\tau$.
Thus $W/q^N$ has **opposite** leading signs for exceptions at $b$
and at $a-b$, since $b/a$ reduces to 0 and 1 respectively.

Choose square roots of $\sigma,-\tau$ in $\mathbf Q(i)$ and put
$$
 C=\frac{\xi^N+\sigma\xi^{-N}}{2\sqrt\sigma},\qquad
 S=\frac{\xi^M-\tau\xi^{-M}}{2\sqrt{-\tau}},\qquad
 D=1+x-y+4iCS .
$$
Here $C,S$ are real rationals, $2C^2=1+x$ and $2S^2=1-y$.
The norm of $D$ is $W^2$. We claim that
$$
             D/z^h,\quad \bar D/z^h                             \tag{2}
$$
are **separate squares in $\mathbf Q(i)$**.

At any odd Gaussian prime away from $L$, a common zero of $D,\bar D$
requires $C=0$ or $S=0$ and $1+x-y=0$ in the residue field. In the
first case $q^N=-\sigma$ and $q^M=\pm i$. In the second $q^N=\pm i$
and $q^M=\tau$. Coprimality gives $q^4=1$, hence $q=\pm i$.
These possibilities require $h=1$.

For $h=1$ both expressions in (2) are Laurent polynomials in $\xi$
over $\mathbf Z[i,1/2]$. Indeed, if $N$ is even, $C$ and $y$ vanish
when $\xi^4=-1$, and $1+x=2C^2$. If $M$ is even the same holds
for $S,x$ and $1-y=2S^2$. This gives divisibility by $z$ by the
monic factor $\xi^4+1$. The two quotients have no common zero even
at $z=0$ modulo an odd prime. For $N$ even the real part reduces
there to $-y/z=\pm M$ and the imaginary coefficient to $4(C/z)S$,
where $2S^2=1$ and $C/z$ is $N/2$ times a unit up to sign.
For $M$ even exchange the indices and use $x/z$ and $4C(S/z)$.
These quotient values follow by differentiating the Laurent
polynomials at $\xi^4=-1$, where $z$ has simple zeros. The two
indices cannot both vanish modulo the prime.

At the primes over $L$ the two values in (2) have the same even
order $-2(N-h)v_p(L)$, since $x$ dominates $y,CS$ there.
At 2 they have odd real part and imaginary part divisible by four
in $\mathbf Z_2$. Their product is square, so the coprimality
just proved gives even orders everywhere. The only possible
unit classes after removing a Gaussian square are $1,i$. A square
of a unit at $1+i$ has odd real part and even imaginary part, so
the class $i$ cannot occur. This proves (2).

## 2. Local consequences and common signs

For the aligned case the analogous separate squares are
$$
                    (c_n\pm s_m/2)/z^h.                          \tag{3}
$$
See [the aligned proof, §2](aligned.md#2-two-rational-squares) for
$h=1$. When $h=0$ the same proof applies with no divisor, since
$q^{2n}=-1,\ q^{2m}=1$ would give $q^2=-1$ with $n$ odd and $m$
even. Both signs in (3) give positive rational squares, as their
values are $1\bmod4$ at 2.

Suppose $h=0$. At each chosen pole divide (2) or (3) by
$\xi^{2N}$ and reduce. In the mixed case the residue is $\sigma/2$.
In the aligned case it is $1/2$ for $n=N$ and $\pm1/(4i)$ for $m=N$.
A square residue of any of these types forces $p\equiv1\bmod8$,
since the primes split and $-1$ is square.

For $N$ even and $h=0$ there is an additional condition. At every
odd prime $l$ dividing the integer $Z=L^2 z$, reduction gives
$q=\pm i$ and $q$ is a square on the norm-one group. Thus $8$
divides $l-1$ for split $l$ and $l+1$ for inert $l$. The aligned
determinant $4c_n^2-s_m^2$ reduces to 3, since $n$ is then even
and $m$ odd. In the mixed case $x=1,y=0$ and (1) reduces to 12.
The prime $l$ cannot be 3 by the group orders. Hence 3 is square
modulo $l$, so $l\equiv\pm1\bmod12$ and therefore
$l\equiv\pm1\bmod24$. As $Z\equiv1\bmod8$, this implies
$Z\equiv1\bmod24$ even for signed $Z$. In $\mathbf F_9$ we have
$\bar\beta=\beta^3$, whence $q=\beta^4/L^2\equiv L\bmod3$.
This proves $L\equiv1\bmod3$.

Now suppose $h=1$ and there are just two nonfull primes, one of
each type. A root $R$ of either value in (2) has leading coefficient
$\pm c$ relative to $\xi^{N-1}$ at either chosen pole, where
$c^2=\sigma$. The product of the two roots is $\pm W/z$, with
opposite leading signs by (1). Thus one of them has a **common**
leading sign at the two poles. Interchange $D,\bar D$ by changing
the sign of $C$ if needed. Choose the root $R$ of $D/z$ so that
its coefficient is $c$ at both. In (3) the same conclusion holds
by the aligned argument, with $c=1$ for $n=N$ or
$c=(1-\epsilon i)/2$ for $m=N$ and the selected sign $\epsilon$.

## 3. An effective bound for each fixed ratio

Take $N>2$, $h=1$ and the common leading sign just obtained.
Set $t=\xi^{-1}$ and $H=N-1$. Then
$$
         Y=t^H R/c,\qquad Y^2=G(t),\qquad G(0)=1
$$
where $G$ is a polynomial over $\mathbf Z[i,1/2]$ of degree
at most $4H$. This follows by the Laurent divisibility above,
or by (3). At both primes dividing $\bar\beta$ the number $Y$
reduces to 1. Let $P$ be the Taylor polynomial through degree
$2H$ of $\sqrt G$ at zero with constant term one, and choose a
power of two $B$ clearing the coefficients of $P$ and $G$.

If $Y\ne P(t)$, the nonzero number
$$
            B(Y-P(t))\,\beta^{2H}/\bar\beta^{2H+1}
$$
is a Gaussian integer. Indeed the approximation at each prime of
$\bar\beta$ has order at least $(2H+1)v_p(L)$, by the difference
of squares and the common sign. At primes of $\beta$ the loss
is at most $2Hv_p(L)$ by the degrees. The factor $B$ handles
the remaining denominators. Taking complex absolute values gives
$$
 \sqrt L\le B(\sqrt{\|G\|_1}+\|P\|_1),                         \tag{4}
$$
where the norms sum absolute coefficients.

If $Y=P(t)$, delete the initial power of the variable from
$B^2(G-P^2)$ and call the resulting polynomial $A$. It is nonzero.
Indeed if $G$ were a square polynomial, the selected Laurent
factor of the determinant would be a square in $\mathbf C(\xi)$.
In the mixed case conjugating its coefficients and inverting
$\xi$ gives the other factor, up to square multipliers. In the
aligned case inverting $\xi$ exchanges (3). Thus the determinant
itself would be a square in $\mathbf C(\xi)$. But [Long, §§2–3][pairs]
gives odd zeros away from zero and infinity for these ratios.
They retain odd multiplicity under $q=\xi^2$. Now $A(t)=0$ and
$\beta,\bar\beta$ are coprime, so $\bar\beta$ divides $A(0)$.
Consequently
$$
                     L\le |A(0)|^2.                             \tag{5}
$$

For fixed weights all the choices in (4) and (5) form a finite list.
Enumerate Gaussian integers of the bounded norm. For each resulting
$q$ the two original quadratic forms determine at most two projective
directions and a scale up to sign, as in [Long, §1][pairs].
Clearing denominators of the rational square roots and taking the
primitive representative gives the desired effective procedure.

[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[mixed]: ../one-wide-row/mixed.md#1-the-square-root
