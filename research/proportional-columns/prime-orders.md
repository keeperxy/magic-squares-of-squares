# Orders at the center primes

**Proposed results, 2026-12-27.** This is unrefereed AI-generated
mathematics. All indices and prime powers are unrestricted except
where indicated.

Keep $n,m,d=n-m$ and $h$ as in the
[four-orientation theorem](orientations.md). We give consequences
of the comparison there, using the order of an element modulo a
center prime. Here $n\ge3$.

* If the smaller column is a corner, at least three of the four
  orientation products are supported entirely on primes
  $1\bmod 2^{3+v_2(n)}$.
* If the smaller column is an edge, every center prime admits 2
  as a fourth power. At least two of the orientation products
  are supported entirely on primes $1\bmod 2^{3+v_2(n)}$.
* At least five different center primes are necessary if $n\ge4m$,
  and at least six if $n\ge9m$.
* For every odd prime $l\mid n$ satisfying
  $l(2d^2-d)\ge2n^2$, at least two different center primes must be
  $1\bmod l^{v_l(n)}$. At least three are required if the smaller
  column is a corner. The inequality holds for **every** odd prime
  of $n$ when $n\ge4m$.

## 1. The two sides of an equal-coefficient pair

Take any two maximal columns whose offsets add or subtract to the
smaller offset or twice that offset. They always exist. If the
smaller column is a corner, all three pairs of maximal columns
qualify. Otherwise use the two corners.

Choose the two phases without unit signs, of the form
$(\alpha_j/\bar\alpha_j)^{2n}$. Invert a phase if necessary so
the two imaginary parts have **difference** equal to the indicated
multiple of the smaller offset up to sign. Call $H,J$ the products
of $p^{v_p(h)}$ on the sides where their valuations agree and
disagree, respectively. Each is the product of two nonempty
orientation products by the [four-orientation theorem](orientations.md).
In particular both have at least two different prime divisors.

The proof of [inequality (2)](orientations.md#1-signs-and-two-inequalities)
gives Gaussian integers $\beta,\gamma$ coprime to their respective
conjugates, of norms $H,J$ respectively, with
$$
     H^{2d}\mid\Im(\gamma^{4n}),\qquad
     J^{2d}\mid\Re(\beta^{4n}),\qquad
     H^d<J^n,\qquad J^d<H^n .                                \tag{1}
$$
Indeed at the common poles the quotient is congruent to 1. On
the other side, inverting one phase changes subtraction to addition,
so the quotient there is congruent to $-1$. Neither coordinate in
(1) vanishes.

For $p\mid J$ the reduction of $(\beta/\bar\beta)^{4n}$ is $-1$.
Thus the order of $\beta/\bar\beta$ has 2-part $2^{3+v_2(n)}$,
which divides $p-1$ since $p$ splits. With a smaller corner the three
maximal phases can be oriented so all their pairwise differences
qualify simultaneously. Indeed their signed offsets are $a,a+b,a-b$
with $b$ the smaller one. Every relative sign pattern except the
all-agreeing one contains a disagreement.

With a smaller edge, take the other edge and either corner. The
corresponding relation has coefficient ratio 2 since their offsets
are twice a corner plus or minus the smaller edge. As in the
[edge comparison][edge], at any $p\mid h$ orient both phases to have
a common pole. Their quotient is congruent to $\pm2$ at that prime.
Here the quotient is a fourth power since the two full columns differ
only by sign switches at some of the primes. We already have
$p\equiv1\bmod8$, so $-1$ is a fourth power too. In particular
$p\ge73$, since $2^4\equiv-1\bmod17$ and $2^{10}\equiv-1\bmod41$.

## 2. Four coprime factors

Write $\gamma^n=U+iV$. Then
$$
                   H^{2d}\mid 4UV(U-V)(U+V).
$$
The four factors after the 4 are coprime away from 2 since $U,V$
are coprime. Let $k$ count those divisible by at least one prime
of $H$. Their product in absolute value is at most $2 J^{kn/2}$,
using $U^2+V^2=J^n$. Thus $H^{2d}\le 2 J^{kn/2}$. Raising to the
power $2d$ and using $J^d<H^n$ gives
$$
               H^{4d^2-kn^2}<4^d,\qquad
                     k>\frac{4d^2-d}{n^2},                  \tag{2}
$$
since $H\ge5$. There are at least $k$ distinct primes in $H$ and
at least two more in $J$. For $d\ge3n/4$, $4d^2-d\ge2n^2$.
For $d\ge8n/9$ and $n\ge9$ we have $4d^2-d\ge3n^2$.
This proves the two bounds on the number of primes.

## 3. Odd prime powers of the larger index

Take either side in (1), naming it $H$ and its complement $J$,
interchanging the previous names if needed. For a fixed sign
$\eta=\pm1$ we have
$$
            (\gamma/\bar\gamma)^{4n}\equiv\eta
                     \pmod{p^{2d v_p(h)}} \quad(p\mid H)
$$
at a place above each such $p$, with $N(\gamma)=J$.
Let $a=v_l(n)>0$ for an odd prime $l$. Suppose no $p\mid H$
is $1\bmod l^a$. Then
$(\gamma/\bar\gamma)^{4n/l}\equiv\eta\bmod p$ there. Indeed
its order is prime to $l$ because $l^{a-1}$ in the exponent kills
the $l$-part of the residue group. Raising to $l$ gives $\eta$,
and $\eta^l=\eta$.

Lifting this last power loses exactly $v_p(l)$ in the valuation
of the difference from $\eta$. Thus, using one coordinate of
$\gamma^{4n/l}$ as in (1),
$$
               H^{2d}<l^{[l\mid H]} J^{2n/l},
$$
where brackets give 1 when the condition holds and 0 otherwise.
Since $l^{[l\mid H]}\le H$ and $J^d<H^n$, this implies
$l(2d^2-d)<2n^2$. Under the stated hypothesis each side therefore
has a prime $1\bmod l^a$.

With a smaller corner this applies to all three partitions, so
the primes $1\bmod l^a$ meet every union of two of the four
orientation products. They must occur in at least three different
products.

[edge]: ../prime-support/edge-norm.md#1-the-two-comparisons

## 4. Exact lifting at a center prime

We obtain an effective upper bound on the indices in terms of **the
base $h$** of the center root $e=h^n$. All logarithms are natural.
$$
            d<\frac{h^{1/4}}4,\qquad
            n<\frac{\sqrt h\log h}{48}.                        \tag{3}
$$
In the range $m/n\le4/5$ one also has
$$
                          h>(3d)^6 .                           \tag{4}
$$
Thus the dependence on the unknown indices can be bounded before
choosing the exponents in the center. These inequalities give no
absolute upper bound on $h$.

In the notation of §3 let $p\mid H$, $g=v_p(h)$ and
$z=\gamma/\bar\gamma$. The original comparison is exact:
$$
         2dg=v_{\mathfrak p}(z^{4n}-\eta)
             =v_{\mathfrak p}(z^{p-1}-1)+v_p(n).               \tag{5}
$$
Here $\mathfrak p$ is a place over $p$, with $v_{\mathfrak p}(p)=1$.
Indeed the two oriented maximal phases $U,T$ have poles of order
$2ng$. The expression
$$
  (U-U^{-1})-\eta(T-T^{-1})=(U-\eta T)(1+\eta/(UT))
$$
has valuation exactly $-2mg$ since it gives the smaller offset or
twice that offset, in the same normalization. The last factor is
a unit. Division by $T$ proves the first equality. Squaring the
power $z^{4n}$ preserves the order of its difference from its
residue sign. The residue order of $z$ divides both $8n$ and $p-1$.
Lifting from that order gives the second equality.

In particular let $p$ be the **largest** center prime. If $p\mid n$,
the argument of §3 with $l=p$ applies on both sides of the partition
since no center prime is $1\bmod p$. Multiplication gives
$h^{2(d-n/p)}<p$, hence $d\le n/p$ by integrality. Thus for $pd>n$
the entire order $2dg$ in (5) must already occur in $z^{p-1}-1$.
In particular this holds whenever $73d>n$ by §1.

### Bounding the gap

Let $p$ now be the **smallest** center prime and
$\lambda=v_{\mathfrak p}(z^{p-1}-1)$. Put $k=(p-1)/4$. Among
the four Gaussian units one has $z^k\equiv\epsilon\bmod
\mathfrak p^\lambda$, since they are distinct modulo $p$ and
their linear factors multiply to the fourth-power difference.
Write $\gamma^k=U+iV$. Then $p^\lambda$ divides one of
$U,V,U+V,U-V$. None is zero by disjoint support, so
$$
               p^\lambda\le\sqrt2\,J^{(p-1)/8}.
$$
Both sides of the partition have at least two prime divisors, giving
$J\le h/p^2$. By (5),
$$
       2d\le\frac{p-1}{8}\left(\frac{\log h}{\log p}-2\right)
                     +\frac{\log(\sqrt2\,n)}{\log 5}.          \tag{6}
$$
The first summand is increasing in $p$ on $[5,h^{1/4}]$.
Indeed $(x-1)/(x\log x)$ decreases and is less than $1/2$ at 5.
Consequently the derivative of
$(x-1)(\log h/\log x-2)$ is positive there.

Write $u=h^{1/4}$. Then $p\le u$, and $u>22$ by the prime
restrictions in §1. Substitution in (6) gives
$$
               2d\le (u-1)/4+\log_5(\sqrt2\,n).               \tag{7}
$$

### Bounding the larger index

Return to the four orientation products $A,B,C,D$. By
[inequality (3) for a triple](orientations.md#1-signs-and-two-inequalities),
both $|\log(AB/CD)|$ and $|\log(AC/BD)|$ are less than
$(\log4+d\log h)/(n+m)$. Their maximum is
$|\log(A/D)|+|\log(B/C)|$. Since $A,D$ are coprime integers
greater than one and both $1\bmod4$, they differ by at least 4.
Consequently
$$
 |\log(A/D)|\ge\frac{2|A-D|}{A+D}
       \ge\frac4{\sqrt{AD+4}}>\frac7{2\sqrt{AD}},
$$
using $AD\ge25$. The first inequality follows by integration or
differentiation. Apply the same bound to $B,C$ and use the arithmetic
and geometric means. This proves
$$
              n+m<\frac u7(\log4+4d\log u).                  \tag{8}
$$

In particular $n<du\log u$, so $\sqrt2\,n<du^2$. If $d\ge u/4$,
(7) would imply
$$
                2d-\log_5 d<(u-1)/4+2\log_5 u.
$$
The left side increases for $d\ge u/4$, so this requires
$(u+1)/4<\log_5(u^3/4)$. The reverse inequality holds at 22
and its left side grows faster for $u\ge22$. This proves the
first bound in (3). For the second, combine $2n=n+m+d$ with (8)
to get
$$
 n<\frac{u^2\log u}{14}+\frac{u\log4}{14}+\frac u8
   <\frac{u^2\log u}{12},
$$
where $u>22$ suffices for the last inequality.

### When six primes are forced

For $m/n\le4/5$ the [square-root sign theorem](roots.md) gives
$p\le h^{1/6}$. The finite exclusion through $n=9$ and coprimality
give $d\ge3$ since $n\le5d$ and $d=2,n=10$ are incompatible.
Substitute $h^{1/6}$ into (6) to obtain
$$
              h^{1/6}\ge 4d+1-2\log_5(5\sqrt2\,d)>3d .
$$
For the second inequality, $d+1>2\log_5(5\sqrt2\,d)$ at $d=3$
and the difference increases thereafter. This proves (4).
