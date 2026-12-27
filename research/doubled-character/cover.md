# An additional sign from the common phase

Use the notation of [the angular argument](README.md) and
[the three pole directions](branches.md). We give additional
restrictions for the two smallest bounds in that calculation.
All choices at the other rows remain unrestricted.

Write $D'=\pm D$ with positive dyadic sign, meaning
$\Re D'\equiv1\pmod {32}$. Thus $D'=W_F W_P W_Q$ by (2).
Define
$$
 \beta=V(U+U^{-1})-l/V-m,
 \qquad Z=\beta D'.
$$
The first offset equation says precisely that $Z$ is real. Therefore
$$
                 Z^2=\beta\bar\beta,\qquad
                 (D')^2\beta=\bar\beta.                    \tag{1}
$$
In particular $Z$ is integral at both places over each prime in $F$,
since the right side of the first identity is integral there. The
variable $D'$ itself need not be integral there.

## 1. The target residues

The following are identities at the indicated primes. As before take
the place where $Y$ has a pole.

| Case | Additional conditions | Row | Identity |
|---:|---|---|---|
| 1 | either $\sigma,\tau$ | $P$ | $(D'Y)^2=1$ |
| 1 | either $\sigma,\tau$ | $Q$ | $(D'Y)^2=1$ |
| 4, 5 | either $\sigma,\tau$ | $G,Q$ | $(D'X)^2=-\sigma$ |

In the first two lines write $R=Y$, and in the last write $R=X$.
Put $t=1/Y$ and
$j=|w|$. Then $t^j R$ is a unit at the target. For $w=\pm1$,
$U$ or $U^{-1}$ has pole order two measured in $Y$.
In case 1 we have $\beta=V(U+U^{-1})-1$ and
$t^3\beta$ and $t\bar\beta$ have identical nonzero residues.
For $w=0$, in cases 4 and 5 we have $U^2=1/2,-1/2$ respectively
modulo the prime by the edge table. Thus $U+U^{-1}=lU$ modulo
the prime. The residues of $t\beta,t\bar\beta$ are $\tau lU$
and $-\tau l$. Here $l=3,-1$ is a unit since all center primes
split. This gives $(D'X)^2=-\sigma$ as required.

For $w=1$ in cases 4 and 5 put $H_1=U/V^2$ in the residue field.
This equals $2,-2$ respectively by the edge table. Thus
$t^3\beta,t\bar\beta$ have residues $\tau H_1$ and
$\tau(H_1-l)=-\tau$. Using (1) and $X^2=U/\sigma$ gives
$(D'X)^2=(H_1-l)/\sigma=-\sigma$.

**Claim.** For cases 4 and 5 with $\sigma=+1$, both residues $i,-i$
of $D'X$ must occur in each of $G,Q$. For the other lines and signs, the
[four-root argument](fourth.md) below gives stronger restrictions.

To prove this claim select one of $G,Q$ and suppose that at every
prime in that row the residue of $D'X$ is the same. Choose $s=1$
or $-1$ so $D'\widetilde X=1$
at all these primes, where $\widetilde X=i^s X$. This also covers
an empty row. We have $U=-\widetilde X^2$ with $V$ unchanged.
For the pole check use the formal case $\sigma=-1$, writing $X$
for $\widetilde X$. The square root of the rotated $X$ need only
exist locally in an extension. We can simply adjoin $\sqrt i$.
The formal computation over this extension still proves integrality
of the rational value. The valuation directions are unchanged.

## 2. Checking the principal parts

Each [record](cover.jsonl) is
 $[[I,1,\tau,w_*],\text{terms},\text{divisor primes},\text{sieve primes}]$.
An entry $[a,b,h,v]$ in the terms represents
$$
             v\big(Z^h\Re(\widetilde X^aY^b)-z_0^h\Re(i^{sa})\big),\qquad
        h=0,1,\qquad z_0=\beta(1,1)=2\sigma\tau-l\tau-m .
$$
Here $\beta(1,1)$ uses the actual signs before rotation. The sum $P_0$
is rational and $z_0$ is an odd integer in every case used.

At each ray $w$ set $m_w=2$ if $w=\pm1$. At $w=0$ set $m_w=1$
for cases 4 and 5, and $m_w=0$ for case 1. Then $t^{m_w}Z$ is
integral at the ray. In fact $t^{m_w+j}\beta$ and
$t^{m_w-j}\bar\beta$ are integral and we can use (1). For case 1
at $w=0$ this uses the vanishing of the leading coefficient of
$V(U+U^{-1})$, since $U^2=-1$ modulo the prime. The vanishing
holds modulo $t$, directly by dividing $H$ by its highest $Y$
power and using that the two leading terms give $U^2+1$ up to
a unit. Alternatively this follows from the lift in
[Section 3 of the first calculation](branches.md#3-integral-expressions).

Use the same formal ring and lift there, writing $\Delta(t)$ for
the lift of $L/M^w$ with $\Delta(0)=z$. At the target write
$$
 A=t^{m_w+j}\beta,\qquad B=t^{m_w-j}\bar\beta,
 \qquad R_0=t^jR,
$$
substituting $X=\Delta(t)^2Y^w$. The leading coefficients satisfy
$A(0)=R_0(0)^2 B(0)$ and are units at every possible prime. Take
the power series $S$ specified by
$$
           S^2=AB,\qquad S(0)=A(0)/R_0(0).
$$
Successive coefficients require division only by $2S(0)$, a unit
at all these primes. The actual $t^{m_w}Z$ has leading residue
$S(0)$ by Section 1. Thus it equals $S(t)$ to every
required finite order by (1).

In $2P_0$ use both signs $s=\pm1$ of each exponent. At the target
require the vanishing of all negative powers of $t$ in the sum of
$$
        v\,t^{-s(wa+b)-h m_w}\Delta(t)^{2sa}S(t)^h.
$$
At the other two rays omit the last factor and check the two sums
for $h=0,1$ separately. This suffices since the second sum is
multiplied by the integral factor $t^{m_w}Z$. Together with
integrality at $F$ and the absence of other denominators this
proves $P_0\in\mathbb Z$.

## 3. Checking the value

Expand each occurrence of $Z$ using $Z=D'\beta$. Undo the rotation
on the entire monomial including the exponents in $\beta$. This
gives a sum of real parts minus one and imaginary parts of monomials
in the original $X,Y,D'$, with signed integer coefficients.
Denote the angular parameters at 2 in
[the earlier notation](branches.md#5-nonzero-and-divisible-at-2)
by $\theta_X,\theta_Y,\theta_D$ and put
$m_0=\min(v_2(\theta_X),v_2(\theta_Y))\ge3$.
Since $\Re\beta$ is odd and $\Im\beta=O_{m_0}$,
$\Im(D'\beta)=0$ implies $\Im D'=O_{m_0}$ as well.

Let $(a_0,b_0)$ be the primitive tangent of $H$ in that calculation,
and write $\beta=\sum b_{ij} X^iY^j$. The linear row of $H$ has
odd gcd for the cases used here. Combining its approximation with
the sine expansion for $\Im(D'\beta)$ shows that the three angles
are a common scalar of valuation $m_0$ times
$$
        D_0=\left(z_0 a_0, z_0 b_0,
                 -\sum b_{ij}(i a_0+j b_0)\right)
$$
up to $O_{m_0+5}$. For each expanded term with exponent vector $b$ and coefficient $v$,
sum $v(b\cdot D_0)$ over sine terms to get $\ell$ and
$v(b\cdot D_0)^2$ over real terms to get $q$. If
$v_2(\ell)<\min(5,2+v_2(q))$, the mixed-sum test in
[the earlier calculation](branches.md#5-nonzero-and-divisible-at-2)
gives $v_2(P_0)=m_0+v_2(\ell)$. The [checker](cover.py) verifies
this for both rotations and uses the resulting nonzero multiple of
$2^{3+v_2(\ell)}$.

Use the same integer bound, divisor primes and sieve as in
[Section 6 of the first calculation](branches.md#6-odd-primes-and-final-check).
Here every retained triple $X,Y,D'$ of squares is evaluated, with
$D'$ satisfying both offset equations in place of $D$. This
substitution is valid since changing the sign of $D$ reverses all
four offsets. The actual unrotated $X$ must be a square. We impose
no such condition on $i^s X$. No allowed nonzero integer survives.
