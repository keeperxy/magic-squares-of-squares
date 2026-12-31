# The entire steep interval at a deficient midpoint in one orientation

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use [the opposite endpoint hypotheses](midpoint-opposite.md)
and the orientation there. In particular one matching direction
is absent, its partner is a prime power, and the indices of
the exceptional prime are $(m,\zeta k,k,-k)$ with $|m|<k$.
Put $\delta=\epsilon\zeta$, $A=k+\delta m$, $B=k-\delta m$.

**Theorem.** If $A>6B$, equivalently $\delta m>5k/7$, the
product $L_b$ is nonsquare.

Together with the [first interval](midpoint-opposite.md) and
the [next four intervals](midpoint-sectors.md), this leaves only
$B>6A$ among nonzero intermediate indices of this type. Section 3
also excludes the sign pair $(\delta,\sigma)=(1,1)$ throughout
that remaining interval.

## 1. Two order tests

Assume $L_b$ is square. Keep the two local parameters
$\alpha,\beta$, of orders $A,B$ at the zero of $\lambda$,
the signs $\delta,\sigma$ and the basis of seven functions from
[the preceding local calculation](midpoint-opposite.md#3-leading-coefficients).
The [coefficient file](midpoint_steep.json) starts with four groups
$[\delta,\sigma,1,y,\text{polynomials}]$, two polynomials per
group, in the same row encoding as there. Form $2F=H+\bar H$
for each polynomial. The table gives $y$, the two coefficients
of $\alpha\beta^y$ in $2F$ and the largest real bound $W$
in each group.

| $\delta$ | $\sigma$ | $y$ | First coefficient | Second coefficient | Maximum $W$ |
|---|---|---:|---:|---:|---:|
| $+$ | $+$ | 7 | $9825/2$ | $2989/2$ | 1238193 |
| $+$ | $-$ | 7 | $29135/4$ | $-18123/4$ | 3376842 |
| $-$ | $+$ | 3 | $-39$ | $-55/16$ | 15281 |
| $-$ | $-$ | 9 | $-133397464609/4096$ | $-159610961669/4096$ | 87011291732 |

The [checker](midpoint_steep.py) verifies the two conditions
$$
      i\ge1,\qquad 6i+j\ge6+y                                  \tag{1}
$$
for every nonzero term $\alpha^i\beta^j$ of $2F$. The second
test is the ordinary finite weight test with weights $(6,1)$.
The first must account for **all** powers of $\beta$ at each
of finitely many powers of $\alpha$. This is done in §2.

By (1),
$$
              Ai+Bj=(A-6B)i+B(6i+j)\ge A+yB ,
$$
with equality possible only at $(1,y)$. In each pair the numerators
have gcd one and the denominators are powers of two. Thus one $F$ has order exactly
$A+yB$, since the exceptional prime $p$ is odd.

Use the [same integrality argument](midpoint-opposite.md#4-integrality-and-the-small-cases)
at all other places. The checker verifies the full-place test
with truncation depth 32, including the depth requirement for
every monomial, and uses the absolute basis weights
$(1,4,4,7,16,28,49)$. The selected $F$ is a nonzero integer.
As $p\ge5$, $A\ge6B+1$ and $B\ge1$, the table gives
$$
              5^{7+y}\le p^{A+yB}\le |F|\le W<5^{7+y},
$$
a contradiction.

## 2. A finite check in one coordinate

Use $b=\beta^2$, $E=1-b^2$ and set
$\alpha=Z\sqrt E$ with the unit square root of constant term
one. Put $z=Z^2$, $a=zE$, $h=ab$. All computations below
are with polynomials in $b$ over $\mathbf Z[1/2]$, truncated
only in $z$.

In the [formulas for $Y,I,J$](midpoint-opposite.md#2-two-local-parameters),
$Y$ is a signed square root with radicand 1 at $z=0$.
The two denominators denoted by $D$ there have the form
$$
             D=E\big(1+h^2+2\delta z b(1+b^2)\big).
$$
For $\delta=1$, $P$ has constant term one in $z$, so
$I=\sqrt E\, I'$ and $J=J'$. For $\delta=-1$, $P$ has
constant term $E$ and every higher coefficient is divisible
by $E$ since $a=zE$. The numerator of $J^2$ has the displayed
factorization for the positive sign, and its denominator has
constant term one. Thus $I=I'$ and $J=\sqrt E\,J'$.
In both cases $I',J'$ have initial values $\sigma,1$, and the
normalized formulas require only inversion and square root
at constant one. The checker verifies the exact division of
$P$ by $E$ in the negative case by multiplying back.

For a summand $\alpha^i\beta^j$ times a normalized basis entry
from the table in the local calculation, let $l$ be the minimum
such $i$ before expansion. If $l\ge1$ the first test is automatic.
Otherwise multiply the sum by $(\sqrt E)^{-l}$. Each summand
now carries
$$
           Z^i\beta^j(\sqrt E)^{i-l+r},
$$
where $r=1$ if the entry contains the single extracted radical,
and $r=0$ otherwise. In particular the last three entries,
which each contain $IJ$, have $r=1$. The exponent is nonnegative.
Expand in $z$ through $\lfloor-l/2\rfloor$. For each exponent
of $Z$ below one the checker verifies zero separately for the
Laurent polynomial in $\beta$ and its multiple of $\sqrt E$.
This proves the first test in (1), since every coefficient at
a fixed power of $\alpha$ was simply multiplied by a unit.

## 3. The other steep interval with equal axial signs

Suppose now that $B>6A$ and $(\delta,\sigma)=(1,1)$.
The fifth group in the coefficient file is $[1,1,0,8,P]$
where $P$ is a **single** polynomial with 97 rows, each
with one coefficient. It yields the same contradiction as
above, with a different nonvanishing test.

Here $U=\alpha$, $t=\alpha\beta$ and $S$ has constant term
one at the exceptional place. The expansion used for the
[full-place test](intermediate-edge.md#3-the-certificate-checks)
therefore also applies formally at $\beta=0$ with $\alpha$
invertible. More precisely, work in Laurent series in $\beta$
over the field of Laurent series in $\alpha$. The square root
$Y$ satisfies the same monic equation as at the full pole, and
$S$ is the unique series determined by its square and its
constant term one. The conjugate $\bar S$ has order at least
$-5$ in $\beta$ by the entry for $\delta=1$ in the basis table.
The full-place test, with depth 20 here, cancels all negative
powers of $t$ in the part free of $\bar S$, and all powers
below five in its multiplier. Substituting $t=\alpha\beta$
gives $j\ge0$ for every nonzero term $\alpha^i\beta^j$ in
$2F$. This formal argument transfers to the convergent
two-variable expansion because both exponents there are
bounded below separately.

The second check is $i+6j\ge8$ by the finite weight test.
Hence $Ai+Bj\ge8A$. The coefficient sum on basis entry zero
is $-7407$. At two, $X,t$ are one modulo two, and
$Y,S,V$ vanish modulo two by their formulas, since $T$ is
a unit. In particular $H\equiv1\bmod2$ in the local Gaussian
integers and $F$ is odd. Together with the same integrality
at other primes as in §1 this gives a nonzero integer with
$$
          5^8\le p^{8A}\le |F|\le235745<5^8 .
$$
Thus for $B>6A$ and $\delta=1$ only $\sigma=-1$ remains.

## Reproduction

Run from the repository root with standard Python 3.10 or later
and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_steep.py
~~~

The first four output lines give the two signs, the leading exponent
pair, its weight at $(6,1)$, the number of polynomials, the largest
bound and the two leading numerators. The last line gives the
row count and bound of §3.
