# Four more Hadamard blocks excluded by Gaussian descent

**Proposed computer-assisted proof, 2026-12-29. AI-generated, unrefereed.**

In a primitive proper grid with all center primes full and
exactly four occupied directions of the same parity, **none of 2113, 2593, 3089, 4993 can
be a block norm**. This uses the [residual slope calculation](residual-slopes.md)
and extends the [1217 descent](block-1217.md). No limit on the other
blocks or square condition on an axis is imposed.

## 1. The seven curves

Use the [Hadamard convention](README.md#1-orientation). For the
block of norm $p$ under test, take its row $s=(1,s_b,s_c,s_d)$,
Gaussian factor $\alpha$ and vertex $U=\prod_j Z_j^{s_j}=\alpha^8/n$,
where $n=p^4$. Choose the positive coordinates of $\alpha$ with
odd real part. Simultaneous conjugation changes all offsets by a
common sign and preserves their ratio $t=b/a$. Define
$$
 V=Z_a Z_b^{-s_b}Z_c^{s_c}Z_d^{-s_d},\qquad
 W=Z_a Z_b^{-s_b}Z_c^{-s_c}Z_d^{s_d}.
$$
Both are fourth powers on the rational circle. At the place over
$p$ selected by $\alpha$, use the [surviving phases](block-1217.md#1-restricting-the-slope)
to obtain
$$
 V^2\equiv t(1-t)/(1+t),\qquad W^2\equiv t(1+t)/(1-t).
$$
For each choice of coordinate type $d$ and sign $\sigma$, take
$u=A/n$ and $v$ as follows. In each case $B$ denotes the coordinate
of $\alpha^8$ complementary to $A$, without the sign change.

| $d$ | $A$ | $v$ |
|---|---|---|
| 1 | $\sigma\Im(\alpha^8)$ | $\sigma s_c\Im V$ |
| 2 | $\sigma\Re(\alpha^8)$ | $-\sigma s_d\Re W$ |

The [two mixed determinants](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions)
give $w^2=(1-2uv)^2+4(u-v)^2$ for rational $w$. In the second
pairing, for example, the determinant arguments
$x=s_d\Re(UW)$ and $y=-s_d\Re(U/W)$ satisfy $x-y=-2uv$ and
$xy=1-u^2-v^2$. Both $(1-u)/d$ and $(1-v)/d$ are nonzero squares
by the circle-square identities in the
[signed-coordinate proof](../four-prime-endpoints/signed.md#2-why-all-four-curves-are-required).

Write
$$
 D=n^2+A^2,\quad K=\Re(\alpha^{16}),\quad h=2d(2D-3An),\quad c=2d|K|,
 \quad M=h^2+c^2.
$$
With $z^2=(1-v)/d$ the corresponding curve and point are
$$
 E:\ Y^2=X((X-h)^2+c^2),\qquad R=(4dD(1-v),4d^2Dnzw).
$$
The marked points $P_1,P_2,P_3$ have abscissas
$$
 4dD(n-A)/n,\qquad 2dDn/(n+A),\qquad 2d(n-A)(3n-2A+2B).
$$
The [certificate](signed_blocks.py) verifies their rational
ordinates and good reduction at $p$. Here $\bar P_1=O$ and
$2\bar P_2=2\bar P_3=O$. In particular $R$ and $P_1$ have abscissas
of the same square class $D$.

## 2. Obtaining a half

Apply the [Gaussian descent](block-1217.md#3-gaussian-square-classes)
with $\rho=h+\mathrm i c$. It gives a homomorphism
$\delta(P)=X(P)-\rho$ modulo Gaussian squares with kernel
$2E(\mathbb Q)$. The norm class is the abscissa class, with $M$
at $T=(0,0)$ and 1 at $O$.

In these examples $|K|$ is odd and squarefree, and $\gcd(c,M)$ is
a power of two. Use the same candidate generators as for 1217,
initially including all odd prime factors of $M$. They are the unit
$\mathrm i$, $1+\mathrm i$, each distinct Gaussian prime of odd
norm in $\rho$, and the rational primes of $K$. Write $g$ for a
subset product and $m=\mathrm N g$. Here are the local tests,
including two extensions of the tests used at 1217.

* If $q^e\parallel M$ is odd, evaluate $g$ at $\mathrm i=h/c$
  modulo $q$, where $\rho$ becomes $2h$. Let $\epsilon=\chi_q(-2h)$.
  Require the character of this evaluation to be 1 for
  $\epsilon=1$. For $\epsilon=-1$ and odd $e$ require it to be
  $-1$ if $q\mid m$ and $+1$ otherwise. For $\epsilon=-1$ and
  even $e$ simply require $q\nmid m$.

  Indeed, for an abscissa $X$ of order at most zero the evaluated
  class is a square and $q\nmid m$, as in the 1217 argument.
  For positive order the evaluated character is $\epsilon$.
  If $\epsilon=-1$, order strictly between zero and $e$ would give
  $Y^2/X^2\equiv-2h\bmod q$, impossible. At order at least $e$
  the other component of $X-\rho$ has order of the same parity
  as $e$. This follows immediately at order greater than $e$,
  and from the cubic at equality. At $T$ use $-\rho$ directly.
* For every $q\mid K$, require $\chi_q(m)=1$ when $q\nmid m$ and
  $\chi_q(m/q^2)=\chi_q(h)$ otherwise. For inert $q$ this is the
  test in the 1217 proof. For split $q$, if $X\equiv h\bmod q$,
  then the two orders of $X-\rho$ above $q$ are positive with
  minimum one, since $q\parallel c$. Their sum is even since
  $X$ is a unit. Thus both orders are odd, and the norm class is
  $X$, giving the second test. Otherwise the norm is a square
  modulo $q$ at integral $X$, and its leading unit is a square
  at a pole.

The tests are multiplicative on the subset products. The script
intersects their kernels by binary linear algebra. A class has
square norm exactly when its generators omit $1+\mathrm i$ and
all the primes of odd norm dividing $\rho$.

The class of $R-P_1$ has square norm. In six cases only the trivial
candidate has square norm. The positive real-coordinate case at
3089 requires two additional characters, checked below. Thus in
all seven cases
$$
                   R=P_1+2Q,\qquad Q\in E(\mathbb Q).                \tag{1}
$$

### Two auxiliary primes for 3089

Here $(p,d,\sigma)=(3089,2,+1)$. First rule out $q=17,37$
as center primes. In the [outer character test](outer-classes.md)
enumerate the center branch with each row of the fixed block and
its prescribed $U$. At 17 the list is empty. At 37 every resulting
character quadruple has product $-1$, whereas the
[residual assignments](residual-slopes.md) have signed product
$K$ and $\chi_{37}(K)=1$.

At each of these split primes take $\mathrm i=4,6$ respectively.
In this component the four $Z_j$ reduce to units $z_j$ of a common
quadratic character, since every phase uses every block with
exponent $\pm1$. The four values $z_j^2-z_j^{-2}$ are the offsets
up to a common nonzero factor. Enumerate quadruples satisfying the
two linear offset equations, this common character condition and
the specified product $U=(55+8\mathrm i)^8/n$. Allow all four rows.
Computing $v=-s_d\Re W$ gives only 0 at 17 and $19,23$ at 37.
The abscissas $8D(1-v)$ are respectively 9 and $21,1$.

The characters of the two differences of the abscissa from
$h\pm\mathrm i c$ are both positive at 17 and both negative at
37, matching $P_1$. All differences are units. Thus the Gaussian
class of $R-P_1$ has both characters positive at each prime.
Of the four candidates of square norm only the identity passes.

## 3. Testing the reductions

For each candidate $g$ for $\delta(Q)$ take its characters in
both split components at $p$. On the reduced curve with nonzero
roots $r,s=h\pm\mathrm i c$, these characters are
$\chi_p(x-r),\chi_p(x-s)$ at abscissa $x$. At $x=r$ substitute
$r(r-s)$ for the first difference, and analogously at $s$.
This follows from the curve equation as in the
[1217 calculation](block-1217.md#4-the-incompatible-points-of-order-two).
Enumerate all reduced points with one of these character pairs.
By (1) their doubles include $\bar R$. Only the abscissas matter,
so both choices of an ordinate are covered by
$$
             X(2P)=\frac{(X(P)^2-M)^2}{4Y(P)^2}.
$$
Doubling at zero ordinate gives infinity. The target $\bar R$
is affine since $V,W$ are integral at $p$.

**Iteration at $(2113,2,-1)$.** Of the 32 candidate classes,
16 have square norm modulo $p$. These 16 are accounted for by
the subgroup $H_0=\langle P_1,P_2,P_3,T\rangle$. Indeed the
rational norm classes $D,2D,2(3n-2A+2B),M$ are independent
and all squares modulo $p$, as the certificate checks. If
$\bar R=2^k\bar Q$ with $k\ge1$ and the norm character of $Q$
is positive, write $Q=J+2Q'$ with $J\in H_0$. Since $2\bar J=O$,
we get $\bar R=2^{k+1}\bar Q'$. The certificate verifies that
eleven successive doublings kill every point of the reduced curve.
Consequently we must reach a negative norm character before then.
For this curve retain only powers of two of points with such a
character and an allowed pair.

Finally compare the resulting abscissas to $4dD(1-v)$ at the
[remaining slopes](residual-slopes.md), allowing either square
root of the prescribed value of $V^2$ or $W^2$ from §1. The
individual results follow.

| $p$ | $d$ | $\sigma$ | Gaussian candidates | Surviving slopes |
|---:|---:|---:|---:|---|
| 2113 | 2 | $-1$ | 32 | 86, 1941 |
| 2113 | 2 | $+1$ | 32 | 65, 2048 |
| 2593 | 1 | $+1$ | 32 | none |
| 3089 | 1 | $-1$ | 64 | 197, 392, 1505, 2307 |
| 3089 | 2 | $+1$ | 128 | 139, 200, 583, 1367, 1722, 2506, 2889, 2950 |
| 4993 | 1 | $-1$ | 32 | 8, 554, 624, 712, 4281, 4369, 4439, 4985 |
| 4993 | 2 | $-1$ | 64 | 1630, 3054 |

Each block needs one slope passing every indicated curve. The
intersection is empty in every case.

## Reproduction

Run from the repository root with Python 3.10 or later.

~~~sh
python3 research/hadamard/signed_blocks.py
~~~

The script verifies the input slope calculations and uses only the
standard library. It checks primality by witnesses of order $q-1$,
recursing on the listed large factors where needed. No estimate
of the rank, generator heights or index is used.
