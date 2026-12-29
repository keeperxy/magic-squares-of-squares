# Two blocks determine both axial twists

**2026-12-29. Proposed AI-generated proof, unrefereed.** Use the
[Hadamard orientation](README.md#1-orientation) of a primitive proper
grid. All center primes are full and the four directions of one parity
are occupied, with any number of primes and arbitrary exponents in
each block. In order the rows are
$$
 ++++,\qquad ++--,\qquad +-+-,\qquad +--+ .
$$
Write $N_i=\mathrm N\alpha_i$, $\beta_i=\alpha_i/\bar\alpha_i$,
$U_i=\beta_i^4$, $K_i=\Re(\alpha_i^{16})$ and $e=\prod_i N_i$.
The slots $a,b,c=a+b,d=a-b$ are normalized by $e^2$, with
$W_j=Z_j^2=R_j+\mathrm i j$ as in the
[common divisor theorem](common-parts.md).

Let $G_\pm,H_\pm$ be the positive root gcds on the outer lines
with midpoints $1\pm a,1\pm b$ respectively. Define
$$
 L_b=G_+G_-,\quad L_a=H_+H_-,\quad L=L_a L_b,\qquad
 D_j=\prod_{v_q(L_j)\ \mathrm{odd}}q \quad(j=a,b).
$$
For odd positive $m$ put $m^*=(-1)^{(m-1)/2}m$ and write
$\chi_q$ for the quadratic character modulo $q$.

* **Any two blocks** with orientations determine $L_a,L_b$ separately,
  with multiplicities, by the gcd formulas in §1.
* The order and character tests in §§2–3 compare the blocks with
  each other and with the individual gcds. In particular
  $D_a^*,D_b^*\equiv1\bmod192$.
* **If neither axis product is a square**, then
  $D_aD_b\ge 57\,657\,599$ and $\max(D_a,D_b)\ge8831$.
  Section 4 gives a finite calculation independent of any height bound.
  The [intersection argument](twist-pairs.md) then raises the
  product bound to $59\,335\,489$.
  Section 5 excludes all nineteen candidate blocks below 10000
  under the same two nonsquare assumptions.

These restrictions work with nonsquare twists directly. They do
not select one of the two conjugate signs on a twisted cover
[at a fixed vertex](../free-support/effective.md#6-why-adjoining-a-nonsquare-axial-twist-does-not-give-the-same-sign).

## 1. Recovering the products

In the table $r,t$ mean the real and imaginary parts of
$(\alpha_i\bar\alpha_j)^4$, and $r',t'$ those of
$(\alpha_i\alpha_j)^4$ for the indicated pair.
Take the gcd of the indicated entry with **either** $K_i$ or $K_j$.
The result is the product at the head of the column.

| $ij$ | $L_b$ | $L_a$ | phase for $L_b$ | phase for $L_a$ |
|---|---|---|---|---|
| 12 | $r$ | $t$ | $W_c W_d$ | $W_c W_d$ |
| 34 | $t$ | $r$ | $W_c/W_d$ | $W_c/W_d$ |
| 13 | $r'$ | $t$ | $W_a W_c$ | $W_b W_d$ |
| 14 | $r'$ | $r$ | $W_a W_d$ | $W_b W_c$ |
| 23 | $t'$ | $t$ | $W_a/W_d$ | $W_b/W_c$ |
| 24 | $t'$ | $r$ | $W_a/W_c$ | $W_b/W_d$ |

Indeed the phase is $U_i/U_j$ for an unprimed entry and $U_i U_j$
for a primed entry. A real-part entry vanishes modulo an odd prime
power precisely when the phase is $-1$, an imaginary-part entry
when it is $+1$, provided the block norms are units. This follows
by dividing the Gaussian fourth power by its conjugate. No prime
of $N_i N_j$ divides either coordinate, by primitivity of the
Gaussian product. The $K_i$ are odd.

If $q^h\mid L_b$, then $a=c=d=\pm1$ with a common sign modulo
$q^{2h}$, $b=0$ there, and $W_a=W_c=W_d=\pm\mathrm i$ modulo
$q^h$. For $q^h\mid L_a$ we have instead
$W_b=W_c=-W_d=\pm\mathrm i$. These are exactly the signs required
in the table, and $L$ divides every $K_i$.

Conversely, let $q$ divide a displayed gcd. In the $L_b$ column the
phase condition forces $b=0$ modulo $q$, and in the $L_a$ column
it forces $a=0$. For example, $W_aW_c=-1$ gives $a=c$ and
$W_b/W_d=-1$ gives $b=-d$. The same implication holds for the
**integral** offsets if $q\mid e$. Indeed for the phase
$P=W_l W_m^\sigma$ with $P\equiv\delta=\pm1$ one has
$W_l=P W_m^{-\sigma}$ and $W_l^{-1}=P^{-1}W_m^\sigma$.
Clear $e^2$ before reducing their difference in a split component,
giving $e^2(l+\delta\sigma m)=0\bmod q$. Fullness excludes this
center case since it kills an integral corner offset.

Away from $e$, the phase condition gives $U_j^2=U_i^{\pm2}$,
so either choice of $K$ in the gcd gives $U_i^2=\pm\mathrm i$ in the
norm-one group. Dividing by the table phase gives a product on the
two complementary slots equal to $\pm\mathrm i$. One complementary
slot is the zero offset, with phase $\pm1$. The other therefore has
offset $\pm1$. Thus $q$ divides the claimed line product.
If the gcd contains $q^h$, the phase condition to order $h$ also
gives $q^h\mid K_i,K_j$, whichever was used to define the gcd.
Indeed $U_j^2$ agrees with $U_i^{\pm2}$ modulo $q^h$, inversion
preserves the real part, and both norms are units.
By [the order comparison](common-parts.md#3-where-the-common-factors-occur)
at most one of $K_i,K_j$ has order greater than $v_q(L)$.
This proves exactness.

## 2. Orders, signs and reciprocity

For $q\mid L$, let $n_q=q-\chi_q(-1)$. In the norm-one group of
order $n_q$,
$$
 \beta_i^8=\mathrm i\theta_i,\qquad
 \theta_i=\begin{cases}
 -s_{ib}\,aR_b & q\mid L_b,\\
 bR_a & q\mid L_a.
 \end{cases}                                                     \tag{1}
$$
This follows by multiplying the four $W_j^{s_{ij}}$.
In particular $\beta_i$ has order exactly 32. If $\alpha_i$ is,
up to a unit, a $2^h$-th power in the Gaussian integers, then
$2^{5+h}\mid n_q$ for **every** $q\mid L$, since the phase of
the unit is $\pm1$ and removing it preserves order 32.
For example a block of square prime-power norm rules out every
$q$ with $v_2(n_q)=5$.

For any Gaussian parameter $\alpha$ of norm $N$ prime to $q$,
$(\alpha/\bar\alpha)^{n_q/2}=\chi_q(N)$ by Frobenius or by the
two split components. Hence
$$
 \chi_q(N_i)=(-1)^{n_q/32},\qquad
 \beta_i^{n_q/4}=(\mathrm i\theta_i)^{n_q/32}.                    \tag{2}
$$
In the [oriented quartic notation](../four-prime-endpoints/quartic.md#4-reciprocity),
$[q^*/\alpha_i]_4$ is the second expression raised to $\chi_q(-1)$,
by biquadratic reciprocity with a primary associate of $\alpha_i$.
In particular the four symbols coincide for $q\mid L_a$.
For $q\mid L_b$ those in rows 1 and 2 agree and those in rows
3 and 4 are their inverses. This keeps the orientation at every
prime of $L$, including those where three is a square.

For $q\mid G_\pm$, the [local progression rule](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression)
on the two transverse lines gives
$$
 \chi_q(H_+^*)=\chi_q(x_b),\qquad
 \chi_q(H_-^*)=\chi_q(y_b).
$$
Indeed each has one zero endpoint, $q\equiv\pm1\bmod32$ and
$\chi_q(e)=1$ by (2). Here $x_b,y_b$ are the normalized roots of
$1+b,1-b$. Both are signs modulo $q$. Thus for $q\equiv-1\bmod32$
we recover $R_b=\chi_q(L_a^*)$ in (1). For $q\equiv1\bmod32$
both transverse characters must be positive, and the flat opposite
line gives $\chi_q(G_\mp^*)=2^{(q-1)/4}\bmod q$ since its middle
root is $\pm e\sqrt2$. Exchange $a,b$ and $G,H$ for the other axis.

For a center prime $p$ in block 3 or 4,
$\chi_p(L_b^*)=1$ by the
[axial factorization and its table](../four-prime-endpoints/quartic.md#3-the-sign-calculation).
These are the two classes with opposite edge signs, where the
table contains a 1. For blocks 1 and 2 use $\chi_p(L_a^*)=1$
by exchanging the axes. Thus at every center prime at least one
of the two characters is positive. Taking the Jacobi symbol over
one matching block and using quadratic reciprocity gives
$$
 1=\left(\frac{L_j^*}{N_i}\right)
   =\prod_{q\mid D_j}\chi_q(N_i)
   =\prod_{q\mid D_j}(-1)^{n_q/32}.
$$
Each $q^*$ equals $1$ or $33\bmod64$ according to this sign,
so $D_j^*\equiv1\bmod64$. The
[modulo-three rule](common-parts.md#4-the-two-factors-and-reduction-at-three)
gives $L_j^*\equiv1\bmod3$, hence $D_j^*\equiv1\bmod192$.

## 3. Small primes

The following additional tests involve the individual signed lines.
At 3, 5 and 7 all offsets vanish. At 3 and 5 this follows directly
from the two square conditions for each slot. At 7 only $0,\pm1$
are possible, two nonzero corners would give an offset $\pm2$,
and just one would give $7\mid L$. These primes are outside $e$,
using the [ordinary center test](../four-prime-endpoints/quartic.md#6-several-primes-per-direction)
at 5.

At 3 we have $e=1$ and $W_j=1$ in the residue field, so
$x_j=y_j=Z_j=\pm1$. At 5 the $W_j$ all equal $\chi_5(e)$
since the norm-one group has order four there too.
For a flat progression with signed midpoint root $v$ the gcd
character is $\chi_q(v)$ when the endpoint roots agree and
$\chi_q(2v)$ when they are opposite, by the local rule.
At both primes the ratio $x_c/x_d$ is $Z_c/Z_d=\beta_3^2/\beta_4^2
=\chi_q(N_3 N_4)$, since $W_c=W_d$. The ratio $x_c/y_d$ differs
by the factor $W_d$. At 5 the middle roots have character
$\chi_5(e)$, as they are $\pm e$. Consequently
$$
 \begin{array}{c|cc}
     &G_\pm^*&H_\pm^*\\ \hline
 \chi_3 & Z_b & Z_a\\
 \chi_5 & \chi_5(N_1 N_2) & \chi_5(N_3 N_4)
 \end{array}
$$
where $Z_a/Z_b=\chi_3(N_3 N_4)$ at 3.

At 7, $Z_j^4=\chi_7(e)=1$. Since 2 is a square, the same flat
rule gives $\chi_7(L_b^*)=R_a$ and $\chi_7(L_a^*)=R_b$.
Hence $\chi_7(L^*)=\chi_7(N_1 N_2)=\chi_7(N_3 N_4)$ by
$U_1U_2=W_aW_b$ and $U_3 U_4=W_a/W_b$.

At 17 all four block norms have the same quadratic character.
Indeed 17 is excluded from the center by the fourth-power slope
test. The possible offsets are $0,\pm1,\pm3$, forcing $a$ or $b$
zero and ruling out $\pm1$ since $17\nmid L$. At a zero slot
$Z_j^8=1$, whereas at $\pm3$ one has $R_j=\pm3$ and
$Z_j^8=(R_j\pm3\mathrm i)^4=-1$. All $Z_j^8=\chi_{17}(e)$
agree, so every offset vanishes. Now $\chi_{17}(N_i)=U_i^2$
is the same product of four signs in every row.

## 4. A lower bound when both twists are nonsquare

For an odd prime $p\nmid e$ the sign of each nonzero value modulo $p$ below,
in the sense of quadratic character, is the indicated character
by the [axial factorization](../four-prime-endpoints/quartic.md#3-the-sign-calculation).
$$
 R_a\pm(R_c-R_d)/2:\ \chi_p(D_b^*),\qquad
 R_b\pm(R_c-R_d)/2:\ \chi_p(D_a^*).
$$
Indeed clearing $e^2$ leaves a signed axis product times a square.
The common sign makes the product $1\bmod4$, and exchanging axes
inverts $W_d$ without changing $R_d$.

Generate the norm-one group modulo $p$ with a generator $z$ and
write $Z_j=z^{k_j}$. All $k_j$ have the same parity by the block
factorization, and their sum is divisible by four because
$U_1=\beta_1^4$. Group the residues by offset $\Im Z_j^2$ and
impose $c=a+b,d=a-b$. The resulting restrictions on the two
characters are as follows.

| Prime | Restriction |
|---|---|
| 5, 17 | both positive |
| 11 | equal |
| 29, 37, 41, 73, 97, 113, 233 | at least one positive |

In the last row, if $p$ divides a twist then the other character
is positive by §2, since all the listed primes split. The calculation
uses only the weaker condition that the characters are not both negative.
The first two rows are outside $e$ and $L$. For $p\mid e$
the last row follows directly from §2. The calculation permits
both signs whenever both displayed values on an axis vanish.

Suppose $D_a,D_b>1$. The modulus 192 gives $D_a,D_b\ge191$.
To check the product bound it suffices to inspect each kernel up
to $\lfloor57\,657\,599/191\rfloor=301872$. The same range
contains both kernels if both are below 8831. Filter squarefree
integers supported on primes $\pm1\bmod32$ by the signed modulus
192 and the first row of the table. There are 206 left. Of their
coprime pairs passing the remaining rows, the only one with
product at most $57\,657\,599$ is $\{6529,8831\}$, and none has
both entries below 8831. This proves both bounds. The endpoint
is a survivor of these necessary tests only.

The following certificate uses Python 3 and the standard library.

~~~python
from itertools import product
from math import gcd, isqrt

def chi(x, p):
    return (pow(x, (p-1)//2, p) + 1) % p - 1

def pairs(p):
    n = p - chi(-1, p)
    def mul(z, w):
        x, y = z
        r, s = w
        return (x*r-y*s) % p, (x*s+y*r) % p
    for t in range(p):
        if (1+t*t) % p == 0:
            continue
        h = pow(1+t*t, -1, p)
        z = ((1-t*t)*h % p, 2*t*h % p)
        powers = [(1, 0)]
        for _ in range(1, n):
            powers.append(mul(powers[-1], z))
        if len(set(powers)) == n:
            break
    assert len(set(powers)) == n
    out = set()
    for parity in (0, 1):
        slots = {}
        for k in range(parity, n, 2):
            r, j = powers[2*k % n]
            slots.setdefault(j, set()).add((k % 4, r))
        for a, b in product(slots, repeat=2):
            offsets = a, b, (a+b) % p, (a-b) % p
            for row in product(*(slots.get(j, ()) for j in offsets)):
                if sum(k for k, r in row) % 4:
                    continue
                A, B, C, D = (r for k, r in row)
                def allowed(R):
                    signs = {chi(2*R+s*(C-D), p)*chi(2, p)
                             for s in (-1, 1)} - {0}
                    assert len(signs) <= 1
                    return signs or {-1, 1}
                out.update(product(allowed(A), allowed(B)))
    return out

S = (29, 37, 41, 73, 97, 113, 233)
for p in (5, 11, 17) + S:
    P = pairs(p)
    if p == 11:
        assert P == {(1, 1), (-1, -1)}
    elif p in S:
        assert (-1, -1) not in P
    else:
        assert P == {(1, 1)}

def star(d):
    return d if d % 4 == 1 else -d

def possible(d):
    if star(d) % 192 != 1 or chi(d, 5) != 1 or chi(d, 17) != 1:
        return False
    n = d
    for p in range(2, isqrt(d)+1):
        if n % p == 0:
            n //= p
            if n % p == 0 or p % 32 not in (1, 31):
                return False
    return n % 32 in (1, 31)

bound = 6529 * 8831
ds = [star(d) for d in range(2, bound//191+1) if possible(d)]
assert len(ds) == 206
survivors = []
for i, d in enumerate(ds):
    for f in ds[:i]:
        if gcd(d, f) > 1 or chi(d*f, 11) < 0:
            continue
        if any(chi(d, p) == chi(f, p) == -1 for p in S):
            continue
        assert abs(d) >= 8831
        if abs(d*f) <= bound:
            survivors.append((f, d))
assert survivors == [(6529, -8831)]
~~~

## 5. All nineteen small blocks with two nonsquare axes

Assume $D_a,D_b>1$. **No block can be below 10000**, subject to
the [earlier nineteen-block reduction](../four-prime-endpoints/quartic.md#1-consequences-for-four-full-directions).
This step uses the factorization data in [the local table](common_parts.py),
but does not need the conclusion $L=|K_i|$ or any restriction on
how many primes the other blocks contain.

For the known block, assign each prime of $K_i$ to $D_a$, $D_b$
or neither, since $L\mid K_i$ and the axes are coprime. Apply
the signed modulus 192 and the character tests of §4. The table
gives **all** remaining unordered pairs of signed kernels.
The final column gives a split prime in one kernel where the other
is a nonsquare, impossible by §2.

| $N_i$ | first | second | split obstruction |
|---|---:|---:|---:|
| 1249 | 7352355649 | 600141026778049 | 7352355649 |
| 2593 | −22931941198079 | −59678758417919 | 673 |
| 4993 | −146256364335359 | −866690158621439 | |
| 5809 | −36246719 | −1529919039978239 | 241537 |
| 7529 | 726805668289 | 2658101303703992449 | 193 |

For example, $193\mid2658101303703992449$ but
$\chi_{193}(726805668289)=-1$. This excludes 7529 in the two-twist
case without computing any slopes at 7529.

For 4993 write $X+\mathrm iY=(63+32\mathrm i)^8$.
The first kernel in the table has prime factors $223,62303,10526911$,
all $-1\bmod32$. At each, $X=Y\bmod q$, so
$\beta_i^8=\mathrm i$ at all three, or $-\mathrm i$ at all three
for the conjugate orientation. The characters of the second kernel
at these primes are $-1,+1,-1$, respectively. By (1) and the
inert sign test in §2, the signs of the disappearing lines are
therefore the same for 223 and 10526911 and opposite for 62303.
This holds whichever axis carries the first kernel, since the
fixed row sign in (1) is constant across the three primes.

Thus the signed squarefree parts of the lines on that axis are
$2347501153$ and $-62303$ in some order. On the other axis they
are $1$ and $-866690158621439$ since the latter absolute value
is prime. Exactly three of the four characters at 41 are negative.
But 41 is outside $e$ by the fourth-power slope test and outside
$L$ by §2 since $32\nmid 40$. At most one negative character is
possible there. To see the last assertion,
keep the actual $Z_j$ in the enumeration of §4. In each progression
with normalized roots $u,v,w$ evaluate the character of a nonzero
$2v\pm(u+w)$, multiplying by $\chi_{41}(e)=(-1)^{k_a}$ to restore
the integer scale. This is the character of the signed gcd by the
[local rule](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression).
The four characters are either all positive or have one negative.

The following continues the Python calculation of §4, run with
`research/hadamard/` as the working directory. The prime factors in
`BLOCKS` are certified in the [earlier calculation](README.md#3-recovering-the-outer-product-from-one-small-block).

~~~python
from common_parts import BLOCKS
from math import prod

hits = []
for N, x, y, primes in BLOCKS:
    for side in product(range(3), repeat=len(primes)):
        a, b = (star(prod(q for q, s in zip(primes, side) if s == j))
                for j in (1, 2))
        if not 1 < abs(a) < abs(b):
            continue
        if any(d % 192 != 1 or chi(d, 5) != 1 or chi(d, 17) != 1
               for d in (a, b)):
            continue
        if chi(a*b, 11) < 0 or any(chi(a, p) == chi(b, p) == -1 for p in S):
            continue
        bad = [q for q in primes if q % 4 == 1 and a*b % q == 0
               and chi(a if b % q == 0 else b, q) == -1]
        hits.append((N, a, b, min(bad, default=0)))
assert sorted(hits) == [
    (1249, 7352355649, 600141026778049, 7352355649),
    (2593, -22931941198079, -59678758417919, 673),
    (4993, -146256364335359, -866690158621439, 0),
    (5809, -36246719, -1529919039978239, 241537),
    (7529, 726805668289, 2658101303703992449, 193),
]

p = 41
fourth = {pow(x, 4, p) for x in range(1, p)}
assert not any((1+t) % p in fourth and (1-t) % p in fourth for t in fourth)
roots = []
x, y = 1, 0
for k in range(40):
    roots.append((k, 2*x*y % p, (x+y) % p, (x-y) % p))
    x, y = (13*x - 18*y) % p, (18*x + 13*y) % p
assert (x, y) == (1, 0) and len({r[2:] for r in roots}) == 40
def line(u, v, w):
    return chi(2*v+u+w, p) or chi(2*v-u-w, p)

counts = set()
for parity in (0, 1):
    for row in product(roots[parity::2], repeat=4):
        if sum(r[0] for r in row) % 4:
            continue
        a, b, c, d = (r[1] for r in row)
        if c != (a+b) % p or d != (a-b) % p:
            continue
        (x, X), (y, Y), (z, Z), (w, W) = (r[2:] for r in row)
        chars = line(z, x, w), line(Z, X, W), line(z, y, W), line(Z, Y, w)
        assert 0 not in chars
        counts.add(chars.count(-(-1)**parity))
assert counts == {0, 1}
~~~
