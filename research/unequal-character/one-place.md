# A criterion without a cutoff on the exponent

Use $n=k+1\ge3$ and the orientation of [the main proof](README.md).
The following is a necessary condition in two families. It does not
assume that class numbers or indices have any particular distribution.

* For **any signs** in the $(1,1,1)$ additive case, suppose
  $Y^n+Y+1$ is irreducible over $\mathbb F_2$. Put
  $f(Y)=uY^n+Y+v$ with $u,v\in\{1,-1\}$.
* For **opposite signs on the endpoints** in the $(1,1,2)$ additive
  case with the 2 at $W$, suppose $n$ is a power of two. Up to
  overall sign put $f(Y)=Y^n\pm2Y-1$.

Let $r$ be a root of $f$, $K=\mathbb Q(r)$ and $\mathcal O_K$ its ring
of integers. In either family, a solution requires at least one of

$$
 \boxed{\quad 2\mid h_K\qquad\text{or}\qquad
 p\mid[\mathcal O_K:\mathbb Z[r]]\ \text{for some }p\equiv1\bmod4.\quad}
$$

Here $h_K$ is the ordinary class number. In particular the index
condition fails if no prime $1\bmod4$ has its square dividing the
discriminant of $f$. This form of the criterion requires no explicit
unit generators or elliptic rank calculation.

## 1. One prime over 2

Assume neither alternative holds. In the first family, 2 is inert
and $r$ reduces to an element other than 0 or 1. In the second,
$f(Y+1)$ is Eisenstein at 2, since all the intermediate coefficients
of $(Y+1)^n$ are even. Thus each field has degree $n$ and a single
dyadic place. In both, $\lambda=(1+r)/(1-r)$ is a dyadic unit. In
the second family $1-r$ and $1+r$ each have norm $\pm2$.

In these fields the narrow class number equals $h_K$. In the first
family with $n$ odd the polynomial has just one real root. Indeed
$Y^n+Y$ is strictly increasing, and the two extrema of $Y^n-Y$ have
absolute value less than 1. For even $n$ there are no real roots if
$u=v$, and there are two of opposite signs if $u=-v$. In the second
family the derivative has one real root and the polynomial has two
real roots of opposite signs. Thus whenever there are two real places
the units $r,-1$ realize all sign patterns. At a single real place
$-1$ suffices.

We use the [narrow Hilbert class field theorem][narrow]. As the
narrow class number is odd, there is no nontrivial quadratic extension
unramified at every finite prime. In particular an element with even
valuations everywhere and square at the dyadic place is a square
in $K$. At an odd prime the square root of a unit can give only a
split or unramified extension.

## 2. Passing from the rational norm to the field

Write $f(Y)=uY^n+wY+v$ allowing the overall sign above.
For $x=(X/Y)^2$ of the main proof, (4) gives
$N_{K/\mathbb Q}(x+\lambda^2)$ a nonzero square, since $f$ is
irreducible. The element
$$
 B=X^2(1-r)^2+Y^2(1+r)^2
$$
differs from $x+\lambda^2$ by a square factor. We show that its
valuation at each odd prime is even.

Fix an odd rational prime $p$. At any prime above it dividing $B$,
$r$ is a unit. If $p\mid X^2+Y^2$, the middle term
$2(Y^2-X^2)r$ prevents $B$ from vanishing modulo that prime.
Otherwise the reduction of $r$ satisfies a reciprocal quadratic
over $\mathbb F_p$. It must lie in $\mathbb F_p$ and be uniquely
determined if there is any such reduction. To see this, distinct
possibilities or a root of degree two would give two distinct roots
$z,z^{-1}$ of $f$ in the algebraic closure of $\mathbb F_p$.
Multiplication of the two equations gives
$$
                    1=w^2+v^2+wv(z+z^{-1}).
$$
For $|w|=2$ this gives $z+z^{-1}=\pm2$, contradicting distinctness.
For $w=1$ it gives $z+z^{-1}=-v$, whence $z^{n+1}=u$. In
characteristic 3 the two roots coincide. Otherwise $z$ has order 3
or 6, so $3\mid n+1$. Then $Y^2+Y+1$ divides $Y^n+Y+1$ modulo 2,
contradicting the first hypothesis.

For $p\equiv1\bmod4$ the order hypothesis makes the chosen root
determine a unique prime of residue degree one. For $p\equiv3\bmod4$,
the sum of two squares defining $B$ now vanishes in $\mathbb F_p$,
forcing $r=1$ or $-1$ modulo the prime. The norms of $1\pm r$ have
absolute values in $\{1,3\}$ in the first family and equal 2 in
the second. Thus here too there is at most one such prime and it
has degree one. The square norm proves the valuation claim.

At 2, $1+\lambda^2/x\equiv1\bmod16$. Section 1 now implies
$x+\lambda^2\in K^{\times2}$, giving the point of the main proof.

## 3. The last local class

Put $\beta=\lambda^2$. By Section 2 here we need no exceptional
primes in the norm step. Take $S$ to consist of the dyadic prime
and the primes with nonzero valuation on $\lambda$ or $\beta-1$.
There is at most one odd member, of norm 3 in the first family. Indeed
$\beta-1=4r/(1-r)^2$, and at most one of $f(1),f(-1)$ has absolute
value 3. An element of $V_S$ locally square at 2 has even valuation
also at this possible prime. Otherwise its norm has rational square
class $3$ or $-3$, neither square at 2. Thus localization on $V_S$
is injective by Section 1. With only one dyadic place, the choice of
a local half can always be matched globally by translating a global
half by a rational 2-torsion point. The induction of the main proof
therefore applies with $m=2$.

**First family, odd $n$.** We have $\beta\equiv1\bmod4$. At $j=2$
the first class in (8) is trivial and the second is represented by 5,
whose norm is $5\bmod8$. A matching global point would have square
first class by injectivity. Its second class is positive at the real
place, and has even valuation over 2. Its norm can have rational
square class only $1$ or $3$, a contradiction.

**First family, even $n$.** Both classes in (8) are trivial since
the residue degree is even. For (9) reduce modulo 2 and put
$c=\bar r$, $a=1/(1+c)$. Then $\bar s=a+a^2$. For
$\bar A^2+\bar A=1$ in the residue field, the absolute trace satisfies
$$
 \operatorname{Tr}(\bar s\bar A)
 =\operatorname{Tr}(a(\bar A+\bar A^{2^{n-1}}))
 =\operatorname{Tr}(a)=f'(1)/f(1)\bmod2=1 .
$$
Here the inverse Frobenius exchanges the two primitive cube roots,
and the trace of $a$ follows by the logarithmic derivative. Thus the
norm of the first class in (9) is $5\bmod8$, using
$N(1+4b)\equiv1+4\operatorname{Tr}(b)\bmod8$. If $u=-v$ there is no
odd prime in $S$, so a global class with even dyadic valuation has
norm of square class $\pm1$. If $u=v$ the field has no real places,
so the norm is positive and its square class is 1 or 3. Both are
impossible.

**Second family.** Now $S$ contains only the dyadic place. The second
class of (8) at $j=2$ is represented by $1+4\beta$. Its square root
generates the unramified quadratic extension locally, because
$z^2+z=\beta$ reduces to an irreducible separable quadratic over
$\mathbb F_2$ and $(1+2z)^2=1+4\beta$. Any matching global class
would give a nontrivial quadratic extension unramified at every finite
place, again impossible. This proves the criterion.

[narrow]: https://www.math.columbia.edu/~chaoli/docs/ClassFieldTheory.html
