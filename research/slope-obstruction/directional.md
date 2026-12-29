# A near-linear bound on the center in a dependent direction

**2026-12-29. AI-generated proposed proof, unrefereed.** This result
uses the three points in a Robertson direction. It is independent of
the T-quotient results. It applies at every height and without any
restriction on prime counts.

Keep the [primitive grid notation](README.md) with $A,B>0$.
Keep the full prime powers on the common support by setting
$$
 A_B=\prod_{p\mid B}p^{v_p(A)},\qquad
 B_A=\prod_{p\mid A}p^{v_p(B)}.
$$
Both are multiples of $h=\gcd(A,B)$. On $y^2=x^3-A^2 x$ let
$P_j$ be the points with $x=E+jB$, $j=-1,0,1$. Either ordinate
works since their squares are products of three grid entries.

**Theorem.** A primitive relation $\sum m_jP_j=O$ of maximum
absolute coefficient $K$ forces
$$
 B_A\le 2K^4.                                                   \tag{1}
$$
In fact $2B_A$ divides the nonzero integer (3) below.
If the three points generate a subgroup of rank at most two,
then
$$
 \boxed{\quad h^{1/4}\log h\ \le\ B_A^{1/4}\log A_B
     \ \le\ \frac{2^{5/4}}{\sqrt3}\big(\log E+\tfrac53\log2\big).\quad}       \tag{2}
$$
There is also an effective bound on the center in terms of just
the reduced slope, within a logarithmic factor of linear:
$$
 \boxed{\quad E < M(\log E)^6 .\quad}
$$
This gives a finite cutoff since $E/(\log E)^6$ is strictly
increasing for $\log E>6$ and the [small check](README.md#5-the-contradiction-and-the-small-check)
gives $\log E>24$.
For the other direction exchange $A,B$. Thus violation of the
outer inequality forces two independent triples in the sense
that each triple separately generates rank three. This asserts
nothing about relations involving points from both directions.

The denominator and lattice ideas appear in
[Dzoba's denominator argument](https://raw.githubusercontent.com/dzoba/magic-squares/main/squares-of-squares/ancillary/B/B64-sol2-denom-s-NORM-FORTY.md)
and [Long's mixed-rank note, §§4–5](https://raw.githubusercontent.com/long-mathematics/magic-square-of-squares/main/notes/gaussian-spacing.tex).
The latter uses a cusp congruence modulo nine. The step here is to
retain **all** the powers in $B_A$, including when a signed sum
of coefficients vanishes identically. The result is a polynomial
bound in $\log E$ even for variable relation coefficients.

## 1. Four signed sums

For $\epsilon,\delta=\pm1$ put
$$
 S=m_0+\epsilon m_-+\delta m_+,\qquad
 D'=\delta m_+-\epsilon m_- .
$$
For these four choices form
$$
 J=\prod_{\epsilon,\delta}
 \begin{cases}
 |S|& S\ne0,\\
 |D'|& S=0.
 \end{cases}                                                  \tag{3}
$$

Work at a prime $p\mid h$. Put $U=A/E$, $V=B/E$, $n=v_p(V)$,
so $v_p(U),n\ge1$ and both are at least three for $p=2$.
Scale to the curve $y^2=x^3-x$ over a field containing $\sqrt U$.
The new abscissas are $(1+jV)/U$, so all points are formal.
With $z$ an inverse square root of the new abscissa, the
invariant differential is, up to sign,
$dz/\sqrt{1-z^4}$. The formal logarithm is given by its
termwise integral. In fact $z$ is a formal coordinate at
infinity since $-x/y=\pm z/(1-z^4)^{1/2}$, and the series
converge here, also at two by $v_2(z)\ge3/2$.
Dividing by $\sqrt U$ and adjusting signs, the relation gives
$$
 m_0 f(1)+\epsilon m_- f(1-V)+\delta m_+ f(1+V)=0,qquad
 f(x)=\sum_{k\ge0}\frac{\binom{2k}{k}}{4^k(4k+1)}
             U^{2k}x^{-2k-1/2}.                              \tag{4}
$$
All series about $x=1$ use the branch with constant one in
the fractional power. The signs in (4) may vary with the prime.

At odd $p$, $f(1+v)$ has integral Taylor coefficients and its
constant and linear coefficients are units. Indeed
$2k-v_p(4k+1)\ge1$ for $k\ge1$ and the half-integral
binomial expansions are integral at odd primes. The first
two coefficients thus reduce to $1,-1/2$. Consequently
$p^n\mid S$ if $S\ne0$ and $p^n\mid D'$ if $S=0$, in the
second case by dividing (4) by $V$.

At two the constant coefficient is a unit. The linear and
quadratic coefficients have valuations $-1,-3$ respectively,
from $-1/2,3/8$ at $k=0$. In fact the contribution of term
$k$ in degree $j$ has valuation at least $4k-2j$ by expanding
the integral power and the inverse square root separately.
Thus terms of $V$-degree $j\ge3$ have valuation at least
$j(n-2)$. In particular
$$
 2^{n-1}\mid S,
 \qquad S=0\ \Longrightarrow\ 2^{n-2}\mid D'.
$$
No choice can have both $S=D'=0$. This would require magnitudes
$(1,2,1)$ by primitivity. At two all possible signed sums are
$0,\pm2,\pm4$. For all signs $D'$ is even, so in (4) the
linear correction has valuation at least $n\ge3$, and higher
corrections also have valuation at least three. Therefore the
signs used at two must give $S=0$, hence $D'=0$. But then the
even second difference $f(1+V)+f(1-V)-2f(1)$ has leading term
of valuation $2n-2$, whereas degrees $j\ge4$ even have
valuation at least $1+4(n-2)>2n-2$. This contradicts (4).

Thus $J$ is positive. At most one signed sum vanishes. Otherwise
a coefficient would be zero and the other two equal up to sign,
forcing equal abscissas by primitivity. Every signed sum is even
since the one used at two is. If the selected sum is nonzero
its valuation is at least $n-1$, with at least two further even
factors. If it vanishes the replacement has valuation at least
$n-2$, with three further even factors. Together with the odd
prime calculation this gives $2B_A\mid J$.

If no signed sum vanishes, $J$ is the absolute value of
$2\sum a_i^2-(\sum a_i)^2$ for $a_i=m_i^2$. This is at most
$3K^4$, by Cauchy–Schwarz for the negative side and
$\sum a_i^2\le3K^4$ for the positive side. If one vanishes the
other absolute sums are twice the three coefficient magnitudes.
The largest magnitude is the sum of the others, so their product
is at most $K^3/4$. The replacement is at most $2K$, giving
$J\le4K^4$ and proving (1).

## 2. A short relation when the triple is dependent

On $y^2=x^3-x$ the three points have abscissas $(E+jB)/A$.
If $A$ is nonsquare, conjugation of $\sqrt A$ acts by negation.
In either case
abscissas of all combinations are rational. At each prime of
$A_B$, the three points are formal of depth $v_p(A)/2$ on
this integral model. Therefore all nonidentity combinations
have reduced denominator divisible by $A_B$ by the formal
group law. This statement needs only preservation of depth,
even for depth one half. In particular these denominators are
even. Duplication in primitive abscissa coordinates is
$$
 [X:Y]\longmapsto[(X^2+Y^2)^2:4XY(X^2-Y^2)] .
$$
For even $Y$ the coordinates stay coprime, no point doubles
to the identity, and the maximum increases from $N$ to between
$N^4$ and $4N^4$, by
$(X^2+Y^2)^2-4|XY(X^2-Y^2)|=(|X^2-Y^2|-2|XY|)^2$.
Thus every nonidentity combination has canonical height at
least $\mu=\tfrac12\log A_B$ and each initial height is at most
$L=\tfrac12\log E+\tfrac56\log2$ by telescoping. This also
proves torsion-freeness.

In rank two the canonical-height lattice generated by the
three points has area at least $\sqrt3\,\mu/2$, using a
reduced basis. Any pair spans area at most $L$, so the signed
two-column minors in a lattice basis give a primitive relation
after division by their gcd with $K\le 2L/(\sqrt3\,\mu)$.
In rank one a pair gives $K\le\sqrt{L/\mu}$, which suffices
as well. Combining with (1) proves (2).

## 3. Real size of a relation

For any primitive relation as in (1),
$$
 E\le16K^2 hM\le32K^6 M .                                   \tag{5}
$$
Indeed suppose $T=\max(U,V)=hM/E<1/(16K^2)$. On the unbounded
real component of $y^2=x^3-x$ take the elliptic logarithm obtained
by integrating $dx/(2y)$ from infinity. The period is
$2\int_1^\infty dx/(2\sqrt{x^3-x})\ge2$. The three logarithms
are, up to signs, $\sqrt U f(1+jV)$ with exactly the series
in (4), by the substitution $z=1/\sqrt x$.
For $15/16\le x\le17/16$ we have
$$
 0<f(x)\le2,\quad |f'(x)|\le1,\quad |f'(1)|\ge1/2,
 \quad 0<f''(x)\le2.
$$
These follow by integrating and differentiating
$f'(x)=-1/(2\sqrt{x^3-U^2x})$, with $f(\infty)=0$.

The signed sum with the three coefficients has magnitude
at most $6K\sqrt U<2$ before reducing modulo the period.
It must vanish exactly, so (4) holds over the reals for some
signs. Since $f(1)\ge1$, the mean value theorem gives
$|S|\le2KV<1$. Hence $S=0$. Taylor's theorem now gives
$|D'|\le4KV<1$, contradicting §1. This proves the first inequality
of (5), and the second follows from $h\le B_A\le2K^4$.

Finally §2 supplies a relation with
$$
 K\le\frac{2(\log E+\tfrac53\log2)}{\sqrt3\log h}
   <0.39\log E
$$
since $h\ge24$ and $\log E>24$. Use $32(0.39)^6<1$ in (5).
