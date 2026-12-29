# A descent for proportional columns

**Proposed computer-assisted proof, 2026-12-29.** This is AI-generated
mathematics and has not been peer reviewed. The [main note](README.md)
explains the Gaussian formulation, the elementary cases and the scope.
No height or prime-support cutoff occurs in the descent.

For $q=\exp(i\theta)$ a square on the rational unit circle as in the
main note, write $s=\sin\theta$ and $s_j=\sin(j\theta)$. An offset $f$
requires both $1+f$ and $1-f$ to be nonzero rational squares. This proof
uses only one additional offset at a time. It applies the method of
[the unequal-character descent][unequal] and the
[quartic descent at ratio two][two] to different number fields.
One change is to divide *locally* by every divisible point of order
two. These points need not be the same at different places.

## 1. Two choices of field

Use $T_j$ for the Chebyshev polynomial of the first kind. We will
construct a number field $K=\mathbb Q(r)$, constants $A,B\in K$ and
a rational number $X$ such that
$$
 X,\ X+A\in\mathbb Q^{\times 2},\qquad
 N_{K/\mathbb Q}(X+B)\in\mathbb Q^{\times 2},\qquad
 X^{-1}=4^j u,\quad j\ge2,\quad u\in1+8\mathbb Z_2 .
 \tag{1}
$$
In each case take $r$ to be a root of the monic integral polynomial
$G$ specified below. Use the construction when $G$ is irreducible
and $0,-A,-B$ are distinct. These facts are checked for the finite
list. In the first construction $T_j(s)=(-1)^{(j-1)/2}s_j$ for odd $j$.

### Both indices odd

Take the additional offset up to sign to be
$$
 f=\frac{T_n(s)+\delta T_m(s)}{b},\qquad
 (b,\delta)\in\{(1,-1),(1,1),(2,-1)\}.
$$
For two edges both signs are available and we use just the difference.
With at least one corner take $b=1$. The sum case for indices prime
to 6 is treated separately in the main note.

Put
$$
 G(Y)=Y^n\left(1-\frac{T_n(1/Y)+\delta T_m(1/Y)}b\right),
 \quad X=s^{-2},\quad A=-1,\quad B=-r^2 .
 \tag{2}
$$
For $b=2$ integrality follows from $T_j(Z)\equiv Z\bmod2$ for odd $j$
by the Chebyshev recurrence. We have $X-1=(\cos\theta/s)^2$.
The norm of $X-r^2$ is $X^n(1-f^2)$ by multiplying the two
linear factorizations at $1/s,-1/s$. Also $8\mid s$ at 2.
This proves (1).

### Opposite parity, two edges

Take $f=(s_n+s_m)/2$. Put $t=\tan(\theta/2)$, the ratio of
imaginary to real part of the chosen square root of $q$ of odd
real part. Thus $t$ is rational, $4\mid t$ at 2 and $1+t^2$ is
a rational square. Define
$$
 H_j(Y)=\frac12\sum_{k=0}^{j-1}(-1)^k
                     \binom{2j}{2k+1}Y^{2k+1}.
$$
Every coefficient is integral by reduction of $(1+Y)^{2j}$ modulo 2.
Since $s_j=2H_j(t)/(1+t^2)^j$, take
$$
 \begin{split}
 G(Y)&=(1+Y^2)^n-H_n(Y)-(1+Y^2)^{n-m}H_m(Y),\\
 X&=t^{-2},\qquad A=1,\qquad B=-1/r^2 .
 \end{split}                                                    \tag{3}
$$
The polynomial has constant term one and degree $2n$. Hence
$$
 N(X+B)=X^{2n}G(t)G(-t)=X^{2n}(1+t^2)^{2n}(1-f^2).
$$
Here $X+1=(1+t^2)/t^2$, proving (1).

## 2. Passing from the norm to a square class

In both cases $B$ is integral and a unit away from 2. For (2) use
$|G(0)|=2^{n-1}/b$. For (3) use $|G(0)|=1$. In particular $B$ is
integral at 2 as required there as well. We impose the order condition
$$
 p\mid[\mathcal O_K:\mathbb Z[r]],\quad p\ne2
 \quad\Longrightarrow\quad (2/p)=-1 .                       \tag{4}
$$
Here $(2/p)$ denotes the Legendre symbol. In the infinite family
below this is a hypothesis. For the finite list it is verified.

At an odd prime where $X$ has negative valuation, $X+B$ has even
valuation at each prime above it. Otherwise a prime above $p$ dividing
$X+B$ forces $X$ to be a unit at $p$ and prescribes the reduction of
$r$ up to sign, namely $\pm 1/s$ in (2) and $\pm t$ in (3).
At most one sign is possible. In (2) the two values of the parenthesis
in $G$ have sum 2. In (3) a common zero of $G(Y),G(-Y)$ would have
$Y^2=-1$ by their sum. But $H_n(\pm i)=\pm i\,2^{2n-2}$ at any odd
characteristic, so this is impossible.

Thus in either case $f\equiv\pm1\bmod p$ and the other square
condition forces 2 to be a square modulo $p$. By (4) the reduction
of $r$ determines a unique prime of $K$ of residue degree one, using
$\mathcal O_K/p\mathcal O_K=\mathbb F_p[Y]/(G)$. The square norm
now forces even valuation there too. At every place over 2 we have
$1+B/X\equiv1\bmod16$, so $X+B$ is locally a square.

For a finite set $S$ of finite primes of $K$, let $V_S$ be the group of
square classes with even valuations outside $S$. Use for $S$ the places
over 2 and those dividing $A-B$. Let
$$
 C: V_S\longrightarrow\bigoplus_{v\mid2} K_v^\times/K_v^{\times2}
                                                               \tag{5}
$$
be localization. Whenever $C$ is injective the preceding argument
proves $X+B$ is a square in $K$.

## 3. Comparing halves

Use the split elliptic curve
$$
 E:\quad y^2=x(x+A)(x+B)
$$
over $K$ and over each $K_v$. We write square classes additively. The
map $\Delta(P)=([x(P)],[x(P)+A])$ has kernel $2E$ over each of these
fields. A vanishing difference $x-e_i$ at a root is replaced by the
product of the two remaining differences. At infinity both classes
are zero. The line through three points, evaluated at each root,
shows additivity by taking the product of the three differences.
For a line through the point at that root, remove the common linear
factor before evaluating. A vertical line gives equal classes at
opposite points. The third class is the sum of the first two.

For the kernel and explicit halves see [Bekker and Zarhin, §2][halving].
For a finite point with all three differences squares take square roots
$r_i$ of $x-e_i$ with product $-y$. A half has abscissa
$x+\sum_{i<j}r_i r_j$. In particular for $e_1=0$ it is
$(r_1+r_2)(r_1+r_3)$. Both ratios $r_2/r_1,r_3/r_1$ can be given
prescribed signs at $x\ne0$, since simultaneous negation adjusts the
product. For a point $T_i=(e_i,0)$ divisible by two, the two possible
abscissas of its halves are
$$
                e_i\pm\sqrt{\prod_{j\ne i}(e_i-e_j)} .        \tag{6}
$$

The image of a global point belongs to $V_S^2$, and the first class
has even valuation also at every odd prime in $S$. Indeed at an odd
prime any negative valuation of $x$ is shared by all three differences
and is even. For integral $x$ the only possible collision of roots is
between $-A$ and $-B$ since both are units. An isolated positive
valuation is even. The same conclusions hold with the root convention.

### The local choices

For $F=K$ or $K_v$ define
$$
 D_F=E[2](F)\cap 2E(F),\qquad
 L_F=\{P\in E(F):2P\in D_F\}.
$$
Multiplication by 2 maps $L_F$ onto $D_F$ with kernel $E[2](F)$.
Thus $L_F/D_F$ is a vector space of dimension two over $\mathbb F_2$,
and $\Delta$ is defined on this quotient. To get a basis, start with
a basis of $D_F$ and extend it to one of $E[2](F)$. Replace each
basis element in $D_F$ by one of its halves and keep the remaining
basis elements. Doubling a putative dependence modulo $D_F$ first
eliminates the half coefficients, then the original independence
eliminates the others.

Let $g$ count the dyadic places and $d=\dim V_S$. Use the following
linear map with $2d+2g$ columns. Its input consists of $a,b\in V_S$
and an independent $\ell_v\in L_{K_v}/D_{K_v}$ at each dyadic place.
Its output is
$$
 M(a,b,(\ell_v))=
 \left((C(a),C(b))+(\Delta(\ell_v))_{v\mid2},
       (v_{\mathfrak p}(a)\bmod2)_{\mathfrak p\in S,\ \mathfrak p\nmid2}\right).
                                                               \tag{7}
$$
Order the first part by coordinate and then place. This allows different
choices at places where more points have halves. We require
$$
       \operatorname{rank} C=d,\qquad
       \operatorname{rank} M=2d+2g-2 .                         \tag{8}
$$

The kernel in (7) contains the image of $L_K/D_K$ by sending a point
to its global classes and its local images in the quotients. This
map is injective. A point mapping to zero lies in $D_{K_v}$ at every
place over 2, hence has order dividing 2, and has trivial global class,
so is in $D_K$. Thus (8) means that **all** kernel vectors arise from
one global torsion point.

Start with a global point at $X$ given by §§1–2. At every dyadic place
start at that point and choose local halves successively. As long as
the current local classes are all zero, maintain a global point
differing from the local points by elements of $D_{K_v}$. It has zero
global class by (5), (8), hence has a global half. Its half differs
from each chosen local half by an element of $L_{K_v}$. Consequently
the new local classes with the extra zero rows of (7) must lie in the
image of $M$. If they are zero, (8) allows subtracting a single global
torsion point from the global half, leaving differences in $D_{K_v}$
again. This proves the induction. In particular a first local vector
outside the image is impossible.

### The last half

At a dyadic place use $v(2)=1$ temporarily and start with $z=1/X$ as
in (1). When $z=4^j u$ with $j\ge2$, $u\equiv1\bmod8$, take the local
roots $R^2=1+Az$, $U^2=1+Bz$ congruent to 1 modulo 4. A local half
has abscissa $H=(1+R)(1+U)/z$. Since
$(1+\sqrt{1+c})/2\equiv1+c/4\bmod8$ for $v(c)\ge4$ with that branch,
$$
 4^{j-1} H\equiv1+4^{j-1}(A+B),\qquad
 4^{j-1}(H+A)\equiv1+4^{j-1}B\pmod8 .
$$
For instance rationalizing the difference shows the error in
$(1+\sqrt{1+c})/2$ is divisible by $c^2/16$. For $j>2$ the two
classes are zero and $1/H$ has the required form with $j$ reduced
by one. At $j=2$ we therefore need
$$
 \boxed{\quad
   \big(( [1+4(A+B)]_v,[1+4B]_v )_{v\mid2},\,0\big)
           \ \in\operatorname{im} M .
 \quad}                                                       \tag{9}
$$
The entries denote local classes with the ordering of (7).
Only their residues modulo 8 matter, by Hensel's lemma. This is a
finite condition even though the number of preceding halves has no
initial upper bound.

## 4. A criterion at all $(2^k+1):(2^k-1)$

Let $u=2^k$ for $k\ge1$ and let $n=u+1$, $m=u-1$. Use (2) with the
sign and denominator appropriate to the additional offset. For **each**
such offset at least one of the following must hold.

* The narrow class number of $K$ is even.
* Some prime $p\equiv\pm1\bmod8$ divides the index of $\mathbb Z[r]$.

For two edges the first alternative can use the **ordinary** class
number. For both edges or a mixed pair the prime in the second
alternative must actually be $1\bmod8$.

This criterion uses no finite verification. In particular it need not
assume that class numbers are one, nor test a matrix of local classes.
It gives a necessary alternative, not a proof that both alternatives
fail at every $k$.

### A single dyadic place

For $b=1$ write $D_j(Z)=2T_j(Z/2)$. These are monic integral
polynomials for $j>0$, with $D_1(Z)D_u(Z)=D_{u+1}(Z)+D_{u-1}(Z)$
and $D_{2j}(Z)=D_j(Z)^2-2$. Therefore
$$
                   D_n(Z)+\delta D_m(Z)-2
$$
reduces to $Z^n$ modulo 2 and has constant term $-2$. It is
Eisenstein at 2. A root $Z$ gives $r=2/Z$ of (2). Thus $G$ is
irreducible, with a single place above 2 of degree $n$, and
$v_2(r)=1-1/n$ there.

For $b=2$, $\delta=-1$, take a root $z$ of
$$
                  z^{u+1}-z^u-z-1=0 .
$$
Translation by one gives an Eisenstein polynomial at 2. Squaring
$z^n-1=z(z^m+1)$ gives
$z^n+z^{-n}-z^m-z^{-m}=4$. Hence $r=2/(z+z^{-1})$ solves (2).
Since $v_2(z-1)=1/n$ and $z^2+1=(z-1)^2+2(z-1)+2$, we have
$v_2(r)=1-2/n$. The reduced denominator $n$ of this valuation forces
local degree at least $n$, so $r$ generates the same field.
It has exactly one real place. Indeed $z^u=(z+1)/(z-1)$ has one
solution above 1 by monotonicity and none on the remaining intervals
separated by $-1,1$. Thus $-1$ realizes the negative signature and
the two class numbers agree.

### The obstruction

For a mixed pair the additional offset $f$ in (2) is a corner. For
two edges it is also a corner. Whenever this corner is $\pm1$ at an
odd prime occurring in the norm step, the other corner cannot be
zero there. In the mixed case a vanishing corner would require one
of $s_n,s_m$ to be zero and the other $\pm1$. This would give
$q^{2n},q^{2m}$ opposite signs, impossible since $n,m$ are both odd.
For two edges, simultaneous extremal sines would give
$q^{2n}=q^{2m}=-1$, so $q^2=-1$ by coprimality and oddness. Then
$s=\pm1$ and the difference in (2) vanishes. The two edges at a
corner equal to $\pm1$ force the other corner and its negative
to be squares, so $-1$ is a square. Together with 2 this gives the
sharper index condition.

Suppose neither alternative holds. Section 2 applies with that
sharpening. There is at most one odd prime in $S$, of norm 3 if
present, since
$$
 |N(1-r^2)|=|G(1)G(-1)|
            =\left|1-((1+\delta)/b)^2\right|\in\{1,3\}.
$$
Any class in $V_S$ locally square at 2 has even valuation at that
odd prime as well. Otherwise its norm has square class $3$ or $-3$,
both nonsquare at 2. A square root of the class now gives an extension
unramified at every finite prime, by even valuation at odd primes and
the local square condition at 2. By the [narrow Hilbert class field
theorem][class] and the odd narrow class number, the class is trivial.
Thus $C$ is injective.

With one dyadic place each local choice of half of a global double
can be matched exactly by a global half, since their difference is a
rational point of order dividing two. The induction in §3 therefore
needs no alignment test. At the last half the first class is represented
locally by $1-4(1+r^2)$, of the same class as 5 since $v_2(r)>0$.
Its norm has 2-adic class $5^n=5$ modulo squares. But a global first
class has even valuations at every odd prime, and the dyadic valuation
is even too. Its norm has rational class $1$ or $-1$, a contradiction.

## 5. Exact computation

Run the [certificate](verify.gp), which reads the [shared field
routines](fields.gp), from the repository root with PARI/GP 2.19.0
or later. The version check matters. The PARI release
notes (`CHANGES`, version 2.19.0, fix 11) report that earlier builds
skipped some checks in **bnfcertify** and **bnfinit** for fields of
degree greater than two. We use 2.19.1 with one worker.

~~~sh
gp -fq -s 384M research/proportional-columns/verify.gp
~~~

For each field the program verifies irreducibility, the image of
the original root in a reduced field, and (4) using the discriminant
ratio. The [PARI number field routines][pari] certify the maximal
order with an empty result from **nfcertify** and class number one
with **bnfcertify** at flag 1. This flag suffices since the computed
group is trivial and the certificate proves the actual group is a
quotient. The proof does not assume GRH or rely on having obtained
a full regulator.

For a field of signature $(r_1,r_2)$ the group $V_S$ has dimension
$r_1+r_2+|S|$ by class number one and Dirichlet's unit theorem. The
program checks that its candidate generators are units or generators
of the individual prime ideals in $S$. Full local rank in (8) then
certifies a basis. Local classes are represented by valuation parity
and unit logarithms modulo squares in
$(\mathcal O_K/P^{2e+1})^\times$, $e=v_P(2)$ in integer valuation.
Units congruent to one modulo $P^{2e+1}$ are squares.

The code uses (6) at each place, without assuming that halves of
2-torsion are globally defined. For a required square root of $d$,
it first removes the even uniformizer exponent. It halves logarithms
in the finite unit group modulo $P^{6e+3}$ to get an approximation
$t$ after rescaling. If the root is inexact and $w=v_P(t)$,
$h=v_P(t^2-d)$, the check $h>2(w+e)$ gives a root within valuation
at least $h-w-e$ of $t$. The program checks this exceeds each
valuation used in the two coordinates by more than $2e$, preserving
the two square classes. At a divisible root either choice of sign
in (6) gives an available half.

All ranks and image tests use exact linear algebra over $\mathbb F_2$.
The 77 fields in the following table satisfy (8) and **fail** (9).
The odd part of the order index is one except at the two edge ratios
$8:5$ and $9:4$, where it is respectively 61 and 29. Both primes
are $5\bmod8$.

| Case | Indices, always coprime with $n>m\ge1$ | Fields |
|---|---|---:|
| (2), $b=2$, difference | Both odd, $3\le n\le19$ | 41 |
| (2), $b=1$ | Both odd, $3\le n\le9$, difference always, sum if $3\mid nm$ | 15 |
| (3) | Opposite parity, $3\le n\le10$ | 21 |

### Two edges at 10:7

To reproduce just this case from the repository root with PARI/GP
2.19.1, run

~~~sh
gp -fq -s 384M <<'GP'
read("research/proportional-columns/fields.gp");
if(lex(version()[1..3],[2,19,0])<0,print("PARI 2.19.0 or later required");quit(1));
iferr(descent(edge_polynomial(10,7),1), err, print(err); quit(1))
GP
~~~

The certificate prints the following line only after checking (9)
has no solution.

~~~text
   degree 20, odd index 1, places 4, ranks 14 34
~~~

Here $G$ is irreducible, with order index $2^{144}$ and field
discriminant $2^{18}\cdot19\cdot127217\cdot136138479619514185061$.
The certified class number is one. Since $G(0)=1$ and
$G(i)G(-i)=2^{36}$, both $r$ and $1+r^2$ are units away from 2.
Thus $S$ consists of the four dyadic places, $d=10+4=14$ and the
required rank of $M$ is $2d+8-2=34$.
Section 3 now gives a contradiction for every initial $j\ge2$.

There is also a way to see the local agreement directly from the
class number. In [the two-edge argument, §4](edge-fields.md#4-opposite-parity),
the orders $j$ at dyadic places other than $v_0$ divide $10-7$ or
$10+7$ and exceed one, so are 3 or 17. Since $2\equiv-1\bmod3$
and $2^4\equiv-1\bmod17$, the involution of $K_v(i)$ fixing $r$
acts by inversion on a residue root of order $j$. It acts nontrivially
on the residue field, so $K_v(i)/K_v$ is unramified quadratic.
Consequently a global class with even odd-prime valuations and local
classes $\pm1$ above 2 can be multiplied by a single sign to become
square at $v_0$ and unramified everywhere else. By class number one
and the absence of real places, the adjusted class is globally trivial.
As $-1$ is nonsquare at every dyadic place, the original local signs
all agree. Applied to both coordinates in (5) of that argument, this
gives detection and agreement. The Hilbert symbol with 2 then rules
out the last half.

[unequal]: ../unequal-character/README.md#3-comparing-local-and-global-square-classes
[two]: ../phase-square/README.md#2-a-pair-of-edges
[halving]: https://arxiv.org/abs/1702.02255
[class]: https://www.math.columbia.edu/~chaoli/docs/ClassFieldTheory.html
[pari]: https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html
