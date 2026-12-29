# An explicit uniform bound on the gap product

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
With the notation of [the uniform proof](uniform.md), put
$s=\min(k/n,\ell/r)$. Then
$$
          G=\log_2(P^n Q^r)<2^{3391},\qquad
          G<2^{31}\quad\text{if }s\ge2^{30}.
$$
These estimates precede the last unit-equation step. We give
the constants for the projected curve below, adapting
[the three-intermediate estimates](../hadamard-intermediate/gap-bound.md).

If $s<2^{30}$, [the quadratic argument](slopes.md#7-tracking-one-explicit-constant)
gives $G\le(2^{30})^{112} h<2^{3391}$ by $h\le 2s$, as well as
$\log_2 e<2^{3480}$ directly. Otherwise $S\le 2/(2s-1)$ and
$q=\lfloor45/S\rfloor\ge2^{34}$. We work in this latter range.

## 1. Clearing a jet row

In integral polynomials in $A_*,B_*,\beta_\nu$ give each variable
degree one and each radical variable weight four multiplicatively
in the sum of absolute coefficients. Reducing $\beta_\nu^2$ to
the corresponding homogeneous quadratic preserves degree and cannot
increase this weighted sum, since each quadratic has coefficient
sum at most eight. An optional parameter $w$ has degree zero and
weight one.

At $U=\infty$ put $w=1/U$ and clear $H$ by $wtV$. At $t=m$,
after multiplying by $B_*^2$, the result is
$$
            a(w)V^2+b(w)V+c(w)=0 .
$$
Each coefficient is homogeneous of degree two in $A_*,B_*$,
of degree at most two in $w$, and has coefficient sum at most
14 by the twelve signed terms. For $U=0$ invert all variables
first, exchanging $A_*,B_*$ and permuting the radicands. For
the other two ends exchange $U,V$. Write $D(w)=b(w)^2-4a(w)c(w)$
and use a subscript zero for evaluation at $w=0$. All of
$a_0,c_0,D_0$ are nonzero by Section 2 of the uniform proof.
Here $D$ has weighted sum below $2^{10}$, and $2\sqrt{D_0}$ is a
homogeneous integral polynomial of degree two and weighted sum
at most 16. Indeed, before homogenizing, the discriminant
divided by its lowest nonzero term in $t$ is one of
$1+4t^2,1+t^2/4,1-6t+t^2,1+6t+t^2$ by the
[unit-root calculation](slopes.md#the-phase-surface-and-its-two-unit-roots).
That term is $d^2 t^{2f}$ with $d=1,2$ and $f=0,1$ because
the two lowest-order monomials form a binomial in consecutive
degrees with coefficients of magnitude one or two. Thus
$2\sqrt{D_0}$ is up to sign $2d$ or $d$ times one of $A_*,B_*$
times the corresponding $\beta_\nu$.

The regularized monomials are $w^p V^{\pm d}$ for $0\le p\le24$
and $0\le d\le12$. Use the reversed quadratic in $1/V$ for a
negative power. Through order 44 in $w$ expand the positive
power by the formula
$$
 \frac{1}{(2a(w))^d}\sum_{j=0}^d\binom dj(-b(w))^{d-j}
    (\pm\sqrt{D_0})^j
    \sum_{l=0}^{44}\binom{j/2}{l}(D(w)-D_0)^l D_0^{-l}.
$$
For $a(w)^{-d}$ use
$$
           \sum_{v=0}^{44}\binom{-d}{v}(a(w)-a_0)^v a_0^{-d-v}.
$$
The binomial coefficient with half-integral upper argument has
denominator dividing $4^l$, by the series for $\sqrt{1+z}$ times
an integral power of $1+z$. Thus the single multiplier
$$
                2^{112}D_0^{44}a_0^{56}c_0^{56}
$$
clears every entry, including for the reversed quadratic. It is
independent of $w$ and invertible in every complex component.
All resulting numerators are homogeneous of degree 400 and
have weighted sum below $2^{4096}$. For example, each summand
has at most 44 factors of $D_0$ or $D-D_0$ in total, at most
112 factors of $a,c$ or their constant terms or differences,
and at most 12 of $b,2\sqrt{D_0}$. These factors each cost at
most 11 bits. The three binomial coefficients together cost
at most 80 bits by $\binom{d+v-1}v\le2^{55}$ for $d>0$ and
$|\binom{j/2}{l}|\le2^6$ by the same series. There are fewer
than $2^{15}$ summands.

## 2. The matrix and scalar value

Multiplication by a squarefree $\beta_I$ and reduction to the
basis now give degree at most 404 and weighted sum at most
$2^{4104}$. On substitution of $A_*,B_*$ each scalar coefficient
in that basis has logarithmic size at most $4104+404G$ in bits.

The scalar cover expansions through order $q$ at either end have
common denominator dividing $2^{16(q+1)}$ and coefficient sums
before clearing at most $2^{32(q+1)}$. Indeed each of the four
radicals, after extraction of its initial term, is the square
root of one plus a polynomial of coefficient sum at most eight
and denominator dividing four. Use the same binomial denominator
bound and include the leading constants of magnitude one or two.
The powers of $M$ only shift indices. Each matrix entry uses one
such expansion coefficient and one cleared jet component. Thus in
[Section 4 of the uniform proof](uniform.md#4-small-coefficients-and-evaluation)
we may take
$$
                 \log_2 A_0\le64q+404G .
$$
There $D_0$ denotes the number of columns, unrelated to the
discriminant in Section 1. We have $D_0\le16^2\cdot96 q$ and
$R_0\ge q/129$, so $D_0/(16R_0)<2^{18}$. Since
$\log_2(6D_0)<q$, the box argument gives
$$
              \log_2 Z_0\le2^{18}(65q+404G)+2 .
$$

At every complex embedding the four radical absolute values
are bounded by four and $|\beta_\nu|\le 4\cdot 2^G$. In the
operator $\partial_b$ each numerator
$\Delta_\nu(m(1+z))-\Delta_\nu(m)$ has coefficient sum at
most 64. After multiplying by $\Delta(m)^b$, each radical
ratio costs at most $(b+1)64^b$, since each remaining copy
of a radicand has magnitude at most eight. The monomial in
$M$ costs at most $2^T$. All entries of the evaluation column
have magnitude one. Including $D_0$ terms, the factor $4^b$
and coefficient bound $\sqrt2 Z_0$ gives
$$
                     \log_2 |J|\le 2^{26}q+2^{28}G .
$$

## 3. Product formula and Vieta estimate

Let $Z=\max(z_P,z_Q)$. In the notation of
[Section 1 of the uniform proof](uniform.md#1-parameters)
we have $x+y\le Z+G$, $\log_2 5\le G$ and
$$
     Z-G/S\le |z_P-z_Q|\le 2\sqrt{(Z+G)G}+2G .
$$
Thus $\sqrt{Z/G+1}\le1+\sqrt{4+1/S}$. Squaring and using
$1/S<(q+1)/45$ gives
$$
          24(z_P+z_Q)/G\le (48/45)q+2^{10}\sqrt q .
$$
Substituting in (3) of the uniform proof yields
$$
 (2-0.79-8/128-48/45-180/q-2^{10}/\sqrt q) qG
                 \le 2^{26}q+2^{28}G .
$$
For $q\ge2^{34}$ the coefficient of $qG$ on the left exceeds
$0.07$. This gives $G<2^{31}$ in the asserted range.
