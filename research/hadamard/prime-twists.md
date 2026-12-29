# A prime numerator class over the real quadratic field

**2026-12-29. Proposed proof, AI-generated and unrefereed.**

## 1. Statement

Let $a,b$ be coprime nonzero integers with $a^2+b^2=n^2$, $n>0$.
Fix a positive squarefree integer $d$ and a prime $q\equiv7\pmod8$, and require
$$
                      n=d r^2,\qquad |a^2-b^2|=q s^2.
$$
Assume that **every prime of $d$ is $5\bmod8$**, allowing $d=1$.
Then there is at most one unordered pair $\{|a|/n,|b|/n\}$.
Section 5 relaxes the assumption on $d$.

Thus in the [vertex rank theorem](vertex-ranks.md) if $d_0$ meets
this condition and the squarefree part of the outer product $L$
is a prime $7\bmod8$, at least seven of the eight vertices have
$|K|/L$ nonsquare. This includes $d=5,q=7$, where $3^2+4^2=5^2$
provides the unique pair. In particular at least 38 of the 40
curves have rank at least three, and at least 28 have rank at
least four. When $d_0=1$, the first count is at least 39.

This gives a second proof of the [circle lemma for five](vertex-five.md).
The argument here only uses small local calculations by hand.

## 2. Uniqueness on the other two residue disks

Write $F=\mathbb Q(\lambda)$ with $\lambda=\sqrt2$ and let $c$
be a unit above 3. On the [real quadratic twist](vertex-twists.md)
$$
             E_c:\quad Y^2=f(X)=(X^2-2c^2)(X-c),
$$
consider any rational $v$ with $1-v^2\in\mathbb Q^{\times2}$
and $(1+\lambda v)/c\in F^{\times2}$. Its abscissa $X=-\lambda c v$
gives a point $P$ on $E_c(F)$. Here $v$ is 3-integral, since at a
pole $1-v^2$ would have nonsquare unit part modulo 3. Taking norms and using that every nonzero square in
$\mathbf F_3$ is one,
$\mathrm N(c)\equiv1-2v^2\bmod3$.

When $v\equiv0\bmod3$, [the residue-zero argument](vertex-twists.md#1-uniqueness-in-one-residue-disk)
already shows that $P$ has infinite order and rank one permits
at most one $v$. The same conclusion holds for $v\equiv\pm1\bmod3$
**with the two residues taken together**.

Indeed choose $\delta=\pm1$ with $v\equiv\delta\bmod3$,
$e=-\delta\lambda c$, $T=(e,0)$. Then $S=P-T$ is nonzero and
in the kernel of reduction at 3. Work over the unramified
quadratic completion at 3. At infinity take the formal parameter
$u=(X-e)^{-1/2}$ with $u=t+O(t^3)$ for $t=-X/Y$.
This series is integral by taking the square root of a unit
series with constant term one. The chord law gives
$$
 X(T+S)-e=\frac{f'(e)}{X(S)-e},\qquad
 v-\delta=-2c(\lambda+\delta)u(S)^2.                       \tag{1}
$$
Integrating the invariant differential $dX/(2Y)$ in $u$ gives
the formal logarithm
$$
 \log(S)=u H(u^2),\qquad
 H(z)=1+\frac{c-3e}{6}z+
            \sum_{j\ge2}\frac{a_j}{2j+1}z^j,\qquad
 a_j\in\mathbb Z_3[\lambda].
$$
Indeed the differential is
$du/\sqrt{1+(3e-c)u^2+f'(e)u^4}$.
These series converge on the kernel, where $H(u^2)\equiv1\bmod3$.
Invariance gives additivity, so in particular $S$ has infinite order.

Suppose this curve has rank at most one and there are two solutions. Use
subscripts 1 and 2, and put $z_i=u(S_i)^2$. The ratio of their
logarithms is rational since some nonzero multiples agree after
clearing torsion. Hence the leading residue of $z_1/z_2$
after removing powers of 3 lies in $\mathbf F_3^\times$.
By (1) this forces $\delta_1=\delta_2=\delta$, since
$(\lambda+1)/(\lambda-1)\bmod3$ is not in $\mathbf F_3$.
Consequently $z_1/z_2$ itself is rational, and so is
$H(z_1)^2/H(z_2)^2$.

If $z_1\ne z_2$, the quotient
$$
 \frac{H(z_1)^2/H(z_2)^2-1}{z_1-z_2}
 \equiv \frac c3\pmod{\mathbb Z_3[\lambda]}.
$$
Indeed $v_3(z_i)\ge2$ and
$2(j-1)-v_3(2j+1)\ge0$ for $j\ge2$, bounding the higher
terms in the divided difference of $H$. But
$c(\lambda+\delta)(z_1-z_2)$ is a nonzero rational by (1).
The displayed congruence would make the leading residue of the
rational number $H(z_1)^2/H(z_2)^2-1$ a nonzero rational residue
times $1/(\lambda+\delta)$, a contradiction. Thus $z_1=z_2$
and $v_1=v_2$.

## 3. The twist and its dyadic image

Take the smaller coordinate $m$ in absolute value. Then
$n^2-2m^2=q s^2$ gives $m$ odd. In fact $v=m/n$ satisfies
$v\equiv\pm1\bmod8$, since the even leg is divisible by four.
Choose the sign giving $v\equiv1\bmod8$. As in the
[factorization for five](vertex-five.md#2-a-curve-over-the-real-quadratic-field),
conjugate factors $n\pm\lambda m$ are coprime and totally positive.
Thus $(1+\lambda v)/c$ is a square with
$$
                c=d\pi,\qquad \mathrm N(\pi)=q,
$$
where $\pi$ is totally positive. Here $q\nmid n$ by primitivity.
Write $\varepsilon=1+\lambda$. At the dyadic prime
$[c]=[\varepsilon]$ since $(1+\lambda v)/\varepsilon$
is one modulo $\lambda^5$. This determines the choice of prime
above $q$ uniquely if any is possible. Indeed $[\pi/\bar\pi]=[q]$
is $[-1]$ locally, a nonsquare. Totally positive unit factors are
squares. Thus all triples use the same twist, up to square scaling.

Use full two-descent with roots
$e_1=-\lambda c,e_2=\lambda c,e_3=c$ as in
[the descent for five](vertex-five.md#3-rank-at-most-one).
Denote the first two entries by $u_1,u_2$. Locally above 2 the
model is square-scaled from $c=\varepsilon$. Encode each entry
by the four binary exponents on $-1,\varepsilon,\lambda,5$.
These give a basis since unit squares modulo $\lambda^5$ are
$1,3+2\lambda$ and the 16 unit residues have eight such classes.

On $E_\varepsilon$, the Kummer pairs of the first two root
points and points of abscissas $-1+\lambda,-3+\lambda$ are
respectively
$$
  0110\ 1110,\qquad 0110\ 0110,\qquad
  1001\ 0001,\qquad 0001\ 1001.
$$
For the last two abscissas the third entry has class $-1$,
so in both cases the product is a local square. These four
independent vectors exhaust the local image. To verify the
entries, divide each difference by its power of $\lambda$ and
compare the unit modulo $4\lambda$ with the eight products of
$-1,\varepsilon,5$ up to the two unit squares above. Indeed the local
group modulo doubling has order $4\cdot4=16$. On a sufficiently
small open subgroup the formal logarithm identifies doubling with
multiplication by 2 on a rank-two $\mathbb Z_2$ lattice, of index
four. Passing to the full group multiplies this index by the
order four of the kernel of doubling, by counting cosets.

In particular **the exponents of $\varepsilon$ and $\lambda$
in both entries are all equal** in the dyadic basis.

## 4. Inert prime factors of the denominator

All global Kummer entries are supported on the units and primes
of $\lambda d\pi$ by the usual root difference argument.
In this section write
$$
  u_i=(-1)^{A_i}\varepsilon^{B_i}\lambda^{C_i}\pi^{D_i}
                 \prod_{p\mid d}p^{a_{ip}}
                    \quad\bmod F^{\times2}.
$$
At the two real places respectively the first and second root
is smallest. Thus $A_1=0$ and $A_2=B_2+C_2$ over $\mathbf F_2$.
The dyadic calculation and $[\pi]=[d\varepsilon]$ give
$$
                   B_1+D_1=C_1=C_2=B_2+D_2.                \tag{2}
$$
Indeed all rational primes of $d$ have dyadic class $5$.
The six bits $B_i,C_i,D_i$ thus have only three degrees of freedom.

At any prime $\mathfrak p$ above $p\mid d$, all differences of
roots have valuation one. The local Kummer images are represented
by infinity and the three root points. If the abscissa is a unit
or has a pole then all three classes agree and are squares. With
positive valuation one difference must have order greater than
one by the cubic, and the other two classes equal those at this
root. The three nonidentity images have distinct, nonzero
valuation pairs modulo two. Hence the local valuation pair
determines the local image.

For the actual solution the Kummer triple is
$$
                      [\lambda\pi,-\lambda\pi,-1].         \tag{3}
$$
Indeed $n\pm m$ are twice squares by the primitive Pythagorean
parametrization. Thus $[1\pm v]=[d]$ in $F$. All three entries
in (3) are units at $\mathfrak p$, so their local classes are
trivial. In particular $\pi$ and $\lambda$ have the same residual
quadratic character.

For $p\equiv5\bmod8$ the residue field is $\mathbf F_{p^2}$.
The character is $+1$ on rational units and on $\varepsilon$,
and $-1$ on $\lambda$ by their norms. At the first root point
the valuation pair is $(0,1)$ and the unit characters are $(-,+)$
after dividing out powers of $p$. At the second root point they
are $(1,0)$ and $(+,-)$. Thus
$$
                  a_{1p}=C_2+D_2,\qquad a_{2p}=C_1+D_1.
$$
This determines all remaining bits from (2). The global group
modulo doubling has size at most eight, so the rank is at most
one. Section 2 now proves the statement.

## 5. An optional matrix criterion for further denominators

Allow arbitrary squarefree $d$ supported on primes $1\bmod4$,
as forced by the circle. Form a matrix over $\mathbf F_2$ indexed
by the primes $p\mid d$ with $p\equiv1\bmod8$. For distinct
indices put $H_{pr}=[(r/p)=-1]$ in Legendre notation. Set
$$
     H_{pp}=[p\equiv9\bmod16]+
      \sum_{r\mid d,\ r\ne p\ \mathrm{prime}}[(r/p)=-1].
$$
The sum includes the inert prime factors of $d$.
**If $H$ is nonsingular, the conclusion of §1 still holds.**
The empty matrix qualifies.

Let $j$ run over all prime ideals over $d$, and take totally
positive generators $\rho_j$, choosing conjugate generators in
each split pair and $p$ itself for an inert prime. In §4 replace
the prime products by $\prod_j\rho_j^{a_{ij}}$. Write $a_i$
for these exponent vectors. We show that for fixed $B_i,C_i,D_i$
the vectors are uniquely determined and constant on conjugate
pairs. This permits exactly the real and dyadic counts in §4,
since the products then involve rational primes only. Split
rational primes here are $1\bmod8$ and are dyadic squares.

Use additive residual characters $\chi_j$ with values in
$\mathbf F_2$. Put $\alpha_j=\chi_j(\lambda)$,
$\beta_j=\chi_j(\varepsilon)$. Here $\chi_j(-1)=0$ and
$\chi_j(\pi)=\alpha_j$ by (3). Define
$$
 (Ma)_j=\sum_{k\ne j}\chi_j(\rho_k)(a_j+a_k),
 \qquad J=\operatorname{diag}(\alpha_j+\beta_j).
$$
The odd local tests give
$$
           Ma_1+Ja_2=B_1\beta+(C_1+D_1)\alpha,\qquad
           Ma_2+Ja_1=B_2\beta+(C_2+D_2)\alpha .           \tag{4}
$$
Indeed at the first root the first unit character is
$\chi_j(2\lambda\varepsilon)=\alpha_j+\beta_j$.
At the second root it is
$\chi_j(2\lambda c/\rho_j)=\sum_{k\ne j}\chi_j(\rho_k)$.
These correspond to valuation pairs $(0,1)$ and $(1,0)$.
Interchanging entries gives the same table with columns reversed.
Expanding the unit parts yields (4).

The matrices $M,J$ commute with conjugation and both right sides
are conjugation invariant, since $\bar\lambda=-\lambda$ and
$\bar\varepsilon=-1/\varepsilon$. Any nonzero kernel of $M+J$
contains a nonzero conjugation-invariant vector, by adding the
conjugate of a vector to it if necessary. On such vectors the
inert rows are identity rows, since rational units are squares
and $\alpha_j+\beta_j=1$ there. After setting the inert entries
to zero the split rows reduce to $H$. Indeed conjugate prime
generators multiply to the rational prime, and the diagonal
contribution from $J$ is the additive character of $2+\lambda$.
This character equals $[p\equiv9\bmod16]$. For a primitive
sixteenth root of unity $\zeta$ in the algebraic closure of
$\mathbf F_p$, choose $\zeta$ with
$\zeta^2+\zeta^{-2}=\lambda$. Then
$(\zeta+\zeta^{-1})^2=2+\lambda$ and Frobenius fixes this
square root precisely for $p\equiv1\bmod16$ among these primes.

Hence $M+J$ is nonsingular. Adding (4) determines $a_1+a_2$,
and substituting then determines each $a_i$. By uniqueness both
are conjugation invariant, as claimed.
