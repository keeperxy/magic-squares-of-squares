# A strict one-twentieth bound for a side and a diagonal

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of [the one-twelfth bound for
mixed lines](mixed_twelfth.md). For a primitive grid of nine
distinct positive squares, let either of the two largest coefficient
roots be $x=p^k q^j$ with distinct primes. Assume that an incident
side has progression gcd $A=p^g>1$ and the incident diagonal
has progression gcd $B=q^h>1$.

**Theorem.** At every height,
$$
                    \min(g/k,h/j)<1/20 .
$$

The [one-agreement argument](mixed_single_change.md) gives
the stronger individual bound in either of those cases. Suppose
both relative signs change. It remains to exclude
$2\le\rho=2k/g-1\le39$ and $1<\sigma=2j/h-1\le39$.
The earlier proof covers $\rho,\sigma\le23$.

## 1. Two primitive ratios

Keep $t,W,X,Z,Y,e,f$ and the series $U_0$ from §3 of the
one-twelfth proof. For a common sign $\eta$ define
$$
              u=\eta w_2/w_3,\qquad v=\eta w_1w_3 .
$$
Thus $uv=W$, $v/u=Y$ and $u^2=U=ZW$. Both elements have norm
one. At $p$ choose $\eta$ so $u$ has constant term one and
put $S=\sqrt{U_0}$ with the same constant term. At $q$ we have
$u^2=-Z^2/U_0$. Since $q\equiv1\bmod8$, take a local
$\iota$ with $\iota^2=-1$. The two expansions are
$$
\begin{aligned}
   p:\quad &(u,v)=(S,S/Z),\\
   q:\quad &(u,v)=(\iota Z/S,\iota/S)
\end{aligned}
$$
for one choice of $\iota$. Both choices are covered by the same
certificate. The function $\texttt{units}$ in
[mixed_double_change.py](mixed_double_change.py) obtains the
series for $S$ by one additional square root. It uses
[mixed_common.py](mixed_common.py) for the other unit factors.

## 2. Columns and poles

Use monomials
$$
               t^r v^l u^{j-n} e^j f^k(\sqrt2)^c.
$$
Here $r,l,n$ are integer indices and $j,k,c$ are bits local to
the column. Conjugation of the real quadratic field replaces
$(r,l,n)$ by $(j+k-r,j+k-l,j+k-n)$ with sign $(-1)^c$.
This follows from $\bar e=e Wt$ and $\bar f=f tY$. As before
add the monomial and its conjugate, taking a fixed triple only
once with $c=0$. Each column is rational and integral away
from $p,q$.

Writing $b=l+j-n$, the local expressions are
$$
\begin{aligned}
 p:\quad &X^{-r}Z^{-l} S^b e^j (f/\sqrt2)^k(\sqrt2)^{c+k},\\
 q:\quad &X^{-r}Z^{-n} \iota^b S^{-b}(Ze)^j f^k(\sqrt2)^c .
\end{aligned}
$$
The two pole orders in $Z$ can therefore be chosen independently.
The checker at $q$ separates powers of $\sqrt2$ and $\iota$
by parity. Thus the vanishing is valid after substituting either
local square root of $-1$.

For general signs $\epsilon,\delta$ of $Ze,f$ at $q$, multiply
each coefficient by $\epsilon^{r+l}\delta^{c+k}$. Over $p$
this is constant at each fixed Laurent degree and $\sqrt2$
coordinate because all unit series have even total degrees.
Over $q$ we must also include $\epsilon^j\delta^k$ from
the radicals. The net sign depends only on the parities of
$r+n$, $b$ and $c$ since $r+l+j=r+n+b$.
Consequently the signs preserve every cancellation.

## 3. Checking the bounds

The [data](mixed_double_change.json) give the endpoints of
the two slope intervals, an order $d$, the residue prime
and sparse rows of terms $(r,l,n,j,k,c,\mathrm{coefficient})$.
There are ten new rectangles from the cuts $2,4,8,15,23,39$
in $\rho$ and $1,2,4,8,15,23,39$ in $\sigma$, with at least
one upper endpoint equal to 39.

Use the interpolation test of §5 in the earlier proof.
The clearing exponents are the maximum $r$ and the maximum
of $l$ or $n$ as appropriate, including conjugate terms.
For each endpoint weight $m$ the checker clears $X^a Z^b$
and verifies vanishing modulo $s^{d+a+mb}$ after substituting
$X=4s$, $Z=4y s^m$ for
$1\le y\le1+\lfloor(d+a+mb-1)/m\rfloor$. For $m=1$
it may put $y$ on $X$ instead. This proves divisibility by
$(AB)^d$ everywhere in the rectangle. As in §5 nonvanishing
on at least one row is checked modulo 3 or 5. All signs of
$w_3$ and of the two remaining midpoint roots are included,
so both choices of $\eta$ are covered.

For the archimedean estimate use
$$
  Q_0=3.147^{|l-r|+|l+n-j-k|}\,2.415^{|r-n|},\qquad
  C_0=3.465^{j+k}\,1.415^c .
$$
Indeed after removing $E^jF^k(\sqrt2)^c$ and the sign,
the variable part is
$w_1^{l-r}w_2^{r-n}w_3^{l+n-j-k}$. Thus use the paired
cost $C_0(Q_0+(-1)^c/Q_0)$ or the unpaired cost $C_0Q_0$.
With the same upward rounding and absolute coefficient sums
as before, the largest row cost $C_*$ gives
$AB\le\lfloor C_*^{1/d}\rfloor$.

For each such finite range repeat the two trace divisibility
tests of §6 in the earlier proof with the extended slope limits.
The checker uses the exact integer root of the relevant bound
in each rectangle.

The largest bound for $AB$ is $1\,567\,027$ in the rectangle
$[23,39]^2$. No pair passes both divisibilities, which proves
the theorem.

## Reproduction

After the [one-twelfth check](mixed_twelfth.md#reproduction)
and [one-agreement check](mixed_single_change.md), keep
mixed_common.py and the JSON file alongside the checker.
Use Python 3.9 or later with the standard library and assertions
enabled.

~~~sh
python3 -B mixed_double_change.py
~~~

The final line gives the counts of split primes, candidate pairs,
pairs passing the first divisibility and pairs passing both.
The pair counts include overlap along cell boundaries.

~~~text
finite 9937 71592 939 0
~~~
