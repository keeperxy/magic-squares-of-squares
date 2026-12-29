# Four outer characters at a fixed vertex

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**
This addresses [issue 2](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2)
at every height. The general existence question remains open.

**Claim.** Suppose a primitive magic square of nine distinct positive
integer squares has center root $e$ equal to a product of four distinct
primes, one of them 1217. Suppose all four primes are full and their
Gaussian sign rows have the same sign product. **At least one axis has
square product of its two outer gcds.**

The proof tests the four gcds separately. Its finite part enumerates
divisors of one explicit integer and residue classes at six primes.
The three other center primes are unrestricted in size. No elliptic
rank calculation, prior list of small blocks or lower bound on
Gaussian rank is needed.

## 1. Normalization and support

Write the squared entries in coefficient order as $e^2(1+ma+nb)$,
$m,n=-1,0,1$. Use $D=(a,b,c,d)=(a,b,a+b,a-b)$. Write $g_1,g_2,g_3,g_4$
for the positive gcds of the three integer roots on the four outer
lines, ordered by midpoint offset $a,-a,b,-b$. Assume for a
contradiction that $g_1g_2$ and $g_3g_4$ are both nonsquares.

All roots are odd by the opposite-pair equations and primitivity.
Every prime dividing $e$ splits in the Gaussian integers since the
two opposite nonzero residues at a full prime are squares. In
particular $e\equiv1\pmod4$. Choose all signed integer roots to be
$1\bmod4$. For each offset let $x_j,y_j$ be the signed roots at
$D_j,-D_j$ divided by $e$. Put
$$
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2,\qquad
 W_j=Z_j^2=x_jy_j+\mathrm iD_j .
$$
Here $Z_j$ has norm one and $Z_j\equiv1\pmod4$ at 2, since
$x_j^2+y_j^2=2$ gives $x_j\equiv y_j\pmod8$.

For each prime $p\mid e$ choose $\pi_p$ over $p$ with odd real
part. Then $eZ_j$ is a Gaussian integer of norm $e^2$.
The two primes above $p$ cannot both divide it, by fullness.
Thus the orders of $Z_j$ at $\pi_p$ are signs $s_{pj}$, and
$$
 Z_j=\prod_{p\mid e}(\pi_p/\bar\pi_p)^{s_{pj}} .
$$
Both sides are $1\bmod4$ at 2, fixing the unit. Swapping the two
axes if needed negates $d$ and switches the common sign product
to $+1$. Conjugate individual $\pi_p$ to make $s_{pa}=1$.
Each row is now among the four orthogonal possibilities
$$
 ++++ ,\qquad ++-- ,\qquad +-+- ,\qquad +--+ .
$$
For each such $s$, the vertex $U_s=\prod_j Z_j^{s_j}$ is therefore
the product of $(\pi_p/\bar\pi_p)^4$ over primes in that row.

The outer gcds are odd, pairwise coprime and coprime to $e$.
Indeed reduction modulo an odd common prime would make the
affine form of the squared entries vanish on two lines, or on an
outer line and at the center, violating primitivity. At a prime
dividing an outer gcd one of $a,b$ is zero and the other is
$\pm1$. Thus three $W_j$ are $\pm\mathrm i$ and one is $\pm1$
in the residue algebra. In particular $\Re U_s^2=0$ there
for **every** row. An empty row would give $U_s=1$, impossible.
Hence there is exactly one prime per row. Every outer gcd prime
divides every $\Re(\pi_p^{16})$, since
$U_s^2=\pi_p^{16}/p^8$ for the singleton $p$ in row $s$.

Reverse both axes if necessary to conjugate all phases and take
$\pi_{1217}=31+16\mathrm i$ up to sign. This only permutes the
gcds within each pair. The certificate checks
$$
 K=\Re(31+16\mathrm i)^{16}
 =257\cdot1151\cdot1206017\cdot3081673031039 .
$$
Use just the **squarefree parts** of the four gcds. Assign each
prime of $K$ to its line if it occurs to odd order, and leave
it unused otherwise. Requiring at least one assigned prime in
each pair of lines leaves $5^4-2\cdot3^4+1=464$ possibilities.

## 2. Four simultaneous character tests

All six test primes $q$ below are $1\bmod4$ and prime to $K$.
For each, the certificate finds $\pi$ of norm $q$ and verifies
$\gcd(K,\Re(\pi^{16}))=1$. The value is independent of the unit
and conjugation. Thus $q\nmid e$ by §1.

Use a square root $i$ of $-1$ modulo $q$ and the split component
sending $\mathrm i$ to $i$. With $z_j$ the image of $Z_j$, the
quadratic character $\chi$ satisfies
$$
             \chi(z_j)=\chi(e)=h .
$$
Indeed, the ratio of the two components of $\pi_p$ has the same
character as their product $p$, and inversion preserves it. Run
through $z\ne0$ in the field. Its two circle coordinates and the
normalized roots are
$$
 r=(z+z^{-1})/2,\quad t=(z-z^{-1})/(2i),\quad
 x=r+t,\quad y=r-t,\quad D=2rt .
$$
Group these choices by $(h,D)$. Combine four choices with common
$h$, satisfying the two offset equations and
$$
 \prod_j z_j^{s_j}=((31+16i)/(31-16i))^4
$$
for the row being tested.

On a line with normalized roots $u,v,w$ in progression order
and integer root gcd $g$, take the first nonzero value among
$2v+u+w$ and $2v-u-w$. Its character multiplied by $h$ must be
$\chi(g)$. Indeed, on the **integer** roots both expressions are
four times a signed gcd times an integer square by the
[progression lemma](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression).
For a direct check, put $V=ev$, $S=e(u+w)/2$, $T=e(u-w)/2$.
Then $V^2=S^2+T^2$ and $\gcd(V,S)=g$, since any common divisor
also divides $T$ and is odd. The integers $(V\pm S)/2$ have gcd
$g$ and product $(T/2)^2$. After division by $g$ each is a square
up to sign, and $-1$ is a square at our test primes. At least
one is a unit modulo $q$, since $q\nmid g$.

In the stated midpoint order the normalized endpoint pairs are
$(x_c,x_d),(y_c,y_d),(x_c,y_d),(y_c,x_d)$. Retain a gcd assignment
only if **one tuple** realizes all four required characters.

## 3. Certificate

From the repository root run

~~~sh
python3 -B research/hadamard/outer_characters.py
~~~

The [Python certificate](outer_characters.py) uses the elementary
Gaussian operations and prime checks in [common_parts.py](common_parts.py).
It checks the number of remaining assignments after each intersection.

| $q$ | $++++$ | $++--$ | $+-+-$ | $+--+$ |
|---:|---:|---:|---:|---:|
| 13 | 74 | 148 | 148 | 74 |
| 17 | 16 | 32 | 32 | 16 |
| 37 | 6 | 12 | 12 | 6 |
| 149 | 3 | 9 | 9 | 3 |
| 181 | 1 | 3 | 3 | 1 |
| 5 | 0 | 0 | 0 | 0 |

This contradicts the two nonsquare products. The argument leaves
open the possibilities with a square product on one axis.
