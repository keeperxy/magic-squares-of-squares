# The slope rank at 2 and a necessary congruence for rank below 320

**2026-12-27. Proposed theorem, unrefereed.** We use the notation,
character decomposition and infinity-divisor method of
[the rank calculation at 3](slope-rank.md). The present proof uses
different polynomial norms and stands independently of its arithmetic
at 3. It builds on [Long's 2-adic rank-312 theorem][L].

## Statement

For a proper primitive square write the entries as $E+ihu+jhv$
with $E=e^2$, $\gcd(u,v)=1$ and $h>0$. Let $J$ be the genus-321
slope Jacobian. Put $k=v_2(h)\ge3$. Then

$$
 \dim_{\mathbb Q_2}\operatorname{span}_{\mathbb Q_2}
      \log_2 J(\mathbb Q)\ \ge\ 318.
$$

This dimension is at least **320** unless, after exchanging the two
steps and choosing their signs, $u,v$ are both odd and

$$
 \boxed{\quad v_2(u-3v)=2k+5,\qquad
          \frac{u/v-3}{32(hv/E)^2}\equiv3\pmod8.\quad}
 \tag{1}
$$

In particular a slope of rational rank below 320 must have one
signed ratio congruent to $3+3\cdot 2^{2k+5}\bmod 2^{2k+8}$.
This applies to the actual solution's $k$, with no upper bound on
the center. The rank calculation at 3 also applies at the same
time. Only a **common** missing pair can keep the rational rank
below 320, since the isotypic factors are defined over $\mathbb Q$.

The lower bound follows from Long's 312 dimensions and at least
six extra logarithms, one for each of three pairs of octics. We
prove independence for every noncentral omission except possibly
the pair in (1). The result is a necessary rank test, with no
claim that an exceptional slope admits a solution.

## 1. Formulas for the octics

The opposite sums modulo 4 imply $e$ and all roots are odd, so
$8\mid h$. Choose $v$ odd and put $s=u/v$, $t=hv/E$. For an
omitted nonzero label $d$ in
$G=\{0,\pm1,\pm s,\pm(1+s),\pm(1-s)\}$ use the monic model

$$
 y^2=F(X)=X(X+\lambda d)\prod_{c}(X^2-\lambda^2 c^2), \tag{2}
$$

where $c$ runs over representatives of the other three nonzero
pairs. The factor $\lambda$ rescales the reciprocal coordinate.
In $T=1/X,\ Y=y/X^4$ the two square points are at
$T=\pm\tau=\pm t/\lambda$. We use $\lambda=1,2,4$ or $\sqrt2$.
In the last case we calculate after the field extension
$\mathbb Q_2(\sqrt2)$, which does not change independence of the
original rational classes. Write $f=T^8 F(1/T)$ and
$f^{-1/2}=\sum b_j T^j$ with $b_0=1$.

In every case below $F=H^2+4G_0$ with integral polynomials,
$H$ monic quartic. In reciprocal coordinates put $h_0=T^4H(1/T)$.
The model with coordinate $(Y-h_0)/2$ is smooth at the two points
$T=0$, since the equation becomes
$Z^2+h_0 Z=T^8 G_0(1/T)$ and $h_0(0)=1$. Thus the two sheets
are separated there. Both $\sqrt f$ with constant 1 and its
inverse have integral series, by the implicit function theorem.
Choose the sign at each of $\pm\tau$ on the disk of $(0,1)$, a
choice of rational roots in the original coordinates.

As in [the proof at 3, §§1–2](slope-rank.md), use rows $A,B$ of
normalized integral pairings in the three differentials $T^j dT/Y$.
Writing $L_j(\tau)=\sum_{n\ge j+1}b_{n-1-j}\tau^n/n$, these are

$$
 A=\frac{L(\tau)-L(-\tau)}{2\tau},\qquad
 B=\frac{L(\tau)+L(-\tau)}{\tau^2}.
$$

Since $v_2(\tau)\ge1$, the first two columns have determinant a
unit. Indeed $A\equiv(1,0,0)$ and $B\equiv(b_1,1,0)\pmod2$
by parity of $n$ and $n-1-v_2(n)\ge1$ for even $n\ge4$.
More precisely,

$$
 A_2\in\tau^2\mathcal O,\qquad B_2\in(\tau^2/2)\mathcal O ,
 \tag{3}
$$

with $\mathcal O$ the valuation ring. If all odd $b_i$ are
divisible by $\delta$, then $B_0\in\delta\mathcal O$ and
$B_2\in(\delta\tau^2/2)\mathcal O$.

Take monic integral $P,Q$ of degrees $n,n-4$ and let
$N=(P^2-Q^2 F)/c_0$ be integral with reduction 1 for a constant
$c_0\ne0$. All choices below have this property. Put

$$
 C_j=\sum_{\ell\ge j+1}b_{\ell-j-1}[X^\ell]\log N(X).
 \tag{4}
$$

This is $n$ times the pairing for $[\infty_+-\infty_-]$, by the
norm argument at 3. Here is the point about characteristic two.
All finite norm roots have $v_2(X)<0$. On that disk,
$T^n(P+Qy)$ on the positive sheet has constant term 2 and
all other coefficients divisible by 2, provided
$P\equiv QH\bmod 2$. The latter congruence follows from
$P^2-Q^2 F\equiv0\bmod4$, since both $P-QH$ and $P+QH$
differ by $2QH$ and the Gauss valuation is multiplicative.
Thus all finite zeros lie on the negative sheet. The divisor
argument and logarithm series of (4) apply unchanged. This works
over the ramified quadratic extension too. All $c_0$ used below
are multiples of 4. We need $\det(A,B,C)\ne0$.

## 2. Odd omissions and the two cases of valuation one

For $d$ odd choose $\lambda=4$. For $d$ even, negate or exchange
the axes as necessary, so either $d=s$ with $s$ even (an axial
omission), or $d=1+s$ with $s$ odd (a diagonal omission).

**Odd $d$, or diagonal $d$ of valuation one.** For the latter
take $\lambda=2$. In both cases use

$$
 H=X^4,\qquad P=X^4+2(X^3+X^2+1),\qquad Q=1,\qquad c_0=4.
$$

In (2) we have $G_0=(F-H^2)/4\equiv X^7\bmod2$. In the second
case this uses that the other three labels $1,s,s-1$ have even
sum of squares. Hence $N\equiv1\bmod2$. The coefficient of $X^3$
in $N$ is $2\bmod4$, and $b(T)\equiv1\bmod2$. Since
$\log(1+2M)\equiv2(M-M^2)\bmod4$, the odd-degree coefficient at
$X^3$ gives $C_2\equiv2\bmod4$. All $C_j$ are even. Equation (3)
gives independence.

**Axial $d$ of valuation one.** Put $\pi=\sqrt2$, $\lambda=\pi$,
$d=2m$ with $m$ odd. Here all other labels are odd. Use

$$
 H=X^4+\pi X^3,\qquad P=H+2,\qquad Q=1,\qquad c_0=4 .
$$

Indeed if $S_1,S_2,S_3$ are the elementary symmetric functions
of the other three squared labels then $S_1\equiv3\bmod8$ and
$S_2,S_3$ are odd. In $G_0$ the coefficients at degrees
$7,6,5,4,3,2,1$ are

$$
 \pi(m-1)/2,\quad -(S_1+1)/2,\quad-\pi m S_1,\quad
 S_2,\quad 2\pi m S_2,\quad -2S_3,\quad -4\pi m S_3 .
$$

Thus $N=1+H-G_0=1+\pi M$ with
$M\equiv X^3+X^5+((1-m)/2)X^7\bmod\pi$.
Modulo $2=\pi^2$ the logarithm is
$\pi M-M^2-M^4$, since $n-2v_2(n)\ge2$ for all other positive
$n$. Its coefficients at $X^3,X^4$ are $\pi,0\bmod2$.
Also $b(T)\equiv1-\pi T\bmod2$ from $h_0=1+\pi T$.
Consequently $C_2\equiv\pi\bmod2$, all three coordinates are
integral, and (3) again gives independence.

## 3. Axial multiples of four and diagonal multiples of eight

**Axial $d$ divisible by four.** Put $\lambda=2$,
$H=X^4$, $P=H+2(X^2+1)$, $Q=1$, $c_0=4$.
Now $G_0\equiv X^6\bmod2$, so $N\equiv1\bmod2$.
All odd $b_j$ are divisible by $d$ by expanding
$(1+2dT)^{-1/2}$ against the other even factors. Also
$b(T)\equiv1\bmod2$ and $b_4\equiv2\bmod4$.
For the last assertion write $f=1+4g$ with $g\equiv T^2\bmod2$.
Then $(1+4g)^{-1/2}=\sum_{i\ge0}(-1)^i\binom{2i}{i}g^i$.
The only contribution to $b_4$ modulo 4 is $6g^2$.

The odd part of $N$ is
$-(d/2)X\prod_c(X^2-4c^2)$. The odd part of $\log N$
therefore equals $-(d/2)X^7\bmod d$: divide the odd part by
the even part of $N$ and expand the odd powers with odd
denominators. Its coefficients of degrees one and three are
zero even modulo $2d$ since the original low terms are divisible
by $8(d/2)$. In (4) the positive even-degree log coefficients
are even and are paired with odd $b_j$ for $C_0,C_2$. The odd
coefficients above degree three are paired with even multiples
of 1 (the $b_j$ with positive even index). Hence

$$
 C_0\equiv0\bmod d,\qquad C_2\equiv-(d/2)b_4\equiv d\bmod 2d.
$$

In the determinant the $C_1$ term gains a factor $d\tau^2/2$
by (3) and $C_0$ gains $\tau^2$, so $C_2$ decides it.

**Diagonal $d=8m$.** Use $\lambda=1$,
$H=X^2(X^2-1)$, $Q=X^2-1$, $c_0=4$. Now
$F=X(X+d)(X^2-1)(X^2-(d-1)^2)(X^2-(d-2)^2)$.
Take $P$ to be the polynomial part of $Q\sqrt F$ at infinity
on the positive sheet. Its coefficients are integral by
$F\equiv H^2\bmod4$. Here $\deg N\le5$.
Direct expansion gives

$$
 N\equiv1\bmod2,\qquad
 N_{\rm odd}\equiv4m(X^5-X)\pmod{8m}.
$$

For reproduction, compute $s_0=1$,
$2s_i=[X^{8-i}]F-\sum_{j=1}^{i-1}s_js_{i-j}$ for $1\le i\le6$,
then $[X^{6-i}]P=s_i-s_{i-2}$ with negative indices zero.
The three odd coefficients of $N$ at degrees $5,3,1$ divided
by $4m$ are integral polynomials reducing to $1,0,1\bmod2$,
respectively. The even coefficients at $4,2,0$ reduce to $0,0,1$.

The odd part of $\log N$ has the same congruence. Now
$b(T)\equiv1/(1+T^2)\bmod2$ and every odd coefficient is
divisible by $4m$ from $(1+8mT)^{-1/2}$. Formula (4) gives
$4m\mid C_0$ and $C_2\equiv4m\bmod8m$. Apply (3) with
$\delta=4m$ to conclude.

## 4. The potentially missing pair

It remains to consider a diagonal $d=4m$ with $m$ odd. Exchanging
the odd axes sends $m$ to $m/(4m-1)$, so we may assume
$m=1+4w$ with $w\in\mathbb Z_2$. Take $\lambda=1$, $H$ and $F$
as in the last case, $Q=1$, $c_0=16$, and

$$
 \begin{aligned}
 P={}&X^4+2mX^3-3(6m^2-4m+1)X^2\\
    &-2m(14m^2-12m+3)X+2m^2(11m^2-12m+3).
 \end{aligned}
$$

This is the polynomial part of $\sqrt F$.
All reductions in this paragraph are coefficientwise in $w$.
Expansion gives
$N\equiv1+4(wX^3+X^2+(1+w)X)\bmod8$.
Again $b(T)\equiv1/(1+T^2)\bmod2$, so
$(C_0,C_1,C_2)/4\equiv(1,1,w)\bmod2$.

At $w=0$ the branch points are the consecutive integers from
$-4$ to $3$. Reflection $X\mapsto-1-X$, $y\mapsto y$ fixes
both points at infinity. It negates $dX/y$ and sends
$X^2dX/y$ to $-(X^2+2X+1)dX/y$. Therefore
$C_2(0)=0$ and $C_0(0)=-C_1(0)$ exactly. The $C_j/4$ are
restricted power series in $w$ with integral coefficients by
(4), since $N-1$ is divisible by 4 and the $b_j$ are integral
polynomials. Hence $C_2/4$ is $w$ times a unit.

If $\det(A,B,C)=0$, (3) first gives
$w\in (t^2/2)\mathbb Z_2\subset32\mathbb Z_2$.
In this range we use two units given by

$$
 C_1/4\equiv5\bmod8,\qquad C_2/(4w)\equiv3\bmod8 .
 \tag{6}
$$

The second expression denotes the analytic quotient, including
at zero. For details, modulo $(32,w^2)$ direct expansion gives

$$
 N\equiv1+4X^2+4X+w(12X^3-12X-8).
$$

Thus at zero $(\log N)/4\equiv
 X+X^2-2(X+X^2)^2\bmod8$. This gives
$C_1(0)/4\equiv-1-4 b_1-2 b_2\equiv5\bmod8$ using
$b_1=-2,\ b_2=13$. In the linear term in $w$, the $b_j$ do
not vary modulo 8 because $d=4+16w$ and taking the inverse
square root loses at most one factor of 2 in the linear term.
The derivative of $(\log N)/4$ at zero is congruent to
$(3X^3-3X-2)(1-4X^2-4X)\bmod8$. Its cubic coefficient
is $3+12\equiv7$, and its quartic coefficient is
$-12\equiv4$. The quintic coefficient is also $-12\equiv4$.
Thus (4) gives $7+4b_1+4b_2\equiv3\bmod8$ as asserted.

Finally by (2) of [the rank calculation at 3](slope-rank.md)
with $\tau=t$,

$$
 A_2\equiv t^2/3,\quad B_2\equiv b_1t^2/2
                \pmod{16t^2},\qquad
 A_0,B_1\equiv1,\quad A_1\equiv0,\quad B_0\equiv b_1\pmod{16}.
$$

For instance the next possible terms of $B_2$ have order
at least $4k-1\ge 2k+5$. Since $b_1=-2m$, the determinant
equation divided by 4 gives, with a unit $U\equiv1\bmod16$,

$$
 0\equiv U\,C_2/4+\frac{t^2}{3}
       (m C_1/4-C_0/4)\pmod{16t^2}.
$$

The bracket is $2 C_1(0)/4\bmod16$. By (6), this forces
$w/(2t^2)\equiv-5/9\equiv3\bmod8$, exactly (1) since
$s-3=16w$. In particular $w=0$ cannot be exceptional.

Negation identifies the two opposite omissions as at 3. When
both axes are odd, at most one diagonal is a multiple of four.
For opposite parities every noncentral pair was covered by §§2–3.
This proves the stated 318 and 320 bounds.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/slope-jacobian.md
