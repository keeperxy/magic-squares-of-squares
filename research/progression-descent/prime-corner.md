# A prime cannot be a corner root

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** Corners refer to the coefficient array, not the
magic permutation.

**Theorem.** Suppose seven positive integer roots of gcd one satisfy
$$
 x^2+z_i^2=2y_i^2\quad (i=1,2,3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,
$$
and the four corner squares are distinct. At this corner $x$
is neither 1 nor prime. If $x=p^k$ is a prime power, exactly
one of the three gcds $\gcd(x,z_i,y_i)$ lies **strictly** between
$1$ and $x$, and both others are one.

The result applies at all four corners of any primitive proper grid.
It does not require $x$ to be least. Common scaling must first be
removed. A corner and its three incident lines suffice.

## 1. Reduction to a single nonprimitive line

All seven roots have the same parity by the midpoint equations
modulo four, so they are odd. No odd prime divides two of the
three gcds, since then the corner relation forces divisibility
of all the roots.

If all three gcds are one and $x$ is 1 or a prime power, the
[one-orbit theorem](README.md) applies. It remains to rule out
the case that one gcd equals $x>1$ and the two other lines are
primitive. We will assume that the two primitive lines lie in
a common orbit under conjugation and norm-one units. This is
automatic when $x$ is a prime power, by the
[local sign calculation](README.md#1-interpretation-at-primes-away-from-the-center).

In fact for arbitrary $x>1$ under this two-line orbit assumption
we show that the full gcd cannot occur on line 3. If it occurs on
line 1 or 2, the two primitive lines have **odd** relative unit
exponent as defined below and $x$ has at least two distinct
prime divisors.

## 2. Denominators of traces

Write $q=3+2\sqrt2$, $q^n=U_n+V_n\sqrt2$ and
$w_i=(z_i+y_i\sqrt2)/x$ of norm $-1$. Denote the rational
coordinate by $\operatorname{Re}$ and the coefficient of $\sqrt2$
by $\operatorname{Im}_2$. We have
$$
      \operatorname{Re}(w_1^2+w_2^2-w_3^2)=3.
$$
The line with full gcd gives a positive unit
$(1+\sqrt2)q^n$, $n\ge1$, because $z_i/x$ is a positive integer
different from one. Its square is $q^{2n+1}$.

After independent negations and conjugations, and ordering the two
primitive lines, the other elements are $q^m w,w$ with $m>0$.
Here $m=0$ would repeat a corner. These changes do not affect
the rational coordinates of the squares. For
$\eta=q^m w^2$ both coordinates have reduced denominator **exactly**
$x^2$. Indeed for each $p\mid x$ the primitive numerator of $w$
has norm zero modulo $p$ and is nonzero at exactly one of the
two roots of 2. Squaring and multiplying by a unit preserves this.
Consequently neither coordinate of $x^2\eta$ vanishes modulo $p$.

If the full gcd occurs on line 3, addition gives
$$
 2U_m\operatorname{Re}\eta=3+U_{2n+1}=2U_nU_{n+1}.
$$
If it occurs on a neighboring line, subtraction gives
$$
 4V_m|\operatorname{Im}_2\eta|=U_{2n+1}-3=4V_nV_{n+1}.
$$
Thus the two respective possibilities are
$$
 x^2=\frac{U_m}{\gcd(U_m,U_nU_{n+1})},\qquad
 x^2=\frac{V_m}{\gcd(V_m,V_nV_{n+1})}.                        \tag{1}
$$

## 3. Removing the trace factors

The addition formulas and $\gcd(U_r,V_r)=1$ give
$\gcd(V_r,V_s)=V_{\gcd(r,s)}$ by the Euclidean algorithm.
Also $V_{2r}=2U_r V_r$. In particular
$$
 \gcd(U_r,V_s)=
 \begin{cases}
 U_{\gcd(r,s)} & v_2(s)>v_2(r),\\
 1 & \text{otherwise}.
 \end{cases}
$$
This follows by taking the odd part coprime to $V_r$ in
$\gcd(V_{2r},V_s)$, since $U_r$ is odd. Using $V_{2s}=2U_sV_s$
in turn gives $\gcd(U_r,U_s)=U_{\gcd(r,s)}$ for equal
2-adic orders and 1 otherwise. For example, when
$v_2(s)>v_2(r)$, $\gcd(r,2s)=\gcd(r,s)$, so the common
factor with $V_{2s}$ is already present in $V_s$.

Only one of $n,n+1$ can have a given 2-adic order.
Hence the denominator in the first quotient in (1) is $U_a$
for a divisor $a$ of $m$, or $U_0=1$. The
[square quotient lemma](quotients.md) excludes this case.

In the second quotient suppose $m=2r$. Then $U_r$ is coprime
to $2V_r$, so
$$
                   U_r/\gcd(U_r,V_n V_{n+1})
$$
must itself be a square. Again the denominator is $U_a$ for a
divisor $a$ of $r$ or is one. The lemma forces $a=r$.
The even index among $n,n+1$ must therefore be divisible by
$r$ and have higher 2-adic order than $r$. It is a multiple of
$m$, giving $x=1$ in (1), a contradiction.

## 4. The two odd-index factors

Finally let $m$ be odd, $a=\gcd(m,n)$ and $b=\gcd(m,n+1)$.
Both are proper divisors of $m$, else $x=1$. Also $\gcd(a,b)=1$.
For $(1+\sqrt2)^j=A_j+B_j\sqrt2$ we have
$V_j=2A_j B_j$, with $A_j,B_j$ odd and coprime at odd $j$.
For each odd divisor $d$ of $m$, the binomial theorem gives
$A_d\mid A_m$ and $B_d\mid B_m$. Now
$\gcd(V_a,V_b)=V_1=2$ and $V_m$ has only one factor 2.
Consequently (1) becomes
$$
           x^2=\frac{A_m}{A_a A_b}\cdot\frac{B_m}{B_a B_b}.
$$
These factors are coprime integers. Both exceed one since
$a+b\le2m/3<m$ and the addition formulas give
$A_{a+b}>A_a A_b$, $B_{a+b}>B_a B_b$ using $A_i\ge B_i$.
Thus $x$ cannot be a prime power. This proves the theorem.
