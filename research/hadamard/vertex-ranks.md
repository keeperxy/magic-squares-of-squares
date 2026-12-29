# Simultaneous rank conditions at all eight vertices

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**

## 1. Statement

Consider a primitive magic square of nine distinct positive squares.
No assumption on the Gaussian rank, parity, multiplicities or number
of primes is needed. Use the [signed phases](common-parts.md#1-statement)
and let $L$ be the product of the four positive outer root gcds.
Write $\ell=(-1)^{(L-1)/2}L$.

At each sign vector $s$ up to overall negation, write
$$
 U_s=\prod_j Z_j^{s_j}=\gamma_s^2/n_s=(A+\mathrm i B)/n_s,
 \qquad n_s=\mathrm N\gamma_s,\qquad K_s=A^2-B^2 .
$$
Here $A,B$ are coprime, $A$ odd and $B$ even. We use $n=n_s$ and
$K=K_s$ when the vertex is understood. The positive squarefree
part $d_0$ of $n_s$ is the same at all eight vertices.

**Theorem.** In each aligned pair $s,(s_a,s_b,-s_c,-s_d)$ there is
a vertex with $|K|/L$ nonsquare. At **every** such vertex the
following ranks over $\mathbb Q$ are necessary.

* The [two-mark curve](../four-prime-endpoints/README.md#3-one-elliptic-curve-for-both-choices-of-coordinate)
  has rank at least three.
* All four [signed curves](../four-prime-endpoints/signed.md)
  with the scaling $d=d_0$ for the imaginary coordinate and
  $d=2d_0$ for the real one have rank at least four.

Thus at least four of the eight vertices meet these conditions.
If $L$ is square, all eight do. The forty curves have **forty
different $j$-invariants**. In particular **at least 36 have
rank at least three, and at least 16 have rank at least four**.
The count below treats the potential exception $n=5$ separately.
An independent [dyadic argument](five-dyadic.md) excludes that
denominator entirely. Together the results require **all 32 signed
curves** to have rank at least three.

The [classification of one dependence](vertex-17.md) uses finite
checks. Omitting that step gives 32 and 12 by hand, or 36 and 16
by hand when $d_0=1$. The [denominator-five argument](vertex-five.md)
also has a [proof by hand](prime-twists.md).
These necessary conditions leave the existence problem open.

## 2. Denominators and mixed pairs

With $m_{pj}$ the local Gaussian indices,
$n_s=\prod_{p\mid e}p^{|m_p\cdot s|}$ by the
[phase factorization](common-parts.md#2-denominators-and-a-norm-identity).
The exponent at $p$ has parity $\sum_jm_{pj}\bmod 2$ for every
$s$. This gives the common $d_0$, equal to one for full centers.

Every $n_s>1$. In fact, a row orthogonal to a sign vector must
be full, since at least three entries have full magnitude.
If $n_s=1$, all rows would be full and orthogonal to $s$, violating
the [endpoint rank theorem](../endpoints/). In particular both
coordinates of every vertex are nonzero. The
[paired obstruction](../free-support/vertex-norms.md#4-a-compulsory-nonzero-kernel)
now applies. The classes $K_s/\ell$ differ across each aligned
pair, so at most one is trivial. If $L$ is square, a trivial class
would give a positive square $K$. Then $K,A^2,n^2$ are squares in
progression of nonzero square step $B^2$, contradicting
[Fermat's descent](../four-prime-endpoints/signed.md#3-independence).
Here $K,\ell$ are both $1\bmod4$, so $K/\ell$ is a rational
square precisely when $|K|/L$ is one.

Take $s_a=+1$. If $s$ has negative parity, replace $b$ by $-b$,
interchanging $c,d$ and conjugating $Z_b$. This preserves the
specified vertex with new signs $(1,-s_b,s_d,s_c)$ and permutes
the outer lines. Thus assume $s_bs_cs_d=1$. Put
$$
 V=s_cZ_a Z_b^{-s_b}Z_c^{s_c}Z_d^{-s_d},\qquad
 W=s_dZ_a Z_b^{-s_b}Z_c^{-s_c}Z_d^{s_d}.
$$
For each choice $\sigma=\pm1$ use the following mixed coordinates.

| $a_0$ | $u$ | $v$ | $d$ |
|---|---|---|---|
| $\sigma B$ | $a_0/n$ | $\sigma\Im V$ | $d_0$ |
| $\sigma A$ | $a_0/n$ | $-\sigma\Re W$ | $2d_0$ |

In both cases
$$
 G=1-2uv+2\mathrm i(u-v),\quad G\bar G=w^2,\quad
 G/\ell\in\mathbb Q(\mathrm i)^{\times2}.                    \tag{1}
$$
This is the [mixed square class](../free-support/vertex-norms.md#2-the-mixed-square-class).
For the second row of the table reverse $b$ and interchange $c,d$
in that argument. This puts the real coordinate in the mixed
pairing. Simultaneous negation of $u,v$ only conjugates $G$.

Also $(1\pm u)/d,(1\pm v)/d$ are nonzero rational squares.
Indeed if $\gamma_s=r+\mathrm i t$, then
$n\pm B=(r\pm t)^2$ and $n\pm A$ are $2r^2,2t^2$. The companion
vertex has denominator in the same square class. This proves the
claim including the cases where the two denominators share primes.

## 3. One class on five curves

On a curve $Y^2=X((X-h)^2+c_0^2)$ put $\rho=h+\mathrm i c_0$.
The [Gaussian homomorphism](block-1217.md#3-gaussian-square-classes)
$\delta$ takes $X-\rho$ modulo Gaussian squares and sends the
identity to 1. Its norm modulo rational squares is the abscissa
class, with $h^2+c_0^2$ at $T=(0,0)$ and 1 at infinity.
It vanishes on doubles. On each curve below we obtain
$$
      \delta(R+P)=[K/L]\quad\text{in}\quad
      \mathbb Q(\mathrm i)^\times/\mathbb Q(\mathrm i)^{\times2}.
                                                               \tag{2}
$$
This extends [the Hadamard calculation](mixed-class.md).
When $|K|/L$ is nonsquare, this is a nonidentity class of square
norm. Indeed a rational number is a Gaussian square exactly when
it or its negative is a rational square.

**The two-mark curve.** Use the first row of the table with
$\sigma=+1$, $h=3n^2$, $c_0=4K$, $C=5n^2+8B^2-12Bn$.
The points $R,P=P_B$ have abscissas $X(t)=C(1+t)/(1-t)$ at
$t=v,u$ by [the two-mark construction](../four-prime-endpoints/README.md#3-one-elliptic-curve-for-both-choices-of-coordinate).
The factorization in [the mixed-class proof](mixed-class.md#the-class-of-the-mixed-point)
gives
$$
 \frac{X(v)-\rho}{X(u)-\rho}
 =\frac{n^2}{K}\,\bar G\,\frac{1-u}{1-v}.
$$
The last fraction is a square. By (1) the ratio represents
$\ell/K$, which equals $K/L$ modulo Gaussian squares.

**The four signed curves.** For each row and each sign let
$$
 D=n^2+a_0^2,\quad C=5n^2+8a_0^2-12na_0,\quad
 h=2d(2D-3na_0),\quad c_0=2d(n^2-2a_0^2).
$$
Thus $h^2+c_0^2=4d^2DC$. The
[signed construction](../four-prime-endpoints/signed.md#2-why-all-four-curves-are-required)
applies because of (1) and the four rational squares in §2.
For $z^2=(1-v)/d$ the point $R$ has coordinates
$(4dD(1-v),4d^2Dnzw)$. The mark $P=P_1$ comes from $v=u$.
Here $X(t)=4dD(1-t)$ satisfies
$$
 X(t)-\rho=2d(a_0-\mathrm i n)
           \big[n-2a_0t+2\mathrm i(a_0-nt)\big].
$$
The ratio at $t=v,u$ is $n^2G/(n^2-2a_0^2)$. The denominator
is $\pm K$ and $-1$ is a Gaussian square. This proves (2) also
in these four cases.

## 4. Counting independent classes

All five curves have only one nonidentity rational point of order
two, since $c_0\ne0$. Thus the dimension modulo doubling is the
rank plus one. Classes with independent norms are independent,
and a nontrivial class of square norm adds one more dimension.

On the two-mark curve the norms for $P_A,P_B,T$ are
[independent](../four-prime-endpoints/README.md#4-independence-for-every-rational-circle-parameter)
for arbitrary primitive circle parameters. Together with (2) this
gives rank at least three.

On a signed curve let $b_0$ be the complementary numerator, so
$a_0^2+b_0^2=n^2$. Put $L_\pm=3n-2a_0\pm2b_0$, so $L_+L_-=C$.
The [three marks](../four-prime-endpoints/signed.md#1-statement)
have abscissas
$$
 4dD(n-a_0)/n,\qquad 2dDn/(n+a_0),\qquad 2d(n-a_0)L_+ .
$$
Their ordinate checks in that proof use only
$(n\pm a_0)/(dn)\in\mathbb Q^{\times2}$, so they apply here.
The norm classes for these marks and $T$ are
$$
                      D,\quad 2D,\quad 2nL_+,\quad DC .       \tag{3}
$$
For square $n$ the [signed independence lemma](../four-prime-endpoints/signed.md#3-independence)
applies directly. The vertices are then rational circle squares,
and $d=1,2$ as there.

For nonsquare $n$, any prime of odd order in $n$ occurs to odd
order only in $2nL_+$ in (3). Indeed $D,C$ reduce to
$a_0^2,8a_0^2$ there and $a_0$ is a unit. Thus $D,2D,2nL_+$
are independent, since $D$ is neither a square nor twice a square
by the same progression argument as in the signed lemma. The
additional class (2) already gives rank at least three.

For rank at least four it suffices to show independence of
$2,D,C$. The odd integer $C$ is nonsquare by the two-mark lemma.
An odd prime dividing both $D$ and $C$ must divide 17. In fact
$z=a_0/n$ there satisfies $z^2=-1$ and $3(1+4z)=0$.
The prime 3 is impossible, so $z=-1/4$ and the prime is 17.
Hence any dependence requires $C=17w_0^2$ for an integer $w_0$.
For even $a_0$ this contradicts $C\equiv5\bmod8$. For odd
$a_0$ at most one sign can give $a_0/n=-1/4\bmod17$.
Any exception requires $D=34r_0^2$ as well, since then $v_2(D)=1$.

The [two descents over the Gaussian field](vertex-17.md)
show that the only parameter satisfying both equations is
$(n,a_0,|b_0|)=(5,3,4)$. Here $|K|=7$, and $L=7$ follows from
$L\mid K$ and $d_3(L)=d_3(K)$ in the
[common divisor theorem](common-parts.md#1-statement).
Thus this exception cannot occur when $|K|/L$ is nonsquare.
This proves all four signed rank bounds.

### Why the qualification matters

At the circle parameter $n=5,a_0=3,b_0=4,d=10$ one gets
$D=34$ and $C=17$. The three classes $2,D,C$ are dependent.
For an additional computational check, PARI/GP returns both
rank bounds equal to two.

~~~gp
E=ellinit([0,-920,0,231200,0]);
print(ellrank(E)[1..2]);
~~~

This illustrates the failure of unqualified independence for
arbitrary circle parameters. It gives no grid.

## 5. All forty curves have different $j$-invariants

First the eight vertices give eight distinct unordered pairs of
absolute coordinates. This is the
[distinctness argument](../direction-index/README.md#6-counting-distinct-rank-jumps).
Indeed equality up to a unit and inversion would give a relation
between the columns of the valuation matrix with coefficients
$0,\pm1$ supported on one, two or three slots. With one or two
slots the phase factorization would give a zero or a repeated
absolute offset. With three slots a full or strictly intermediate
row cannot satisfy the relation. Its three terms are either all
of magnitude $k$, or two of magnitude $k$ and the third of
magnitude strictly between zero and $k$. If all rows are endpoint
rows, the endpoint rank theorem excludes every column relation.

For either curve model put $t=h/c_0$. Directly from the cubic,
$$
             j=64\frac{(3-t^2)^3}{(1+t^2)^2}.
$$
This is strictly decreasing as a function of $t^2\ge0$, with
derivative $-64(t^2-3)^2(t^2+9)/(1+t^2)^3$. Thus equality
requires the same $t$ up to sign. On the two-mark curves,
$t=3n^2/(4K)$ has order $-2$ at two. Its absolute value recovers
the unordered absolute coordinates since their squares sum to
one and their difference is $K/n^2$.

For the signed curves $t=f(x)$ where $x=a_0/n$ and
$$
          f(x)=\frac{2+2x^2-3x}{1-2x^2}.
$$
All $x$ are integral at two. The denominators are odd, and
$f(x)=f(y)$ implies $x=y$ since after clearing denominators the
difference is
$$
            -3(x-y)(2xy-2x-2y+1)
$$
with the last factor odd. The 32 inputs are distinct by the
vertex argument. To exclude $f(x)=-f(y)$, use that every $Z_j$
has imaginary part divisible by four and real part $1\bmod8$.
The latter follows by squaring the real part and using
$Z_j\equiv1\bmod4$. This gives the following congruences.

* The signed imaginary coordinates are all equal modulo 8, since
  changing any sign negates a multiple of four in the linear
  terms, and higher terms vanish modulo 8. Thus $f(x)$ has order
  one at two, and $f(x)+f(y)=4\bmod8$ on these inputs.
* The real parts $\Re U_s$ are all $1\bmod8$
  and agree modulo 16. In fact their reductions modulo 16 are
  the product of the four real parts of the $Z_j$. The real
  inputs give odd $f(x)$. For equal coordinate signs the sum
  $f(x)+f(y)$ is 2 modulo 4. For opposite signs, $y=-x\bmod16$,
  so this sum is congruent modulo 16 to
  $$
           f(x)+f(-x)=\frac{4(1+x^2)}{1-2x^2}\equiv8\pmod{16}.
  $$

This separates the two types and all signs. In particular no
rank count in §1 counts the same $j$ twice.

Let $r$ be the number of vertices with $|K|/L$ nonsquare.
The argument up to the finite checks gives rank at least three
on at least three signed curves at each of the $8-r$ other vertices.
It also gives rank at least four on at least three signed curves at
each of the $r$ vertices. This proves the bounds $24+2r$ and $3r$
by hand.

Using the classification, there is at most **one** signed curve
in the entire list where the four marks including $T$ may fail to
be independent. Indeed the unordered pair at $n=5$ is unique and
only the input $3/5$ is exceptional. Put $b=1$ if a vertex with
$n=5$ occurs, $b=0$ otherwise. We therefore have at least
$$
      32+r-b\quad\text{of rank at least three},\qquad
      4r\quad\text{of rank at least four}.
$$
For $d_0=1$ the same conclusion with $b=0$ follows directly
from the square-denominator case in §4. When $b=0$, $r\ge4$
suffices. When $b=1$, the [circle lemma](vertex-five.md) forces
$r=7$ because $d_0=5$ and $L=7$. The counts are then at least
38 and 28, proving §1 also in this case.

The [real quadratic twist test](vertex-twists.md) applies to other
common denominator and numerator square classes as well. If the
squarefree part of $L$ is a prime $7\bmod8$ and every prime of
$d_0$ is $5\bmod8$, the [prime twist theorem](prime-twists.md)
gives $r\ge7$. The [denominator-five exclusion](five-dyadic.md) gives
$b=0$, so these hypotheses force at least 39 and 28 curves,
including when $d_0=1$.
