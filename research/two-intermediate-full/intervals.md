# Both intermediate entries exceed nine tenths of their widths

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** Assume the [three groups with a full row](README.md).
The two strictly intermediate rows have widths $k,\ell$ and
exceptional magnitudes $k-n,\ell-r$. Write $P^k Q^\ell R=e$ for
the primitive center root. The bases may be composite. We use the
[exclusion through three quarters](README.md) but no height bound.

**Theorem.** With the shifts $i,j$ defined below,
$$
             \min(2k/n-i,2\ell/r-j)\ge21.
$$
In particular **both** $k/n,\ell/r$ exceed 10. The two widths
are each at least 11, and $\Omega(e)\ge23$ in this case.
The theorem does not decide the remaining simultaneous approach
to full rows.

The method has two parts. A congruence bounds the product $P^nQ^r$
from below when one slope is bounded. For larger products a
Laurent polynomial has to vanish because of high orders at both
groups. At one group it has a single lowest term, which forbids
vanishing. One representation of the polynomial removes every
positive power of the longer coordinate. This is what allows
the last interval for that coordinate to be unbounded.

## 1. Local coordinates

Use [the three-coordinate projection](slopes.md#1-three-coordinates)
and its ordering of the four marker patterns. Put
$$
 \begin{gathered}
 (i,j)=(1,1),(0,1),(1,0),(0,0),\\
 U=X^{2k-in},\qquad V=Y^{2\ell-jr},\qquad t=X^{-n}Y^{-r},\\
 h_x=2k/n-i,\quad h_y=2\ell/r-j,\qquad D=P^n,\quad C=Q^r .
 \end{gathered}
$$
In particular $h_x,h_y>7$. The variables have complex absolute
value one. They satisfy $H(U,V,t)=0$ with integral coefficients
and exponents between $-1$ and 1. A star inverts all variables,
and $H^*=-H$.

For $p^u\parallel P$ take the pole of $X$ and measure order
in units of $2nu$. The orders of $(U,V,t)$ are $(-h_x,0,1)$.
At the poles of $Y$ over $q^v\parallel Q$, in units of $2rv$,
the orders are $(0,-h_y,1)$. At the conjugate places they are
negated. Outside these primes all three are units.

The [verifier](intervals.py) builds $H$ from the marker differences
and signed minors using [corners.py](corners.py). It checks
that exchanging $U,V$ and $i,j$ takes the list of 192 projections
into itself up to overall sign. Hence take $h_x\le h_y$.
For the auxiliary polynomials in §§3–4 we may also change the
three variable signs independently. The verifier checks that
the 24 cases with the first choice of the column signs suffice
under these substitutions. In §2 we use the original variables
and include all signs in the equations.

## 2. A lower bound for the gap product

Suppose $h_x<21$, so $4<k/n<11$ and $\ell/r>4$.
Write
$$
 H=V f+g-V^{-1}f^*,\qquad
 t^j f=a+bZ+t(c+d/Z),\qquad Z=U^{2i-1}.
$$
The second identity is up to overall sign. The support and
$|ab|\in\{1,2\}$ are checked for every signed case.
At a pole of $Y$ the orders of $g,f^*$ are at least $-1$.
Consequently
$$
       \operatorname{ord}(t^j f)\ge h_y+j-1=2\ell/r-1>7 .
                                                               \tag{1}
$$

We prove $DC>2^{20}$ by an exact enumeration. Let
$X=(\gamma/\bar\gamma)^2$, $Y=(\delta/\bar\delta)^2$,
where $\gamma,\delta$ have norms $P,Q$ and are each coprime to
their conjugates. Put $\beta=\delta^r$. Thus
$$
      N\beta=C,\qquad t=X^{-n}(\bar\beta/\beta)^2 .
$$
Each of $\gamma,\beta$ can be chosen with positive odd real part
and even imaginary part by multiplying by a Gaussian unit.
Conjugate the equation if needed so that $\Im\gamma>0$.
We enumerate **all** primitive such $\beta$ with both signs of
its nonzero imaginary part. This includes all possible powers.

By (1) the expression $a+bZ+t(c+d/Z)$ vanishes modulo
$\bar\beta^{14}$, at all prime divisors simultaneously. In
particular $a+bZ=0\bmod\bar\beta^2$. To screen the latter condition
write
$$
                    x+\mathrm i y=\gamma^{2(2k-in)} .
$$
Then $Z$ is the ratio of this number to its conjugate, or
the inverse ratio. Clearing the denominator in $a+bZ$ gives
a combination of the two numbers. For $|ab|=1$ the combination
is $\pm2x$ or $\pm2\mathrm i y$. As $\beta,\bar\beta$ are
coprime, $C^2$ divides $x$ or $y$ in the rational integers.
For $|ab|=2$ take norms instead. Thus $C^2$ must divide at least
one of
$$
                    x,\quad y,\quad 9x^2+y^2,\quad x^2+9y^2 .
$$

For the final check, if $\beta^{14}=s+\mathrm i z$, use
$\mathrm i=s/z\bmod C^{14}$. Indeed $s,z$ are relatively
prime since the power and its conjugate are coprime. This map to
$\mathbf Z/C^{14}\mathbf Z$ kills $\bar\beta^{14}$ and gives the
full quotient by equality of the orders. The denominators from
$\gamma,\bar\gamma,\beta$ are units by coprimality.

The loops in `small_gaps` use $P,C\ge5$, $P^n C\le2^{20}$
and $4n<k\le11n$. They compute the two possible shifts $i$
and use every four-tuple of coefficients for that shift.
No tuple passes (1). In particular there is no enumeration
bound to assume for $\ell$ or the full group.

The [T quotient application](../slope-obstruction/three-groups.md#5-one-axis-group)
uses the same check for $P^n,Q^r\le700$ and $4n<k\le25n$.
The modulus and the four filters above are unchanged.

## 3. Vanishing and nonvanishing

For each representative use the following bands. The first
interval is **open** and the two ranges for $h_y$ include
their common endpoint.

| $h_x$ | First range for $h_y$ | Second range for $h_y$ |
| --- | --- | --- |
| $(7,10)$ | $[7,15]$ | $[15,\infty)$ |
| $(9,13)$ | $[9,18]$ | $[18,\infty)$ |
| $(12,17)$ | $[12,24]$ | $[24,\infty)$ |
| $(16,21)$ | $[16,32]$ | $[32,\infty)$ |

These rectangles cover $7<h_x<21$ with $h_y\ge h_x$.
For each rectangle take the certified integral Laurent
expressions $E$ and positive integer $A$ in
[intervals.jsonl](intervals.jsonl). Each has
$$
     E^*=-E,\qquad
     \|E\|_1<48(2^{20})^{2A},
$$
where the norm is the sum of absolute coefficients. The check
in §4 gives order at least $A$ at both groups in the units
of §1. Now $J=E/(2\mathrm i)$ is a rational sum of integer
multiples of imaginary parts of monomials. Each imaginary part
is divisible by 8 at 2, by the
[Gaussian phase calculation](README.md#3-vanishing-by-interpolation-at-2).
At 3, a square of a norm-one element reduces to $\pm1$ since
the norm-one group over $\mathbf F_3$ has order four. Hence
each imaginary part is also divisible by 3. The sign changes
of §1 preserve both assertions. Outside $P,Q$ the imaginary
parts have no denominators. Rationality and the two local
orders therefore give
$$
          J\in24(DC)^{2A}\mathbf Z .
$$
But $|J|\le\|E\|_1/2<24(DC)^{2A}$ by §2. Thus every such $E$
vanishes.

At the first group the order check also retains the coefficient of
one monomial of weight $A$. For interior $h_x$ every other
term has strictly larger weight. After clearing powers of two
these coefficients in a record have positive gcd supported on
$2,3,7,11,19,23$. No prime of $P$ divides this gcd, since each
is $1\bmod4$. Choosing any prime of $P$, some $E$ therefore has
order exactly $A$, a contradiction.

## 4. Checking the expressions

The records give the two zero-based case indices, radius $T$,
degree $d$, endpoints $l,h$ of the first-coordinate band, gain
$A$, endpoints of the second-coordinate range (end zero means
infinity), and a list of coefficient vectors. The exact column
order is given in `columns`. Write $[M]=M-M^*$.

* On a bounded rectangle the columns are $[U^i V^j t^k]$
  for selected $0\le i\le d$, $|j|\le1$, $|k|\le T$.
  The omitted columns just reduce the size of the calculation.
* For an infinite second range use $[U^i t^k]$ and
  $[U^i t^k]W$, where $W=Vf+V^{-1}f^*$. At the second group
  replace $W$ by $W-H=-g+2V^{-1}f^*$. This represents the same
  value and has no positive powers of $V$.

The following expansion applies at the first group. At the second
group interchange the variables and use the indicated representation.
Write
$$
           x=t/16,\qquad y=1/(16Ut^2),\qquad V=\lambda Z .
$$
At the first group $V$ is a unit. The terms of lowest $t$ degree
in the coefficient of $U$ in $H$ form a binomial in consecutive
powers of $V$. Its nonzero root $\lambda$ is a signed power of
two. Divide $H$ by $U$ and by that lowest power of $t$, and
substitute $t=16x$, $U^{-1}=16yt^2$, $V=\lambda Z$.
The resulting Laurent equation in $Z$ has nonnegative $x,y$
degrees. At $(x,y,Z)=(0,0,1)$ its derivative in $Z$ is a
signed power of two. Divide by that derivative. The verifier
checks that the coefficients are now integers.

There are unique integral series for $Z,Z^{-1}$ with constant
terms 1. At every higher bidegree the product equation gives
the sum of the two coefficients, and the normalized equation
gives a linear combination whose two multipliers differ by
one. Both series converge at the given place since $x,y$
have positive orders. They give the actual unit root and its
inverse by the binomial reduction and the unit derivative.

In this chart the order assigned to $y^a x^b$ is
$b+a(h_x-2)$. A monomial $U^i V^j t^k$ contributes
$$
      16^{k-3i}\lambda^j y^{-i}x^{k-2i} Z^j .
$$
Only terms of weight at most $A$ at one of the endpoints
can matter. For a series index $(m,n)$ of $Z^j$, in powers
of $y,x$ respectively, it suffices to keep
$$
  m\le i+\left\lfloor\frac{\max(0,A+2i-k)}{l-2}\right\rfloor,\qquad
  n\le A-\min_{\xi\in[l,h]}(k-i\xi).
$$
Indeed all indices $m<i$ are included. For $m\ge i$ the
minimum weight is $k-2i+n+(m-i)(l-2)$, proving the first
bound. Increasing $m$ can only increase the weight at every
endpoint since $l>2$, giving the second bound. On an infinite
interval $i\le0$, so the minimum uses just $l$.
Collect the coefficients after clearing a common power of two.
Every monomial of weight below $A$ at either endpoint must
cancel. In the **open** first band a surviving monomial of
weight $A$ must then have $a=0,b=A$, by linearity in the
slope. This is the distinguished coefficient used in §3.

### Reproduction

From the repository root, with Python 3.11 or later and its
standard library, run

~~~sh
python3 -B research/two-intermediate-full/intervals.py
~~~

For discovery, take the homogeneous linear equations cancelling
the forbidden coefficients in both expansions. Compute a
saturated integral kernel and reduce its basis by LLL, adding
a large weight to the distinguished coefficient divided by
the gcd of all its values on the kernel. This makes a small
nonzero value of that coefficient easy to obtain. The verifier
uses only the supplied integers and the order, norm and gcd
conditions, independently of this search procedure.
