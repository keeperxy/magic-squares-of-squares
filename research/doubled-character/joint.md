# Combining fourth roots from the two equations

This strengthens the row bounds for cases 4, 5 and 7. Use the
[notation for the three poles](branches.md#1-statement) and the
[common phase](cover.md), including $N^2=D'$, $Z=\beta D'$ with
$N$ normalized as in [the earlier fourth-root calculation](fourth.md).
At each prime in $P,G,Q$ we use only the Gaussian place at which
$Y$ has a pole.

The claim for each line is that the residues of $\Omega$ include
**all four** fourth roots of unity in the indicated row, allowing
arbitrary choices in the other rows. For example, the first line
requires each of $1,i,-1,-i$ to be attained by some prime in $G$.

| Case | $\sigma$ | Row | $\Omega$ | $(u,c,q)$ |
|---|---:|---|---|---|
| 4, 5 | $+$ | $G$ | $(1+i)X^2NL$ | $(1,2,1)$ |
| 4, 5 | $+$ | $Q$ | $(1+i)(Y/X)NL$ | $(1,-1,1)$ |
| 7 | $+$ | $G$ | $X NL$ | $(1,1,0)$ |
| 7 | $-$ | $G$ | $NL$ | $(1,0,0)$ |
| 7 | $+$ | $Q$ | $NM$ | $(0,0,0)$ |
| 7 | $-$ | $P$ | $NM$ | $(0,0,0)$ |
| 4, 5 | $-$ | $P$ | $D'Y LM/(1+i)$ | See Section 3 |

Together with the [first residue calculation](branches.md#1-statement)
and [fourth roots of $D'X$](fourth.md), these statements require
four distinct primes in each of $P,G,Q$ for every sign in these
three cases.

## 1. Local identities

Let $w=-1,0,1$ correspond to $P,G,Q$, and put $j=|w|$,
$t=1/Y$, $\delta=L/M^w$. For $w=\pm1$ put $m_w=2$.
For $w=0$ put $m_w=1$ in cases 4 and 5, and $m_w=0$ in case 7.
All references to leading coefficients below use
$$
      A_0(t)=t^{m_w+j}\beta,\qquad
      B_0(t)=t^{m_w-j}\bar\beta .
$$
These are integral at the ray. This follows directly by substitution,
except for the leading cancellation at $G$ in case 7. There $U^2=-1$
modulo $t$ by the [edge equation](branches.md#2-the-equation-and-its-edges),
so $\beta=V(U+1/U)+1$ is integral too. In every case
$(t^{m_w} Z)^2=A_0 B_0$.

For all rows in the table except the last, set
$$
 R=X^u Y^{1-u},\quad W=N L^u M^{1-u},\quad C=(X/Y^{w_*})^c,
 \quad \Omega=(1+i)^q C W
$$
with $w_*$ the row under consideration. At this row $wu+1-u=j$,
so $R_0=t^j R$, $C$ and $W$ are units. In particular
$W^2=D'R$, since $D'$ has a zero of order $j$ in units of $t$.

* In cases 4 and 5 with $\sigma=+1$ we have $(D'X)^2=-1$
  by the [common-phase identities](cover.md#1-the-target-residues).
  In $G$, $X^4=\pm1/2$ and in $Q$, $(X/Y)^2=\pm2$.
  Thus $C^4=1/4$ at either target, so $\Omega^4=1$.
* In case 7 at $G$ we have $B_0(0)=1$. The second offset
  equation gives $(D')^2\gamma=\bar\gamma$ with
  $\gamma=V(U-1/U)-2/V-3$. The residues of
  $t\gamma,t\bar\gamma$ are $2\tau U,-2\tau$.
  Thus $(D')^2=-1/U$, $A_0(0)=-U$ and $(D'X)^2=-\sigma$.
  Since $X^4=-1$, the indicated $\Omega$ again has fourth power 1.
* In case 7 at $P,Q$, $A_0(0)=B_0(0)\ne0$ because the
  dominant monomial in $U+1/U$ is the same in both and
  $\beta=V(U+1/U)+1$. Thus $(D'Y)^2=1$ and $\Omega^4=1$.

All such residue identities are taken at the chosen Gaussian place.
The exceptional last line follows in Section 3.

## 2. Expressions for the first six lines

Suppose one residue is missing. Replace
$$
  Y,D',W\quad\text{by}\quad
  \tau Y,\ (-1)^e\tau^{1-u}D',\ i^{-e}W .
$$
The new $\tau$ is 1, the equations for $W$ and $Z$ still hold,
and $\Omega$ has been multiplied by $i^{-e}\tau^{-w_* c}$.
Thus we can choose $e$ so that 1 is missing. Keep the old variable
names for the new variables. A term $[a,b,h,v]$ in the
[integer witnesses](joint.jsonl) is
$$
           v\Im(X^a Y^b T_h),\qquad
           (T_0,T_1,T_2)=(1,i^q Z,(1+i)^q\beta W).
$$
Write $P_0$ for the sum. All three columns are integral at $F$,
since $(\beta W)^2=\beta Z R$ and $Z^2=\beta\bar\beta$.
The conjugates are integral there as well.

At each ray use the [lift](branches.md#3-integral-expressions)
$\Delta(t)$ of $\delta$ with $\Delta(0)=z$, in
$\mathbb Q[z]/(z^d-c_{\mathrm{edge}})$, so $X=\Delta^2Y^w$.
In $2iP_0$ take both signs $s=\pm1$ of the exponent and use
the factor or its conjugate respectively. The bounds for the pole
orders of the factors in powers of $Y$ are
$$
    0,\qquad m_w,\qquad m_w+s(j+wu+1-u)/2,
$$
as in the [earlier calculation](fourth.md#2-pole-check).
At each nontarget ray require cancellation separately for
$1,Z,\beta W,\bar\beta/W$, using these shifts. Thus only
$\Delta^{2sa}$ needs expansion at nontarget rays. The signs in
the $Z$ column are both positive if $q=1$, because $\overline{iZ}=-iZ$.

At the target write $\zeta\in\mu_4$ for the residue of $\Omega$,
lifted to the same fourth root in the local field. Write
$C_0=z^{2c}$ and $R_0=\Delta^{2u}$. Define series by
$$
 \begin{array}{c|c|c}
       & \text{square} & \text{constant term}\\\hline
   S   & (-1)^q A_0 B_0 & A_0(0)/(2^q C_0^2 R_0(0))\\
   S_+ & 2^q A_0 S R_0 & A_0(0)/C_0\\
   S_- & (-2)^q B_0 S/R_0 & 2^q C_0 B_0(0)
 \end{array}
$$
where $A_0,B_0$ now use the formal $\Delta$. The constants are
units at all possible primes, since the nonzero rational factors have
prime support in $2,3$ and all center primes split. The
[checker](joint.py) verifies the initial squares and solves for the
successive coefficients. Squaring and matching residues gives
$$
 \begin{aligned}
   i^q t^{m_w} Z &= \zeta^2 S,\\
   (1+i)^q t^{m_w+j}\beta W &= \zeta S_+,\\
   (1-i)^q t^{m_w-j}\bar\beta/W &= \zeta^{-1} S_-
 \end{aligned}
$$
to the needed finite orders. In particular the second equality
uses $W^2=D'R$ and $Z=D'\beta$.

After substitution collect each negative power of $t$ in $2iP_0$
as $c_0+c_1\zeta+c_2\zeta^2+c_3\zeta^3$. For the $Z$ column
the multiplier is $v$ for both signs when $q=1$. All other
multipliers are $sv$. Require $c_0=c_1=c_2=c_3$ in the edge
algebra. This gives zero at all three permitted fourth roots.
Consequently $P_0$ has no poles at any of $P,G,Q$.

## 3. The last line

Here $w_*=-1$ and $\sigma=-1$. Write
$\rho=1-l=2h_0$, so $h_0=-1,1$ in cases 4 and 5 respectively.
By the edge equation $\delta^4=-1$ for $\delta=LM$, and
$U^{-1}/Y^2=1$ in the residue field. In the formal series with
$\tau=1$ this gives $A_0(0)=1$, $B_0(0)=\rho$. For either
original sign both constants are multiplied by $\tau$. Thus
$J=D'Y$ satisfies $J^2=\rho$ at the target, and
$$
       \Omega=J\delta/(1+i),\qquad \Omega^4=1
       \quad\text{in the residue field}.
$$

Write $\tau=(-1)^r$ and replace $L,M$ by $i^{r-e}L,i^r M$.
Leave $D'$ unchanged. This sets $\tau=1$ and multiplies $\Omega$
by $i^{-e}$. Choose $e$ to make 1 the missing root again.
In the rotated variables a term $[a,b,h,v]$ now means
$$
             v\Im\big(i^{-a}X^aY^b((1-i)ZLM)^h\big),
             \qquad h=0,1 .
$$
These terms are integral at $F$. For the two signs $s=1,-1$ in
$2iP_0$ use exponent pairs $(a',b')=(a,b),(-a-h,-b-h)$
respectively and multiplier $sv$. This accounts for conjugation
since $(LM)^2=XY$ and $1+i=i(1-i)$.

At a nontarget ray the pole order is bounded by
$$
         wa'+b'+h(m_w+(w+1)/2).
$$
Check cancellation for each $h$ separately, factoring out the
common shifted $(1-i)ZLM$ when $h=1$. Separate the two parities
of $a'$ to account for $i^{-a'}$, leaving only the sign
$(-1)^{\lfloor-a'/2\rfloor}$ and the expansion of $\Delta^{2a'}$.

At the target write $\Delta=z E(t)$ with $z^4=-1$. The series
$E$ has rational coefficients and $E(0)=1$. Indeed the exponents
of $X$ in $H$ are even, so all exponents of $\Delta$ in its
edge equation are multiples of four. Set $S^2=A_0 B_0/\rho$,
$S(0)=1$. With $\zeta$ as before,
$$
   z^2=i h_0\zeta^2,\qquad
   t^2 Z=(1+i)\zeta S/z .
$$
The first equality follows from the residues of $J,\Omega$ by
uniqueness of the lifted fourth roots. The second follows by
squaring and using $t^2Z=A_0 J$ at the target. Hence each signed
monomial without its multiplier is
$$
 t^{a'-b'-2h}\,2^h h_0^{a'}\zeta^{2a'+h} E^{2a'+h}S^h.
$$
Require the same equality of four coefficients at every negative
power of $t$ as in Section 2. This proves integrality at the target.

## 4. Checking the values

In both computations $P_0$ is now a rational integer. Indeed the
only other possible denominator prime, 2, gives integral coordinates
directly in the displayed expressions, including after rotation.
The denominator in the definition of $\Omega$ in Section 3 never
enters these expressions.

In the original variables let $\mu$ be the minimum 2-adic valuation
of $\Im L,\Im M$. We have $2\le\mu<\infty$ and
$v_2(\Im N)\ge\mu$ by [the argument for the earlier fourth roots](fourth.md#3-nonvanishing-after-rotation).
In fact $\mu\ge a_*$, where $a_*=2$ in case 7 with $\sigma=-1$
and $a_*=3$ otherwise. To see the improvement, all primes of
$G$ are $1\bmod8$ by the edge table. Thus $\Im W_G$ is divisible
by 16, as is $\Im W_Q^2$. Consequently $\Im(XY)$ is divisible
by 16 since $XY=(W_G W_Q^2)^{-1}$. In all cases requiring
$a_*=3$ the first two coordinates of the primitive tangent
have odd sum, checked for both signs of $\tau$. If $\mu=2$ the
linear term of $\Im(XY)$ would have valuation exactly three,
a contradiction.

More explicitly, expand all terms in the original $L,M,N$ for each
of the eight $(\tau,e)$. The [checker](joint.py) verifies that
the constant at $L=M=N=1$ is zero. Let $k$ be the 2-adic valuation
of the gcd of the two slopes of $H$, always zero or one here.
The [three-coordinate tangent](cover.md#3-checking-the-value)
applies to $L,M,N$ using half the doubled sine in the equation
$H=0$ after removing its content and in $\Im(D'\beta)=0$.
Its error has valuation at least $\mu+5-k$ after
division by the gcd, since $3\mu+1\ge\mu+5$. The tangent
is primitive at 2 since $\beta(1,1)$ is odd. With the linear and
quadratic sums $\ell,q_0$ of the
[mixed-sum test](branches.md#5-nonzero-and-divisible-at-2),
require
$$
          v_2(\ell)<\min(5-k,2a_*-1,a_*-1+v_2(q_0)).
$$
Thus the value is nonzero and divisible by $2^{a_*+v_2(\ell)}$.
Use the smallest divisor over the eight rotations.

For each listed inert prime use all the normalized triples $X,Y,D'$
from [the common-phase check](cover.md#3-checking-the-value).
In Section 2 take both roots $W$ of $D'R$ and use
$\beta W=ZW/D'$. In Section 3 take both roots $LM$ of $XY$.
The sum $P_0$ vanishes at every such choice for each divisor
prime. Multiplying these primes by the power of two gives
a divisor exceeding the sum of absolute coefficients after expanding
in the real and imaginary parts of the original monomials. Each such
coordinate has absolute value at most one. This contradicts
nonvanishing and proves the row requirements.

Each record is a key $[I,\sigma,1,w_*]$, the list of terms, and
the lists of divisor and optional sieve primes, in that order. From
the repository root the independent check uses Python 3.11 or later
with its standard library.

```sh
python3 -B research/doubled-character/joint.py
```
