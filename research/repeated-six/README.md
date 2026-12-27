# Repeated Gaussian exponents with third exponent 6 or 3

**Proposed theorem, 2026-12-27.** AI-generated mathematics, unrefereed.
The calculations use PARI/GP and are given explicitly for verification.

**Theorem.** A magic square of nine distinct positive squares admits
no Gaussian character with sorted absolute coefficients
$$
                       (0,1,1,6)\quad\text{or}\quad(0,1,1,3).
$$
This holds for all signs and placements at arbitrary height, with no
restriction on the number, multiplicity or grouping of primes.

Only three offsets are needed. More generally, suppose that $d_1,d_2,d_3$
are nonzero rational numbers distinct in absolute value, $1\pm d_i$
are rational squares and the $d_i$ satisfy a signed linear relation
with absolute weights $(1,1,1)$ or $(2,1,1)$. Their normalized phases
cannot have a multiplicative relation with absolute weights $(1,1,6)$
or $(1,1,3)$.

## 1. Signs and placements

Use the [signed Gaussian phases][phases] of the offsets
$a,b,a+b,a-b$ of the square divided by its central entry. The first
two labels are corners and the last two are edges. Given
$1\pm d=s_\pm^2$, put
$$
   Z=(s_++s_-)/2+i(s_+-s_-)/2,\qquad U=Z^2 .
$$
Then $Z$ is on the rational unit circle and $\operatorname{Im}U=d$.
Choose the signs so that $Z$ has odd real part at 2. In lowest terms
the circle point has odd denominator and its even coordinate is
divisible by 4, by reduction modulo 4 and 8. Thus $U$ is uniquely
specified by $d$ and $\operatorname{Re}U\equiv1\bmod4$. In fact
$$
       \operatorname{Re}U\equiv1\pmod{32},\qquad
       \operatorname{Im}U\equiv0\pmod8 .
$$
Consequently a relation on the signed valuation columns gives an exact
phase relation. The product has zero Gaussian valuations and hence is
a Gaussian unit, forced to be 1 by the congruence at 2.

Dropping an edge gives three unit additive weights. Dropping a corner
gives weight two on the other corner and unit weights on both edges.
If the two exponents of magnitude 1 have equal additive weights, the
[repeated-exponent theorem][equal] excludes both values of the third
exponent, since both are divisible by 3. In the remaining placement
one exponent of magnitude 1 is on the doubled corner and the other
is on an edge. Invert individual phases as needed and name them so
that
$$
 U_AU_B=U_C^n,\qquad
 2\operatorname{Im}U_A+\delta\operatorname{Im}U_B
       =\epsilon\operatorname{Im}U_C,\qquad
 n\in\{6,3\},\quad \delta,\epsilon\in\{1,-1\}.
$$

## 2. A square condition on a single phase

Write $U_C=x+is$, so $x^2+s^2=1$ and $xs\ne0$. Let $T_n$ be the
Chebyshev polynomial with $T_n(\cos t)=\cos(nt)$. As in the
[three-term norm argument][norm], $2U_A-\delta U_B^{-1}$ has squared
modulus $5-4\delta T_n(x)$ and imaginary part $\epsilon s$. Thus
the square of its real part is
$$
                   D=4+x^2-4\delta T_n(x).
$$
In fact **neither sign gives a rational square** for either exponent
and any such normalized phase $U_C$.

### Exponent 6

Set $X=x^2/s^2$. Both $X$ and $X+1=1/s^2$ are squares, and
$v_2(X)\le-6$. Also $v_3(X)<0$. Indeed a rational unit circle point
has denominator prime to 3 by reduction of its primitive triple.
The four points of the circle over $\mathbb F_3$ square to $\pm1$,
so $s\equiv0\bmod3$.

* For $\delta=1$, $D=x^2+8s^2(4x^2-1)^2$. Hence
  $$
     (X+1)^3D=X(X+1)^2+8(3X-1)^2=X^3+74X^2-47X+8 .
  $$
  This contradicts the [cubic lemma](cubic-six.md). Its proof uses
  an elliptic curve of rank two over a cubic field of class number two.
* For $\delta=-1$, $D=x^2(1+8(4x^2-3)^2)$. Hence
  $$
     (X+1)^2D/x^2=(X+1)^2+8(X-3)^2=9X^2-46X+73 .
  $$
  This contradicts the [quadratic descent](halving.md#2-the-quadratic).

### Exponent 3

Set $X=(1+x)/(1-x)$. For the chosen square root $Z_C=u+iv$ we
have $X=u^2/v^2$, $X+1=1/v^2$, and $v_2(X)\le-4$.
Using $T_3(x)=4x^3-3x$ gives
$$
 (X+1)^3D=
 \begin{cases}
     X^3+71X^2-49X+9 & (\delta=1),\\
     9X^3-49X^2+71X+1 & (\delta=-1).
 \end{cases}
$$
Both contradict the [cubic descents](halving.md#3-the-two-cubics).
This exhausts the signs and proves the theorem.

[phases]: ../laurent-certificates/proof.md#1-from-offsets-to-phases
[equal]: ../three-offsets/angular-relations.md
[norm]: ../three-term-characters/README.md#2-unequal-additive-weights
