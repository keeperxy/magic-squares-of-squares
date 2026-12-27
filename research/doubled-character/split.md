# Two factors on the full row in case 7

We sharpen the [full-row argument](full.md) for the open case
$A,D$ with $\epsilon=-1$. Use $U,V,D',L,M,N$ as in
[the joint calculation](joint.md). Rotate $M$ by a power of $i$
so that $V=M^2$.

**Claim.** At the places over $F$ where $D'$ has a pole, each of
the following two factors must vanish modulo at least one such place.
$$
             f(M)=M^4-2M^3+2M^2-M+1,\qquad f(-M).
$$
They cannot vanish at the same place. Thus $F$ needs at least two
distinct primes.

## 1. Equation at the full row

Put $T=(D')^{-2}$ and
$$
 \begin{aligned}
 A&=(T-1)V(V^2+T),\\
 B&=(2+3V-T(2V^2+3V))(V^2-T),\\
 C&=V^4-T^2 .
 \end{aligned}
$$
In this case $\beta=V(U+1/U)+1$ and
$\gamma=V(U-1/U)-2/V-3$ satisfy
$\beta=T\bar\beta$, $\gamma=T\bar\gamma$ by the offset equations.
These give $C(U+1/U)=A$ and $C(U-1/U)=B$, hence
$$
              H=A^2-B^2-4C^2=0.
$$
At the chosen places $V$ and $C$ are units and $T$ has a zero.
At $T=0$ we have
$$
       H(0,M)=-4M^8(V^4+2V^2+3V+1)=-4M^8 f(M)f(-M).
$$
If both factors vanish, their difference gives $2V+1=0$ since
$M$ is a unit. The displayed quartic in $V$ equals
$V^4+(1+V)(1+2V)$, a unit in this case, impossible.

Suppose that one factor never vanishes. Change the sign of $M$ if
needed, so all primes in $F$ have $f(M)=0$ modulo the chosen
place. The argument also covers an empty row.

## 2. Integrality

Use the [list of integer coefficients](split.json). Each term
$[a,b,d,v]$ in $P_0$ means
$$
           v\Re\big(U^a M^b (D')^d\big),\qquad
           d\in\{0,2,4,6\}.
$$
At the chosen place of each prime in $F$, only positive powers
of $D'$ in $2P_0$ could produce poles. Multiply those terms by
$M^6(2C)^2T^3$. For $U$ or $U^{-1}$ substitute
$(A+B)/(2C)$ or $(A-B)/(2C)$ respectively. The result $R(T,M)$
is an integer polynomial because $b\ge-6$ and $|a|\le2$
for these terms.

Put $J=-4M^8 f(-M)$, a unit at all these places. The
[checker](split.py) divides $R(0,M)$ by $f(M)$ with zero
remainder to get $Q(M)$, then replaces
$$
                     R\longleftarrow (JR-QH)/T .
$$
This is again an integer polynomial since $H(0,M)=Jf(M)$.
Three successful iterations show the original $R$ divisible
by $T^3$ at the place. This uses no separability of $f$ in the
residue field. Thus $P_0$ is integral at $F$.

At the other three rows use the [weighted pole check](full.md#2-expressions-with-no-poles-when-f-is-absent)
on $2Z^6P_0$. Formally take $X^2=U$, $Y=V$ so the signs in
the determinant are both positive. For $\sigma=-1$ this changes
the original $X$ by a factor $i$. As in the
[rotated cover calculation](cover.md#1-the-target-residues) we
can adjoin $\sqrt i$ to take its square root. Express $Z^6(D')^{sd}$
as $\beta^{3-sd/2}\bar\beta^{3+sd/2}$ for $s=\pm1$.
For a resulting monomial $X^x M^y$ substitute
$X=\Delta^2 M^{2w}$ and expand $\Delta^{2x}$ in $1/M^2$
as in [the first calculation](branches.md#3-integral-expressions).
Require cancellation of all powers of $M$ above $24|w|$.
This is the exact pole order of $Z^6$ in powers of $M$ by
[the order calculation](full.md#1-exact-pole-orders-of-z).
Division gives integrality at the ray. The original expression
has no other possible denominators, so $P_0$ is an integer.

## 3. Exclusion by finite residues

Write the rotated $M$ as $i^r$ times the original one, for
$r=0,1,2,3$ with $\tau=(-1)^r$. In the original variables a
monomial now has phase multiplier $\sigma^a i^{rb}$ and exponent
vector $(4a,b,2d)$ in $L,M,N$. Write $c$ for $P_0$ evaluated
at $L=M=N=1$. The [joint calculation at 2](joint.md#4-checking-the-values)
gives the angular lower bound $a_*=3$ for $\sigma=+1$ and
$a_*=2$ for $\sigma=-1$, and the tangent error with $k=1$.
Use its linear test on $P_0-c$ for odd $r$. For even $r$ the
expression has only real terms, so use the
[quadratic test](branches.md#5-nonzero-and-divisible-at-2) with
$v_2(q)<\min(6-k,2a_*-2)$ and guaranteed divisor
$2^{2a_*-1+v_2(q)}$.

Thus $P_0\ne c$ and $P_0$ lies in an explicit congruence class
modulo the guaranteed divisor for each rotation. Enumerate these
integers with absolute value at most $\sum |v|$. For each sign
$\sigma$ take all triples $X,Y,D'$ of the
[common-phase check](cover.md#3-checking-the-value) with
$\tau=1$ and both square roots of $Y$ for the rotated $M$.
Use $U=\sigma X^2$ with the original $X$ here. Filtering the
integers at the inert primes up to 67 leaves none.

From the repository root, using Python 3.11 or later with its
standard library, run

```sh
python3 -B research/doubled-character/split.py
```
