# Three intermediate rows of one Hadamard matrix

**Proposed results, 2026-12-27. AI-generated and unrefereed.** The
interval exclusion is computer assisted. The comparison of block sizes
in §§1–4 has a separate proof by hand.

Suppose the primes of the primitive center root of a magic square of
nine distinct positive squares form three nonempty groups of identical
normalized Gaussian rows up to sign. Each row has three extreme entries
of magnitude $k_i$ and an exception of magnitude $k_i-n_i$, with
$0<n_i<k_i$. Assume the three sign directions are distinct and the
products of their four signs agree. Equivalently, the signs give three
rows of a Hadamard matrix of order four, up to switches and permutations.

Use the [Gaussian bases](../variable-width/README.md#1-normalization-and-inequalities)
$P_i$ and put
$$
 B_i=P_i^{k_i},\qquad D_i=P_i^{n_i},\qquad
 \alpha_i=k_i/n_i,\qquad e=B_1B_2B_3 .
$$
Thus $B_i$ is the entire contribution of the group to the center root
$e$, and $D_i$ is its contribution to the gcd of the exceptional pair
of roots. None of the following bounds needs a bound on the number of
primes per group.

* **At least one exception has magnitude greater than two thirds of
  its width**, or $\max_i\alpha_i>3$. This is the
  [simultaneous interval exclusion](intervals.md). In particular at
  least one normalized width is at least four. The four primitive
  relation weights in increasing order satisfy $c_3<c_1+c_2$ and
  $c_4<3c_2$ by §6.
* For **every** $i\ne j$,
  $$
           D_j<5 B_i^2,\qquad B_j<B_i^{13/2}.                    \tag{1}
  $$
  Fixing any one entire block therefore leaves an effective finite
  search, regardless of the other prime multiplicities. The sharper
  exponent $3+\sqrt5$ with an absolute multiplier is given in §4.
* Write $x_i=\log B_i$, $g_i=\log D_i$, $G=g_1+g_2+g_3$ and
  $z_i=2x_i-g_i$. Then
  $$
        (z_i-z_j)^2\le (G+\log5)(z_i+z_j).                     \tag{2}
  $$
  The [two-gap approximations](../near-full/) also give
  $D_i<(D_jD_l)^{16}$ for distinct $i,j,l$. In increasing order the
  two smaller slopes satisfy $\alpha_{(2)}<208\alpha_{(1)}$.
  If $\alpha_{(2)}$ tends to infinity, all three $x_i$ must be
  asymptotic and $\limsup\alpha_{(2)}/\alpha_{(1)}\le32$.

These conditions leave open the existence of a square in this case.

## 1. The missing direction

Take phases $W_j$ on the rational Gaussian unit circle whose imaginary
parts in physical order are $a,b,a+b,a-b$ in center-one units, as in
[the normalization](../four-prime-endpoints/README.md#1-isolating-one-direction).
The phases are themselves squares on that circle. Write $m$ for the
fourth sign direction of the given parity and put
$$
 w_j=m_j W_j^{m_j}=Z_j^2,\qquad
 T=\prod_j Z_j,\qquad U_i=\prod_j Z_j^{H_{ij}} .
$$
Here $H_i$ is the sign row of group $i$ multiplied entrywise by $m$,
then oriented to be positive at its exception. Each row has two pluses
and two minuses. They realize the three different partitions into
pairs. The $w_j$ still have the prescribed imaginary parts, and the
$Z_j$ are rational Gaussian circle points since $-1=\mathrm i^2$.

Use the sign rows for the phases $W_j$ chosen here. Changing the real
sign of one $W_j$ while keeping its imaginary part inverts that column
up to a unit, so preserves the hypotheses. At $p^u\parallel P_i$
use the place where the two positive slots
have poles. Their orders of pole in $w$ are $2k_i u$ and
$2(k_i-n_i)u$. The other two slots have zeros of order $2k_i u$.
Consequently $T$ has a zero of order $n_i u$ and $U_i$ has a pole of
order $(4k_i-n_i)u$. For $j\ne i$ the absolute order of $U_j$ there
is just $n_i u$. Conjugate places reverse all orders.

Fix group $i$ and use its two pairs. Form one phase for each pair by
multiplying the $w$'s raised to their $H_i$ signs, allowing an overall
sign on each product. At $P_i$ the two pole orders, in units of $u$,
are $4k_i$ and $4k_i-2n_i$. At each other group $j$ the pair
containing its exception has absolute order $2n_j$ and the other
pair is a unit.

Write $x,y$ for the real parts of these pair products. Choose their
signs and order as in [the three pairings](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions).
The [paired determinant](../four-prime-endpoints/effective.md#2-a-square-root-with-a-common-sign)
gives a rational $w$ with
$$
 w^2=
 \begin{cases}
 4x^2+y^2-1 & \text{corners first, edges second},\\
 x^2+y^2-6xy+6x-6y+5 & \text{one corner per pair}.
 \end{cases}                                                  \tag{3}
$$
In the second line the pairs may be exchanged by replacing
$(x,y)$ by $(-y,-x)$. The sign on a whole pair product is chosen to
keep the two prescribed signed sines in the binary quadratic form.
Both $x,y$ are nonzero and have magnitude below one by their valuations.

At a group $j\ne i$ write $v$ for the coordinate of the unit pair.
There is one $v_0$ for the whole group with
$$
            v\equiv v_0\pmod {D_j^2},\qquad
            v_0\in\{1,-1,5/4,-5/4\}.                         \tag{4}
$$
Indeed the exceptional integer offset vanishes modulo $D_j^2$ and
the others are units at this group. Setting that offset to zero in
$a,b,a+b,a-b$ gives ratios $\pm1,\pm2,\pm1/2$ of the other three.
After orienting those slots toward a common pole at $P_j$, each
ratio agrees up to a fixed sign with the ratio of pole phases to
that precision, since the inverse terms have relative order $4k_j u$.
The unit pair uses one of those ratios or its inverse by orthogonality.
Taking $(V+1/V)/2$ proves (4). In the aligned pairing $v_0=\pm1$,
since the two ordinary slots in the same pair have equal absolute
offsets after that specialization.

## 2. Removing both outside denominators

If the two outside exceptions lie in the same pair, the coordinate
$v$ of the other pair has denominator dividing $B_i^4$. At $P_i$
it has a pole, so $4B_i^4(v-v_0)$ is a nonzero integer. For each
outside group apply (4) separately to obtain $D_j^2<9 B_i^4$.

Suppose instead the exceptions lie in different pairs. Denote the
outside group at which $x$ has a pole by $j$ and the one at which
$y$ has a pole by $l$. Use $(a_0,b_0)=(2,1)$ for the first line
of (3), $(1,1)$ for the second. There are signs $s,t$ such that
$$
                    f=w-s a_0 x-t b_0 y
$$
is integral at **both** outside groups. At the $x$ pole choose the
sign $s$ for which $w/x$ reduces to $s a_0$. At the $y$ pole choose
$t$ in the same way. These choices are uniform within each group.
Here is the detail for composite groups. Use the
[explicit determinant root, formula (2)](../four-prime-endpoints/effective.md#2-a-square-root-with-a-common-sign)
with the smaller pole pair first, starting with an ordinary slot.
The ratio of its two offsets is integral. After division by the larger
pole coordinate, the term containing the smaller pair's sine vanishes
in the residue field. The other term reduces to a fixed coefficient
times the product of two signed copies of $\mathrm i$, coming from
the larger pair and the first ordinary slot. The signs are fixed by
the oriented indices in the group. This argument uses only the
strict inequality of the two pole orders and ordinariness of that
slot, so it applies to the present intermediate rows. Reordering
the pairs may change the rational root by one global sign.

At $P_j$ write $y_0$ for (4). At $P_l$ use $x_0$. Then
$$
\begin{array}{c|cc}
 & f\bmod D_j^2 & f\bmod D_l^2\\ \hline
 \text{aligned} & -t b_0 y_0 & -s a_0 x_0\\
 \text{mixed} & 3s-(3s+t)y_0 & -3t-(3t+s)x_0 .
\end{array}                                                    \tag{5}
$$
For example in the mixed case subtract $(x+3(1-y))^2$ from
$w^2$. The difference depends only on $y$, so is integral at $P_j$.
Dividing by $w+s(x+3(1-y))$, which has the full pole, gives the
first congruence. Use $y-3(1+x)$ at the other group. The aligned
case follows by subtracting $4x^2$ or $y^2$.

Crucially $f$ still has a pole at $P_i$. For example, let $x$ have
the larger pole there. If its leading term does not cancel this is
immediate. Otherwise in the mixed case
$$
               f=3s-(3s+t)y+O(y^2/x)
$$
in the valuation sense. This follows by the same subtraction, with
numerator now having pole at most twice that of $y$. The error has
strictly smaller pole than $y$ and $3s+t$ is an odd-prime unit. In
the aligned case the surviving term is $-t b_0 y$ with the same
error bound. For the other order of poles interchange the roles,
using $-3t-(3t+s)x$ in the mixed case.

Thus $B_i^4 f$ is an integer by (3) and (5), and $f$ differs from
each residue in (5). In the aligned case $|f|<5$ and the residues
are integers of magnitude at most two. In the mixed case $|f|<7$
since $|w|\le5$. Each residue is either an integer of magnitude
at most eight or a half-integer of magnitude at most $11/2$.
Subtract it and clear the denominator. The resulting nonzero integer
has magnitude less than $25B_i^4$ and is divisible by the square of
the corresponding gap power. This proves the first inequality in (1).

## 3. Keeping the gap contribution throughout Vieta iteration

For a Gaussian circle point let $h$ be the log norm of the reduced
Gaussian denominator. Section 1 gives
$$
                 h(T)=G,\qquad h(U_i)=G+2z_i .               \tag{6}
$$
Choose distinct $i,j,l$. Invert slots according to $H_l$, moving the
inversion signs into the two offset relations. Order the slots so
that $H_iH_l$ and $H_jH_l$ read $-+-+$ and $--++$.
The signed relation columns are a permutation of
$(1,1),(1,-1),(-1,0),(0,-1)$ with individual signs. Write $d_{ab}$
for their determinants in this order. The projection used in
[the two-row Vieta proof](../near-full/vieta.md) has the form
$$
     \sum_{a\ne b} d_{ab}p_a/p_b=0,\qquad
     (p_0,p_1,p_2,p_3)=(1,U/\tau,V/\tau,UV).
$$
Indeed the $p$'s are the four inverted phases divided by the first
one. The square of $\tau$ is the product in slots 0 and 3 divided
by that in 1 and 2, using the inverted phases. Since
$H_iH_j=\pm H_l$, this gives $\tau=T^{\pm1}$. The variables $U,V$
are $U_i,U_j$ up to signs, by the square-root products in §1.

Multiplication by $UV$ gives a quadratic $AU^2+L U+E$ with
$$
 A=d_{12}+d_{10}V/\tau+d_{32}\tau V+d_{30}V^2,\qquad
 E=-V^2\overline A .
$$
The four monomials of $L$ are $\tau^{\pm1}$ and $V^2\tau^{\pm1}$
with nonzero coefficients of magnitude one or two. The
[nonvanishing and product-formula argument](../near-full/vieta.md#2-the-second-root-always-exists)
applies verbatim since $\tau^2$ has a nonzero valuation. The other
root $U'$ is a rational Gaussian circle point and
$$
               h(U)+h(U')\le2h(V)+2S,\qquad S=G+\log5 .
$$
The same holds on interchanging variables.

There is a positive lower bound for **every** iterate. At a center
place put $m=|\operatorname{ord}\tau|>0$. Suppose
$|\operatorname{ord} V|\ge m$. With $b=\max(0,-\operatorname{ord} V)$
the orders of $A,E$ are at least $-2b$, while $L$ has order
$-2b-m$ by a unique lowest term. Consequently a root with absolute
order below $m$ would have a unique lowest term $LU$ in the
quadratic. This proves preservation of the absolute order bound.
It holds initially by §1, so subtraction of $G$ leaves nonnegative
heights throughout the iteration.

For completeness let $a_0\le a_1$ be the two starting heights after
this subtraction, and alternate replacements starting with the
larger. By induction the height after $m\ge0$ backward steps from
$a_0$ is at most
$$
                a_0-m(a_1-a_0)+m(m+1)S .
$$
Choose $m+1/2$ nearest to $(a_1-a_0)/(2S)$ among positive
half-integers. Completing the square gives
$(a_1-a_0)^2\le2S(a_0+a_1)$. Now use (6) to obtain (2).

## 4. Explicit block bounds

Fix $i$ and abbreviate $x=x_i$, $L=\log5$. Section 2 gives
$g_j<2x+L$ for both other groups. Thus
$S+z_i\le6x+3L=:M$ and $0<z_i<2x$. Solving (2) as a quadratic
in $z_j$ gives
$$
 z_j\le z_i+\frac{S+\sqrt{S^2+8Sz_i}}2
 \le\frac{M+2x+\sqrt{80x^2+72xL+9L^2}}2 .
$$
Indeed at $S=M-z_i$ the radicand is
$M^2+6Mz_i-7z_i^2$, increasing up to $2x$. Its upper bound in
the display has square root at most $4\sqrt5 x+9L/\sqrt5$.
Since $2x_j=z_j+g_j$, this proves
$$
           x_j<(3+\sqrt5)x+\frac{5+9/\sqrt5}{4}L .             \tag{7}
$$
Now $x\ge2L$ because the group has an intermediate index. This
gives $x_j<13x/2$ and completes (1). For example $e<B_i^{14}$
for each $i$. Given a block, one can enumerate the remaining blocks
within (1) and test the four pairs of offsets for each center.

## 5. Comparing the three gap powers

For distinct $i,j,l$ one has
$$
                      D_i<(D_jD_l)^{16}.                      \tag{8}
$$
This part uses the approximation lemmas and finite certificates in
[the two-gap argument](../near-full/README.md#2-a-square-root-with-a-specified-expansion).
We spell out the change of input, since treating the outside groups as
one block of identical rows would impose an extra assumption.

Use the pairs of §1 at $i$, and orient each phase toward its pole
at this group. Order the two products as $\Xi,\Xi s$, with the
exception in the second, retaining the signs from the determinant
forms. Put $C=D_i$ and $D=D_jD_l$. Then
$$
 \Xi=\pm X_i^{2k_i}\prod_{a=j,l} X_a^{\delta_a n_a d_a},
 \qquad s=\pm X_i^{-n_i}\prod_{a=j,l} X_a^{-\delta_a n_a},
$$
where $X_b$ is the squared Gaussian generator for $P_b$ oriented as in
§1, $\delta_a=\pm1$, and $d_a$ is one if the outside exception is
in the first pair and zero otherwise. In fact each outside row cancels
in the product without its exception, and contributes precisely the
gap in the other product. In particular $s=\pm T^2$
according to pair signs, with the orientations of §1.

Use the notation of the linked proof with $\beta=\alpha_i$ and its
local parameter $t=s^e$, where here $e=2$ for the aligned determinant
and $e=1$ for the mixed determinant. Use $W=2w$ up to sign. At $P_i$
the orders, determinant and choice of leading sign are exactly those
of its (5). The additional powers in $\Xi,s$ are units there. At a
prime of $P_a$ for $a=j,l$, take the pole of $s$ and put
$v_a=\Xi s^{d_a}$. This is a unit with
$$
            v_a\equiv\pm1,\ \pm2,\ \pm1/2\pmod{\pi^2}
$$
by the ordinary-pair calculation before (4). The local congruence
for $W/s$ in its (6) follows by squaring with **that** $v_a,d_a$.
The order of the pole of $s$ is $2n_a u$ over $p^u\parallel P_a$.
Away from all three groups $W$ is integral by its square.

Here are the uses of the outside data in
[§§3–4 of the approximation proof](../near-full/README.md#3-comparing-gap-powers-at-finite-slopes).

* In an unequal truncation $\Xi t^b=v_a s^{eb-d_a}$ has nonzero
  valuation at the outside group since $eb\ge2$. The two pole bounds
  $eb,\max(1,e(b-1))$ hold separately at each outside prime.
* For a symmetric approximation the bound $eb$ holds at each such
  prime. To rule out vanishing of every row in a record one may use
  any **one** outside prime. The coefficient checks include both
  values of $d_a$ and both possible local signs.
* The four large mixed approximants have pole bound $b+1$ at every
  outside group by $0\le d_a\le1$. In the large aligned construction
  the primitive polynomial of $s^2$ has extreme coefficients
  $(CD)^4$ since $s^2+s^{-2}$ has denominator exactly $(CD)^4$.
  The transported pole bound $e(b+J)+1$, with $b$ the linked
  aligned truncation index $j$, also holds at each outside prime.

Thus the outside denominator costs multiply to the same powers of
$D$ as in that proof. Neither the finite intervals nor the large-slope
estimates require a common $d_a$ or a unit $v_a$ independent of $a$.
They contradict $C\ge D^{16}$ for every $\beta>1$, proving (8).

Take $i$ of smallest slope. Equations (1) and (8) give
$$
 \frac{x_i}{\alpha_{(1)}}<16(g_j+g_l)
 \le\frac{16(x_j+x_l)}{\alpha_{(2)}}
 <\frac{208x_i}{\alpha_{(2)}}.
$$
If the second smallest slope tends to infinity, the first must also.
Then $G=o(\sum_i x_i)$ and (2) gives $z_i-z_j=o(\sum_i x_i)$ for
every pair. Since $z_i=2x_i-g_i$, the three $x_i$ are asymptotic.
The first two inequalities in the display now give the stated limit
superior.

## 6. The multiplicative relation

After orienting by the missing direction there is a positive primitive
integral relation vector $c$ on the four valuation columns. In phase
language $\prod_j w_j^{c_j}=\pm1$, since it has zero valuation
everywhere and is a circle square. More precisely, if
$o_i$ denotes the exceptional slot, then
$$
              H_i\cdot c=c_{o_i}/\alpha_i>0.                 \tag{9}
$$
Here is a direct proof of positivity. Start at the three full sign
rows and continuously replace the exceptional entry in each by
$1-t/\alpha_i$ for $0\le t\le1$. Every three-column minor keeps its
initial sign. Indeed at the vertices where the selected entries are
each kept or set to zero, expand the determinant as the sum of the
six signed permutation products. At the full vertex its magnitude is
four by Hadamard orthogonality, so five terms have one sign and one
the other. Deleting one entry kills two terms. Deleting two or three
may kill more, so we check the three-deletion case explicitly below.

Put the permutation of the lone opposite term on the diagonal. If
that term dies, the conclusion at this vertex follows. If it survives
and all three transpositions die, at least one entry from each pair
of opposite off-diagonal positions has been deleted. With at most
one deletion per row this takes exactly three deletions. Their arrows
form a directed three-cycle because each row has one outgoing arrow
and no two arrows are opposite. The reverse three-cycle survives.
Thus at every vertex at least one term balances any surviving opposite
term. Multilinear interpolation gives the initial strict sign at our
point since the full vertex has positive weight. The alternating
minors therefore have the same strict sign as one another, as they do
in the full matrix with kernel $(1,1,1,1)$. This proves positivity
and rank three. Substitution gives (9).

In increasing order write the four weights as $a\le b\le c\le d$
just for this paragraph. No partition into two pairs has equal sums.
The difference $d+c-a-b$ is strictly less than $d$ by (9), so
$c<a+b$. The smallest absolute difference is $|d+a-b-c|$. By the
[interval exclusion](intervals.md) at least one difference is less
than $d/3$, whence $2d/3<b+c-a<2b$. Thus **$d<3b$**. Also
$k_i$ divides the weight in slot $o_i$ whenever the row is primitive,
by (9) and $\gcd(k_i,n_i)=1$. This relates the entire width list
to a single primitive character.
