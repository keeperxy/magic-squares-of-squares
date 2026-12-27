# Division on split elliptic curves

**AI-generated, unrefereed proof, 2026-12-27.** Use the notation of
the [determinant table and common inputs](README.md). This covers
the elliptic rows, with [one additional argument](conics.md) for
rows 8 and 15. The method adapts the
[unequal-weight descent](../unequal-character/). A difference here is
that $t$ need not be a square, and divisibility of local torsion can
vary from one place to another.

## 1. Starting with three squares

Take $S$ to consist of the primes over 2 and the primes where $t$ or
$1-t$ has nonzero order. We show that $X+t$ is a square in $K$.

First its class is in $V_S$. Use the primitive integral polynomial
of $t$, taking its reciprocal if necessary so the leading coefficient
is a power of two up to sign. Write $\eta=t$ or $1/t$ accordingly.
In the reciprocal case $N(t)$ is checked square and
$$
 X+t=Xt(X^{-1}+\eta).
$$
Thus in either case it suffices to treat a number $B+\eta$ with
$B=X$ or $X^{-1}$ and square norm. At odd $p$ the generator $\eta$
is integral. For $v_p(B)<0$ the orders at all primes over $p$ are
even. Otherwise a divisor over $p$ requires the residual value $-B$
of the generator.

The polynomial discriminant divided by the field discriminant is a
power of two, except for an extra factor $5^2$ in row 3. Away from
that exception, the local order at an odd prime is maximal, by the
index formula after making the polynomial monic over $\mathbb Z_p$.
The specified residue thus picks at most one prime of residue degree
one. Its order is even by the norm. In the exception the only
multiple root modulo 5 is zero. A simple root still picks one prime
of degree one by Hensel's lemma, and the primes with residual value
zero are already in $S$.

Write $m_0=2$ if $t$ is integral everywhere above 2, and $m_0=3$
otherwise. In the latter rows $4t$ is integral there. In all cases
$j\ge m_0$. Thus $1+t/X$ is 1 modulo 16 everywhere above 2 and
$X+t$ is locally square. The localization
$$
 A: V_S\longrightarrow\bigoplus_{P\mid 2}K_P^\times/K_P^{\times2}
$$
is checked injective except in row 15.

### Removing the kernel in row 15 at the start

Here $S$ consists of the two primes over 2 and $\dim\ker A=2$.
In `witness15` in [the certificate](verify.gp), the first polynomial
defines the field with generator $\xi$ and $b_0=-1-\xi^2/2$. The
second list is
$$
 \mathcal D=(1,\kappa,\nu,\kappa\nu).
$$
The three entries after 1 have even orders everywhere, are positive
at both real places and are squares at both dyadic places. They give
the three nonzero classes in the kernel, as the following sieve also
proves.

For $p=5,11,19$ each entry $d$ of this list is a unit at every
$P\mid p$. If $[X+t]=[d]$ and $v_p(X)<0$, then $d$ is square in every
residue field above $p$, since $X$ is square and $t$ integral. For
integral $X$ its residue $r$ must make $r,r+1$ squares modulo $p$
and $(r+t)d$ square at every residue field above $p$. Zero residues
are allowed. For both $\epsilon$, `sieve` checks that each $d\ne 1$
fails both alternatives at some $p$ in this list. In particular no
such $d$ is a global square, since then it would pass the first
alternative at every $p$. This proves both the kernel description
and $[X+t]=0$.

## 2. Global points and local halves

We now have a point of abscissa $X$ on
$$
 E:\quad y^2=x(x+1)(x+t)
$$
over $K$. Write $\delta(P)=([x],[x+1])$ for its Kummer map, with
zero image at infinity. At a cubic root replace a vanishing difference
by the product of the other two. Over $K$ and each completion this is
a homomorphism with kernel $2E$. For the homomorphism, intersect
with a line and evaluate the resulting cubic at each of its original
roots. If the line contains $(e_i,0)$, divide the intersection
polynomial by $x-e_i$ before evaluating at $e_i$. The derivative
of the squared linear term then vanishes, giving the product of the
other two differences as required. A vertical line gives an inverse
pair, with equal classes. For the kernel use
[Bekker and Zarhin's formula][halves].
With $e_0=0,e_1=-1,e_2=-t$, choose $r_i^2=x-e_i$ and
$r_0r_1r_2=-y$. A half has abscissa $h$ with
$$
 h-e_i=(r_i+r_j)(r_i+r_k),\qquad \{i,j,k\}=\{0,1,2\}.
$$
For $y\ne0$ either relative sign can be prescribed independently
since a simultaneous sign change adjusts the product.

For any global point, $\delta$ belongs to $V_S^2$. Away from $S$
the roots are integral and distinct modulo the prime. A pole has
the same order in all three differences. A positive order occurs in
at most one. In either case the product forces even order. At a real
embedding the sign bits $a,b$ of the two coordinates satisfy
$$
 b=\mathbf 1_{t>1}\,a.
$$
This follows by ordering the three roots, including the values at the
roots by the replacement rule.

Let $D=(0,0)$ and $J=(-1,0)$. Their classes are
$([t],0)$ and $([-1],[1-t])$. When $t=\lambda^2$ in the field in
question, $L=(\lambda,\lambda(1+\lambda))$ has double $D$ and class
$([\lambda],[1+\lambda])$. At each dyadic place the script uses $D,J$
if the first has nonzero class, and $L,J$ otherwise. It checks rank
two. These classes span the image of local torsion. Indeed the
2-primary torsion is finite and has two independent points of order
two. It injects modulo doubling into the Kummer space since a half
of a torsion point is torsion. In the first case its order is four,
and in the second eight. The indicated generators span modulo doubling
and so generate the finite 2-group.

### The comparison matrix

For $g$ dyadic places and $d_S=\dim V_S$, form a binary matrix $M$
with $2d_S+2g$ columns.

* The first $2d_S$ columns give the localizations of the two global
  classes. Append the real equations $b+\mathbf 1_{t>1}a$.
* Add the two torsion columns at each place supported **only there**,
  with zero real rows. Write $T$ for their dyadic matrix.

For this matrix, append zeros to each local target for the real equations.
There are always two independent elements of the kernel from global
torsion together with its localizations. The script checks independent
dyadic images of $D,J$ except in row 4, where it checks those of
$L,J$ with $\lambda\in K$.

Suppose we track dyadic reference points $P_v$ such that a global
point $P$ differs from them by local 2-primary torsion. This holds
at the start with the actual point. Then the vector of $\delta(P_v)$
must be in the image of $M$. If this vector is zero and
$\dim\ker M=2$, the two global torsion choices account for the entire
kernel. Subtracting a global torsion point gives a global point with
zero Kummer image. Take a global half. Its difference from any chosen
local halves is again 2-primary torsion, so the argument repeats.

In row 15 the four further dimensions of the kernel are accounted for
by $\ker A$ in the two coordinates, with zero coefficients on the local
torsion columns. The representatives in $\mathcal D$ are totally
positive. After
subtracting global torsion as above the local errors have zero class,
hence vanish because the local 2-primary torsion has order four
everywhere in this row. The possible global classes now have both
coordinates in $\mathcal D$. The [conic calculation](conics.md#2-row-15)
forces both trivial whenever this passage to a half is needed.

## 3. Reaching the decisive step

Here and below congruences at a dyadic place use $v(2)=1$. At a
reference point of abscissa $1/z_0$ with $z_0=4^j u$,
$u\equiv1\bmod8$ and $j\ge m_0$, take the local half of abscissa
$$
 h=\frac{(1+R)(1+S')}{z_0},\qquad
 R=\sqrt{1+z_0},\qquad S'=\sqrt{1+t z_0},
$$
choosing the roots equal to 1 modulo 4. In all places
$$
 4^{j-1}h\equiv1+4^{j-1}(1+t),\qquad
 4^{j-1}(h+1)\equiv1+4^{j-1}t\pmod8 .
$$
Indeed $(1+\sqrt{1+c})/2\equiv1+c/4\bmod8$ for
$c\equiv0\bmod16$ with the indicated sign. This follows by rationalizing
the difference of the root and 1. The input congruence on $u$ suffices
even when $u$ belongs only to the local field.

For $j>m_0$ both residues are 1, so the new class is zero and
$1/h$ satisfies the starting congruence with $j$ decreased by one.
At $j=m_0$ the class of this half is the vector $\Lambda$ given by
the two displayed residues. The table gives the verified values for
both choices of $\epsilon$ where applicable. The last column is the
rank increase on adjoining the target to $M$. The target is $\Lambda$
except for row 11.

| Row | $d_S$ | $g$ | $m_0$ | $\dim\ker M$ | Increase |
|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 2 | 3 | 2 | 1 |
| 2 | 4 | 2 | 3 | 2 | 1 |
| 3 | 5 | 1 | 2 | 2 | 1 |
| 4 | 5 | 1 | 2 | 2 | 1 |
| 5 | 9 | 2 | 3 | 2 | 1 |
| 6 | 5 | 2 | 2 | 2 | 1 |
| 7 | 10 | 3 | 2 | 2 | 1 |
| 8 | 8 | 2 | 2 | 2 | 0 |
| 9 | 4 | 2 | 2 | 2 | 1 |
| 11 | 5 | 1 | 2 | 2 | 1 |
| 14 | 7 | 2 | 2 | 2 | 1 |
| 15 | 11 | 2 | 2 | 6 | 1 |

A rank increase rules out the required global half. In row 8 the
[conic calculation](conics.md#3-row-8) rules out the surviving class.

### Row 11

Here $\Lambda=0$ and $1/h=4u_1$ with $u_1\equiv1\bmod8$.
The residue degree is even and $s=(t-1)/4$ is integral. Use the
last half of the [unequal-weight argument](../unequal-character/README.md#the-last-half)
with an explicit lift at the ramified place. Take
$$
 A^2+A=u_1,\qquad B^2+B=t u_1
$$
with the same reduction, possible by Hensel's lemma above a primitive
cube root of unity. Subtracting gives $B-A\equiv4s\bmod8$ since
$B+A+1$ is a unit and is then 1 modulo 2. The new half using
$1+2A,1+2B$ has abscissa $(1+B)/A$. Its two classes are represented by
$$
 1+4sA,\qquad (1+2A+4s)/A.
$$
For the first use $(1+A)/A=u_1/A^2$ and $1/(1+A)\equiv A\bmod2$.
Both representatives are units. The script verifies
$A^2+A\equiv1\bmod8$ for its approximation, which fixes the chosen
root modulo 8 by the unit derivative. This gives the target in the table.

[halves]: https://arxiv.org/abs/1702.02255
