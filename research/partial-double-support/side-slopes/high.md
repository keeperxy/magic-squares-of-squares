# A shared side takes less than a twentieth at each prime

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Suppose $x=p^k q^\ell$ is one of the two largest coefficient
corner roots in a primitive magic square of nine distinct positive
squares, with $p,q$ distinct primes. Suppose both primes occur
in the gcd $G=p^g q^h$ on one side at $x$.

**Theorem.** At every height,
$$
                 \boxed{\max(g/k,h/\ell)<1/20 .}
$$
In particular $k,\ell\ge21$ and $k+\ell\ge42$.

Order the primes so that $k/g\ge\ell/h$. The
[earlier twentieth bound](../side-twentieths.md) gives $k/g>20$,
and the [low-slope argument](README.md) gives $\ell/h>5$.
Thus the two slopes
$$
                  s=k/g-1,\qquad r=\ell/h-1
$$
satisfy $s>19$ and $r>4$. We exclude $4\le r\le19$ with $s$
unbounded. Since both ratios are above two,
[the local lower bound](../small-support.md) gives
$$
                    G=\gcd(G,x/G)>20\,000 .                   \tag{1}
$$

## 1. Laurent forms

Use the variables and four radicals of
[§1 of the earlier proof](../side-twentieths.md#1-choosing-the-two-parameters).
At the selected places over $p$ and $q$ the respective orders
of $(z,v)$ are $(2g,2gs)$ and $(2h,2hr)$. In both cases
$$
              Y_a^2=1+z(c_a+b_a v+c_a v^2)+z^2v^2
$$
with the [two rows D and S of coefficient pairs](../side-twentieths.md#1-choosing-the-two-parameters).
Choose the signs to give $Y_a$ constant term one at $p$.
At $q$ use all eight possible tuples $\eta$ with $\eta_1=-\eta_2$.

For each case and sign tuple the [coefficient file](high.txt)
specifies positive integers $m,b,L$ and a form
$$
 H=z^{-m}v^{-b}F,\qquad F=\sum_{A,i,j} C_{A,i,j} z^i v^jY_A,
 \qquad Y_A=\prod_{a\in A}Y_a .
$$
Use all subsets of $\{1,2,3,4\}$ and the
[reflection rule](../side-twentieths.md#2-rational-laurent-forms).
Thus $H$ is rational and integral outside $p,q$. Every nonempty
product vanishes modulo two and both $z,v$ reduce to one there.
The sum of coefficients for the empty subset is odd, so $H\ne0$.

## 2. Different conditions at the two primes

At $p$ we require three conditions.

* For $j<b$, split $[v^j]F$ according to
  $(|A\cap\{1,2\}|\bmod2,[3\in A],[4\in A])$. In each group
  the coefficients through $z^{2m+4(b-1)}$ vanish.
* For $j=b$, the full coefficient $[v^b]F$ vanishes through
  $z^{m+L-1}$.
* We have $m+L\le19$.

The [algebraic coefficient argument](README.md#the-unbounded-slope-at-p)
shows that the first condition makes every $[v^j]F$ with $j<b$
identically zero. In that argument the three bits select the
radical over the rational function field in $z$, since $c_1=c_2$.
Changing any of the four fixed signs only changes the signs on
individual summands before grouping. Here we take them all positive.

Every remaining term satisfies $(i-m)+s(j-b)\ge L$.
For $j=b$ this follows from the second condition. For $j>b$
it follows from $s>19\ge m+L$. Hence $\operatorname{ord}_p H\ge 2gL$.

At $q$ multiply each product by $\prod_{a\in A}\eta_a$ when
forming the series of positive-constant radicals. In the resulting
expansion of $F$ the verifier checks
$$
       [z^iv^j]F=0\quad\text{if}\quad
        i<m+L+\max\{4(b-j),19(b-j)\}.                         \tag{2}
$$
This is a finite check since the right side is nonpositive
for $j\ge b+\lceil(m+L)/4\rceil$. It gives
$(i-m)+r(j-b)\ge L$ by linearity on $[4,19]$, so
$\operatorname{ord}_q H\ge 2hL$.

The two expansions converge and are integral at the respective
odd primes before the Laurent shifts. We have shown
$H\in G^{2L}\mathbb Z$. On the other hand, using the
[real estimate for each monomial](../side-twentieths.md#4-real-bounds-and-verification)
the verifier gives $0<|H|<20\,000^{2L}$, contradicting (1).

## 3. Why one slope remains bounded in this construction

There is a limitation to requiring strictly positive formal weight
$(i-m)+t(j-b)$ term by term after expansion of a fixed reflected
form at slope $t$. If both slopes were
allowed to be arbitrarily large, at both places every coefficient
of $v^j$ in $F$ for $j<b$ would have to vanish identically in $z$.

At $v=0$ the three distinct linear polynomials
$1+c_a z$ for $a=1,3,4$ have independent square classes over
$\mathbb Q(z)$, by the orders at their distinct simple zeros.
Thus the eight products of their square roots are independent
over $\mathbb Q(z)$. In each group the two subsets differ by
toggling both $1$ and $2$. Their constant terms in $v$ differ
by a factor in $\mathbb Q(z)^\times$, and their relative sign is reversed
between the two places because $\eta_1\eta_2=-1$.
Vanishing at both places forces the coefficient polynomials for
both subsets at $j=0$ to be zero. Inductively the same argument
applies at every $j<b$, since all earlier terms are absent.

Reflection now leaves only the empty subset at $j=b$.
The resulting reciprocal Laurent polynomial in $z$ alone has
positive order at $z=0$ only if it is zero.

## 4. Verification

Run [the verifier](high-check.py) with Python 3.8 or later from
the repository root.

~~~sh
python3 -B research/partial-double-support/side-slopes/high-check.py
~~~

Each block begins with the case, the signs at $q$ and $m,b,L$.
Each remaining line gives the digits of $A$ (a dash for the
empty set), then $i$, then $C_{A,i,j}$ for consecutive $j$
starting at zero. Include each reflected term unless fixed.
Unlisted coefficients are zero.

The verifier uses $z=8u$ and first multiplies the radicands in
each subset. It takes the square root of constant term one by
coefficient comparison. The retained rectangle contains every
required index at both primes. Verification uses only exact
integer arithmetic.

All sixteen forms have $(m,b,L)=(9,3,7)$. The largest printed
bound on $|H|$ occurs for case S with signs $(-,+,+,-)$ and
is strictly below $14\,896^{14}$.

For construction we took the integer kernel of the first set
of conditions at $p$ separately for each group. On the direct
sum we imposed the second condition at $p$ and (2) at $q$.
Weighted lattice reduction then gave forms of small real size
with the necessary odd coefficient sum.
