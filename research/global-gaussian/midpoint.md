# Four center primes cannot all have balanced exceptions

**AI-generated working proof, 2026-12-27.** The finite parts have a
[standalone exact certificate](midpoint.py). The argument is unrefereed.

**Theorem.** In a primitive magic square of nine distinct positive squares
let the center be $e^2$. If for every $p^k\parallel e$ some opposite pair
has both roots divisible by $p^k$, then $e$ has at least five distinct
prime divisors.

In particular, for a **squarefree** center root with at most four prime
divisors there must be a center prime dividing none of the other eight
roots. This includes Gaussian rank four. At higher exponents the theorem
requires divisibility by the whole prime power in the exceptional pair.
An intermediate exponent is outside this conclusion.

The input is the [local Gaussian encoding](../prime-support/block-balance.md)
and the comparison of two slots in [Long, §2][comparison]. Long treats
rank three in that note. Here we retain which linear factor receives the
prime power and bound its **integer quotient**. In the last rank-four
case eight such quotients give enough equations for unique lifting at 7.
The proof below is self-contained and uses neither a rank exclusion nor a
height conjecture.

## 1. Signs and prime powers

The four opposite offsets have the form $d=(a,b,a+b,a-b)$, in integer
units, with distinct nonzero absolute values. Call the first two slots
corners. For each offset the paired roots $x,y$ give
$z=(x+y+\mathrm i(x-y))/2\in\mathbf Z[\mathrm i]$ with
$z\bar z=e^2$, $\operatorname{Im}(z^2)=d_j$. Every center prime is
$1\bmod4$. An inert prime or 2 dividing $e$ would divide both coordinates
of every $z$ and hence all roots. The assertion for 2 follows modulo 4.

An odd center prime can kill at most one offset modulo that prime. Two
would kill all four since every two coefficient vectors have determinant
$\pm1$ or $\pm2$, contradicting primitivity. At the exceptional slot of
the theorem, $p^k\mid z$ and $p^{2k}\mid d_j$. At each other slot $z$ is
supported on exactly one of the conjugate primes above $p$ since the
offset is a unit. Thus, writing $B_i=p_i^{k_i}$, choose
$\alpha_i=\pi_i^{k_i}$ of norm $B_i$, with odd real part, and set
$\beta_i=\alpha_i/\bar\alpha_i$. Then for some $\epsilon_j=\pm1$,

$$
 W_j=\prod_i\beta_i^{2r_{ij}},\qquad
 d_j/e^2=\epsilon_j\operatorname{Im}W_j .
$$

Each row $r_i$ has one zero, at its exceptional slot, and three signs.
In the terminology of the sign cube each is a midpoint. A row is
identified with its negative by conjugating $\alpha_i$. Column sign
changes are absorbed into $\epsilon$. No column is zero and no two
columns coincide up to sign. This already rules out zero or one prime.
All $B_i\ge5$. If the exception is an edge, $a\equiv\pm b$ and the
nonzero offsets modulo $p_i$ include a square and twice that square up
to sign, so 2 is a square and $B_i\ge17$.

### A linear factor with an integer quotient

For each row $i$, the three nonexceptional offsets are in the following
ratios modulo $B_i^2$, with a common unit multiplier.

| Omitted | $a$ | $b$ | $a+b$ | $a-b$ |
| --- | ---: | ---: | ---: | ---: |
| $a$ | 0 | 1 | 1 | $-1$ |
| $b$ | 1 | 0 | 1 | 1 |
| $a+b$ | 1 | $-1$ | 0 | 2 |
| $a-b$ | 1 | 1 | 2 | 0 |

For $j<l$ with equal nonzero absolute multipliers $m_j,m_l$ in this
table put
$$
 \sigma=r_{ij}r_{il},\quad \delta_u=r_{uj}-\sigma r_{ul},\quad
 \lambda=\epsilon_j\epsilon_l\sigma m_jm_l,\qquad
 \gamma=\prod_{\delta_u>0}\alpha_u^{\delta_u}
          \prod_{\delta_u<0}\bar\alpha_u^{-\delta_u}=x+\mathrm i y .
$$
Here $\delta_i=0$. The norm $D=\prod_u B_u^{|\delta_u|}$ exceeds one.
The Gaussian integers $\gamma,\bar\gamma$ are coprime. In particular
$x,y,x\pm y$ are nonzero, $x$ is odd and $y$ even.

At $\pi_i$ the phases $W_j,W_l^\sigma$ both have order $2k_i$ or
both have order $-2k_i$. In
$2\mathrm i d_j/e^2=\epsilon_j(W_j-W_j^{-1})$ and its analogue for
$l$, the smaller term relative to the larger has order $4k_i$.
Taking the ratio, and inverting if needed since $\lambda=\pm1$, gives
$$
 W_j/W_l^\sigma=(\gamma/\bar\gamma)^2
    \equiv\lambda\pmod{\pi_i^{2k_i}} .
$$
The four fourth roots of unity are distinct modulo $\pi_i$.
Thus $\gamma/\bar\gamma\equiv\mathrm i^t$ for a unique $t\bmod4$,
with $(-1)^t=\lambda$. Equivalently $B_i^2$ divides the corresponding
ordinary integer $L_t$ below. Define $k=|L_t|/B_i^2$ locally to this
comparison, a positive integer distinct in meaning from the exponents
$k_i$. For $Z=\gamma/\bar\gamma=X+\mathrm iY$ the formulas are

| $t$ | $L_t$ | $f_t(Z)=L_t^2/D$ |
| ---: | --- | --- |
| 0 | $y$ | $(1-X)/2$ |
| 1 | $x-y$ | $1-Y$ |
| 2 | $x$ | $(1+X)/2$ |
| 3 | $x+y$ | $1+Y$ |

Consequently, with $h=[\lambda=-1]$,
$$
 \boxed{\quad k^2 B_i^4/D=f_t(\prod_u\beta_u^{\delta_u})<2^h .\quad} \tag{1}
$$
Strictness follows from $xy(x^2-y^2)\ne0$. At a corner with ordinary
slots $j<l<m$ the three roots obey the extra relation
$$
 t_{jm}=t_{jl}+r_{ij}r_{il}t_{lm}\pmod4 . \tag{2}
$$
Indeed their signed exponent vectors satisfy the same relation over
the integers. These are simultaneous congruences at one chosen Gaussian
prime, including for different pairs in the same row.

### A corner bound

We will also use
$$
 B_i^6<2\prod_{u\ne i}B_u^2 \tag{3}
$$
at a corner exception. Here is a proof allowing a zero exceptional
index. Orient the three integral phases $Y_j=\pm e^2W_j^{\pm1}$ to
have the desired signed imaginary parts in arithmetic progression
$A-b,A,A+b$, with $B_i^2\mid b$, and to be units at $\pi_i$. This is
possible since replacing a number by minus its conjugate preserves the
imaginary part. All conjugates vanish to order $4k_i$ there.
The second difference $T=Y_--2Y_0+Y_+$ is rational integral and is
therefore divisible by $\pi_i^{4k_i}$ by conjugation. The three units
agree modulo $\pi_i^{2k_i}$ by their imaginary parts. Expanding their
reciprocals about $Y_0$ gives
$\Delta(1/Y)\equiv-T/Y_0^2\equiv0\pmod{\pi_i^{4k_i}}$.
As $T=e^4\Delta(1/Y)$, we get $B_i^8\mid T$. Also $2\mid T$ by
parity and $0<|T|<4e^2$ by equal lengths and distinct absolute
offsets. This proves (3). The second difference is the one in
[Long's valuation argument][valuation]. It does not require the strict
valuation after (17) in the local block-balance note.

## 2. Exceptions of a single kind

If all exceptions are corners take the common ordinary slots $a+b,a-b$.
If all are edges take $a,b$. The pair qualifies for (1) at every prime.
Partition the primes by $\sigma=\pm1$ for this pair, with products $H,J$
of their prime powers. Both groups occur by the distinct-column condition.
For the $H$ group, $\gamma$ is the same at every comparison and is a
Gaussian square $w^2$ with $N(w)=J$. Thus $B_i^2<\sqrt2 J$ for each
member. The analogous assertions hold interchanging $H,J$.

If the $H$ group has one prime and the other at most three,
$H^2<\sqrt2 J$ and $J<(\sqrt2 H)^{3/2}$, so $H<2^{5/2}$ and $H=5$.
Then every prime power of $J$ is below 5, impossible. Each group must
therefore contain two primes.

If $\lambda=+1$ at any member of $H$, its square divides a coordinate of
$w^2$. Writing $w=u+\mathrm i v$, this coordinate is $2uv$ or
$(u-v)(u+v)$. At the odd prime the factors are coprime, so the whole
$B_i^2$ divides one factor and $B_i^4<2J$. The second member still
satisfies $B_j^2<\sqrt2 J$. Hence $H^2<2J^{3/2}$, while $J^2<2H^2$
gives $J<16$, impossible. The same applies to the other group.
If all $\lambda=-1$, then $H^2\mid x^2-y^2$ in the $H$ group, so
$H^2<J^2$. Interchanging groups contradicts this.

## 3. Mixed exceptions

The certificate enumerates unordered multisets of rows, allowing repeated
directions. It identifies row and column switches, permutations of the
corners and permutations of the edges. The slot permutations preserve
the offset equations up to signs, which are enumerated again in §4.
It skips zero and repeated columns up to sign. The only inequalities
needed for the first pass are $B_i^4<2D$ from (1), and (3). They are
independent of column signs. To exclude a matrix the program multiplies
at most nine inequalities with repetitions until the resulting exponent
vector $v$ is nonnegative and $\prod b_i^{v_i}\ge 2^n$, where $n$ is
the number of factors and $b_i=5$ or 17 is the appropriate lower bound.

| Primes | Mixed matrices | Excluded by products | Left |
| ---: | ---: | ---: | ---: |
| 2 | 1 | 1 | 0 |
| 3 | 20 | 20 | 0 |
| 4 | 114 | 112 | 2 |

The two remaining matrices, with prime powers $P,Q,R,S$ in row order, are
$$
 M_1=\begin{pmatrix}
 -1&-1&-1&0\\-1&0&1&-1\\-1&0&1&1\\-1&1&-1&0
 \end{pmatrix},\qquad
 M_2=\begin{pmatrix}
 -1&-1&-1&0\\-1&0&1&-1\\-1&1&0&1\\0&-1&1&1
 \end{pmatrix}.
$$
Their absolute determinants are 8 and 9.

For $M_1$ the first two slots compare at $P$ and $S$ with opposite
$\lambda$. Thus $P^4S^4<2(QRS^2)(P^2QR)$ and
$(PS)^2<2(QR)^2$. The first and third slots compare at both $Q$ and
$R$ with the same $\lambda$ and the same $\gamma$, of norm $(PS)^2$.
For positive sign, $(QR)^2\mid xy$ contradicts $|xy|\le (PS)^2/2$.
For negative sign, $(QR)^2\mid x^2-y^2$ forces
$|x^2-y^2|=(QR)^2$. Together with $x^2+y^2=(PS)^2$ this gives three
squares in arithmetic progression with nonzero square difference, contrary
to Fermat's right triangle theorem.

For completeness, three such squares $u^2,v^2,w^2$ give a right triangle
with legs $w-u,w+u$, hypotenuse $2v$ and square area. Choose one of
smallest integer hypotenuse and remove the gcd, which preserves square
area. With the primitive Pythagorean parametrization, the area is
$m n(m-n)(m+n)$ with $m>n$, coprime and of opposite parity. The four
factors are pairwise coprime, hence squares. Write
$m=A^2,n=B^2,m+n=C^2,m-n=D^2$. The odd squares $C^2,D^2$ force $n$
even and $B$ even. The integers $(C+D)/2,(C-D)/2$ are legs of another
right triangle with hypotenuse $A$ and area $B^2/4$, strictly smaller
in hypotenuse than $m^2+n^2$. This proves the claimed contradiction.

## 4. Eight comparisons for the second matrix

For $M_2$ there are eight comparisons, one per edge row and three per
corner row. Let $A$ have rows $A_l=4e_i-|\delta|$, where $e_i$ is the
$i$th unit vector and $l$ runs over the comparisons. Each row sums to
zero. Choose one comparison per prime in all nine ways. Each resulting
four-row matrix has a positive integral left null vector. The certificate
takes signed minors of its first three columns and checks positivity
and cancellation on all four columns. Extend by zeros to a vector $c$
on the eight comparisons. Equation (1) gives
$$
 \prod_l k_l^{2c_l}< 2^{\sum_l c_l h_l}. \tag{4}
$$
For each of the eight sign choices up to simultaneous negation and each
$l$, some such inequality forces $k_l<4$. The certificate verifies this
with integer powers. It enumerates the remaining integers using (4),
the parity of $L_t$ and (2). There are 512 choices of signs, sizes and
roots.

**Reduction at 7.** All $B_i$ are 7-adic units. The reductions of
$\beta_i$ lie in the cyclic norm-one group of order 8 over
$\mathbf F_7[\mathrm i]$, generated by $2+2\mathrm i$. Put $b_i=B_i/B_1$
so $b_1=1$. Then
$$
 b_i^3=(\beta_i/\beta_1)^4\pmod7,
$$
since $\bar\alpha=\alpha^7$ modulo 7 gives
$\beta^4=\alpha^{-24}=N(\alpha)^3$. Enumerate the $8^4$ phases and
the $6^3$ norm ratios, indexing the latter by this character and the
eight values $b^{A_l}$. Impose the two signed addition equations and
$$
 f_{t_l}(\beta^{\delta_l})=k_l^2 b^{A_l}\qquad(1\le l\le 8).
$$
Exactly 32 choices survive, with 256 total residue tuples including
the choices. Every tuple has $k_l=1$, all $b_i=1$ and all $\beta_i$
fourth roots of unity. Replacing these roots by their exact Gaussian
values gives a characteristic-zero solution of the same ten equations.
Indeed all $W_j=\pm1$ and all eight $f_{t_l}$ equal 1, each checked
on the exact roots.

**Uniqueness of the lift.** There are seven local coordinates. Write
the first-order variations as $\Delta\beta_i=\mathrm i\beta_i u_i$
and $\Delta b_i=b_i v_i$, with $v_1=0$. For a norm-one phase the first
formula describes every tangent vector since 7 is odd. The derivative
of the comparison residual is
$$
 f'_{t_l}(\beta^{\delta_l})\,\delta_l\cdot u
   - f_{t_l}(\beta^{\delta_l}) A_l\cdot v ,
$$
where $f'_t$ in table order is $Y/2,-X,-Y/2,X$. For an addition row
$\mu=(1,1,-1,0)$ or $(1,-1,0,-1)$ the derivative is
$2\sum_j\mu_j\epsilon_j\operatorname{Re}(W_j)\sum_i r_{ij}u_i$.
The $10\times7$ matrix has rank seven modulo 7 for **every** residue
tuple by exact row reduction. If another lift agreed through $7^s$
for $s\ge1$, divide its difference from the exact lift by $7^s$ and
reduce modulo 7. It would give a kernel vector, hence agreement through
$7^{s+1}$. Induction proves equality. Thus the original phases would
also have zero imaginary parts, impossible.

To reproduce the finite proof, run `python3 research/global-gaussian/midpoint.py`
from the repository root. It uses no numerical optimization and no
search cutoff on the center.

[comparison]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-p2qrs.md
[valuation]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/valuation-rank.md
