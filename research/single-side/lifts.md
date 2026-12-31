# A single shared prime cannot be on a side

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

In a primitive magic square of nine distinct positive integer
squares let $x=c$ or $d$ be one of the two largest
[coefficient corner roots](../progression-extension/).
Suppose $x=p^kq^\ell$ with two distinct primes.

**Theorem.** If exactly one prime divisor of $x$ occurs in any
of the other three corner roots, it must occur at the **opposite
corner**. In particular the pattern $(p^g,1,1)$ of progression
gcds at $x$ is impossible, up to exchange of the two sides.

The proof combines a small upper bound on a gcd, a much larger
upper bound on the whole root and independent congruences for
two exponents. The congruences force a nonzero difference of
exponents to be divisible by an integer larger than that
difference. No loop ranges over the possible values of $x$,
$q$, $k$ or $\ell$.

The [diagonal version](diagonal-lifts.md) uses the same tables
with shifted indices. In that case we obtain a lower bound on the
shared power.

## 1. Short ratios and two free exponents

The [three incident gcds](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
are pairwise coprime, so a single shared prime gives exactly one
nontrivial gcd. Suppose it is on a side $b$, and write $G=p^g$
for it. We use three earlier results.

* The [whole power exclusion](../progression-extension/no-whole-power.md)
  gives $0<g<k$.
* The [single-side estimates](README.md) give $6g<k$ and $G<10^6$.
* The [finite-place estimate](../single-height/) gives
  $\log\log x<150$, with natural logarithms.

In [the notation of the single-side proof](README.md#1-a-trace-zero-square-root-supported-at-one-prime)
take the primitive line $i$ matching $b$ at $p$ and the other
primitive line $j$. Write $\epsilon=1$ if $i$ is a side and
$\epsilon=-1$ if $i$ is the diagonal. For
$w_s=(Z_s+\sqrt2\,y_s)/x$, with signed endpoint $Z_s$ and
midpoint $y_s$, the ratios
$$
        t=w_i/w_b,\qquad T=w_i/w_j
$$
are positive of norm one. The three $w_s$ have equal orders
at either place over $q$. The orders of $t,T$ at one place
over $p$ are $g,2k$, and at the other $-g,-2k$.
There is no further finite support. Orient so that
$$
         1<t,\qquad t+t^{-1}<8,\qquad
                       t+t^{-1}<6\quad(\epsilon=1).
$$

Put $\lambda=1+\sqrt2$, $\eta=\lambda^2$.
Choose $\alpha=(a+b'\sqrt2)/p$ of norm one, positive, with
coprime coordinates and $1<a/p<3$. Choose the sign of $b'$
so that $\alpha$ has order 1 at the zero of $t$.
Such generators are checked by the [certificate](lifts.cpp)
for every split prime below $10^6$, using the
[parametrization of the earlier verifier](README.md#4-a-finite-norm-obstruction).
The positive units of norm one are the powers of $\eta$.
Consequently for some integers $e,m$,
$$
                   t=\alpha^g\eta^e,\qquad
                   T=\alpha^{2k}\eta^m.                         \tag{1}
$$

The function `models` uses both orientations. After each
multiplication by $\alpha$ it multiplies by a power of $\eta$
to put the result in $(1,\eta)$. The upper endpoint corresponds
to trace six and cannot occur because of the nonzero orders.
Only this representative and possibly its product by $\eta$
can have $t>1$ and trace below eight. This gives **170,655**
choices of $(p,g,\alpha,e,\epsilon)$, including every possibility.
The only unknown exponents needed below are $k,m$.

## 2. Two necessary tests in a residue field

Use an odd auxiliary prime $l\ne p$. Work in
$\mathbf F_l[\sqrt2]$, allowing the product of two fields when
$l$ splits. Let $d=(l-(2/l))/2$ where $(2/l)$ is the Legendre
symbol. The norm-one group modulo sign has order $d$. Indeed in
the split case the two components are mutual inverses, and in
the inert case the norm is the $(l+1)$-st power in
$\mathbf F_{l^2}^*$. Both groups are cyclic.
The program checks for a period of exactly $d$ by successive
multiplication up to the first return to $\pm1$. For a norm-one
element $w$, let $[w]$ denote its index modulo $d$ in this cycle.
The classes of $t$ and $T$ are
$$
            g[\alpha]+e[\eta],\qquad 2k[\alpha]+m[\eta].        \tag{2}
$$

**Small fields.** For $l\ne q$ let $I,J,Z$ denote the reductions
of $Z_i^2/x^2,Z_j^2/x^2,Z_b^2/x^2$, respectively. The corner
equation and the remaining two midpoints give
$$
 Z+\epsilon(I-J)=1,\qquad
 \frac{I+J}{2}\text{ square},\qquad
 \begin{cases}
   (Z+J)/2\text{ square}&\epsilon=1,\\
   (Z+I)/2\text{ square}&\epsilon=-1 .
 \end{cases}                                                   \tag{3}
$$
Zero is always accepted as a square.
The table in `Field::build` runs through the possible $w_i,w_b$
modulo sign, each of the form $\lambda$ times a cycle element.
For the element $a_0+b_0\sqrt2$ in the cycle the corresponding
endpoint square is $(a_0+2b_0)^2$. Once $I,Z$ are known, (3)
determines $J$, and the table takes **all** indices of $w_j$
with that square. The differences of the indices give $[t],[T]$.

For $l=q$ the prime splits. At the common pole of the three
$w_s$ we have $Z_s=x(w_s-w_s^{-1})/2$, with $Z_s$ a unit.
After division by $Z_i^2$, the three endpoint squares reduce to
$$
                          I=1,\quad J=T^{-2},\quad Z=t^{-2}
$$
in that component. The corner equation is now
$Z+\epsilon(1-J)=0$, since $x^2/Z_i^2$ vanishes. Both midpoint
tests in (3) still apply. For every split auxiliary prime the
program adds these possibilities for **either** component to
the table, without needing to know $q$.

**Larger fields.** To avoid quadratic tables when $d>3500$,
use the [direct square test](rotations.md#1-fixed-residue-classes).
Here is the calculation for general $p$. Set
$$
 \begin{aligned}
 t^2&=c_0+d_0\sqrt2,\qquad T=A+B\sqrt2,\\
 D&=t^{-2}+\epsilon(1-T^{-2}),\\
 f&=1+B(B+\epsilon(c_0 B-d_0 A)).
 \end{aligned}
$$
By the corner equation $w_i^2D=3+U$ with $\bar U=-U$.
Taking norms gives $N(D)=9-U^2=9-8f$, the last equality
by expansion. Thus $f$ is the square of the rational
$U/(2\sqrt2)$ and is integral at $l$. Its value is independent
of the signs of the cycle representatives. Reject nonsquares.
If $N(D)$ vanishes in the residue field, retain the class.
This includes $l=q$ since $w_i$ has a pole above $q$ while
$3+U$ is integral there.

Otherwise try both roots $y^2=f$ and set
$$
 L=\frac{3+2\sqrt2 y}{D},\quad
 I=\frac{\Re L-1}{2},\quad J=\frac{\Re(L/T^2)-1}{2},\quad
 Z=\frac{\Re(L/t^2)-1}{2}.
$$
Here $\Re$ extracts the rational coordinate. One choice must
give $L=w_i^2$, so $I$ and $\Re L+1=4y_i^2/x^2$ must be
squares, as must both means in (3). The program retains a
class if at least one choice passes.

## 3. The base modulus

Start from the sole pair $(k,m)$ modulo one. Successively
multiply the modulus by
$$
                     6,5,2,3,2,3,7,2,5,11,13,2,17.
$$
At a step from $M$ to $rM$ test all $r^2$ lifts of every
retained pair. Apply the small-field table via (2) for every
odd prime $l\le2600$, $l\ne p$, for which $d$ divides $rM$
but did not divide $M$. The final modulus is
$367567200=240N$, with $N=1531530$.

The certificate obtains **2,626,944** model and residue pairs.
Reduce both coordinates to centered representatives modulo $N$
and remove duplicates within the same model. There are
**512,483** resulting pairs $(k_0,m_0)$ counted with their
models, and every one satisfies
$$
                    |k_0|\le g,\qquad |m_0|\le2g+4.             \tag{4}
$$
In particular there has been no assumption that the actual
exponent $k$ is small.

## 4. Independent divisors of the same difference

Fix one retained pair. For each prime $19\le r<240$ we try
to force the divisibility $r\mid k-k_0$. All these $r$ are
coprime to $N$. Use auxiliary primes with cycle length $d=rh$,
$h\mid N$. In increasing order of $h$ with $2rh-1\le48000$,
try both $2rh-1$ and $2rh+1$, keeping primes of the indicated
cycle length. Stop after the first $h$ giving a cumulative
total of at least 15 fields, if reached. This can give 16.
As always, omit the field of characteristic $p$.

Write $u=k-k_0$, $v=m-m_0$. Both differences are multiples
of $h$. In this field the index of $T$ is
$$
 2[\alpha]k_0+[\eta]m_0+h j \pmod{rh},\qquad
 j=h^{-1}(2[\alpha]u+[\eta]v)\pmod r .
$$
Thus each field gives a set of allowed values of a linear form
on $(u,v)\bmod r$. Use the first two independent forms as
coordinates. Test their allowed Cartesian product, evaluating
the other forms in these coordinates. The inverse matrix
recovers $u\bmod r$, so it suffices to test the pairs for which
this is nonzero. If none survives, we have proved $r\mid u$.
If any survives, or if there are no two independent forms,
we credit no factor for $r$.

Since $N\mid u$ and $N>2^{20}$, initialize a counter at 80.
For each forced prime add $\lfloor\log_2(r^4)\rfloor$, computed
using integer shifts. At 868 the product of $N$ and the forced
primes is strictly greater than $2^{217}$. The certificate
reaches this threshold for 512,263 pairs by $r=173$ and the
last 220 at $r=179$.

But by (4), $6g<k$, $p\ge7$ and the height bound,
$$
             0<k-k_0\le k+g<7k/6<\log x<e^{150}<2^{217}.
$$
The last inequality follows already from $\log 2>0.692$.
This contradicts the divisibility for every pair and proves
the theorem.

## Reproduction

Run from the repository root with a C++17 compiler. OpenMP
is optional. A failed assertion, a survivor or a resource
limit aborts the calculation.

~~~sh
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra research/single-side/lifts.cpp -o /tmp/single-side-lifts
OMP_NUM_THREADS=4 /tmp/single-side-lifts
~~~

The first and last lines of the successful run are

~~~text
Models 170655, final base classes 2626944, reduced classes 512483
All divisors exceed 2^217.
~~~

All comparisons use integers. During normalization each
unadjusted real value lies between $\eta^{-1}$ and $\eta^2$,
with denominator below $10^6$. Even the numerator products
before unit cancellation fit in 32 signed bits. The base
modulus fits as well. The tables are indexed only up to
$3500^2$. Field products, products of the large exponent
representatives with cycle indices, and the fourth powers in
the counter use 64-bit intermediates.
