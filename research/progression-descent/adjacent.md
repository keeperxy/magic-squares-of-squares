# Two prime-power corners are impossible

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** Corners refer to the coefficient array.

**Theorem.** In a primitive proper grid of nine positive integer
squares at most **one** of the four corner roots is a prime power.
Such a root is one of the two smaller corner roots, has exponent
at least two, and has exactly one incident progression with a
nontrivial gcd, which is strictly smaller than the root.
Consequently three of the four corner roots each have at least
two distinct prime divisors. No assumption is made on the
number of center primes.

The [prime corner theorem](prime-corner.md) and
[one-step exclusion](one-step.md) give the individual conclusions.
Here we compare two hypothetical prime powers using their
**common edge**. The square tests in the last two cases are
proved in the [companion calculation](two-indices.md). The
[common-edge theorem](common-edge.md) also excludes the matching configurations
of §§3–4 without a prime-power hypothesis.

## 1. The two small corners

The two smaller corners are adjacent. Suppose their roots are
$x=p^k$, $a=\ell^j$, and call their common midpoint root $y$.
The primes $p,\ell$ must differ. Otherwise the smaller of $x,a$
would divide both endpoints and their midpoint, contrary to the
prime corner theorem. Hence the common edge is primitive,
$x^2+a^2=2y^2$, and $y$ is a unit at both primes.

Call the other two corner roots $b,c$, with $c$ opposite $x$
and $b$ opposite $a$. Thus
$$
                  x^2+c^2=a^2+b^2=2e^2 .
$$
At $x$, exactly one line to a large corner is primitive, so its
Pell element is in the orbit of $a+\sqrt2 y$. Indeed the two
primitive lines have only the one prime $p$ at which to compare
signs. If the primitive large endpoint is $z$ with midpoint $w$,
we obtain
$$
      z=\epsilon U_m a+2V_m y,\qquad
      w=U_m y+\epsilon V_m a,\qquad \epsilon\in\{1,-1\},        \tag{1}
$$
where $q=3+2\sqrt2$, $q^m=U_m+V_m\sqrt2$ and $m>0$.
This follows by multiplying $\epsilon a+\sqrt2 y$ by $q^m$.
The exponent must be positive since $z>a$ and $w>y$.
At $a$ we have the same formula with $x,\delta,n$ in place
of $a,\epsilon,m$.

The [trace denominators](prime-powers.md#2-two-primitive-lines)
give the following rules:
$$
 \begin{array}{c|c|c}
       &\text{nonprimitive diagonal}&\text{nonprimitive side}\\ \hline
    x  &p\mid U_m&p\mid V_m\\
    a  &\ell\mid U_n&\ell\mid V_n .
 \end{array}                                                   \tag{2}
$$

## 2. Both diagonals nonprimitive

Now $p\mid c$ and $\ell\mid b$. Formula (1) at $a$ gives
$c=\delta U_n x+2V_n y$, hence $p\mid V_n$. Combined with
$p\mid U_m$ this implies $v_2(n)>v_2(m)$ by the
[trace gcd formula](prime-corner.md#3-removing-the-trace-factors).
But $\ell\mid b$ gives $\ell\mid V_m$ and $\ell\mid U_n$,
forcing the reverse inequality.

## 3. Both diagonals primitive

Here the two lines (1) have common midpoint $e$, so
$$
           \epsilon V_m a-\delta V_n x=(U_n-U_m)y .
$$
In particular $m\ne n$, since $x\ne a$. For a rational line
$L a+M x=N y$ through a point on $a^2+x^2=2y^2$, the integer
$2(L^2+M^2)-N^2$ is a square when $L,M,N$ are integral.
Indeed it equals $((M a-L x)/y)^2$.
Thus
$$
              2(V_m^2+V_n^2)-(U_m-U_n)^2=2U_m U_n-2
$$
is a square. By the companion calculation this forces
$|m-n|=1$. But $p\mid b$ gives $p\mid V_n$ by (1) at $a$,
and $p\mid V_m$ by (2). Consecutive $V$ terms have gcd two.

## 4. One primitive diagonal

Exchange the two small corners if needed so that $p\mid c$
and $p\mid U_m$. The two primitive lines (1) have the common
large endpoint $b$. Hence
$$
             \epsilon U_m a-\delta U_n x=2(V_n-V_m)y .
$$
Again $m\ne n$. The same line test gives a square
$$
             2(U_m^2+U_n^2)-4(V_m-V_n)^2=4(1+2V_mV_n).
$$
The companion calculation forces consecutive indices. But
$b^2\equiv-a^2\bmod p$ by the corner identity, while (1)
at $a$ gives $b^2\equiv4V_n^2 y^2\equiv2V_n^2 a^2\bmod p$.
Thus $p\mid U_n$ as $U_n^2=1+2V_n^2$. Consecutive $U$ terms
are coprime. This completes the proof.
