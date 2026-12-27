# Subsets of the fourth roots on the common-phase cover

Use $D',\beta,Z$ from [the extra sign calculation](cover.md).
Write $N^2=D'$ with $\Re N\equiv1\pmod8$, $\Im N\equiv0\pmod4$.
Use $L^2=X,M^2=Y$ as in [the first calculation](branches.md).

| Case | Sign $\sigma$ | Target rows | $R$ | $W$ |
|---|---|---|---|---|
| 1 | either | $P,Q$ | $Y$ | $NM$ |
| 4,5 | $-$ | $G,Q$ | $X$ | $NL$ |

At every prime of each target row we have $W^4=(D'R)^2=1$ in the
residue field by [the identities at these primes](cover.md#1-the-target-residues).

**Claim.** In cases 4 and 5 all four residues of $W$ in
$\{1,i,-1,-i\}$ must occur in each target row. In case 1 at least
three must occur in each target row. These give separate minimum
prime counts for each row.

For case 1 we only have to check $P$ for both signs. The substitution
$(A,B,C,D)\mapsto(B,A,-C,D)$ gives the same offset equations, and
$U\mapsto-1/U$, $V\mapsto-V$. It exchanges $P,Q$ and replaces $X$
by $1/X$ without changing $Y,D'$ or $W$. Both signs of $\sigma$
and $\tau$ are covered.

## 1. Normalization and expressions

Write $R=X^u Y^v$. For cases 4 and 5 suppose the missing root is
$i^e$. In case 1 suppose the residues lie in some two-element set.
This set is $i^e\{1,-1\}$ or $i^e\{1,i\}$, which also covers any
row with fewer than two residues. Replace $Y,D',W$ by
$$
          \tau Y,\qquad (-1)^e \tau^v D',\qquad i^{-e}W
$$
respectively. This sets $\tau=1$ and removes the rotation $i^e$
without changing $U,V$. Write the variables after this change with their old
names until Section 3. The equations $W^2=D'R$, $Z=D'\beta$ real
still hold. The changed $D'$ is still a square on the rational circle.

Each [record](fourth.jsonl) contains a key, terms, divisor primes and
sieve primes. The key is $[I,\sigma,1,w_*]$ in cases 4 and 5. For
case 1 append a fifth entry, 0 for an opposite pair and 1 for an
adjacent pair. Put
$$
          (T_0,T_1,T_2)=(1,Z,\beta W),\qquad H_h=X^aY^b T_h.
$$
An entry $[a,b,h,v]$ in the terms represents $v\Im H_h$ in cases
4 and 5 and for the opposite pair in case 1. The opposite pair
uses only $h=0,1$. For the adjacent pair the three choices are
$$
       v\Im H_0,\qquad v\Re H_1,\qquad v\Im((1-i)H_2).
$$
Call the sum $P_0$. All three factors are integral at primes in $F$.
Indeed $R,\beta,\bar\beta$ are integral, $R$ is a unit, and
$$
                      (\beta W)^2=\beta Z R .
$$
The conjugate has the corresponding property. Thus only the three
rays of the [principal-part calculation](branches.md) remain.

## 2. Pole check

At each ray $w$ let $t=1/Y$, $j=|w|$ and $m=m_w$ as in
[the two-sign proof](cover.md#2-checking-the-principal-parts).
Write $R=X^uY^v$ and $n=wu+v$, so $t^n R$ is a unit. For a term
and sign $s=\pm1$, use the factor $T_h$ when $s=1$ and its
conjugate when $s=-1$. Bounds on their pole orders in powers of $Y$
are
$$
              0,\qquad m,\qquad m+s(j+n)/2
$$
respectively. This follows from the pole bounds $m\pm j$ for
$\beta,\bar\beta$ and $W^2=D'R$. We double the orders in the
calculation to allow halves.

At a nontarget ray require cancellation separately for the four
factors $1,Z,\beta W,\bar\beta/W$. This uses the principal parts
of the signed monomials shifted by the corresponding bound, as in
the two-sign proof. At the target $n=j$. Write $A,B,R_0,S$ as in
that proof and $\zeta\in\mu_4$ for the residue of $W$. Then
$$
 \begin{aligned}
             t^m Z &=\zeta^2 S,\\
       t^{m+j}\beta W&=\zeta S_+,\\
       t^{m-j}\bar\beta/W&=\zeta^{-1} S_-,
 \end{aligned}
 \qquad
 \begin{aligned}
  S^2&=AB,& S(0)&=A(0)/R_0(0),\\
  S_+^2&=A S R_0,& S_+(0)&=A(0),\\
  S_-^2&=B S/R_0,& S_-(0)&=B(0).
 \end{aligned}
$$
These are statements to every needed finite order. They follow
by squaring and comparing the leading coefficient, which is a unit
at every possible prime. The factor $R_0$ equals $\Delta(t)^{2u}$
in the notation of the two-sign proof.

For each pole order and basis coefficient in the edge ring, collect
four coefficients $c_0,c_1,c_2,c_3$ by powers of $\zeta$. Use
multiplier $sv$ on signed monomials except for $h=1$ in the
adjacent-pair calculation, where both signs use $v$. The following
conditions kill the corresponding coefficient of $2iP_0$.

* In cases 4 and 5 require $c_0=c_1=c_2=c_3$. The sum
  $\sum c_j\zeta^j$ vanishes for all fourth roots other than 1.
* For the opposite pair require $c_0+c_2=0$ with $c_1=c_3=0$,
  giving zero at $\zeta=\pm1$.
* For the adjacent pair the coefficient in $2iP_0$ is
  $c_0+(1-i)c_1\zeta+i c_2\zeta^2+(1+i)c_3\zeta^3$.
  At $\zeta=1,i$ its real component is $c_0+c_1+c_3$ and its
  imaginary component is $\pm(c_2-c_1+c_3)$. Require both
  expressions to vanish.

This proves integrality at the target, hence $P_0\in\mathbb Z$.
At nontarget rays these fixed factors $i,1-i,1+i$ do not affect
the separate vanishing checks.

## 3. Nonvanishing after rotation

We first improve the lower bound on the angular valuations at 2.
For every case in this calculation every prime in $P,G,Q$ is
$1\bmod8$. At case 1 row $G$ and cases 4 and 5 row $P$ this follows
from $\delta^8=-1$ and $\delta^4=-1$ respectively. For the other rows
use the [edge table](branches.md#2-the-equation-and-its-edges).
It gives $2$ a square in the residue field, since $-1$ is a square
and $\delta^d$ is a square. The supplementary law for $2$, together
with $p\equiv1\bmod4$, gives the assertion.

If $p=\pi\bar\pi\equiv1\pmod8$, the even coordinate of $\pi$
is divisible by four. Thus $\Im(\pi/\bar\pi)$ is divisible by eight.
For the original variables $L,M$ this proves
$$
              m_0=\min(v_2(\Im L),v_2(\Im M))\ge3 .
$$
Also $v_2(\Im N)\ge m_0$. Indeed the imaginary parts of $X,Y$
and hence of $\beta$ have valuation at least $m_0+1$, while
$\Re\beta$ is odd. Using $\Im(D'\beta)=0$ gives the same bound
for $\Im D'=2\Re N\Im N$.

Expand the normalized expression in the original $L,M,N$. The
[checker](fourth.py) does this for both $\tau$ and all four values
of $e$. For each of these eight choices it checks that the constant
at $L=M=N=1$ is zero. Apply
[the three-angle calculation](cover.md#3-checking-the-value) to
the square roots, using half the sine of the doubled angle for
each equation. The errors in the linear rows have valuation at
least $3m_0+1\ge m_0+5$. The tangent is unchanged. With
$\ell,q$ as in [the mixed-sum test](branches.md#5-nonzero-and-divisible-at-2),
using this three-component tangent, the checker requires
$$
                  v_2(\ell)<\min(5,2+v_2(q)).
$$
Thus the expression is nonzero and divisible by $2^{3+v_2(\ell)}$.
Take the smallest divisor over the eight rotations.

## 4. Odd primes

At the listed inert primes enumerate the normalized triples $X,Y,D'$
as in [the two-sign proof](cover.md#3-checking-the-value). Take both
square roots of $D'R$ for $W$ and use $\beta W=ZW/D'$.
This contains all reductions of the normalized variables. The
[integer witnesses](fourth.jsonl) each vanish in every enumerated
case at every divisor prime. Multiplying these primes by the power
of two from Section 3 gives a guaranteed divisor. The absolute bound
is the sum of absolute coefficients after expanding $\beta$ since every
sine or cosine has absolute value at most one. For the adjacent
pair, the $h=2$ column contributes both coordinates. For the two
pair types and for targets in $G$ the height bound is already
less than the divisor. For the other targets use the listed extra sieve primes
as in [the first calculation](branches.md#6-odd-primes-and-final-check).
No nonzero multiple inside the bound remains.
