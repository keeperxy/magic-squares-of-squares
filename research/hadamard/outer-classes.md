# Four outer gcd classes at one fixed Hadamard block

**2026-12-29. Proposed computer-assisted exclusion, AI-generated and unrefereed.** Consider a
primitive grid of nine distinct positive squares with all center
primes full and four occupied directions of one parity. Suppose
**neither** pair of opposite outer lines has a square product of
its root gcds. Then no block with the Gaussian parameter in any
of the nineteen rows of [the block table](common_parts.py) can
occur. This includes the prime block $1217$ at every height.
The other blocks can have arbitrarily many prime factors with
arbitrary exponents.

The [six-prime test](outer-characters.md) treats the original
squarefree case at 1217 separately. Here we also check the case
where a test prime divides the center.

The statement about the nineteen *specified parameters* uses no
elliptic rank calculation. To infer that every block is at least
10000 requires the earlier [reduction to the table](README.md#1-orientation),
including its restrictions on Gaussian orientations. This
exclusion says nothing about a square product on either axis.

## 1. Signed classes on the four outer progressions

Use [the Hadamard orientation](README.md#1-orientation), with
directions in slot order $(a,b,c,d)=(a,b,a+b,a-b)$. Write $x_j,y_j$
for the normalized signed roots of $1+j,1-j$, each $1\bmod 4$
at two. The center root $e$ is a product of split primes, hence
$e\equiv1\pmod4$. The corresponding integer roots are $e x_j,e y_j$. As in the
[singleton proof](outer-characters.md#1-normalization-and-support),
fullness gives orders of magnitude $k$ at primes above $p$ when
$p^k$ exactly divides $e$. The two exponents of $eZ_j$ are then
$0,2k$ in some order. Orthogonality isolates one block.
For $Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2$, the fixed row
$s$ and its Gaussian parameter $\alpha$ of norm $B$ give
$$
 U_s=\prod_j Z_j^{s_j}=\alpha^8/B^4,\qquad
 K=\Re(\alpha^{16}).
$$
A simultaneous conjugation of the parameters negates both offsets
and permutes the four outer lines. Thus either conjugate of the
tested parameter is covered by the same calculation.

Let $u,v,w$ be signed integer roots along one such line, with
$v$ at the midpoint. Set $G=\gcd(u,v,w)>0$ and
$G^*=(-1)^{(G-1)/2}G$. We claim
$$
          (2v+u+w)/4,\quad (2v-u-w)/4\ \in\ \{G^*m^2:m\in\mathbf Z\}.
$$
Indeed $z=(u+w)/2$, $t=(u-w)/2$ satisfy $v^2=z^2+t^2$ and
$\gcd(v,z)=G$, since every common divisor divides $t$ as well.
The integers $(v\pm z)/2$ have gcd $G$ and product $(t/2)^2$.
Their signs agree, by distinctness of the endpoint squares.
To fix this sign, write $v=1+4h$, $u=1+4j$, $w=1+4k$. Then
$2h+4h^2=j+k+2(j^2+k^2)$, so $j+k$ is even and
$j+k\equiv 2h\pmod4$. Thus $(v+z)/2\equiv1\pmod4$,
which selects $G^*$. At an odd prime not dividing $G$, at least
one of the two integers is nonzero modulo the prime and determines
the character of $G^*$.

Every prime $q$ of an outer gcd is away from $e$. Otherwise the
three squares vanishing on that line force both integral offsets
and hence the entire grid to vanish modulo $q$. As $q$ is odd,
one of $a,b$ is $\pm1$ and the other zero modulo $q$. This
determines a unique line, so the four gcds are pairwise coprime.
Now $Z_j^2=x_jy_j+\mathrm i j$ is $\pm1$ at the zero slot
and $\pm\mathrm i$ at the three others. Hence $\Re U_s^2=0$
modulo $q$, giving $q\mid K$.

It suffices to assign each distinct prime $q\mid K$ to one of
the four lines where it occurs to odd order, or to no line.
Each assignment contributes $q^*=(-1)^{(q-1)/2}q$ to the signed
square class of its line. Keep only assignments using at least
one line in **each** opposite pair. No equality between the
product of the gcds and $|K|$ is required.

For the lines in this order the pairs of endpoints are in slots
$(+c,+d),(-c,-d),(+c,-d),(-c,+d)$.

## 2. Two local calculations at a prime $p\nmid 2BK$

Write $\chi$ for the quadratic character modulo $p$. Record the
characters on the four lines in midpoint order $+a,-a,+b,-b$.
For any nonzero rescaling of the integer roots, the same character
of the scale factor multiplies all four entries.

**When $p\nmid e$**, enumerate $Z=r+\mathrm i t$ of norm one
modulo $p$, including in the split algebra. Its offset is $2rt$,
with roots $r+t,r-t$. The four slots must have the same value
$$
                    Z^{(p-\chi(-1))/2}=\chi(e).
$$
Indeed $Z_j=\gamma_j/\bar\gamma_j$ for a Gaussian parameter
of norm $e$ by fullness. In the split case the character of
the ratio of the two components is the character of their
product. In the inert case $\gamma_j^p=\bar\gamma_j$, giving
the formula by raising to the indicated power. Within each
character, enumerate the four slots satisfying the offset
relations and $\prod Z_j^{s_j}=U_s$. Evaluate the four line
characters from §1, multiplying by $\chi(e)$ since the enumerated
roots are normalized.

**When $p\mid e$**, $p$ is split. Fix $i^2=-1$ modulo $p$ and
work at the corresponding Gaussian place. Let $m$ be its full
row, with either overall orientation, taking $m_j=+1$ for a
zero of $Z_j$ and $-1$ for a pole. Since $p\nmid B$, the
direction is different from $s$ and $m\cdot s=0$. All integer
noncentral roots are units. Divide them by the root $e x_a$
and call the resulting residues $X_j,Y_j$. For $b_0$ the ratio
of the two integral offsets in slots $b,a$, enumerate
$$
 X_a=1,\qquad (X_b^2,X_c^2,X_d^2)=(b_0,1+b_0,1-b_0)
$$
with all roots nonzero. The vanishing numerator of $eZ_j^{m_j}$
gives $Y_j=-i m_jX_j$. The surviving numerator $eZ_j^{-m_j}$,
after the same rescaling, equals $(1-i m_j)X_j$ modulo $p$.
Thus test the identity
$$
              U_s=\prod_j\big((1-i m_j)X_j\big)^{-m_j s_j}
                     \pmod p.
$$
This is obtained before reduction by cancellation of all
scale factors since $m\cdot s=0$. Record both overall character
signs for the four lines, allowing either character of $e x_a$.

For each row and prime, take the **union** of the two local
lists. The same assignment from §1 must pass at every prime.

## 3. Certificate

From the repository root run

~~~sh
python3 -B research/hadamard/outer_classes.py
~~~

The [certificate](outer_classes.py) verifies the norm and
factorization data, checks primality, and uses the per-block
auxiliary lists in `AUX`. For $1217$ it starts with
$5^4-2\cdot3^4+1=464$ assignments per row. The subsequent
counts in the row order of [§1 of the Hadamard notes](README.md#1-orientation)
are

| Prime | ++++ | ++-- | +-+- | +--+ |
|---:|---:|---:|---:|---:|
| 3 | 336 | 336 | 336 | 336 |
| 5 | 136 | 136 | 136 | 136 |
| 11 | 112 | 112 | 112 | 112 |
| 13 | 24 | 48 | 48 | 24 |
| 17 | 4 | 8 | 8 | 4 |
| 37 | 2 | 4 | 4 | 2 |
| 149 | 1 | 3 | 3 | 1 |
| 181 | 0 | 0 | 0 | 0 |

All nineteen parameters have zero survivors in all four rows.
The auxiliary primes bound only the finite certificate. There is
no height cutoff on the grid.
