# Two parallel progressions and the Gaussian phases

**Proposed theorem, 2026-12-27.** The proof is at every height and uses no
finite search. It has not been peer reviewed.

Consider the following array of *values*, with $i$ indexing rows and $j$
indexing columns.

$$
 X_{ij}^2=E+ia+jb,\qquad E=e^2,\qquad a,b>0,\quad i,j\in\{-1,0,1\}.
 \tag{1}
$$

Require the two outer rows and the center to be distinct positive integer
squares. Take the gcd of their seven roots to be one. These are precisely
the conditions on the three pairs of offsets
$a,c=a+b,d=a-b$ in a signed $211$ relation, $c+d=2a$, allowing $d<0$.
In particular, one can start with rational right triangles on the unit
hypotenuse, use four times their signed areas as offsets about 1, then clear
denominators. The full problem includes the two remaining squares $E\pm b$.
Its magic array is a permutation of (1). For a primitive full square
the seven roots here automatically have gcd one. If $g$ divides them,
then $g^2$ divides $E$ and the three retained offsets, hence also the
missing offset $b$ and both remaining squares. Thus $g$ divides all
nine roots. See the
[centered array](../prime-support/block-balance.md) and
[triangle parametrization](../prime-support/hourglass-sunit.md).

A complete row gives an elliptic point
$$
 P_i=(X_{i0}^2,X_{i,-1}X_{i0}X_{i1})\in
 \mathcal E_b(\mathbb Q),\qquad \mathcal E_b:\ y^2=x^3-b^2x .
$$
For each opposite pair $E\pm j$ of squares, choose signed roots $x_j,y_j$
respectively and put
$$
 z_j=\frac{x_j+y_j+\mathrm i(x_j-y_j)}{2e},\qquad
 z_j^2=\frac{x_jy_j+\mathrm i j}{E}.
$$
These are Gaussian rationals of modulus one. Independence of phases means
multiplicative independence modulo the Gaussian units. Changing root signs
only inverts points or changes phases by units and inversion.

**Theorem.** Suppose two different complete rows give linearly dependent
elliptic points.

1. The three gcds of corresponding roots of these two rows, in column
   order, form a primitive triple whose squares are in arithmetic progression
   of positive step. Its middle root $T$ is at least 5. The two opposite
   pairs for $c,d$ both have coprime roots.
2. The phases $z_a,z_c,z_d$ are independent. In fact all four possible
   relative sign patterns of their three Gaussian valuations occur at primes
   of $e$ where all three valuations are nonzero. The four corresponding
   coprime factors of the reduced hypotenuse $e/T$ each exceed $e^{1/48}$.
   For two outer rows each exceeds $e^{1/28}$.
3. For a full square the four phases $z_a,z_b,z_c,z_d$ are independent.
   This also holds with the axes exchanged.

Thus at Gaussian rank three in the full problem, **every two points on a
given axis are independent**. A relation among its three points would
have to use all three. For the isolated seven squares, the theorem leaves
open the existence of solutions with two independent elliptic points or
with three independent phases.

There is also a restriction on the indices in the dependent pair. Write
the two points, up to sign, as $[m]R,[n]R$ with $m,n>0$ coprime. For two
outer rows **every prime divisor of $mn$ is $1$ or $7$ modulo 8**. For
adjacent rows the same holds for the index of the middle row. This is a
condition on each prime, stronger than a congruence on the whole index.
In particular, the eligible pairs have density zero among the coprime odd
pairs in a growing square box, in either placement. For the restricted
index, sieve by the primes $3,5\bmod 8$ up to any fixed bound and then let
the bound tend to infinity. The product of $1-1/p$ tends to zero by
Dirichlet's theorem on the divergence of the reciprocal prime sums in
these classes. Coprimality and oddness together have positive density.

The two outer indices also satisfy
$$
 \boxed{\big(\gcd(e,b)\gcd(e/T,T^2)\big)^2\mid m^2+n^2.}
$$
In particular for a full square the gcd of the three middle-row roots
is at most $\max(m,n)$ in this case.

## 1. Gcds and the generator of the two rows

All seven roots are prime to 6. If $2$ or $3$ divides $e$, the opposite
pairs, reduced modulo 4 or 3 respectively, contradict primitivity.
Otherwise the same reduction modulo 8 and 3 gives $24\mid a,b$.
A primitive triple of distinct squares in arithmetic progression also
has roots prime to 6 and step divisible by 24, by the same reasoning.

Write $b=s t^2$ with $s$ positive squarefree and scale to $\mathcal E_s$
by dividing coordinates by $t^2,t^3$. Keep the notation for the points
after scaling. Each belongs to $2\mathcal E_s(\mathbb Q)$ by the
[split cubic halving criterion][halving], since $x,x-s,x+s$ are squares.
Conversely a finite double has these three square conditions. None is
zero, since $x\ge s>0$ and $s,2s$ cannot both be squares. If
$x=Y^2/B^2$ in lowest terms, the three square roots with common denominator
$B$ give a primitive triple with middle numerator $Y$ and step $s B^2$.
Indeed a common prime would have square dividing $s$. Also
$\gcd(Y,sB)=1$ since a prime of $s$ dividing $Y$ would divide all three
roots.

We record the height estimate used below, following
[Bąk, Lemma 4.2][bak]. For such a point $P$,
$$
 \log Y\le \widehat h(P)\le\log Y+\tfrac13\log 2 .
 \tag{2}
$$
In fact the reduced fraction $x(P)/s=U/V$ has $U=Y^2$ odd, $V=sB^2$
even, $U>V>0$. Duplication replaces it by
$(U^2+V^2)^2/(4UV(U^2-V^2))$ in lowest terms. Its numerator lies between
$U^4$ and $4U^4$. Iterate and use the canonical height limit, half the
logarithmic height of the abscissa divided by $4^k$ after $k$ doublings.
The fixed scaling by $s$ disappears in the limit. In particular every
nonzero double has positive height, since the middle root of a primitive
triple is at least 5. The latter follows from the associated nondegenerate
integer right triangle with that hypotenuse.

The group of doubles is therefore torsion-free. A dependent pair generates
a cyclic subgroup, giving the asserted representation with coprime indices
and generator $R$ itself a double. For each positive $r$ write
$$
 x([r]R)+js=\frac{Y_{rj}^2}{B_r^2},\qquad
 j=-1,0,1,\qquad \gcd(Y_{rj},B_r)=1 ,
$$
using positive integers. Put $T=Y_{10}$, $b_0=s B_1^2<T^2$ and
$U_r=B_r/B_1$. For any prime $p$, the points with $p^h$ dividing the
root denominator, together with the identity, form a subgroup for $h\ge1$.
This is the formal group filtration in the parameter $-x/y$, whose
valuation at a pole is $-v_p(x)/2$. It follows by Bézout that
$\gcd(B_m,B_n)=B_1$ and that $U_j\mid U_r$ for $j\mid r$.

The two selected rows together have gcd one. An odd common prime would
divide both steps and $E$, since the row indices differ by 1 or 2.
Consequently $t=\operatorname{lcm}(B_m,B_n)$, the row gcds are $U_n,U_m$
in that order, and
$$
 b=b_0(U_m U_n)^2,\qquad
 |X_{ij}|=U_n Y_{mj},\quad |X_{i'j}|=U_m Y_{nj}.
 \tag{3}
$$
In particular both $U_m$ and $U_n$ are prime to 6.

To see that $m,n$ are prime to 6 as well, scale $R$ to the integral
point $S$ on $\mathcal E_{b_0}$ with abscissa $T^2$. The root denominator
of $[r]S$ is $U_r$. At 2 and 3 the reduction of $S$ is a nonidentity
smooth point on $y^2=x^3$, whose smooth group has order 2 and 3
respectively. A multiple by that prime reduces to the identity and hence
has that prime in its denominator. One may also obtain this directly
from $x([2]S)$ and $\psi_3(S)=3T^8-6 b_0^2 T^4-b_0^4$ in the
division formulas below.

For each column $j$, the gcd in (3) is $\gcd(Y_{mj},Y_{nj})=Y_{1j}$.
For the second equality take any prime $p$ of one of these numerators.
Then $p\nmid 2s$, as above. At this good prime the condition $p^h\mid Y_{rj}$
is precisely that $[r]R$ reduce to the two-torsion point $(-js,0)$
modulo $p^h$. Indeed at that point the other two linear factors of the cubic
are units, so the ordinate has valuation $v_p(Y_{rj})$ and the difference
of abscissas has twice that valuation. Since both indices are odd,
$R$ reducing to this point suffices. Conversely a Bézout combination of
$m,n$ giving 1 has odd coefficient sum, so reduction of both multiples to
this point forces the same for $R$. In the full grid the gcd in each
column is unchanged on adjoining the third row, since its square is
determined from the other two by the progression and the roots are odd.

Let $G_j=\gcd(x_j,y_j)$ for $j=a,c,d$, and put $B=\gcd(x_b,y_b)$
in the full case and $B=1$ otherwise. We just proved $G_a=T$. In fact
$$
 G_c=G_d=1 .
 \tag{4}
$$
Otherwise a prime of one of these gcds divides $e$ with $a=\pm b\ne0$
in the residue field. The selected points on $\mathcal E_b$ then reduce
to distinct nonzero points of order two, because their abscissas are
distinct among $0,\pm b$. The relation $[n]P_i=\pm[m]P_{i'}$ contradicts
oddness at this good prime. This proves part 1.

## 2. Individual prime divisors of the indices

Here we use the standard division polynomials and formal group facts in
[Silverman][aec], Chapters III (Exercise 3.7 and the degree of $[r]$),
IV and VII. On $\mathcal E_{b_0}$ the division formula for $x([r]S)$
has numerator $\phi_r(T^2)$ monic in $T^2$ of degree $r^2$, and
denominator $\psi_r(S)^2$. There is no cancellation. At good primes
the reduced abscissa map still has degree $r^2$ by descent of $[r]$
through the degree-two map $x$, including in characteristic dividing $r$.
At primes dividing $2b_0$, the numerator is congruent to $T^{2r^2}$,
a unit. Indeed its lower terms are divisible by $b_0^2$ by homogeneity
in $x,b_0^2$ of weights $1,2$, and $2\mid b_0$. Thus $U_r=|\psi_r(S)|$.
For odd $r$, the same homogeneity gives
$$
 \psi_r(S)\equiv r T^{r^2-1}\equiv r\pmod 8 .
 \tag{5}
$$

Every prime of an outer row gcd makes $2$ a square in its residue field.
The row vanishes there, $e$ is a unit by primitivity, and its opposite
row has middle value $2E$. If $U_m$ is an outer row gcd, apply (5) at
each prime $\ell\mid m$. Every prime of $U_\ell\mid U_m$ is $\pm1\bmod8$,
so $\ell\equiv\pm1\bmod8$. This proves the index assertion, since the
gcd of the row of index $n$ is $U_m$.

### The two outer indices together

Suppose both selected rows are outer. Put $L=U_mU_n$, which is
coprime to $e$ by primitivity. Their middle values give
$$
 2e^2=L^2\big(x([m]S)+x([n]S)\big)
 =\phi_m(T^2)\psi_n(S)^2+\phi_n(T^2)\psi_m(S)^2.
$$
The last expression is congruent to
$(m^2+n^2)T^{2(m^2+n^2-1)}$ modulo $b_0^2$ by the same homogeneity
as in (5). Since $\gcd(e,b)=\gcd(e,b_0)$ and $T$ is prime to $b_0$,
we obtain $\gcd(e,b)^2\mid m^2+n^2$.

At the primes of $T$, translate $S$ by $(0,0)$ to $S'$ with
$x'=x(S')=-b_0^2/T^2$. For odd $r$, translation commutes with
multiplication by $r$. In the local rings at these primes we have
$$
 \frac{x([r]S)}{T^2}
 =\frac{\big(\psi_r(S')/(x')^{(r^2-1)/2}\big)^2}
         {\phi_r(x')/(x')^{r^2}}
 \equiv r^2\pmod{T^4}.
$$
Indeed the lower terms contain $b_0^2/(x')^2=T^4/b_0^2$ and the
denominator is a unit. Thus $2(e/T)^2\equiv L^2(m^2+n^2)\bmod T^4$.
Since $T\mid e$, this gives $\gcd(e/T,T^2)^2\mid m^2+n^2$.
The two divisors are coprime because $\gcd(T,b)=1$ by primitivity.
Their product is odd, so it actually divides $(m^2+n^2)/2$.
In a full square the middle-row gcd divides $\gcd(e,b)$, proving
the bound in the statement.

## 3. Lower bounds from the two rows

Write $L$ for the product of the two outer row gcds, $K=BL$ and
$M=\max(m,n)$. We have
$$
 e\ge 2^{-5/6} T^{M^2},\qquad
 K\ge U_m U_n>2^{1/4} e^{3/4}/T .
 \tag{6}
$$
The first follows from (2), canonical height scaling by $M^2$ and
$Y_{M0}\le\sqrt2 e$. For the second, some selected middle root has size
at least $e$ (the center itself, or the larger outer middle). In a
primitive progression with middle root $Y$, write the endpoint roots
as $u+v,u-v$, $u>v>0$. Then $u^2+v^2=Y^2$, $u\ge Y/\sqrt2$ and
$v^2=(Y-u)(Y+u)>Y$. The step $2uv$ therefore exceeds $\sqrt2 Y^{3/2}$.
Rescaling by an integer gcd only strengthens this inequality in terms
of the rescaled middle root. Thus $b>\sqrt2 e^{3/2}$, and (3) proves (6).
In the outer case $K$ can be replaced by $L$ in the second bound.

Use natural logarithms and abbreviate
$$
 H=\log e,\quad \alpha=\log T,\quad \beta=\log B,\quad
 w=\tfrac14\log(B K^3/e^2).
$$
Two consequences that keep track of the constants are
$$
 w>\left(\frac{M^2}{16}-\frac34\right)\alpha+
 \frac{\beta}{4}+\frac{13}{96}\log 2,\qquad
 w>\frac{\alpha}{2}.
 \tag{7}
$$
Indeed $M\ge5$ since the indices are distinct and prime to 6.
For two outer rows $M\ge7$, so using $L$ in (6) also gives
$$
 w>\alpha+\beta,\qquad L^3>e^2T^2 .
 \tag{8}
$$

## 4. Measuring the four sign patterns

For each $p^k\parallel e$ choose one prime of $\mathbb Z[\mathrm i]$
above $p$ and let $n_j$ be the valuation of $z_j$ there. Such primes
split since at least one of the opposite pairs is nonzero modulo $p$
and exhibits a square root of $-1$. Indeed any two offsets in
$a,b,c,d$ determine $a,b$ modulo an odd prime. The two conjugate
valuations of $z_j$ are opposites, and
$$
 |n_j|=k-v_p(G_j)
$$
by taking the gcd of the two integer coordinates of $e z_j$. Use
$G_b=B$ when present. Thus $|n_c|=|n_d|=k$, and at primes of $B$ we
also have $|n_a|=k$. Set $s_j=n_j/k$ and $\beta_p=v_p(B)$.

For any two distinct labels $j,l\in\{a,c,d\}$ we claim
$$
 \left|\sum_{p\mid e}(k+\beta_p)s_j s_l\log p\right|<\log(e/K).
 \tag{9}
$$
This is where using both the row gcds and the prime factors of the
center matters. Let $D_\pm$ be the primitive coordinate denominators of
$z_j z_l^{\pm1}$. These have exponents
$|n_j\pm n_l|=k(1\pm s_j s_l)$, since at least one index is extreme.
The denominator formula follows either from the Gaussian valuations
or the primitive Pythagorean parametrization. Define
$$
 N_+=D_+|\operatorname{Re}(z_j z_l)|,\qquad
 N_-=D_-|\operatorname{Im}(z_j/z_l)|.
$$
Then $0<N_\pm<D_\pm$, since a vanishing real or imaginary coordinate
of either product would give equal absolute offsets. Each numerator
is coprime to its denominator. The addition formula gives
$$
 2N_+N_-=|j-l|\in\{b,2b\},\qquad D_+ D_-=e^2 .
 \tag{10}
$$

The row gcds in $K$ are pairwise coprime by primitivity. At a prime
power $q^v$ of an outer row gcd, $e$ is a unit and
$z_a^2,z_c^2,z_d^2$ all reduce to the same $\pm\mathrm i$ modulo $q^v$.
Indeed a whole outer row vanishes, and all three real numerators vanish
with it. Thus $(z_j/z_l)^2\equiv1$ and $(z_j z_l)^2\equiv-1$.
Thus each ratio equals its inverse modulo $q^v$ and each product
equals the negative of its inverse. Hence $L$ divides both $N_-$ and
$N_+$.

At $p\mid B$, the step $b$ has valuation at least $2\beta_p$. If
$s_j s_l=1$, the denominator $D_+$ contains $p$, so all this divisibility
goes to $N_-$ by (10). For $s_j s_l=-1$ it goes to $N_+$. Hence
$$
 D_\pm>L\prod_{p\mid B}p^{\beta_p(1\mp s_j s_l)} .
$$
Taking logarithms proves (9). Multiplying also gives $K<e$.

Orient each Gaussian prime so that $s_c=1$, and write $u=s_a$,
$\delta=s_d\in\{1,-1\}$. For $\sigma,\tau\in\{1,-1\}$ give the sign
pattern $(\sigma,\tau)$ weight
$$
 W_{\sigma,\tau}=
 \sum_{p\mid e}\frac{(1+\sigma u)(1+\tau\delta)}4
                  (k+\beta_p)\log p .
$$
Expansion and (9) give
$$
 W_{\sigma,\tau}>\tfrac14(H+\beta-3\log(e/K))=w .
 \tag{11}
$$

For a fixed pattern let $J$ be the log of the product of
$p^{|n_a|}$ over its primes, meaning $\sigma u>0$ and $\delta=\tau$.
The four products are pairwise coprime and multiply to $e/T$.
For $\delta=\tau$ the contribution to $W_{\sigma,\tau}$ from the
$k$ term, in units of $\log p$, is
$$
 (k-|n_a|)/2+\mathbf 1_{\sigma u>0}|n_a|.
$$
The additional $\beta_p$ term can contribute only at a prime of
this pattern with $|n_a|=k$. Therefore
$$
 J+\min(J,\beta)\ \ge W_{\sigma,\tau}-\alpha/2
 > H/16-5\alpha/4+\beta/4+\tfrac3{16}\log 2 .
$$
For $M\ge7$, (6) gives $H/16-5\alpha/4+\tfrac3{16}\log2
>29H/784$. Since $\min(J,\beta)-\beta/4\le3J/4$, we have
$J>29H/1372>H/48$. For two outer rows we can use $L$ in (6),
replacing $\beta/4$ on the right by $\beta$. This gives
$J>29H/784>H/28$.

For $M=5$ the index restriction forces a middle row of index 1 and
an outer row of index 5. Thus $B=U_5$ and (6) gives
$\beta>3H/4-\alpha+\tfrac14\log2$. Consequently
$2J>H/4-3\alpha/2+\tfrac14\log2>19H/100$ by the first part of (6).
This proves the quantitative assertion in all cases.

For each fixed $\tau$ this gives two different values of $u$.
The rows $(u,1,\delta)$ therefore span three dimensions, proving part 2.

## 5. The fourth phase for a full square

Suppose a multiplicative relation exists. By part 2 it must involve
$z_b$. Taking valuations gives rational constants $x,y,z$ with
$$
 s_b=x u + y + z\delta
 \tag{12}
$$
at every prime. We may negate both sides, writing $v=\pm s_b$ for the
left side, so that the coefficient $x$ on the right is nonnegative.

### Two outer rows

Here $L=U_m U_n$. The column $b$ cannot have the same signs, up to
a global reversal, as any $j\in\{a,c,d\}$ wherever both are nonzero.
Otherwise some $z_b z_j^{\pm1}$ has denominator $B G_j\le BT$,
by subtracting absolute valuations. At primes of $L$, its square has
zero real part modulo the entire row gcd, since $z_b^2\equiv\pm1$
there and $z_j^2\equiv\pm\mathrm i$. The real part is nonzero over
$\mathbb Q$, since otherwise a rational circle point would have square
$\pm\mathrm i$. Thus $L\le (BT)^2$. This contradicts $BL<e$ and (8).

For each fixed $\delta$, the occurrence of both signs of $u$ implies
$|y+z\delta|\le1$. If $x\ge1$ then $v$ has the sign of $u$ whenever
both are nonzero. For $|u|=1$ this follows from the bound just given.
For $|u|<1$ we have $|v|=1$ by primitivity and the sign follows from
(12). This was just excluded. Hence $0\le x<1$.

Consider the four values $f_{\sigma,\tau}=x\sigma+y+z\tau$. On the
primes of pattern $(\sigma,\tau)$ with $\sigma u>0$, any nonzero
$v$ has the sign of $f_{\sigma,\tau}$. For a partial $u$ this holds
because $|v|=1$ and $x<1$. If $u=0$ then $|v|=1$ and the signs agree
for either completion. If a value $f_{\sigma,\tau}$ is zero it can
be assigned either sign, since all its actual rows have $v=0$.

Any sign table with product $+1$ on four entries is, up to negation,
one of $1,\sigma,\tau,\sigma\tau$. The first three would align $b$
with $c,a,d$ respectively, already excluded. The last is impossible
since $f_{+,\tau}-f_{-,\tau}=2x$ has the same sign in both columns
when $x>0$. If $x=0$ a zero can be assigned a sign constant within
each column. In all cases we can either obtain an excluded alignment
or choose signs $\epsilon_{\sigma,\tau}$ with product $-1$.

The alternating sum with coefficients $\sigma\tau$ is zero for $f$ and
has absolute value 2 for $\epsilon$. Hence
$$
 2w < \sum_{\sigma,\tau} W_{\sigma,\tau}
           \left|1-|f_{\sigma,\tau}|\right| .
$$
For each prime the average of $|\sigma-u|$ with the weights
$(1+\sigma u)/2$ is $1-u^2$. The triangle inequality and (12) bound
this last display's right side by
$$
 \sum_{p\mid e} (k+\beta_p)\log p\,
      \big(1-|v|+x(1-u^2)\big)
 \le 2\beta+2\alpha .
$$
Indeed $k(1-|v|)=\beta_p$, and $\beta_p=0$ wherever $1-u^2\ne0$.
This contradicts (8).

### A middle and an outer row

Let $[n]R$ be the middle point, $[m]R$ the outer one, up to signs.
Then $B=U_m$ and $e=B Y_{n0}$. We claim
$$
 \gcd(B,Y_{n0})=1,\qquad
 \sum_{p\mid T} k\log p \le \alpha+\log n .
 \tag{13}
$$
A common prime in the first assertion would be odd, prime to $s$,
with $[m]R$ reducing to the identity and $[n]R$ to $(0,0)$ on
$\mathcal E_s$. This is inconsistent with odd $m$. In particular
$s_b=0$ throughout the support of $B$, and $|s_b|=1$ elsewhere.

At $p\mid T$, $R$ reduces to $(0,0)$ with depth $v_p(T)$, and
$[n]R$ does so with depth $v_p(T)+v_p(n)$. To see this, translate by
$(0,0)$ and use oddness of $n$. In the formal parameter $-x/y$,
multiplication by a unit integer preserves positive depth, and
$[p](t)=pt+O(t^3)$ increases it by one. The quadratic term is absent
because inversion negates the parameter. Since $p\nmid B$ this gives
$k=v_p(T)+v_p(n)$ and proves (13).

Every pattern in (11) has a prime outside $T$. In fact, for $M\ge7$,
(7) gives $w>\alpha+\log M$, using
$(M^2/16-7/4)\log 5>\log M$ for $M\ge7$ (check at 7 and differentiate).
For $M=5$, $n=1,m=5$ by the index restriction. Here $B=U_5$,
so $\beta>3H/4-\alpha+\tfrac14\log 2$ by (6). Inserting this
into $w>H/16+\beta/4-3\alpha/4+\tfrac3{16}\log 2$ gives $w>\alpha$.
In both cases apply (13).

Consequently every $f_{\sigma,\tau}$ takes a value in $\{-1,0,1\}$,
with $u=\sigma$ at the prime just found. Since its alternating sum
vanishes, the table is identically zero, a signed copy of $1,\sigma$
or $\tau$, or a half-sum of two distinct signed members of that list.
For the last assertion, two nonzero entries can be adjacent or opposite
and their relative sign is fixed by the alternating sum. Four nonzero
entries have product $+1$ and the alternating pattern is excluded.
These descriptions determine the three coefficients uniquely, hence
hold as linear forms on all the actual rows, even at partial $u$.

The zero and single-column cases force a zero or repeated absolute
offset. The half-sum would give $2n_b=\pm n_j\pm n_l$ for two distinct
$j,l\in\{a,c,d\}$ at all primes. We give the short exclusion for this
placement to make the proof independent of any classification.

### The doubled column

The following argument specializes [Long's doubled-coefficient
calculation][double]. Choose signed roots of all pairs congruent to
1 modulo 4. Then every $z_j^2$ is 1 modulo 4 in the Gaussian rationals
integral at 2. Equality of Gaussian valuations therefore implies the
phase identity $(z_b^2)^2=(z_j^2)^{\pm1}(z_l^2)^{\pm1}$ with unit 1.
After inversion the two phases on the right are
$e^{\mathrm i(w_0+\theta)},e^{\mathrm i(w_0-\theta)}$, with
$z_b^2=e^{\mathrm i w_0}$. Both $e^{\mathrm i w_0}$ and
$e^{\mathrm i\theta}$ are squares of rational circle points.

The additive relation on these three labels has form
$$
 \sin(w_0+\theta)\ \pm\ \sin(w_0-\theta)=t\sin w_0,\qquad |t|=1,2 .
$$
Here $|t|=2$ for the two edges and $|t|=1$ otherwise. Neither
$S=\sin\theta$ nor $\cos\theta$ vanishes by distinctness. The plus
case forces $\cos\theta=t/2$, impossible for a rational circle point
with both coordinates nonzero. The minus case gives
$\tan w_0=\pm2S/t$. Both $1-S^2$ and $1+4S^2/t^2$ are squares.
For $|t|=2$ this gives a right triangle of square area, since the
three squares $1-S^2,1,1+S^2$ are in progression with square step,
contrary to Fermat. For $|t|=1$, $X=-4S^2$ gives a point of nonzero
ordinate on $Y^2=X(X-1)(X+4)$. Translation $X'=X-1$ gives
$Y^2=X'(X'+1)(X'+5)$, which has only two-torsion and the identity
by the [descent in §1](../prime-support/three-block-squarefree.md).
This proves part 3.

## Sources and scope

The elliptic formulation is the classical Robertson–Bremner one.
[Bąk][bak] studies the two triples of elliptic points and their height
pairings. His [two-point reduction][pair] uses a common generator and
residue restrictions at denominator primes. The [dyadic conditions][dyadic]
restrict the whole indices modulo 8. Here the primitive progression of
gcds and the divisibility of the denominators at **all divisors** of an
index let us use individual prime factors.

The weighting in (9)–(11) uses ideas from Long's [four-factor
identity][blocks] and [bounds on outer gcds from phases][short].
The additional weight $v_p(B)$ in (9) comes from the allocation of the
*unreduced* step to the two factors in (10). The conclusion distinguishes
two-point dependence from a relation with three nonzero coefficients.
It makes no exclusion of the latter. This comparison is bounded and
does not establish priority.

[halving]: https://arxiv.org/abs/1702.02255
[bak]: https://aixiv.online/html/2612.02222v1
[aec]: https://doi.org/10.1007/978-0-387-09494-6
[pair]: https://github.com/i-kacba/effective-heights-lean/blob/b8f49c71a80357d0e01e9489b1b61c3d94145151/squares/sector23/PART2.md#7-explicit-residual-curves-for-all-two-support-profiles
[dyadic]: https://github.com/i-kacba/effective-heights-lean/blob/b8f49c71a80357d0e01e9489b1b61c3d94145151/squares/profiles/PART3.md
[double]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#a-doubled-coefficient
[blocks]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/block-factors.md
[short]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-gcd.md
