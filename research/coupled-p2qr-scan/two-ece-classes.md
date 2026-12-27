# Two ECE classes by a direct Gaussian integer argument

**AI-generated working proof, 2026-12-27.** This derives two cases of
[Christopher D. Long's proposed exclusion][long]. It uses the first Laurent
polynomial in each of his [certificate entries][data] for indices 2 and 4.
The argument below checks integrality and derives a contradiction for all
signs without a computer algebra calculation. It has not been peer reviewed.

## Claim and conventions

Neither `I2:0000/*001/01*1` nor `I2:0000/*011/01*1` in
[class_table.h](class_table.h) can give a magic square with center root
$e=p^2qr$ for distinct split primes. The two matrices differ at just one
entry, $\eta=-1$ for index 2 and $\eta=1$ for index 4.
The [comparison with Long's table](../independent-2026-audit/lavault-and-prime-support.md)
uses zero-based indices among the 16 filter survivors.

```math
J=\begin{pmatrix}
-2&-2&-1&-2\\
0&-1&\eta&1\\
-1&1&0&1
\end{pmatrix}.
```

For Gaussian primes $\pi,\beta,\gamma$ above $p,q,r$, take
$X=(\pi/\bar\pi)^2$, $Y=(\beta/\bar\beta)^2$ and $Z=(\gamma/\bar\gamma)^2$.
All three have absolute value one. Their nonzero Gaussian valuations have
nonempty, pairwise disjoint supports. In particular $Y^2\ne1$ and $XZ\ne1$.

By the [coupled equations](rigidity.md), the four normalized offsets are,
up to signs, the imaginary parts of the column monomials

```math
A=X^{-2}Z^{-1},\quad B=X^{-2}Y^{-1}Z,\quad
C=X^{-1}Y^\eta,\quad D=X^{-2}YZ.
```

Write $[T]=T-T^{-1}=2i\operatorname{Im} T$. Negate all signs together
to fix the first. Exchanging the two edges reverses the second corner's
sign in the sum and difference, so it suffices to consider all
$b,c,d\in\{1,-1\}$ in

```math
F=[A]+b[B]-c[C]=0,\qquad G=[A]-b[B]-d[D]=0.
```

## One expression for all signs

Set $m=bd$ and take $n=cd$ if $\eta=-1$, or $n=-bc$ if $\eta=1$. Put

```math
K=2/Y+mY,\qquad H=1/X-nZ,\qquad S=KH.
```

In Long's data the first polynomial for each of the 16 combinations of
index and signs is $S-(2+m)(1-n)$. We show directly why it must vanish.

### Integrality

Work at one Gaussian prime at a time, with valuation $v$. At most one
of $X,Y,Z$ has nonzero valuation. In the following reductions, “modulo
$T$” for $v(T)>0$ means modulo the full power of the prime of exponent
$v(T)$ in the local ring.

* If $v(X)>0$ or $v(Z)<0$, multiply $F-G=2b[B]-c[C]+d[D]$ by
  $X^2/Z$. Modulo $X$ in the first case or $1/Z$ in the second, the
  surviving terms give $2b/Y+dY=bK\equiv0$. This cancels the possible
  pole of $H$.
* If $v(Y)\ne0$, let $T$ be whichever of $Y,1/Y$ has positive valuation.
  Multiply each equation by $T$ and reduce modulo $T$. For clarity the
  two reductions are shown before solving them. Each entry is zero
  modulo $T$.

```math
\begin{array}{c|cc}
 & T=Y & T=1/Y\\ \hline
 TG & -bX^{-2}Z+dX^2/Z & bX^2/Z-dX^{-2}Z\\
 TF,\ \eta=-1 & bX^{-2}Z-c/X & -bX^2/Z+cX\\
 TF,\ \eta=1 & bX^{-2}Z+cX & -bX^2/Z-c/X
\end{array}
```

In either column, $G$ gives $Z^2\equiv mX^4$. For $\eta=-1$ the equation
$F=0$ gives $Z\equiv bcX$, and for $\eta=1$ it gives
$Z\equiv-bcX^3$. Substitution gives $X^2\equiv m$ in both cases.
Thus $XZ\equiv n$ and $H\equiv0$, cancelling the possible pole of $K$.

All other valuations are already nonnegative on both factors. Hence
$S\in\mathbb Z[i]$.

### Size and congruences

For $\pi=u+iv$ of odd prime norm $p$, the real and imaginary parts of
$X=\pi^4/p^2$ are

```math
1-8u^2v^2/p^2,\qquad 4uv(u^2-v^2)/p^2.
```

One of $u,v$ is even. With odd denominators allowed, the real part is
$1\bmod 32$ and the imaginary part is $0\bmod 8$. These congruences hold
for all three phases, their inverses and their products. Expanding $S$
therefore gives

```math
\operatorname{Re} S\equiv(2+m)(1-n)\pmod{32},\qquad
\operatorname{Im} S\equiv0\pmod{8}.
```

Since $|S|\le3\cdot2=6$ and the target real value is $0,2$ or $6$,
integrality forces $S=(2+m)(1-n)$.

### Contradiction

If $n=1$, then $S=0$. The two terms of $K$ have unequal absolute values,
so $H=0$ and $XZ=1$, contradicting disjoint support.

If $n=-1$, put $U=1/X$ and $V=Z$. Now $K(U+V)=2(2+m)$ is real and
nonzero. Conjugation gives $UV=\bar K/K$. Consequently

```math
K^2(U-V)^2
=4\big((2+m)^2-K\bar K\big)
=-8m(Y-Y^{-1})^2.
```

Dividing by $4(Y-Y^{-1})^2\ne0$ makes $-2m$ a square in $\mathbb Q(i)$.
Neither $2$ nor $-2$ is such a square. Indeed a Gaussian rational with
real square has zero real or zero imaginary part, and $2$ has no rational
square root. This excludes the last sign choices for both matrices.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md
[data]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/code/intermediate_certificates.json
