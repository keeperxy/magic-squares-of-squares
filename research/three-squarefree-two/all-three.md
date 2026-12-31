# Counting all primitive grids with a three-prime large corner

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $N_3(Y)$ count primitive magic squares of nine distinct
positive integer squares for which one of the two largest
[coefficient corner roots](../progression-extension/) $x=c,d$
is at most $Y$ and has exactly three distinct prime divisors.
Use positive roots. Counting both choices of $x$ and all
symmetries separately is allowed. For $Y\ge3$,
$$
          \boxed{N_3(Y)\le Y^{1/3}
                 \exp\!\left(O\left(\frac{\log Y}
                                     {\log\log Y}\right)\right).}
$$
In particular $N_3(Y)\ll_\epsilon Y^{1/3+\epsilon}$. There is
**no restriction** on the three exponents or how much of each
power divides any other corner root.

The [fixed-denominator argument](ratios.md) controls families of
grids, even when their heights are unbounded. Here its direct
use leaves a single multiplicity pattern $(2,2,1)$. Two short
coefficient comparisons bound the allowed fraction of residue
classes for each fixed form by $1/2+O(1/\sqrt\ell)$ at almost
every auxiliary prime $\ell$. A
projective version of Gallagher's larger sieve finishes the proof.

## 1. Removing variable powers

Write $\mathcal B(Y)=\exp(O(\log Y/\log\log Y))$, allowing the
implicit constant to change. This absorbs fixed powers of
$\log Y$. Call a prime strictly partial if its exponent in
$\prod_i(x,z_i)$ is positive but strictly less than that in $x$,
where $z_i$ are the other three corner roots.

For a fixed cofactor $M\le Y$, [§2 of the denominator argument](ratios.md#2-removing-one-or-two-prime-powers)
and [the case of different lines](separate.md) give two bounds.

* Varying one prime power coprime to $M$ costs at most
  $\mathcal B(Y)$ grids in total.
* Varying two powers of distinct primes coprime to $M$ costs
  at most $\mathcal B(Y)$ grids in total if neither is
  strictly partial.

All uses below count positive integers up to the indicated bounds,
so there is no need for a prime density estimate.

With no strictly partial primes, fix the smallest prime power
$M\le Y^{1/3}$ and apply the second bound. With just one such
prime $p$, write its power as $p^a$, $a\ge2$. If $p\le Y^{1/3}$,
fix $p,a$ and apply the second bound. Otherwise
$M=x/p^a\le Y^{1/3}$, so fix $M$ and use the first.

With at least two strictly partial primes and total multiplicity
at least six, write the underlying primes as $u<v<w$. Then
$$
                 x\ge u^3v^2w\ge(uv)^3 .
$$
Indeed two distinct primes occur at least twice, and an additional
factor is at least $u$. Fix $u,v$ and their two exponents, then
remove the power of $w$ by the first bound. There are at most
$Z(1+\log Z)$ ordered pairs of integers with product at most $Z$
by summing $Z/u$. Taking $Z=Y^{1/3}$ gives the result in this case.

## 2. A square value with a variable prime

It remains to handle
$$
             x=p^2q^2r,\qquad p<q,
$$
where $p,q$ are strictly partial and $r$ is a third prime of
arbitrary size. Fix $p$. The following two lemmas supply the
same alternatives, according as $r$ is
[free](free-discriminant.md) or
[fully shared](full-discriminant.md).

1. A quotient of two oriented elements $w_i,w_j$ has denominator
   dividing $p^4$. In that case the total number for this $p$
   is at most $\mathcal B(Y)$ by [the first ratio bound](ratios.md).
2. There exist coprime integers $h,k$ and one of $O(1)$ homogeneous
   forms $D(H,L)\in\mathbf Z[H,L]$ of degree 16 depending only on
   $p$ and finitely many choices, such that
   $$
                 h^2-2k^2=q,\qquad \max(|h|,|k|)\ll\sqrt q,
                        \qquad D(h,k)=z^2\quad(z\in\mathbf Z).
   $$
   For every prime $\ell\nmid 6p$ the reduction
   of $D(H,1)$ is not a square in
   $\overline{\mathbf F}_\ell(H)$.

The two lemmas use the same normalization of a generator
$h+k\sqrt2$ over $q$. In particular the projective slope
$[h:k]$ determines $q$ and each form has a uniform bound
on its degree even when $r$ tends to infinity.

## 3. The larger sieve for these slopes

Suppose $Q\le q<2Q$, $Q\ge2$. For each form the number of
distinct slopes is $O(\sqrt Q)$, with an absolute constant.
Here is the determinant argument, as in
[Zywina's projective larger sieve](https://davidzywina.github.io/papers/Quantitative-HIT.pdf#page=9).

For $\ell\nmid6p$, any slope reducing to a finite point gives
a square value of $D(H,1)$, since multiplying a representative by
a nonzero scalar changes the value by a sixteenth power.
The [Weil bound for square values, Theorem 2](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=2)
applies since $Z^2-D(H,1)$ is absolutely irreducible.
Allowing infinity, at most $\nu_\ell=\ell/2+O(\sqrt\ell)$
classes are available, with a common positive error constant.

Take $m>0$ distinct primitive slopes, one representative for
each. For two different slopes, a common reduction implies
$\ell\mid hk'-h'k$, a nonzero integer of absolute value
at most $C Q$ for an absolute $C$. Counting ordered pairs that
coincide at each prime by Cauchy–Schwarz gives
$$
  \sum_{\substack{\ell\le L\\\ell\nmid 6p}}
       \log\ell\left(\frac{m^2}{\nu_\ell}-m\right)
                    \le m(m-1)\log(CQ).
$$
We use
$$
 \sum_{\ell\le L}\log\ell\ll L,\qquad
 \sum_{\ell\le L}\frac{\log\ell}{\ell}=\log L+O(1),
$$
with both sums over primes. For the first, primes in $(n,2n]$
divide $\binom{2n}{n}\le4^n$ and one sums over dyadic intervals.
For the second, expand $\log(\lfloor L\rfloor!)$ by prime powers.
Terms with exponent at least two are $O(L)$ since
$\sum_{\ell}\log\ell/(\ell(\ell-1))<\infty$, and rounding the
first powers also costs $O(L)$ by the first estimate. Compare
with $L\log L+O(L)$.

Omitting $2,3,p$ costs $O(1)$ in the second estimate. The errors
from $1/\nu_\ell=2/\ell+O(\ell^{-3/2})$ are summable with
weight $\log\ell$. Thus
$$
                  m(2\log L-\log(CQ)-O(1))\ll L.
$$
Taking $L=C'\sqrt Q$ with sufficiently large absolute $C'$
makes the parenthesis at least one, as required.

## 4. Combining the two counts

Use dyadic intervals with lower ends $P,Q,R$ for $p,q,r$.
Then $P\le Q$ and $P^2Q^2R\le Y$. Fixing $p,r$ and removing
$q^2$ costs at most $PR\mathcal B(Y)$ grids for the box.
Alternatively, fix $p$ and use §§2–3. Outside the first
alternative there, we have $O(\sqrt Q)$ possible $q$ per $p$.
Fix $p,q$ and remove $r$, giving at most
$P\sqrt Q\mathcal B(Y)$ grids including the first alternative.
Finally
$$
             (P\min(R,\sqrt Q))^3\le P^3RQ\le P^2Q^2R\le Y.
$$
This gives the asserted count in each box and hence, absorbing
the logarithmically many choices in each direction, in total.
