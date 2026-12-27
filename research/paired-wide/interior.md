# An effective bound up to the two endpoints

**Proposed proof, 2026-12-27. AI-generated and unrefereed.**

Use [the quartic setting](quartic.md) with $0<M<N$ coprime, $N>2$
and both nonfull directions present. All full groups are unrestricted.
Here $L$ is the Gaussian norm in [the normalization](factors.md).
Put
$$
          D=\min(M,N-M),\qquad K=\max(M,N-M).
$$

**Theorem.** Under the hypotheses of the [quartic theorem](quartic.md),
$$
                      D^2 \log_2 L\ \le\ 2^{76} K .              \tag{1}
$$
In particular this holds with **exactly two nonfull primes** of
different types, for all signs and both placements. It also holds
in every aligned case with **at most five nonfull primes**.
Section 1 gives the more general leading-root condition. With no
restriction on the number of primes, the [balance theorem](balance.md)
bounds the discrepancy between the prime products of the different
leading roots.

Consequently for any rational $0<\epsilon<1/2$ the union over
$\epsilon\le M/N\le1-\epsilon$ is effectively finite under these
hypotheses. Indeed $N\log_2 L\le 2^{76}/\epsilon^2$. Enumerate
the possible weights and Gaussian integers $\beta$ of the bounded
norm, then recover the primitive arrays as in [Long, §1][pairs].
The bound is intended for finiteness. It is far too large for
direct enumeration. It allows sequences tending to either endpoint.

The proof uses an unused sign in the scale of the offsets. Compare
[Long's varying-weight argument][long] for a single exceptional
column. Here both exceptional columns occur. We interpolate in
two powers $x=t^K,y=t^D$. Away from rational approximations to
$K/D$ of bounded denominator, the exponents in a resultant have
large gaps. Near a rational $p/q$ we first combine powers with the
same weight, using $x^q/y^p$ as a coefficient of controlled height.

## 1. An unused branch

Retain $t=\bar\beta/\beta$, $\beta\bar\beta=L$ and the quartic
$A r^4+B r^2+C=0$ of [§1](quartic.md#1-keeping-the-scale).
In that notation $X=xy$ and $Y=t^M$ equals $x$ or $y$, so
$u=X/Y$ is the other variable. The polynomials $A,B,C$ have
integer coefficients, degree at most 8 in each variable and
absolute coefficient sums at most $2^{10}$. For the last bound,
the entries of $T$ in the quartic proof have magnitude at most
two, those of $TD$ there have coefficient sum at most four, and
those of its heavy form have coefficient sum at most one.

There is a Gaussian rational $\zeta$ with $\zeta^2=r$. Indeed $r$
is a square phase times $t^N$, and $t$ itself is a square when
$N$ is odd by the exponents in $\beta$. Use
$$
             F=A\zeta,\qquad P(F)=F^8+A^3 B F^4+A^7 C=0 .
$$
Here $|\zeta|=1$ and $\zeta$ is a unit at the primes over $L$.
At other finite primes $F$ is integral by its equation. The
polynomial $P$ is irreducible in both cases of
[the quartic irreducibility proof](quartic.md#2-irreducibility).
In that proof $r^2$ has degree two and is a nonsquare in its
quadratic field. Its square root $r$ in turn has norm $-r^2$
to that field, a nonsquare since $i$ is present. Thus $\zeta$
has degree eight.

At $x=y=0$ the two values $\lambda$ of $r^2$ correspond to the
two heavy exceptions. They are $1,-1$ in the aligned case, and
$\pm1,\pm1/2$ with like signs in the mixed case, the unit magnitude
belonging to the corner exception. For each $\lambda$, group the
four roots of $Z^4=\lambda$ into conjugacy classes over $\mathbf Q(i)$.

| $\lambda$ | Number of classes | Size of each |
| --- | ---: | ---: |
| $1$ | 4 | 1 |
| $-1$ | 2 | 2 |
| $1/2$ or $-1/2$ | 1 | 4 |

For the middle row use $Z^2=\pm i$. For the last row use that
$\pm1/2$ is a nonsquare and $i$ is in the ground field, as in
the norm argument above.

At each prime of $\bar\beta$, the reduction of $\zeta$ selects one
of the classes, by the factor of $Z^4-\lambda$ that vanishes.
The factors are disjoint in odd characteristic. We assume **at
least one class is unused**. This follows for the singleton type
in either hypothesis of the quartic theorem, and in the aligned
case with at most five nonfull primes because six classes would
need six primes. In the mixed case with $\lambda=1$ for the corner,
up to three primes of that type also suffice.

Select all classes except an unused one. We have at most seven
series for $F$ at $x=y=0$, closed under conjugacy over $\mathbf Q(i)$.
Vanishing on all selected series costs at most seven linear
conditions over $\mathbf Q(i)$ per coefficient. This follows by
expanding one representative of each class in a basis of its
field over $\mathbf Q(i)$. At every prime of $\bar\beta$ one of the
selected series gives the actual value. In fact the roots at the
origin are simple away from 2, the series converge there and the
root lifting the specified reduction is unique.

## 2. Heights of the series

All roots at the origin belong to $\mathbf Q(i,\alpha)$ with
$\alpha=2^{1/4}$. Use the basis $1,\alpha,\alpha^2,\alpha^3$
over $\mathbf Q(i)$ and give a coefficient $a+bi$ of $\alpha^j$
the norm $(|a|+|b|)\alpha^j$. Sum these norms over all terms of
a polynomial. This norm is submultiplicative since $\alpha^4=2$.

Through total degree $k$ the series $F^j$ for $0\le j\le7$
have norm at most $2^{512(k+1)}$, and the same power of two
clears all denominators. Here are details giving generous constants.
Write $\zeta=\zeta_0+w$ for its series and
$$
 H(Z)=A Z^8+B Z^4+C,\qquad
 b_0=4\zeta_0^3 A(0,0)(\lambda-\lambda')
$$
where $\lambda'$ denotes the other value. The latter expression
is the derivative at the origin. Both $\zeta_0$ and its reciprocal
have norm at most two and denominator dividing two. Also
$|A(0,0)|\in\{1,4,8\}$ and $|\lambda-\lambda'|\in\{1/2,2\}$.
Thus $b_0^{-1}$ has norm at most four and denominator dividing
$2^9$.

In the equation $w=w-H(\zeta_0+w)/b_0$ the right side is a
polynomial of norm at most $2^{25}$, with denominators dividing
$2^{20}$. It has no constant or linear term in $w$ at $x=y=0$.
Iterate from zero. Each expanded term is indexed by a rooted
ordered tree, with a monomial of the right side at each node
and one child per power of $w$ in that monomial. Up to degree
$k\ge1$ there are at most $k$ nodes of positive degree in $x,y$,
and all other nodes have at least two children. Hence there are
at most $2k-1$ nodes. For $n$ nodes there are at most $4^n$ shapes
by the parenthesis encoding. Summing over labels costs at most
$2^{25n}$ for each shape. Thus the series for $w$ through degree
$k$ has norm at most $2^{54k}$ and denominator dividing $2^{40k}$.
The claimed bounds follow by multiplication for $F^j$.
The conjugate-pair classes for $\lambda=-1$ use just the basis
$1,\alpha^2$.

## 3. Choosing weights

Write $h=K/D\ge1$ and set
$$
 T=4096,\quad U=T+1,\quad Q=2^{16},\quad \eta=2^{-40}.
$$
There are two cases.

* **Separated.** Suppose $|qh-p|\ge\eta$ for all positive integers
  $q\le Q$ and integers $p$. Give a monomial $x^i y^j$ weight
  $ih+j$ and keep distinct exponent pairs separate. Use $h'=h$
  and set $m=0$ for the height estimates.
* **Grouped.** Otherwise choose coprime $p,q$ with $1\le q\le Q$
  and $|qh-p|<\eta$. Then $p\ge q$, $h'=p/q\le2h$ and
  $m=qK-pD$ satisfies $|m|<\eta D$. Give the monomial weight
  $(pi+qj)/q$. In this case only, write
  $v=t^m=x^q/y^p$ and combine equal weights using
  $$
           x^i y^j=v^a x^{i-qa}y^{j+pa},\qquad
                   a=\lfloor i/q\rfloor .                     \tag{2}
  $$
  This gives a unique representative with $0\le i<q$ and
  nonnegative $j$. When $m=0$ take $v=1$.

All exponents of $x,y$ used here are nonnegative. Let $S(b)$
be the number of representatives of weight at most $bh'$ for a
nonnegative integer $b$. With $q=\infty$ in the separated case,
$$
        S(b)=\sum_{0\le i\le b,\ i<q}
                          (1+\lfloor (b-i)h'\rfloor).
$$
We will use
$$
     \frac{8 S(3984)}{7 S(4097)}
        \ \ge\ \frac{8\cdot3984\cdot3985}{7\cdot4098\cdot4099}
        \ >\ \frac{17}{16}.                                  \tag{3}
$$
Indeed use $h'\max(3984-i,0)$ below and
$h'\max(4098-i,0)$ above for the summands in numerator and
denominator. Truncating at $i<q$ can only increase their ratio
of sums, by the decreasing ratios of corresponding summands.

## 4. A small auxiliary expression

Seek
$$
 E=\sum_{l=0}^7 E_l(x,y)F^l,\qquad
 \operatorname{weight}(E_l)\le (T-16l)h',
$$
where each coefficient uses just the representatives of §3.
Require every term of weight below $Uh'$ in every selected branch
to vanish, combining terms by (2) in the grouped case. The number
$n$ of unknowns is at least $8S(3984)$ and the number $b$ of
linear equations over $\mathbf Q(i)$ at most $7S(4097)$. Hence
$n>17b/16$ by (3), and also $n\le2^{29}h$ by the counting formula.

The system can be cleared to Gaussian integers with row sums of
absolute values at most
$$
                B_0=2^{2^{26} h}\, L^{2^{12}|m|}.               \tag{4}
$$
Indeed the series are needed only through total degree
$k=\lfloor2^{14}h\rfloor$ since $i\le U,\ j\le Uh'\le 2Uh$.
Both the coefficient norm and the common denominator from §2
are at most $2^{2^{24}h}$. Grouping uses powers of $v$ up to
$U$, so one common denominator of magnitude $L^{U|m|/2}$
suffices, a power of $\beta$ or $\bar\beta$. The complex norm of
$v$ is one. Multiplying the two series bounds and the denominator
bound by the number of unknowns proves (4).

Take real and imaginary parts of the unknowns in the integer box
$[0,Z]$, $Z=\lceil(6B_0)^{16}\rceil$. There are at most
$(5B_0 Z)^{2b}$ possible images, less than the number of inputs.
Take a nonzero difference with zero image. With absolute coefficient
sums in the ordinary complex norm we have
$$
 \|E\|_1\le 2n Z\le 2^{2^{31} h} L^{2^{16}|m|}.
$$
Define $R=\operatorname{Res}_F(P,E)$ as a polynomial in $x,y$.
For the actual point we get
$$
 |E(x,y,F)|,\ \|R\|_1
      \ \le\ 2^{2^{35} h} L^{2^{19}|m|}.                       \tag{5}
$$
Indeed $|F|\le2^{10}$, $\|P\|_1\le2^{81}$ and the Sylvester
determinant has at most $15!$ terms with eight factors from $E$
and at most seven from $P$. The $x$-degree of $R$ is at most
$8T+7\cdot64<Q$.

## 5. When the auxiliary value is nonzero

Measure orders over each prime $l\mid L$ in units of $v_l(L)$.
If a nonzero Gaussian rational has orders at least $a$ at primes
of $\bar\beta$, at least $-b$ at primes of $\beta$, and is integral
elsewhere, then its absolute value is at least $L^{(a-b)/2}$ by
its norm.

In the separated case the conditions in §4 give order at least
$UK$ at primes of $\bar\beta$. At primes of $\beta$ the loss
is at most $TK$ since $\zeta$ is a unit there and $A$ has weight
at most $16h$. In the grouped case a term of weight $w$ has
actual $t$-exponent $wD+i m/q$ with $0\le i\le w/h'$
before grouping. Therefore after cancelling all groups below
$Uh'$ the remaining order at primes of $\bar\beta$ is at least
$Uh'D-U|m|/q$. The series converge and all their original
coefficients are integral at those primes. The loss at primes
of $\beta$ is at most $Th'D+T|m|/q$ by the same weight bound
on $A$. At other primes $F$ is integral. In both cases
$$
                         |E(x,y,F)|\ge L^{D/4}                 \tag{6}
$$
if the value is nonzero, using $h'\ge1$ and $|m|<\eta D$.

## 6. When the value is zero

The resultant then vanishes at the point. In the separated case
distinct exponent pairs in $R$ have $t$-exponents separated by
at least $\eta D$ by its $x$-degree and §3. The same holds for
each $E_l$, so $E$ remains nonzero as a polynomial in $F$ after
$x=t^K,y=t^D$ with indeterminate $t$. By irreducibility, $R$
remains nonzero. Its first coefficient in ascending powers of $t$
has order at least $\eta D$ at primes of $\bar\beta$ by the other
terms. Thus
$$
                       \|R\|_1\ge L^{\eta D/2}.                 \tag{7}
$$

In the grouped case consider the polynomial resulting from $R$
after combining equal weights as in (2) at the actual $v$. It is
nonzero. To see this choose integers $a,b$ with $qa-pb=1$ and
substitute
$$
                 x=z^p v^a,\qquad y=z^q v^b
$$
with $z$ an indeterminate. Equal weights are precisely equal powers
of $z$, with coefficient sums as in (2) up to a common nonzero
power of $v$. The expression $E$ stays nonzero as a polynomial
in $F$ because its coefficients use only representatives.
If $m\ne0$, twisted irreducibility in [the quartic proof](quartic.md#twists-for-use-with-varying-weights)
applies to $X=xy$, $Y=x$ or $y$. The exponent determinant is
$\pm1$, and we can invert $v$ to obtain $+1$. The order of $v$
at the odd primes over $L$ is nonzero. If $m=0$, coprimality
gives $K=p,D=q$, and ordinary irreducibility applies.
Thus the resultant after substitution is nonzero.

Take the first nonzero grouped coefficient $B(v)$ in order of
increasing weight. Every coefficient in (2) now has $v$-degree
at most $Q/q$, and the powers of $x$ in all original terms are
below $Q$. At primes of $\bar\beta$, comparison with all higher
weights gives order at least $(D-Q|m|)/q$ for $B(v)$. In detail,
divide the vanishing sum by the representative monomial for
$B(v)$. Each original term of higher weight gains at least
$D/q$ from its weight difference and loses at most $Q|m|/q$
from the difference of $x$-exponents. At primes of $\beta$ the
loss in $B(v)$ is at most $Q|m|/q$ by (2). Therefore
$$
                \|R\|_1\ge |B(v)|\ge L^{D/(4q)} .              \tag{8}
$$

## 7. Conclusion and reproduction

Combining (5) with (6), (7) or (8) gives
$$
                        L^{2^{-41}D}\le 2^{2^{35}h}.
$$
Indeed in the grouped case $1/(4q)-2^{19}\eta\ge2^{-41}$,
and in the separated case $m=0$. Substituting $h=K/D$ proves (1).

The [symbolic check](quartic.py) verifies the signed quartics used
in §1. The optional arithmetic check verifies the bounds and the
parameter margins in the present proof.

~~~sh
python3 -B research/paired-wide/interior.py
~~~

[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-gap-extension.md
