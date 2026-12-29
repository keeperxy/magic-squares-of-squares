# The remaining composite Hadamard blocks below 10000

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**

In a primitive grid of nine distinct positive squares, assume all
center primes are full and exactly four directions of one parity
occur. **None of 5809, 6649, 8473 can be a whole block norm.**
The other directions may contain arbitrarily many prime factors
with arbitrary exponents. We impose no condition on the outer gcds.

Use the [oriented block theorem](../four-prime-endpoints/quartic.md#6-several-primes-per-direction)
and the [Hadamard convention](README.md#1-orientation). Write
$B=x^2+y^2$, $\alpha=x+\mathrm i y$ for the tested block. The
positive coordinates with $x$ odd and $8\mid y$ are as follows.

| $B$ | Factors | $x$ | $y$ |
|---:|---|---:|---:|
| 5809 | $37\cdot157$ | 25 | 72 |
| 6649 | $61\cdot109$ | 75 | 32 |
| 8473 | $37\cdot229$ | 27 | 88 |

## 1. Signed roots at a prime in the block

For a prime $p\mid B$ choose $i=-x/y\bmod p$. Let $s$ be the
row of the block, beginning with a plus. With integral offsets
$j=a,b,c,d$ and signed integer roots $X_j,Y_j$ at $\pm j$,
the [center calculation](residual-slopes.md#2-center-slopes) gives
$$
 Y_j=-i s_j X_j,\qquad \chi_p(X_j)=\chi_p(1-i s_j).
$$
Indeed $eZ_j^{-s_j}$ is a Gaussian square reducing to the unit
$(1-i s_j)X_j$. This step also works for $p\equiv5\bmod8$.
For $t=b/a$ enumerate ratios $X_j/X_a$ with squares
$1,t,1+t,1-t$, all nonzero. Restore the factor $\chi_p(1-i)$
when computing the [four gcd characters](outer-classes.md#1-signed-classes-on-the-four-outer-progressions).
Because $-1$ is a square, both signs of a root give the same
character for the individual root. We keep both signs when
computing the character of a sum.

## 2. Two character tables for 6649

For $K=\Re(\alpha^{16})$ the prime factors of $|K|$ are
$31,607,42017,69877921,68152211686529$. At both 13 and 61 their
Legendre characters in order are $-,+,+,+,+$. Every prime of an
outer gcd divides $K$, so the four signed gcds must have the same
characters at the two primes. Apply the
[auxiliary prime test](outer-classes.md#2-two-local-calculations-at-a-prime-pnmid-2bk)
at 13 and §1 at 61. In the table each string also includes its
simultaneous negative. The order is $+a,-a,+b,-b$.

| Row | 13 | 61 |
|---|---|---|
| `++++` | `--+-` | `-+++` |
| `++--` | `--+-`, `-+--` | `-+++` |
| `+-+-` | `--+-`, `-+++` | `---+` |
| `+--+` | `-+++` | `---+` |

No row has a common tuple.

## 3. The first signed projection

For each of 5809 and 8473, the only possibilities at 37 from §1
are `++--` with $t=10$ and `+-+-` with $t=11$.
Use the [signed curves](signed-blocks.md#1-the-seven-curves) with
$d=1$, $n=B^4$, $A=\sigma\Im(\alpha^8)$ and $D=n^2+A^2$.
The formulas there apply with the whole block in $n$ and a
prime divisor $p$ for the reduction. Indeed the vertex is still
$U=\alpha^8/n$ and orthogonality cancels the valuations of the
tested block in each other vertex. In particular at $p$ we have
$$
 z^2=t(1-t)/(1+t),\qquad v=\pm(z-z^{-1})/(2i),\qquad
 X(R)=4D(1-v).
$$
Allowing both signs covers every choice of $s_c$ and $\sigma$.

Put $h=2(2D-3An)$, $c_0=2|K|$ and $M=h^2+c_0^2$. The curve is
$Y^2=X((X-h)^2+c_0^2)$. The
[Gaussian class calculation](signed-blocks.md#2-obtaining-a-half)
uses only $h,c_0$, the squarefree factorization of $|K|$ and the
odd Gaussian factors of $h+\mathrm i c_0$. In each of the three
curves below it gives 32 candidates and a trivial kernel of the
norm on these candidates. Thus $R=P_1+2Q$ for a rational point
$Q$, since $X(R)$ and $X(P_1)$ have the same square class. The
marked point $P_1$ has abscissa $4D(n-A)/n$ and reduces to infinity
at every tested $p$. All these reductions are good.

Write $r=h+i c_0$ and $r'=h-i c_0$ modulo $p$. If the global
class of $Q$ is represented by $g=u+\mathrm i w$, the two
characters at $p$ are
$$
 (\chi_p(X(Q)-r),\chi_p(X(Q)-r'))=(\chi_p(u+iw),\chi_p(u-iw)).
$$
Here $2Q$ reduces to an affine point, excluding infinity and
two-torsion for $Q$ after reduction. For each trial abscissa $X$
with $f=X(X-r)(X-r')$ a nonzero square, the abscissa of its
double is $(X^2-M)^2/(4f)$.

### 8473

Take $\sigma=+1$ and $p=37$. The 32 classes allow just
$3,10,36$ as finite doubled abscissas. Both slopes give
$X(R)\in\{9,33\}$, which excludes this block.

### 5809

**Both signed curves are necessary for the same grid.** To see
the quantifiers, let $u_0=\Im(\alpha^8)/n$ and
$v_0=s_c\Im V$ for its first mixed vertex $V$. Both
$1-v_0$ and $1+v_0$ are rational squares, since $V$ is a circle
square. The grid gives $F(u_0,v_0)=w^2$ and the identity
$F(-u_0,-v_0)=F(u_0,v_0)$ gives the same square for the other
sign. Taking $z_\sigma^2=1-\sigma v_0$ thus constructs a point
on **each** curve, with the original slope $t=b/a$ unchanged.
See [the signed-coordinate construction](../four-prime-endpoints/signed.md#2-why-all-four-curves-are-required).
At a fixed prime the two possible residues of the square root
in §3 are alternatives, so the calculation takes their union
on each curve. It then intersects the two necessary slope sets.

The point $Q$ can differ between curves. On each curve
**one global class must work at both primes**. With $i=31$
at 37 and $i=28$ at 157, the root $r$ is 25 and 120 respectively
for both signs. Reading just the first character at each prime,
the 32 candidates give these pairs in order of the primes.

| $\sigma$ | Possible pairs |
|---|---|
| $+1$ | $(+,+),(-,-)$ |
| $-1$ | $(+,+),(-,+)$ |

At 37 both slopes give $X(R)\in\{26,34\}$, forcing the first
character of $Q$ to be negative. Hence at 157 the positive curve
requires a negative character and the negative curve a positive
one. But the curves have identical reductions there, and for
each fixed slope the two possible target abscissas together force
a single character. The table covers the §1 slopes in the two
surviving rows.

| $t$ at 157 | $X(R)$ | $\chi_{157}(X(Q)-120)$ |
|---|---|---|
| 10, 47 | 27, 156 | $+1$ |
| 12, 13 | 30, 153 | $+1$ |
| 36, 109 | 90, 93 | $-1$ |

There is no slope compatible with both curves.

## Reproduction

Run the [certificate](composite_blocks.py) from the repository root.

~~~sh
python3 -B research/hadamard/composite_blocks.py
~~~

It uses only the Python standard library and the local certificate
modules, including the prime and Gaussian factor checks in
[signed_blocks.py](signed_blocks.py).
