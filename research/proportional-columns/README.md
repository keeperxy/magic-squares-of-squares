# Proportional Gaussian columns

**Proposed results, 2026-12-29.** This is unrefereed AI-generated
mathematics. All height and support sizes are allowed. The
[number-field certificate](verify.gp) requires PARI/GP 2.19.0 or later.

Consider a primitive magic square of nine distinct positive squares.
Suppose two columns of Gaussian indices are, up to independent signs,
$nV,mV$ with coprime integers $n>m\ge1$. The ratio concerns the
columns of indices, not the numerical values of the offsets.

**Theorem.** The following ranges are excluded with no height bound.

* **A pair including a corner** is impossible for $3\le n\le20$.
* **Two odd indices** are impossible in every placement for
  $3\le n\le19$.
* **Two edges with opposite parities** are impossible for
  $3\le n\le10$.

The [separate square-relation argument](../phase-square/) treats
$n=2$. Thus **every placement is excluded through $n=10$**, including
[two edges at $10:7$](descent.md#two-edges-at-107). The general
question of two proportional columns remains open.

There are also restrictions without a cutoff on $n$.

* In **every placement**, [all four relative sign patterns](orientations.md)
  of the three maximal columns must occur. Thus at least four distinct
  primes divide the center. For $m/n\le4/5$ the
  [signs of individual square roots](roots.md) force **at least six**.
  The two proofs use [two Laurent identities](orientation.py) and
  [28 further cases](roots.py), respectively.
* The center root must be $e=h^n$. At every ratio,
  [prime orders and exact lifting](prime-orders.md) give
  $n<\sqrt h\log(h)/48$ and $h>(4(n-m))^4$. For $m/n\le4/5$
  one also has $h>(3(n-m))^6$. These bounds are effective for
  a fixed base $h$.
* For **even $n$**, put $M=2^{4+v_2(n)}$. Then
  [quartic reciprocity](reciprocity.md) gives $h\equiv1\bmod 2M$
  if a corner occurs and $h\equiv1\bmod 3^{1+v_3(n)}M$ for two
  edges. In the latter case the factor $3^{1+v_3(n)}$ divides
  $h-1$ also for odd $n$ and even $m$.
* If the pair includes a corner and the indices have opposite parity,
  the even index must have a prime divisor $p\equiv\pm1\bmod8$.
  If $n$ is even the modulus increases to $2^{4+v_2(n)}$ and the
  prime can be required to have odd multiplicity in $n$. A
  [further residue test](even-index.md) excludes 14 as the even
  index and also applies to infinite classes of indices. For two
  corners or for a larger edge paired with a smaller corner only
  $+1$ is then allowed. For even $n$,
  [quartic reciprocity](reciprocity.md) gives $n\ge514$ for
  two corners and $n\ge6782$ for a larger corner with a smaller
  edge. A larger edge with a smaller corner requires $n>2^{33}$
  when $n$ is even. A larger corner with a smaller **even** edge
  requires [$m\ge19202$](even-index.md#3-a-smaller-even-edge).
  See §§2–3.
* For **two corners**, when $\gcd(nm,6)=1$, the nonzero integer
  $n\chi_{-3}(n)+m\chi_{-3}(m)$ must have at least two different
  prime divisors $\pm1\bmod48$. In particular $n+m\ge9118$. A
  mixed pair with $\gcd(nm,6)=1$ and the sum sign defined in §4
  requires $n+m\ge1551842$.
* For **two edges** at every ratio, a [uniform descent](edge-fields.md)
  requires a prime $1\bmod8$ dividing a specified order index or
  an unramified quadratic extension of one of the indicated fields,
  split at all real and dyadic places. A Hilbert symbol gives the
  final obstruction for both parities.
* For $(2^k+1):(2^k-1)$, $k\ge1$, the
  [number-field descent](descent.md) requires an even narrow
  class number or an odd prime $\pm1\bmod8$ dividing a specified
  order index. For two edges it requires an even **ordinary** class
  number or a prime $1\bmod8$ dividing the index.

[Christopher D. Long, §§3–4][long] gives finiteness for any fixed
ratio and excludes $2:1$ for corners and $3:1$ for edges. We use
his common phase and the project's [Gaussian representation][phase].
The proofs below build on the [cosine quotient argument][angular],
the [square-relation calculation][two] and the
[unequal-character descent][unequal].

## 1. The underlying circle points

Write the four signed offsets in units of the central square $e^2$
as $a,b,a+b,a-b$. The first two are corners, the last two edges.
For every offset $d$ both $1+d$ and $1-d$ are nonzero rational
squares. The Gaussian index at $p^l\parallel e$ is the signed
exponent $j$ in the usual Gaussian factorization, with the two
exponents over $p$ equal to $l+j,l-j$. All center primes split and
at most one index at a prime has magnitude less than $l$. Indeed at
such an index the offset in integer units vanishes modulo $p$.
Two such offsets force all four to vanish by their linear relations,
contradicting primitivity. See [the full derivation][phase].

At every center prime the column $nV$ must attain the maximum, so
$l=n|V_p|$ and the smaller column is the unique exception. Thus
$$
             e=h^n,\qquad h=\prod_{p\mid e}p^{|V_p|}.
$$
Choose one Gaussian prime over each $p$ using the sign of $V_p$,
and let $\alpha$ be their product with exponents $|V_p|$. Choose
odd real parts throughout. Then $N(\alpha)=h$ and $\alpha$ is coprime
to its conjugate. Write
$$
         t=\alpha/\bar\alpha,\qquad q=t^2=\exp(i\theta),\qquad
         s=\sin\theta,\quad c=\cos\theta,\quad s_j=\sin(j\theta).
$$
The two given offsets are $\pm s_n,\pm s_m$. The other two are
of the form $\pm\Im(t_j^{2n})$ with $t_j=\alpha_j/\bar\alpha_j$,
where $\alpha_j$ is obtained from $\alpha$ by conjugating a subset
of its prime powers. Indeed their indices also have maximal
magnitude at every center prime. The unit ambiguity after squaring
is absorbed in the sign.

The phases have infinite order by the nonzero valuations, so no
sine or cosine of a positive multiple vanishes. We have
$$
 C=h^2c=\Re(\alpha^4),\qquad S=h^2s=\Im(\alpha^4).
$$
Each numerator is prime to $h$, $C$ is odd and $8\mid S$. In
particular $1\pm s=(\Re t\pm\Im t)^2$ are rational squares.
The real part of $t$ is odd at 2 and its imaginary part is divisible
by 4.

For an odd prime $p\nmid h$, reduce all these points in the norm-one
group of $(\mathbb Z[i]/p)^\times$. It is cyclic of order
$N_p=p-(-1/p)$, with the Legendre symbol in parentheses. Indeed
it is the multiplicative group of the residue field in the split case
and the norm kernel over the quadratic field in the inert case.
All $t_j/t$ are **squares in this group** by the subset description.
If two of the $t,t_j$ have different 2-parts of their orders,
the larger 2-part must divide $N_p/2$. Otherwise one would be a
nonsquare and the other a square.

## 2. A prime of the even index

Suppose one index $l$ is even and the other $k$ odd, and the pair
includes a corner. Another offset is $s_k\pm s_l$ up to sign, since
two corners give both edges, and a mixed pair gives the other corner.

The integer $|C|$ cannot be a square. Otherwise $|c|$ is a square
and, after interchanging $\Re t,\Im t$ if needed, we have three
squares $1,1-v^2,1-2v^2$ in arithmetic progression with nonzero
square difference, where $v$ is the second coordinate of $t$ after
interchange. This contradicts [Fermat's right triangle theorem][fermat].

Take any $p\mid C$ and let $r=v_p(C)$, $w=v_p(l)$. Then $q^2=-1$
in the residue group, $t$ has order 8 and $p\equiv\pm1\bmod8$.
In particular $s_k\equiv\sigma\bmod p$ for some $\sigma=\pm1$,
while $s_l\equiv0$. The exact valuations are
$$
 v_p(s_l)=r+w,\qquad
 v_p(1-\sigma s_k)=2(r+v_p(k)).                            \tag{1}
$$
In fact $-q^2$ differs from 1 to order $r$ at either place over $p$,
by $q^2+1=2cq$. Raising to power $j$ adds $v_p(j)$ to this order
by the binomial theorem in an unramified local field. For $l$ even
this gives the order of $s_l$ and for $k$ odd that of $\cos(k\theta)$.
Use $(1-\sigma s_k)(1+\sigma s_k)=\cos^2(k\theta)$.

If $p\nmid l$, (1) gives valuation $r$ for $1-\sigma(s_k\pm s_l)$,
which is a square. Thus **every prime occurring to odd exponent
in $C$ divides $l$**, and at least one exists. In particular powers
of two, or even indices supported on 2 and primes $3,5\bmod8$, are
impossible in these placements.

### Stronger congruences

If $n$ is even, each $p\mid C$ makes the third offset $s_k\pm s_l$
equal to $\pm1$ modulo $p$. Hence $t_j^{2n}$ has order 4 and the
2-part of the order of $t_j$ is $2^{3+v_2(n)}$. Since $t$ has
order 8, §1 implies
$$
                         p\equiv\pm1\bmod 2^{4+v_2(n)}.      \tag{2}
$$

In a mixed pair with **even edge index** the fourth offset is
$\pm 2s_k\pm s_l$. Its reduction is $\pm2$. Thus $-1,3$ must
be squares modulo $p$ as well, giving $p\equiv1\bmod24$. For even
$n$ this combines with (2) to give $p\equiv1\bmod 3\cdot2^{4+v_2(n)}$.

For **two edges** one can still use the comparison of orders, even
though the square argument above for $s_k\pm s_l$ does not apply.
Each remaining corner is $\pm1/2\bmod p$. Thus $t_j^{2n}$ has
order 12, since a unit vector with sine $\pm1/2$ has cube $\pm i$
and does not have order 4. Here $p\ne3$ since $p\equiv\pm1\bmod8$.
It follows that $p\equiv\pm1\bmod24$, and for even $n$ the comparison
gives $p\equiv\pm1\bmod 3\cdot2^{4+v_2(n)}$. These conditions concern
all primes of $C$, without claiming any of them divides the even
edge index.

## 3. An even larger index in a pair containing a corner

Take $n$ even, $m$ odd. For **every** $p\mid C$, writing $r=v_p(C)$
and $w=v_p(n)$, one has
$$
          r=w\quad\text{or}\quad r\ge w+2,\qquad r\equiv w\bmod2 .
                                                               \tag{3}
$$
In particular the squarefree part $d$ of $|C|$ is a nontrivial
divisor of the squarefree part of $n$.

Indeed at the additional offset $f=s_m\pm s_n$ we have
$v_p(1-\sigma f)\ge2w+2$, with $s_m\equiv\sigma\bmod p$.
To see this, $t_j^{4n}\equiv-1$ for the corresponding full phase.
Writing $n=p^w n_0$, the $p^w$-power map on the residue group is
invertible, so $t_j^{4n_0}\equiv-1$ already. Lifting as in (1)
gives valuation at least $1+w$ for the cosine and at least $2+2w$
for $1-\sigma f$. If $r<w$, then $p\nmid m$ and (1) gives valuation
$2r$ instead. For $r>w$ it gives $r+w$, which must be even and at
least $2+2w$.

If the larger index is a corner, $r=w$ is impossible. In addition
to $s_m\pm s_n$, another full offset is $s_m\mp s_n$ for two
corners, or $s_m\pm2s_n$ with matching sign in the mixed case.
Both satisfy the same lifting bound, and subtraction gives
$r+w\ge2w+2$. For **two corners**, the two squares have opposite
leading residues at order $r+w$, so $-1$ is a square modulo $p$.
This selects the positive sign in (2), as also holds for a mixed
pair with the even index on the edge by §2.

### A quartic residue condition

Suppose the pair consists of two corners, or the even index belongs
to an edge in a mixed pair. Then $p\equiv1\bmod 2^{4+v_2(n)}$ for
every $p\mid C$, and
$$
                      \prod_{p\mid d} (2/p)_4=1,             \tag{4}
$$
where $(2/p)_4=2^{(p-1)/4}\bmod p$ is interpreted as $1$ or $-1$.
For example if the only eligible prime of $n$ is 97, the pair of
corners is impossible since $2^{24}\equiv-1\bmod97$.

Write $\alpha=x+iy$ and put $R_\pm=x^2-y^2\pm2xy$.
These are coprime odd integers with product $C$. Let $d_\pm$ be the
positive squarefree parts of $|R_\pm|$, respectively. At any $p\mid
d_+$ we have $p\nmid y$ and $x/y=-1\pm\sqrt2$. Thus
$$
            (d_-/p)=(R_-/p)=(-4xy/p)=((1\pm\sqrt2)/p).
$$
The two choices agree since their product is $-1$. At $p\mid d_-$
the same argument uses $R_+=4xy\bmod p$ with $x/y=1\pm\sqrt2$.
In either case $2+\sqrt2$ is a square, being
$(\zeta+\zeta^{-1})^2$ for a suitable primitive sixteenth root
$\zeta$ in $\mathbb F_p$. Since $2+\sqrt2=\sqrt2(1+\sqrt2)$,
the final symbol is $(2/p)_4$. Multiplying all these equalities gives
(4) by quadratic reciprocity between $d_+$ and $d_-$. This permits
either of them to be 1.

### A mixed pair with the larger index on the edge

Every $p\mid d$ has $w=v_p(n)\ge1$, $p\equiv1\bmod96$, and
$$
        (2+\sqrt3)^{(p-1)/8}=1
         \quad\text{in }(\mathbb Z/p^{w+1}\mathbb Z)[\sqrt3] . \tag{5}
$$
Here $\sqrt3$ denotes a formal root of $T^2-3$.

The remaining edge has offset $\pm2s_m\pm s_n$. Since $r\ge w$,
(1) makes this $\pm2\bmod p^{2w}$. Its full phase $t_j^{2n}$
has imaginary part equal to the offset up to sign. Work at a split
place above $p$, identifying $i$ with one of its two values in
$\mathbb Z_p$. A norm-one point with this imaginary part satisfies
$Z-Z^{-1}\equiv\pm4i\bmod p^{w+1}$. Thus $t_j^{2n}$ is congruent
to one of $\pm i(2\pm\sqrt3)$, since the roots are distinct modulo
$p$ and $2w\ge w+1$.

The point $t$ of order 8 modulo $p$ is a square in the residue group
since $32\mid p-1$. By §1 the same holds for $t_j$, so it is a
square in $\mathbb Z_p^\times$ by Hensel lifting. Raising $t_j^{2n}$
to $(p-1)/8$ therefore gives 1 modulo $p^{w+1}$, by Fermat's little
theorem and lifting through the factor $p^w$ of $n/2$. This exponent
kills $\pm i$ as well. The two values of $2\pm\sqrt3$ are inverses,
so the congruence holds at both roots of $T^2-3$, proving (5).

No prime below $2^{32}$ passes even the test modulo $p^2$. The
following exact PARI/GP calculation counts 6,351,302 primes and zero
survivors. Since $p$ is odd and $n$ is even this gives $n>2^{33}$.

~~~gp
default(nbthreads,1);
go(N) = {
  my(c=0,s=0,z=Mod(2+y,y^2-3),w);
  forprimestep(p=97,N,96,
    c++; w=(z*Mod(1,p^2))^((p-1)/8);
    if(w==1,print("candidate ",p);s++)
  );
  print("count ",c," retained ",s, " time ms ", gettime())
};
gettime();go(2^32)
~~~

## 4. Two odd indices prime to 3

Use $T_j$ as in [the descent](descent.md) and define
$\chi_{-3}(j)=1$ or $-1$ according as $j\equiv1$ or $-1\bmod3$.
Suppose $\gcd(nm,6)=1$ and one additional offset is, up to sign,
$$
                        f=T_n(s)+T_m(s).
$$
Two corners always supply this sign since they give both edges.
For a mixed pair the other corner can give this sign or the difference.

Both $1+2s$ and $1-2s$ are nonsquares in $\mathbb Q$. Otherwise
$1-s,1,1+s$ would extend to four rational squares in arithmetic
progression, contrary to [Fermat's four squares theorem][four].
Neither is a negative square either, by its residue 1 modulo 8.
They have square denominators and coprime odd numerators
$h^2\pm2S$. Hence each has a different prime of odd valuation.

At any such prime $p$, $s\equiv\eta/2$ with $\eta=\pm1$.
Since $1\pm s$ are squares, both 2 and 3 are squares modulo $p$.
Here $p\ne3$ since $3\mid S$ by the squares in the norm-one group
modulo 3. In particular $p\equiv\pm1\bmod24$. For $j=n,m$,
$$
 T_j(\eta/2)=\eta/2,\qquad
 T'_j(\eta/2)=j\chi_{-3}(j)
$$
by $T_j(\cos u)=\cos(ju)$ at $u=\pi/3$ and oddness. It follows that
$$
 p\ \mid\ \kappa=n\chi_{-3}(n)+m\chi_{-3}(m).                \tag{6}
$$
Otherwise $1-\eta f$ would have the odd valuation of $s-\eta/2$
by Taylor expansion, impossible for a square. The two primes are
distinct and $\kappa\ne0$.

For two corners the other edge vanishes at $p$. Now $q$ has order
12 and $t$ order 24, while the other edge gives $t_j^{4n}=1$.
The 2-parts differ since $n$ is odd. By §1 we get $48\mid N_p$.
The two smallest possible primes are 47 and 97, so evenness of
$\kappa$ gives $n+m\ge|\kappa|\ge 2\cdot47\cdot97=9118$.

For a mixed pair the remaining edge has magnitude $3/2$ up to sign
modulo $p$, since the two terms in the other corner are each $\eta/2$.
Thus $-1,5$ are squares too. The prime must be $1\bmod24$ and
$\pm1\bmod5$. A further restriction follows from the full
edge phase. At one split place, this phase has one of the values
$$
                   \pm i\,(3\pm\sqrt5)/2
$$
since its imaginary part is $\pm3/2$. By §1, its quotient by
$t^{2n}$ is a fourth power, with the sign harmless since
$8\mid p-1$. Now $t^{2n}$ has order 12 by $\gcd(n,6)=1$.
Its cube is $\pm i$ and it is a square. Thus it has the same
fourth-power class as $i$. It follows that
$$
     \frac{3+\sqrt5}{2}=\left(\frac{1+\sqrt5}{2}\right)^2
                 \quad\text{is a fourth power modulo }p .
$$
The other choice gives its inverse. Equivalently
$(1+\sqrt5)/2$ is a square since $-1$ is a square.

The only primes below 1009 satisfying the first two congruences
are $241,409,601,769$. The first three fail the new test and
769 and 1009 pass. This small check can be made with the following
exact calculation.

~~~python
from math import isqrt

for p in range(25, 1010, 24):
    if p % 5 not in (1, 4) or any(p % j == 0 for j in range(2, isqrt(p) + 1)):
        continue
    r = next(j for j in range(p) if (j*j - 5) % p == 0)
    print(p, pow((1 + r) * pow(2, -1, p), (p - 1) // 2, p) == 1)
~~~

Consequently $n+m\ge|\kappa|\ge 2\cdot769\cdot1009=1551842$.
Also both $h^2\pm2S$ are positive in this mixed case. The residue
argument up to the congruence $p\equiv1\bmod24$ applies to every
prime dividing either integer, regardless of valuation. Both
integers are $1\bmod8$, so neither can have negative sign.

## 5. Combining the exclusions

For opposite parities with a corner, the only even index through 20
having a prime divisor $\pm1\bmod8$ is 14. It is excluded by
[the test at 31](even-index.md). For two odd indices with a corner
take an edge if given two corners, or the other corner if given one
edge. The additional offset is $T_n(s)\pm T_m(s)$ up to sign.
The sum for indices both prime to 3 is excluded by §4. For the other
signs the [first descent](descent.md#5-exact-computation) covers
$3\le n\le9$ and the [supplement](corners.md) covers
$11\le n\le19$, sometimes using the other edge of a mixed pair.
For two edges the first descent covers both ranges stated at the start.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-geometry.md
[phase]: ../laurent-certificates/proof.md#1-from-offsets-to-phases
[angular]: ../three-offsets/angular-relations.md
[two]: ../phase-square/README.md
[unequal]: ../unequal-character/README.md
[fermat]: ../prime-support/two-block-exponent-one.md#2-a-fermat-descent-lemma
[four]: https://arxiv.org/abs/0712.3850
