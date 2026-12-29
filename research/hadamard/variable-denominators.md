# The signed classes at a vertex of small denominator

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the notation of [the common divisor theorem](common-parts.md)
for a primitive magic square of nine distinct positive squares.
No bound on the center or restriction on its support is assumed.

**Theorem.** Every vertex whose reduced
denominator satisfies $1<n\le10^8$ has one of the following
reference signatures. Here $d_j$ is the positive squarefree part of the central pair gcd
at $j=a,b,c,d$. The four $g_i$ are signed squarefree classes of
the outer root gcds, in midpoint order $+a,-a,+b,-b$. In each
reference exactly one corner is designated as inactive, say $a$
or $b$. The other three central classes are one, and the inactive
one is $D=\operatorname{sf}(n)$. This allows $D=1$.

After the symmetries in §1 write $U=U_s=(A+\mathrm i B)/n$.
For any base $w=(A_0+\mathrm i B_0)/n_0$ in reduced form write
$u=\operatorname{sf}(A_0+B_0),\ v=\operatorname{sf}(A_0-B_0)$,
where $\operatorname{sf}$ keeps the sign of a nonzero integer.
The full list is
$$
\begin{array}{c|c|c|c}
  \text{base} & \text{inactive} & s & (g_1,g_2,g_3,g_4)\\ \hline
  w=U & a & ++++,\ ++--,\ +-+- & (1,1,u,v)\\
  w=U & b & +-+-,\ +--+ & (u,v,1,1)\\
  w=U & b & ++-- & (v,u,1,1)\\
  U=w^{-3} & a & +--+ & (1,1,u,v)\\
  U=w^{-3} & b & ++++ & (v,u,1,1)
\end{array}                                                     \tag{R}
$$
The last two rows have $n=n_0^3$. These conclusions concern
**square classes**. The grid itself need not equal any of the
degenerate examples used in §5.

**Consequences.** Exactly one axis has a square product of its
two root gcds. Both gcds on this axis are individually squares.
Indeed if $uv$ were a square up to sign, so would be
$K_0=A_0^2-B_0^2$. Then $|K_0|$, $\max(A_0^2,B_0^2)$
and $n_0^2$ would be three squares in progression with nonzero
square difference $\min(A_0^2,B_0^2)$, contrary to
[Fermat's descent](../four-prime-endpoints/signed.md#3-independence).
Also both central edge gcds must be squares and at most one
central corner gcd can be nonsquare. Thus any violation of these
conditions implies that **all eight denominators exceed**
$10^8$. In every case the [key comparison](variable-keys.md)
shows that **at most one** of the eight denominators can be
at most $10^8$.

## 1. Assigning the squarefree parts of the center slots

Use the notation of the [common divisor theorem](common-parts.md).
Exchange the two corner axes, reversing the $d$ slot, if the
chosen vertex has negative parity. Replace all four signs by their
negatives as necessary to put $s_a=1$. The row $s$ is then one of
$++++,++--,+-+-,+--+$. Write
$$
 U_s=\prod Z_j^{s_j}=(A+\mathrm i B)/n,
 \qquad A+\mathrm i B=(x+\mathrm i y)^2,
 \quad n=x^2+y^2,\quad K=(A+B)(A-B).
$$
Here $x$ is odd, $y$ even and $\gcd(x,y)=1$. We can use $x,y>0$
by reversing both offsets, which exchanges the positive and negative
lines on each axis. These symmetries preserve the hypotheses.

At $p^k\parallel e$ put $m_j=v_{\pi}(Z_j)$ at one place above $p$.
At least three slots have $|m_j|=k$, and $v_p(n)=|m\cdot s|$.
The central gcd in slot $j$ has order $k-|m_j|$. Its squarefree
part $d_j$ therefore occurs in a partition
$$
   d_a d_b d_c d_d=\operatorname{sf}(n),\qquad
   (d_j,d_{j'})=1\quad(j\ne j').
$$
Every prime of odd order in $n$ has a unique deficient slot, and
is assigned to that slot. For $p\equiv5\bmod8$ this must be $a$
or $b$. A deficient edge would make the other three cleared
offsets nonzero, including a unit square and twice that square
modulo $p$. For $p\equiv1\bmod8$ try all four slots.

The Gaussian integer $e Z_j/d_j$ is a square. Both prime orders
$k\pm m_j$ become even after removing $d_j$. The real part is odd
and the imaginary part even, so the possible unit is $\pm1$,
itself a square. For an odd $p\nmid e$ this gives
$$
  \chi_p^{\rm circ}(Z_j)=\chi_p(e)\chi_p(d_j),\qquad
  \chi_p^{\rm circ}(r+\mathrm i t)=\chi_p(2+2r),
$$
with value one at $-1$. Indeed the square root has norm $e/d_j$,
and $2+2r$ is four times its squared real part divided by $e/d_j$.
This gives the square character of the norm-one group, also at
inert primes.

For $p\mid e$ choose $i^2=-1$ modulo $p$ and let $h_j=m_j/k$
at a full slot, using the place corresponding to $\mathrm i=i$.
For the cleared integer roots $X_j=e x_j, Y_j=e y_j$ at this slot,
$$
  X_j\ne0,\qquad Y_j=-i h_j X_j,\qquad
  \chi_p(X_j)=\chi_p(1-i h_j)\chi_p(d_j).                    \tag{1}
$$
This uses the unit component $X_j+Y_j$ of $eZ_j$ and $p\nmid d_j$.

## 2. Outer assignments

In midpoint order $+a,-a,+b,-b$ let $g_i$ be the signed squarefree
class of the integer root gcd, replacing each odd-order prime $q$
by $q^*=(-1)^{(q-1)/2}q$. An odd prime of an outer gcd divides
$K$ and occurs on exactly one line. For each distinct $q\mid K$
assign $q^*$ to one line or omit it. Either axis can have no
assignments. By the common divisor theorem, if
$\chi_q(3)=-1$ then $v_q(L)=v_q(K)$. In this case an odd order
requires an assignment and an even order requires omission. An
omission can still represent a positive even order.

For every prime $p\mid n$ require
$$
  \chi_p(g_1g_2g_3g_4)=\chi_p(2),
  \qquad \chi_p(g_1g_2)=\chi_p(g_3g_4)=1\quad(p\equiv1\bmod8).
$$
The first follows from the [aligned classes](../aligned-curve/areas.md#1-removing-the-denominators),
since $p\mid e$ is split and $\chi_p(2L)=1$. To check the second,
use $Y_j=-i h_j X_j$, choosing either sign at a deficient slot
where both sides vanish. Divide the negative line on each axis
by the multiplier $-i h_j$ of its midpoint. This is a square
when $p\equiv1\bmod8$, and the result differs from the positive
line only in the signs of its endpoints. Flipping one endpoint
preserves the character by
$(2v+u+w)(2v-u+w)=2(v+w)^2$.
Choose the sign of $w$ to avoid vanishing on the right, possible
since $v=w=0$ would make all three roots zero.

At any prime away from an outer gcd, compute its character from the
[outer progression formula](outer-classes.md#1-signed-classes-on-the-four-outer-progressions)
using either nonzero $2v\pm(u+w)$ for endpoint roots $u,w$ and
midpoint $v$. All four characters are multiplied by the character
of a common rescaling of the integer roots. This argument uses no
fullness hypotheses.

## 3. The assigned primes

If $q$ is assigned then $q\nmid e$ and the vanishing line determines
$(a,b)$ modulo $q$ as $(-1,0),(1,0),(0,-1),(0,1)$, respectively.
The phase on the zero corner slot has order dividing four.
On the other three slots it has order eight. Since
$q\equiv\pm1\bmod8$, the first phase is a square in the circle
group. The last three have character
$$
 \epsilon_q=\begin{cases}
 1&q\equiv\pm1\pmod {16},\\
 -1&q\equiv\pm7\pmod {16}.
 \end{cases}
$$
This follows from the cyclic group order $q-\chi_q(-1)$.
Thus the three active values $\chi_q(d_j)$ must agree, and the
inactive value is that common sign times $\epsilon_q$.
Even for an omitted prime forced to have positive even order,
at least one of the two axis choices must pass this test.

For an assigned prime check all 32 root choices at its indicated
offsets, using $0,\pm1,\pm\sqrt2$ as appropriate. Require the exact
phase product $U_s$ and the three nonvanishing line characters.
The common character of the scale is
$\chi_q(e)=\chi_q^{\rm circ}(Z_a)\chi_q(d_a)$.
The extra checks for omitted primes are specified in §7.

## 4. Auxiliary primes and poles

At each odd prime $p\le601$ outside $nK$ the following two branches
give a table independent of the height. The columns are indexed by
$x:y$ on the projective line, $s$, and the three characters of
$d_a d_j$ for $j=b,c,d$. The output is a mask of the possible
four signs $\chi_p(d_a g_i)$.

* If $p\nmid e$, enumerate every possible $(a,b)$ and every
  normalized root pair above each of $a,b,a+b,a-b$.
  Require the prescribed phase product. The ratio of circle
  characters of slots $a,j$ fixes the indicated column.
  Multiply the line characters of the normalized roots by the
  circle character of $Z_a$.
* If $p\mid e$ then $p$ splits and $m\cdot s=0$. All slots are
  full since three full entries cannot be canceled by a deficient
  one. Thus $h=m/k$ is one of the other three rows up to sign.
  Scale the cleared positive-side roots to $(1,u,v,w)$, where
  $u^2=t,v^2=1+t,w^2=1-t$ and $t\notin\{0,1,-1\}$.
  Take all choices and recover the other four roots from (1).
  In the component $\mathrm i=i$, the required product is
  $\prod_j(X_j+Y_j)^{-h_js_j}$ in the scaled coordinates,
  since the common scaling cancels. Put
  $c_j=\chi_p((1-i h_j)X_j)$ in the same coordinates.
  Then $c_a c_j=\chi_p(d_a d_j)$ by (1), and multiplying the
  scaled line characters by $c_a$ gives the requested signs.

At $p^h\parallel n$ with $h$ odd the deficient slot $j$ has
already been specified. Take $i=-x/y$ modulo $p$, so
$m\cdot s=h>0$. Enumerate the three full signs $h_t$ and put
$T=\sum_{t\ne j}s_t h_t$. Since $|h-kT|<k$, necessarily $T=1$
or $T=3$ with $h\ge3$. At the deficient slot both roots vanish.
Up to scaling and independent signs, the positive-side roots in
the four respective cases $j=a,b,c,d$ are
$$
 (0,1,1,i),\quad(1,0,1,1),\quad
 (1,i,0,\sqrt2),\quad(1,1,\sqrt2,0).
$$
Take the negative-side roots from (1). Require the same implied
character of the scale from each full entry of (1). Test all four
actual outer characters with that scale. This is only a necessary
test, so no search over $k$ is needed.

## 5. Recognizing the reference signatures

For $w=(A_0+\mathrm i B_0)/n_0$ consider the degenerate grid
$a=0$, $b=\Im(w^2)$ with center root $n_0$. Its phases are
$(1,w,w,w^{-1})$. Indeed $A_0\pm B_0\equiv1\pmod4$ for our
choice of odd real part in the primitive Gaussian parameter.
The two constant lines have root gcds $|A_0\pm B_0|$,
and both other line gcds are one. The central gcds are
$n_0,1,1,1$. The row product is $w^{s_b+s_c-s_d}$, giving
the two cases with inactive $a$ in (R). Likewise $b=0$ gives
phases $(w,1,w,w)$ and product $w^{1+s_c+s_d}$. Substituting
either $w$ or $w^{-1}$ gives the stated choices with inactive $b$.

The six possibilities with $w=U$ are recognized directly from
the assignments to the primes of $A+B$ and $A-B$. The scan checks
that exactly six rows per primitive pair in total were omitted
as references after the early tests. In the cubed case,
$w=(u_0+\mathrm i v_0)^2/n_0$ up to conjugation, where
$u_0>0$ is odd, $v_0>0$ even, $\gcd(u_0,v_0)=1$.
The cubed parameter still has coprime coordinates by the split
prime factorization. To recognize these signatures it suffices to
list $n_0^3\le10^8$ and choose the conjugate giving $U=w^{-3}$
with $B>0$. The verifier compares the entire row, including the
four central and four outer classes.

## 6. The half test

After omitting the references the verifier checks directly
$|K|/|g_1g_2g_3g_4|\in\mathbf Q^{\times2}$. The denominator
represents the outer gcd product $L$ up to a square. Thus on the
[oriented main curve](half-support.md) there is a rational point
$2Q=R+P$.

Apply the [finite Gaussian list](ten-million.md#2-a-finite-list-for-the-half)
to $\delta(Q)$, with integer coordinates
$H=3n^2$, $C=4K$, $M=H^2+C^2$. No assumption that $n$ itself
is square enters here. In particular $\gcd(H,C)=1$, since $n$
is odd, $\gcd(n,K)=1$, and $3\nmid K$. The candidate generators
are $\mathrm i$, the distinct rational primes of $K$, and the
Gaussian prime factors of $H+\mathrm iC$. For a split $q\mid K$
the two valuation parities agree since $X$ is a unit whenever
$X\equiv H\bmod q$, and otherwise both are even. The norm has
even order at two by $Y^2=X\mathrm N(X-H-\mathrm iC)$ for
unit $X$, and by the dominant terms otherwise. Impose the
[odd local tests](signed-blocks.md#2-obtaining-a-half), omitting
the norm test at $q^2\mid K$. The factorization
$$
 M=\prod_{\lambda,\mu=\pm1}(3n+2\lambda A+2\mu B)
$$
reduces all integer factorizations to trial division below
$7\cdot10^8$. The program enumerates the complete binary kernel
of the resulting equations.

At split auxiliary primes, discard a test prime whenever the
center branch in §4 is nonempty or a denominator or good-reduction
test fails. For the other primes compute the
[half masks](ten-million.md#3-testing-the-half-simultaneously)
on every ordinary branch in §4. In the split group the component
$z_j\in\mathbf F_p^\times$ of $Z_j$ determines the entire
phase and the circle character equals $\chi_p(z_j)$. Use
$\chi_p(z_j)\chi_p(d_j)=\chi_p(e)$ for all four slots.
With $U$ prescribed the fourth phase is determined by the
first three. The two components of the Gaussian class are
compared with every possible abscissa of a half, including
the torsion and infinity values. A global candidate must pass
the simultaneous obstruction at every test prime. This eliminates
all but two rows without prescribing the valuations of the half
above $K$.

The two rows needing an additional condition have
$(x,y)=(4265,8984)$, $n=98,902,481$,
$(A,B)=(-62522031,76633520)$ and
$$
\begin{array}{c|c|c}
s&d&g\\ \hline
++++&(1,n,1,1)&(-139155551,14111489,1,1)\\
+--+&(n,1,1,1)&(1,1,14111489,-139155551).
\end{array}
$$
In each case $7\parallel K$ and the selected axis product in
[the half-support theorem](half-support.md#1-statement) has trivial
square class. It is $g_3g_4$ for the first row and $g_1g_2$ for
the second.
Consequently $v_7(\delta(Q))$ is even. Seven is inert, and none
of the other Gaussian generators has norm divisible by seven.
Of the eight candidates, exactly four have even order. Every one
of those four representatives $a+\mathrm i b$ has
$\chi_{101}(a+10b)=1$. At $p=101$ the half mask is $10$, with
bits $1$ and $3$ set when counted from bit zero. Both demand
$\chi_{101}(a+10b)=-1$. This excludes the last two rows.

## 7. Reproduction

The following commands build fresh tables, perform the two
disjoint denominator scans and check the survivors. The binary
table is an intermediate file for use on the same machine.

```sh
g++ -std=c++20 -O3 variable_build.cpp -o variable_build
g++ -std=c++20 -O3 variable_all.cpp -o variable_all
g++ -std=c++20 -O3 -fPIC -shared variable_ell.cpp -o variable_ell.so
./variable_build > variable_tables.bin
./variable_all 1 100000000 square > square.out
./variable_all 1 100000000 nonsquare > nonsquare.out
python3 variable_certificate.py 100000000 square.out nonsquare.out
```

The scan uses a four-bit block per prime of $K$, with an asserted
maximum of sixteen such primes per input. The first auxiliary
stage goes through 71 and the second through 601. In the second
stage a prime of $K$ is still omitted. In the final line check,
if an unassigned prime $q\le601$ has $v_q(K)=1$, then $q\nmid L$
and the two auxiliary branches of §4 apply at $q$ as well.
For a forced prime of positive even order with unknown line,
take the union of the four vanishing-line masks. The character
of the vanishing line is left unrestricted. Other omitted primes
of $K$ require no additional test.

The two scan summaries contain the following counts in order. A partition
specifies the four $d_j$ for one primitive pair. A row also specifies
$s$ and the four signed outer classes. The second count is purely
diagnostic and imposes no restriction.

| Count | Square $n$ | Nonsquare $n$ |
|---|---:|---:|
| Primitive pairs | 1,593 | 15,913,899 |
| Pairs with at least two potentially assignable primes | 1,592 | 15,913,246 |
| Central partitions in §1 | 1,593 | 226,129,044 |
| Partitions after the forced prime tests in §3 | 1,593 | 88,966,046 |
| Partitions with a possible sign row through 71 | 1,593 | 36,339,510 |
| Nonreference rows after the exact tests through 71 and center products | 72,184 | 704,825,538 |
| Rows after the auxiliary tests through 601 | 56 | 547,534 |
| Rows after the odd-order pole tests | 56 | 117,366 |
| Pairs with a surviving row after the tests at $q\mid K$ | 4 | 1,944 |
| Reference rows with $w=U$ omitted earlier | 9,558 | 95,483,394 |
| Surviving rows sent to the final verifier | 10 | 4,260 |

At the early stage “nonreference” means the six $w=U$ choices were
removed. The final verifier recognizes all 148 further references
with $U=w^{-3}$, six in the square scan and 142 in the nonsquare
scan. This leaves 4,122 rows for the rational-half test.

The sizes of the initial Gaussian lists are $8,16,32,64,128$
with multiplicities $866,1712,1140,368,36$, respectively.
This gives 98,960 assignment-class pairs.
The largest auxiliary prime used in an eliminating mask is 2729.
The final verifier checks that the two inputs together have exactly
4,270 distinct complete rows, including the ten square rows and
all 148 cubed references. It checks every elimination, including
the two separate tests at seven. Its trace records the input row,
the initial list size, and each triple of auxiliary prime, mask
and remaining list size. For the two rows at 98,902,481 the
trace starts with the eight initial candidates and records the
test at 101 after the restriction at seven.
