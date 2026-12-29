# Common powers of the ordinary corner ratio

**Proposed results, 2026-12-29. AI-generated and unrefereed.**
Use the [six-prime description](six.md#2-statement-for-moving-weights)
for proper primitive grids of Gaussian rank three with center root
$e$. Keep its switches and let $a,b$ denote the two corner slots.
Write $m_{pj}$ for the **actual** signed Gaussian indices, before
any division by a row gcd, so $|m_{pj}|\le k_p=v_p(e)$.

Choose either repeated row and let $\sigma$ be the product of
its two corner signs. Put
$$
      R=Z_a/Z_b^\sigma,\qquad d=\gcd_{p\mid e}|m_{pa}-\sigma m_{pb}|.
$$
The integer $d$ is positive by distinctness of the offsets.
Reversing prime orientations has no effect. If both products of
corner signs occur among the repeated rows, apply the results to
**both** choices of $\sigma$.

**Theorem.** For any fixed $K$, the following hold above an
effective bound on $e$. In parts 2 and 3 take the tolerance
of the six-prime description sufficiently small in terms of
the chosen compact subinterval and the desired accuracy.

1. $d$ has no prime divisor at most $K$.
2. On any fixed closed subinterval of $0<t<1$, every prime $p$
   in a repeated row of corner sign product $\sigma$ satisfies
   $p\equiv1\pmod {d}$. More precisely, writing $R=V^d$ with
   $V$ a Gaussian rational of modulus one, the reduction of
   $V^4$ has order **exactly $d$** there.
3. On the same subinterval, put $u=2\min(t,1-t)$. For any
   prescribed $\epsilon>0$ the following lower bounds hold.
   $$
   \frac{\varphi(d)}d\ \ge
   \begin{cases}
     u/(2(1+t))-\epsilon &\text{paired model},\\
     u-\epsilon &\text{three-weight model, fourth slot an edge},\\
     u/2-\epsilon &\text{three-weight model, fourth slot a corner}.
   \end{cases}
   $$
   In particular in the second case, along grids with $e\to\infty$
   and both repeated omitted entries tending to zero (equivalently,
   $t\to1/2$ in descriptions with tolerances tending to zero),
   $\sum_{\ell\mid d,\ \ell\ {\rm prime}}1/\ell\to0$.

In the first two cases both repeated groups drop out of the
gcd. Write $n_+,n_-$ for the gaps $k_p-|m_{po}|$ at the two
singletons if the omission is a corner, and zero otherwise.
Then the integer in the theorem is simply
$$
                  d=\gcd(2k_+-n_+,2k_- - n_-).              \tag{1}
$$
In the last case the other repeated group contributes its two
$2k_p$ to the gcd. Of the singletons one contributes $2k_p-n_p$
and the other $n_p$, according to whether the limiting corner
sign product is $-\sigma$ or $\sigma$. These formulas follow
by inspection of the models since the singleton signs agree
exactly with their limiting signs at large height.

## 1. A fixed odd prime divisor

For $2\mid d$ the two corner columns agree modulo two. Since
at most one slot in each row is nonextreme, both corner gaps
are then even everywhere. This is excluded at large height by
the [progression argument](progressions.md). We handle any
fixed odd prime $\ell\mid d$. The valuations and Gaussian
factorization give a lift of the grid to
$$
                              W^\ell=R,                       \tag{2}
$$
since raising to $\ell$ permutes the four Gaussian units.
The lift has modulus one. The cover of the surface is geometrically
integral of degree $\ell$ since at some full sign divisor $R$
has order two.

At the chosen oriented edge omission the two extreme corner
roots have ratio $R$ equal at the node to some $\alpha\in\mu_4$.
In taking this ratio orient the row positively on $a$, or
invert both the ratio and the value. At a prime of this mark,
with actual gap $g_p$ in the omitted edge,
$$
                       R\equiv\alpha\pmod {p^{2g_p}}.         \tag{3}
$$
Indeed the ordinary offsets have leading ratio $\pm1$ with
that precision because their signed difference is the omitted
offset. The inverse terms in the two oriented phase formulas
cost relative order $4k_p$. Taking the square root with the
specified sign gives (3) at the Gaussian place, and conjugation
gives it also at the other since both sides have modulus one.
These are the [ordinary multiplier comparisons](three.md#2-marks-and-degrees-in-the-balanced-case).

Over each node the $\ell$ choices in (2) include a distinguished
one, the unique $\beta\in\mu_4$ with $\beta^\ell=\alpha$.
Whether the lift selects this choice is a single bit of
information independent of extending the Gaussian place.
At primes away from $\ell$ use reduction. At $p=\ell$ the residue Frobenius gives
$W\equiv\beta$ at the Gaussian place. In the binomial
expansion of $W^\ell-\beta^\ell$ the linear term in $W-\beta$
has uniquely least order since $\ell$ is odd. Hence
$v_p(W-\beta)\ge2g_p-1$. This detects the distinguished
sheet at large gap, since the other roots differ from
$\beta$ by order $1/(\ell-1)$.
The same rule applies in the local series at an end below.

In a compact interior range use the
[split interval argument](progressions.md#3-separating-a-repeated-row-away-from-the-limit-vertices).
Here are the changes. The ratio $R$ is a regular unit in the
chart at the node, being the ratio of two nonvanishing ordinary
forms in a homogeneous frame. The cover is étale there in
characteristic zero and restricts over the exceptional conic
to the $\ell$ constant choices. On the interval of one chosen
corner ratio sign, give the distinguished sheet weight
$\ell-1$ and the remaining sheets weight $-1$, multiplying by
a rational piecewise linear test supported in the interior
and one near the cut. Use the same rule at the conjugate node
over $\mathbf Q(\mathrm i)$. This assignment is Galois invariant
and has pushforward zero, so the resulting divisor is orthogonal
to all pullbacks. The positive-square perturbation there applies
with intersections divided by $\ell$. It forces its weighted
integral arbitrarily small off effectively bounded grids. Yet
exactly one prime uses this sign at the chosen orientation and
has weight bounded below. Its gap tends to infinity if the
prime is fixed. The integral has absolute value at least half
that prime's weight, a contradiction.

## 2. A fixed power near an end

We give details to ensure a uniform assertion even when the
two ordinary signs approach the same vertex. Use the
[small character interpolation](arithmetic-widths.md#4-a-strict-saving-in-interpolation)
now on the lifted generic fiber. Put $h$ equal to the model
normal at the end, so it has either two or four ones and the
rest zero. Take $Y=Z^h$, $z^\ell=Y(P)$, $H=\log e$ and
$G=2h_{\rm abs}(z)$.

The limiting full labels $s$ up to reversal number $a_0=4$
for two ones, $a_0=3$ for four. In the latter case the two
repeated rows coalesce at one label. The limiting weights of
the labels are $1/a_0$. With $\xi=\min(t,1-t)$ the rates
$|h\cdot r|/\ell$ of the repeated groups equal
$2\xi(1+o(1))/\ell$, and those of both singletons are
$o(\xi)/\ell$. Indeed if $c_*(t)$ is the model normal then
$h-c_*(t)=O(\xi)$ annihilates both model singletons, and
$\|c-c_*(t)\|=o(\xi)$. Use $c\cdot r=0$ at the actual
singletons. These estimates mean any fixed accuracy by choosing
the tolerance in [the six-prime result](six.md) small enough.
Let $\lambda_s$ be the maximum rate at a label. Thus
$$
  \Lambda=G/H=(1+o(1))\sum_s\lambda_s/a_0 .
$$
For each label of positive rate the orientation at the zero
of $Y$ is fixed, also in the coalescing case since both
omissions move in the same direction from the same vertex.
We may again take $G$ arbitrarily large by fixed-curve finiteness.

On the base generic fiber there are $m=2\sum h_j$ points
of each orientation, with parameter $T$ of order one in
the [full-vertex charts](arithmetic-widths.md#2-a-connected-generic-fiber-and-its-points).
The base generic fiber is geometrically integral by the
[two end calculations](progression-ends.md#2-geometric-fibers).
On it $R$ has a pole or zero of order two at a full label
with corner sign product $-\sigma$. Such a label exists
since in the two-weight case at least one corner is light
and in the four-weight case both products occur. Thus (2)
is still geometrically integral on this fiber.

At each base point with corner sign product $\sigma$ the
lift has $\ell$ points of multiplicity $b=1$. At an opposite
product it has one point of multiplicity $b=\ell$. Indeed
$R$ has order $0$ or $\pm2$ respectively and $\ell$ is odd.
Hence for either orientation the total multiplicity at a
label is $m\ell$. At a base point in either end chart, $R$
is a monomial in $T$ and the slow parameter $v_0=z$ or $1/z$
times an analytic unit, using the substitution of
[the arithmetic charts](arithmetic-widths.md#3-specialization-and-arithmetic-charts).
The exponent of $v_0$ is divisible by $\ell$ before rescaling
$T$, since all active weights are one and $Y=Z^\ell$ in
the parameter variable $Z$. Set $T=T_1^b$ and then
$T_1=v_0^C T'$ for a fixed sufficiently large $C$.
The monomial now admits an $\ell$th root and the remaining
unit has simple root expansions after extending constants.
For $b=\ell$ the choices differ by changes of parameter
$T_1$ by $\ell$th roots of unity. This also proves the claimed
unramified splitting of the end expansions on the parameter
line after the substitution. Locally at a prime of this
label, with $v(p)=1$, the fast order is
$$
 v(T')=k_p/b-C|v(z)|
       \ge |v(z)|\left(1/(b\lambda_s)-C\right).
$$
Here $v(T)=k_p$ before the two substitutions. In particular
$v(T')\le k_p/b$, as needed when undoing the pole frame.

Take the repeated group chosen in §1 and either sign $\alpha$.
At **each** end it specifies two base points per branch of
the splitting cover, since the omitted slot has weight one
and the other ordinary sign is free. Only one rational prime
can use that omission and that sign in this label. At both
points $b=1$ and the limiting value of $R$ is $\alpha$.
The bit of §1 allows at least one lifted choice to be left
out at each point. We may include all choices elsewhere.
Thus at the chosen label the listed multiplicity at each end
is at most $m\ell-2$. This works at the opposite orientation
too, by (3). At a bad place where $|v(z)|$ stays bounded we
may ignore the local gain as in the product formula below.

For clarity, take a generic linear combination of the base
$Z_j^{\pm1}$ for the pole divisor on the lifted fiber, of
degree at least $2a_0m\ell$. Use the full Riemann–Roch basis
there, as in [the basis construction](arithmetic-widths.md#3-specialization-and-arithmetic-charts).
The lifted affine fiber is smooth, since (2) adjoins a root
of a unit in characteristic zero. The same polynomial
presentations now include $W$, of modulus one at the grid.
The monic pole estimates are unchanged, using the base linear
combination. For a jet list with multiplicity $b$ use rate
$l_{sb}=1/(b\lambda_s)-C$ and omit labels of rate zero.
At either end the sum of $1/l_{sb}$ over all listed points
is bounded above by
$$
 (1+o(1))\left(m\ell\sum_s\lambda_s-2\lambda_{s_*}\right)
                    \le (1-4\theta)a_0m\ell\Lambda
$$
for a fixed $\theta>0$, since the chosen label $s_*$ has
rate comparable to the maximum. The bound also holds when
the other end lists a different subset. At complementary
levels the combined length is thus at most $Q+1$ times this
upper bound plus fixed rounding. The points at the two ends
have opposite orientations and hence disjoint support.
This is exactly the strict saving required in
[§§4–5 of the width proof](arithmetic-widths.md#4-a-strict-saving-in-interpolation),
with $M=a_0m\ell$. The same product formula gives a contradiction
for small enough $\xi$ and large $G$. In particular the
nonunit derivative of (2) at primes above $\ell$ costs only
the fixed bad-place errors there. This finishes part 1 by
taking the two end neighborhoods first and the compact
interior next, for finitely many $\ell$.

## 3. Exact orders and a cyclotomic inequality

Use natural logarithms and write
$$
 D=\sum_{p\mid e}|m_{pa}-\sigma m_{pb}|\log p\le2H.
$$
After part 1, $d$ is odd, so $R=V^d$ by factorization.
Write $V=\eta\gamma/\bar\gamma$ with $\eta\in\mu_4$ and
$\gamma,\bar\gamma$ coprime Gaussian integers. Then
$\log N(\gamma)=D/d$. In particular $d\le2H/\log5$.

At a prime $p$ in a repeated group of the chosen sign product
put $j_p=\operatorname{ord}_{\mathbf F_p^\times}(V^4)$ using
either Gaussian place. By (3), $j_p\mid d$ and
$$
  2g_p\log p
   \le v_p(V^{4j_p}-1)\log p+\log d
   \le 2j_p D/d+\log 2+\log d .                              \tag{4}
$$
For the first inequality use odd-prime lifting on raising
to $d/j_p$. For the second, the nonzero Gaussian integer
$\gamma^{4j_p}-\bar\gamma^{4j_p}$ is divisible at both places
to the indicated order, since it is purely imaginary.
On a fixed compact interior range $g_p\log p\gg H$ by the
row and individual share estimates. Thus $d/j_p$ is bounded
effectively. It must equal one by part 1, proving part 2.

For each $\alpha$ choose $\beta\in\mu_4$ with $\beta^d=\alpha$.
At every prime of (3) for that $\alpha$, the order of $V/\beta$
is exactly $d$ since its $d$th power is one and its fourth
power has order $d$. Thus the entire order in (3) comes
from $\Phi_d(V/\beta)$, the cyclotomic factor of index $d$,
because factors at proper divisors are units. Clearing the
denominator gives the same divisibility at both Gaussian
places. Its complex absolute value is at most
$(2|\gamma|)^{\varphi(d)}$ by the linear factors, and it
is nonzero since $R$ is nontorsion. Consequently
$$
     2\sum_{p\ {\rm of\ sign}\ \alpha} g_p\log p
         \le \varphi(d)\left(\log 2+\frac{D}{2d}\right),      \tag{5}
$$
using just the chosen repeated groups.

In all cases $D/d$ tends to infinity effectively. In (1)
the two singleton contributions to $D$ have asymptotically
equal positive shares of $H$. In the last placement take
instead the two primes of the opposite repeated group, each
contributing $2k_p\log p$. If $D/d$ were bounded, the two
contributions divided by $d$ would be logarithms of bounded
positive powers of distinct primes, and their ratio would
be effectively separated from one.

In the paired case $D/H=2(1+t)/(2+t)+o(1)$, and each
$\alpha$ in a chosen group occurs at a prime of share
$1/(4(2+t))+o(1)$. In the three-weight case $D/H=1+o(1)$.
If the fourth slot is an edge, both repeated groups have
the same corner signs and omit the same edge. Thus each
of their two values of $\alpha$ occurs twice, at primes of
combined share $1/4+o(1)$. If the fourth slot is a corner,
each sign in the chosen group has share $1/8+o(1)$.
Inserting these shares and $g_p/k_p=u+o(1)$ in (5) proves
part 3. The final assertion follows from
$\sum_{\ell\mid d}1/\ell\le-\log(\varphi(d)/d)$ with the
sum over primes.
