# Four simultaneous quadratic norms at every vertex

**2026-12-29. Proposed AI-generated proof, unrefereed.** These are
necessary conditions for a proper primitive grid. They allow every
Gaussian rank, including four, and arbitrary prime powers and
intermediate indices. They do not prove nonexistence.

## 1. Statement

Use [the signed normalization and common divisor theorem](../hadamard/common-parts.md).
The center root is $e$, the normalized offsets are
$(a,b,c,d)=(a,b,a+b,a-b)$, and
$Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2$ with $x_j^2=1+j$,
$y_j^2=1-j$, $x_j,y_j\equiv1\pmod4$ in $\mathbf Z_2$.
Write $W_j=Z_j^2$ and let $L$ be the product of the four positive
gcds of the integer roots on the four outer progressions in the
coefficient grid. Set $\ell=(-1)^{(L-1)/2}L$.

At any sign vector $s\in\{\pm1\}^4$ put
$$
 U=\prod Z_j^{s_j}=A+\mathrm iB=(a_0+\mathrm i b_0)/N,
 \qquad H=A^2-B^2=K/N^2 ,
$$
using the least positive denominator $N$, so
$K=a_0^2-b_0^2$. Reversing $s$ just conjugates $U$.

**Theorem.** The same square class $[K/\ell]$ is represented by
$x^2-Dy^2$ over $\mathbf Q$ for each of the four numbers
$$
       D=1+A^2,\quad 1+B^2,\quad 5+8AB,\quad 5-8AB .             \tag{1}
$$
This formulation includes a split quadratic algebra when $D$ is
a square. It is the field norm when $D$ is nonsquare.

Here is a test involving only one vertex at a time. Take columns
indexed by **all distinct** primes $q\mid K$ with
$q\equiv\pm1\pmod{24}$ and put $q^*=(-1)^{(q-1)/2}q$.
Use as rows

* every prime $p\mid N$,
* every odd prime $p$ of odd valuation in any one of
  $N^2+a_0^2,N^2+b_0^2,5N^2+8a_0 b_0,5N^2-8a_0 b_0$.

Use entry 0 or 1 over $\mathbf F_2$ according as $(q^*/p)$ is
$+1$ or $-1$. There are no zero Legendre symbols. Then
$$
      \big(v_q(K/L)\bmod2\big)_q\ \text{belongs to the kernel}.  \tag{2}
$$
In the list of vertices separate the four disjoint pairs given by
$s$ and $(s_a,s_b,-s_c,-s_d)$, up to simultaneous negation.
**In every pair at least one of the two kernels must be
nontrivial.** This accounts for at least four of the eight
projective vertices. If $L$ is square and the Gaussian rank is
four, **all eight kernels must be nontrivial**.

One may discard rows when testing for a zero kernel. Removing a
column requires a reason that the corresponding valuation is even.
In particular one cannot discard the primes of even valuation in
$K$ merely for having that parity. When all rows are full of a
single parity, the four vertices of that parity each depend only
on the Gaussian product in their own direction, by
[Hadamard orthogonality](../hadamard/README.md#1-orientation).
The paired kernel test in this case can compare two blocks before
choosing the other two or the outer gcds.

## 2. The mixed square class

Choose $V=Z_a^{s_a}Z_c^{s_c}Z_b^{-s_b}Z_d^{-s_d}$, and write
$\epsilon=s_as_c,\ \delta=s_bs_d$,
$X=\epsilon\Re(UV),\ Y=\delta\Re(U/V)$. Put
$$
 (u,v)=
 \begin{cases}
 (\epsilon\Im U,\Im V)&\epsilon=\delta,\\
 (-\epsilon\Re U,\Re V)&\epsilon=-\delta .
 \end{cases}
$$
The [mixed determinant](../four-prime-endpoints/README.md#2-a-square-from-the-two-mixed-pairs)
uses only the offset identities, so its calculation applies here
without a rank hypothesis. The pair products cannot be real by
the distinct absolute offsets. It gives
$$
 X-Y=-2uv,\quad XY=1-u^2-v^2,\qquad
 G=1-2uv+2\mathrm i(u-v),\qquad
 G\bar G=(1+X-Y)^2+4(1+X)(1-Y)\in\mathbf Q^{\times2}.
$$
Indeed $(1+X)(1-Y)=(u-v)^2$.
We prove the stronger statement
$$
                    G/\ell\in\mathbf Q(\mathrm i)^{\times2}.     \tag{3}
$$
Compare the [separate mixed factors in the paired setting](../paired-wide/factors.md#1-splitting-the-mixed-determinant).

At an odd Gaussian prime over $p$, the smaller of the orders of
$G,\bar G$ is the minimum of the rational orders of $1-2uv,u-v$.
The two orders have the same parity by their product.

First let $p\mid e$. For either vertex, if it has index $m$ at
a prime above $p$, both coordinates have order $-|m|$ when
$m\ne0$ and are integral otherwise. The two vertex indices are
congruent modulo two, since their exponent vectors differ by even
entries. If both have poles the minimum is minus the sum of the
two pole orders. If only one does, the minimum is minus its pole
order. Both results are even.

If both are integral, the indices in both pairs $a,c$ and $b,d$
cancel. At least three of the four slot indices have full magnitude
by [block balance](../four-prime-endpoints/README.md#1-isolating-one-direction),
so all four do. In particular $e^2a,e^2b$ are units at $p$.
A positive minimum would require $u=v$, $2u^2=1$ modulo $p$,
and therefore $(X,Y)=(-1,0)$ or $(0,1)$ there. But
$$
 a^2+2Xac+c^2=1-X^2,\qquad b^2+2Ybd+d^2=1-Y^2 .
$$
Clearing $e^4$ in the first equation at $X=-1$ gives $e^2b=0$
modulo $p$, and the second at $Y=1$ gives $e^2a=0$. Thus the
minimum is zero.

Outside $2e$ all quantities are integral. The same two residue
possibilities now force $b=0,a=\pm1$ or $a=0,b=\pm1$, respectively.
These are exactly the primes of $L$, and conversely each gives
one of those two values of $(X,Y)$ directly from the phases.
Thus at such a prime $u=v$ and $2u^2=1$ modulo $p$.

At $p\mid L$ the ideals generated locally by
$(1-2uv,u-v)$ and by $(1-2u^2,1-2v^2)$ are equal, by subtraction
and the fact that $u+v$ is a unit. Up to signs the second pair
is $\Re U^2,\Re V^2$. The vertices are distinct directions of
the same parity. Their numerator orders are both at least
$v_p(L)$ and at most one exceeds it by
[the common divisor theorem, §3](../hadamard/common-parts.md#3-where-the-common-factors-occur).
Thus the minimum is exactly $v_p(L)$.

This proves even orders for $G/\ell$ at all odd Gaussian primes.
Its real part is odd at two and its imaginary part even, so it
is a unit there. Unique factorization leaves only the unit classes
$1,\mathrm i$ modulo Gaussian squares. The square of a Gaussian
unit at $1+\mathrm i$ has odd real and even imaginary part, excluding
the second class. This proves (3).

## 3. Completing squares

Write $G=\ell(r+\mathrm i t)^2$. Subtract $u$ times the imaginary
part from the real part to get
$$
              (1-2u^2)/\ell=(r-ut)^2-(1+u^2)t^2.
$$
Since $-1=u^2-(1+u^2)$ is a norm, this also represents $H/\ell$
up to a square. Replacing $b$ by $-b$, interchanging $c,d$, and
replacing the signs by $(s_a,-s_b,s_d,s_c)$ preserves $U$ and
switches $\epsilon\delta$. This proves both mixed cases in (1).

For the aligned neighbor $V=Z_a^{s_a}Z_b^{s_b}Z_c^{-s_c}Z_d^{-s_d}$,
use the [aligned square class at arbitrary support](../aligned-curve/areas.md#1-removing-the-denominators):
$$
        \Re(UV)\pm\tfrac12\Im(U/V)\in\ell\mathbf Q^{\times2}.
$$
Write $V/U=(c_0+\mathrm i d_0)^2$ with rational circle coordinates,
using $Z_c^{-s_c}Z_d^{-s_d}$ as the root. The left side becomes
$$
 H(c_0^2-d_0^2)-(4AB\pm1)c_0d_0.
$$
Multiplying by $4H$ gives
$$
 (2Hc_0-(4AB\pm1)d_0)^2-(5\pm8AB)d_0^2.
$$
Here $4H^2+(4AB\pm1)^2=5\pm8AB$. This proves the two remaining
claims in (1), since $H\ell$ and $K/\ell$ have the same class.

## 4. A compulsory nonzero kernel

The common divisor theorem gives $L\mid K$ and leaves only primes
where three is a square in $K/L$. Also $2,3\nmid K$. For each
odd $q\mid K$ we have $A^2=B^2=1/2$ modulo $q$, so two is a
square as well. This gives exactly the permitted congruence classes
$\pm1\bmod24$ for the support of $K/L$. Since $K\equiv\ell\equiv1$
modulo four, the signed primes $q^*$ with odd exponent represent
$[K/\ell]$ including its sign.

The primes dividing $K$ are prime to $N$. At such primes (1)
reduces to $3/2,3/2,1,9$ in some order. Hence none of the row
primes divide $K$. At an odd prime where $D$ has odd valuation,
any unit represented by $x^2-Dy^2$ must reduce to a square.
The two terms have different valuation parity, so only $x^2$
can provide the unit. This proves (2) at the rows from (1).
At $p\mid N$, the nonzero reduction $K\equiv2a_0^2$ and the
[quadratic residue of $2\ell$ at each center prime](../aligned-curve/areas.md#1-removing-the-denominators)
give (2) there too.

For aligned neighbors write $X=\Re(UV)$ and $h=\Im(U/V)$.
The identity $H_U H_V=X^2-h^2$ follows by cosine addition.
If both classes $[H_U/\ell],[H_V/\ell]$ were trivial, this and
the aligned square class would give two nonzero squares
$$
                 1-4z^2,\quad 1-z^2,\qquad z=h/(2X).
$$
Here $X\ne0$ since $UV$ is a rational circle square, and $h\ne0$
by distinctness of the edge offsets. This contradicts
[the endpoint descent, (2)](../endpoints/README.md#2-why-eight-types-suffice).
In fact the two classes must be distinct, which proves the paired
assertion.

Finally in rank four neither coordinate of any $U$ can vanish.
If $L$ is square then $\ell=L$. A square $H$ would give three
rational squares $H,A^2,1$ in progression of nonzero square step
$B^2$, contradicting
[Fermat's square-area descent](../four-prime-endpoints/signed.md#3-independence).
Thus (2) supplies a nonzero vector at each vertex.
