# The unit relations and the center modulo three

**Proposed proof, 2026-12-27.** AI-generated mathematics, unrefereed.
The first result holds for any number of full directions and arbitrary
prime multiplicities. It uses no height bound.

## 1. Statement

Let the center of a primitive magic square of nine distinct positive
integer squares be $E=e^2$. Suppose every center prime has a full
Gaussian row. Then
$$
                         e\equiv1\pmod3 .
$$
Together with [the dyadic calculation](../four-prime-endpoints/quartic.md#5-the-center-and-the-gaussian-imaginary-coordinates)
this gives $e\equiv1\pmod{24}$.

Use the [integral offset and root convention](../four-prime-endpoints/quartic.md#2-notation-and-general-statement).
Thus $D=(a,b,a+b,a-b)$, the signed roots of $E\pm D_j$ are
$1\bmod4$, their product is $R_j$, and
$$
 W_j=(R_j+\mathrm iD_j)/E=\rho(\alpha_j)^2,\qquad
 \rho(z)=z/\bar z,\qquad \mathrm N(\alpha_j)=e.
$$
Every $p^k\parallel e$ is split and has four orders $2k s_{pj}$
on the $W_j$ at one prime $\pi_p$ over $p$, with each $s_{pj}=\pm1$.
All $D_j,R_j$ are units at $p$.

Take any relation $\lambda\cdot D=0$ on three slots with coefficients
$\pm1$, and choose arbitrary signs $s_j$ on its support. Define
$$
 c_j=\lambda_j s_j,\qquad
 F=\sum_j c_j R_j,\qquad N=\prod_{s_p=\pm s\text{ on the triple}}p^{k_p},
 \qquad m=F/N^4.
$$
The following restrictions hold.

* For two plus signs and one minus among the $c_j$, the integer $m$
  has all its prime factors $\pm1\bmod24$.
* For three plus signs, $3\parallel m$ and every prime factor of
  $m/3$ is $\pm1\bmod12$.
* In both cases $m/(\sum_j c_j)$ is an integer congruent to
  $1\bmod240$. Simultaneous negation handles the other signs.

## 2. Cube roots at the remaining primes

The two expressions
$$
            F=E\sum_j c_j W_j^{s_j}=E\sum_j c_j W_j^{-s_j}
$$
follow from the offset relation. At a prime of $N$, orient $\pi_p$
so that each $W_j^{s_j}$ has order $2k$. The first expression gives
$p^{4k}\mid F$. At every other center prime, changing one sign, up to
overall negation, gives the aligned form. The change is twice a signed
$R_j$, a unit at this prime. Consequently $m$ is integral and has no
prime factors of $e/N$. It is odd since $F$ is odd.

Let $q\ne3$ divide $m$. If $q\nmid e$, take $z_j=c_jW_j^{s_j}$
in the norm-one group modulo $q$, of order $q-(-1/q)$ where the
symbol is Legendre. In the split case use one component of the split
algebra. We have
$$
                      \sum z_j=\sum z_j^{-1}=0 .
$$
If $q\mid N$, work at the oriented Gaussian prime over $q$ and divide
all three $c_jW_j^{s_j}$ by one of them before reducing to $z_j$.
The sum vanishes since $v_q(F)>4k$ and the reciprocal sum vanishes
by the second expression for $F$. Here the group is
$\mathbb F_q^\times$, again of order $q-(-1/q)$.

The first two elementary symmetric functions vanish. Thus the $z_j$
are the three distinct roots of $X^3-z_1z_2z_3$, so each pair ratio
is a primitive cube root of unity. This requires $q\equiv\pm1\bmod12$.

In the case of mixed signs take a pair with opposite $c_j$. Its ratio
is minus a fourth power in the indicated group. Indeed the quotient
of any two oriented phases has all orders divisible by four and is
a fourth power of a product of the $\rho(\pi_p)$, by the
[full-row factorization](../global-gaussian/one-full.md#1-normalization).
At $q\mid N$ this underlying product is a local unit. A cube root of
unity is itself a fourth power, hence $-1$ is a fourth power too.
The group order must be divisible by 8 and 3, giving
$q\equiv\pm1\bmod24$.

## 3. Recovering the residue of the center

Modulo 3 the norm-one group has order four. Each phase reduces to
$(e/3)$ in Legendre notation, since
$\rho(\alpha_j)^2=\alpha_j^{-4}$ by Frobenius.
Consequently if $\sum c_j=1$, then $m\equiv(e/3)\bmod3$.
In particular $3\nmid m$. The prime support just proved puts $m$
in $\{1,-1\}\bmod24$, including its sign. But $m\equiv1\bmod4$
by the convention for the signed roots. This proves $e\equiv1\bmod3$.

All $D_j$ vanish modulo 3 and $R_j\equiv E\bmod9$ by squaring.
For $\sum c_j=3$ this gives $m\equiv3\bmod9$, as asserted.
At 5, which cannot divide an ordinary center by the
[local square test](../four-prime-endpoints/quartic.md#6-several-primes-per-direction),
we have $R_j\equiv1\bmod5$. Indeed the nonzero fourth power
$R_j+\mathrm iD_j=\alpha_j^4$ is 1 in both split components.
Finally $R_j\equiv E\bmod128$ and $E\equiv1\bmod16$ by the
dyadic calculation cited in §1. Since $N^4\equiv1\bmod16$
and $N^4\equiv1\bmod5$, division by $\sum c_j$ gives the stated
congruence modulo $16\cdot3\cdot5$.

## 4. The corresponding axial congruences

For the relations with coefficient magnitudes $2,1,1$, use the same
definitions. The same divisibility $N^4\mid F$ holds. If
$C=\sum c_j$ is nonzero, its magnitude is two or four and
$$
                     m/C\equiv1\pmod{240}
$$
with $m/C$ integral. This follows from the same congruences for the $R_j$.
If $C=0$ then $128\cdot9\cdot25\mid m$, since all $D_j$ also vanish
modulo 5 and the real parts are equal modulo 25. Here one can improve
128 to 256 by [the axial factorization](../four-prime-endpoints/quartic.md#3-the-sign-calculation)
and $16\mid a,b$.

The support conditions are necessary. They do not give an upper bound
on a nonconstant quotient.
