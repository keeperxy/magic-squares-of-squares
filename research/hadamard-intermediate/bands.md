# Higher orders at all three gaps

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** We assume the [three intermediate Hadamard rows](README.md#hypotheses)
and use the slope bounds proved in §§1–6 there. Each group can be
a product of prime powers.

**Theorem.** Write $k_i$ for the width, $k_i-n_i$ for the
exceptional magnitude and $\alpha_i=k_i/n_i$. In increasing order,
$$
             \alpha_{(1)}>6,\qquad \alpha_{(2)}>9.
$$
Thus the sorted widths are at least $(7,10,10)$ componentwise.
The argument allows the third slope to be arbitrarily large.

The [earlier calculation](README.md#6-coverage-and-reproduction)
gives $\alpha_{(1)}>3,\ \alpha_{(2)}>5$. In each remaining
region we need to exclude, some $\alpha_i\le9$. First we use
that one slope to bound the **product** of the three gap
contributions from below. Then we force high orders proportional
to the individual gaps. This gives room for larger coefficients
in the auxiliary functions.

## 1. Small gap products

Use the [signed phases](README.md#1-keeping-the-signed-phases)
$w_0,w_1,w_2,w_3$. The pair of equal signs containing slot 0
in group $i$ is $\{0,i+1\}$, for $i=0,1,2$. Write $P_i$ for
its group base, so $e=\prod_i P_i^{k_i}$. We claim that
$$
     \min_i\alpha_i\le9\quad\Longrightarrow\quad
     F=\prod_i P_i^{n_i}>2^{23}.                              \tag{1}
$$

Choose a group with slope at most nine, writing $P,k,n$ for
its data. Let $U$ be the product of the two phases in its
equal-sign pair containing its exception, and $V$ the product
in the other pair. Orient the split places above primes of $P$
so both factors of $U$ have poles. Then for primitive Gaussian
integers $\gamma,c,d$,
$$
 \begin{split}
   U&=\pm(\alpha/\bar\alpha)^2,\quad \alpha=\gamma^{2k-n}c,\\
   V&=\pm(\bar\beta/\beta)^2,\quad  \beta=\gamma^{2k}d,\\
   \mathrm N\gamma&=P,\quad \mathrm Nc=C,\quad \mathrm Nd=D,
       \qquad P^n C D=F .
 \end{split}                                                    \tag{2}
$$
Indeed, take the conjugate of the selected prime at each
$p^u\parallel P$ to power $u$ in $\gamma$. In each of the
other two groups the signs are opposite **within** both pairs.
Only the pair containing that group's exception has nonzero
order, of absolute value $2u'n_j$ at $p'^{u'}\parallel P_j$.
Put the corresponding Gaussian prime power of exponent $u'n_j$
in $c$ or $d$, conjugating as required. All phases have norm
one and are squares, so the remaining Gaussian unit is a square
and gives just a sign. The three norms $P,C,D$ are pairwise
coprime and $CD\ge5\cdot13$ since the other groups are
nonempty and coprime. One of $C,D$ may be one.

For $z^2=x+\mathrm i y$ define
$$
             S(z)=xy(9x^2+y^2)(x^2+9y^2).
$$
We have the two filters
$$
                   C^2\mid S(\beta),\qquad D^2\mid S(\alpha).   \tag{3}
$$
For example, let $q^v\parallel C$. The factors of $V$ are
ordinary slots with one pole and one zero at the same place
over $q$, say $w_j,w_l$ respectively. For $q^h\parallel e$,
their orders have absolute value $2h$ and the exceptional
magnitude at this prime is $h-v$. Thus the exceptional offset
divided by an ordinary one vanishes modulo $q^{2v}$. The
ordinary offsets are among $a,b,a+b,a-b$ with one of those
four forms set to zero to this precision. Their ratios are
therefore in $\{\pm1,\pm2,\pm1/2\}$ modulo $q^{2v}$. Also
$$
 \frac{\Im w_j}{\Im w_l}
       =-w_j w_l\,\frac{1-w_j^{-2}}{1-w_l^2}
       \equiv -V\pmod{q^{2v}} .
$$
Here and below the congruence uses the chosen split component.
By (2) the ratio $(x+\mathrm i y)/(x-\mathrm i y)$ for
$z=\beta$ must be in the same list. Both numerator and
denominator are units there. The cases $\pm1$ force $y$ or
$x$ to vanish modulo $q^{2v}$. In the other cases clear the
denominator and multiply by the conjugate linear form to
obtain one of the two quadratic factors in $S$. This proves
the first divisibility prime by prime, allowing different
choices at different primes. Interchanging pairs proves the
second.

Finally use the [pair determinant](README.md#5-the-pair-determinant).
With $x=\Re U$, $y=\Re V$ the aligned test requires one of
$4x^2+y^2-1$ and $x^2+4y^2-1$ to be a rational square. In the
mixed test, allowing the sign change in that calculation and
the signs in (2), test
$$
                    (1+x-y)^2+4(1+x)(1-y)
$$
with all four signs on $x,y$. Exchanging the order gives the
same list by negating both variables. For $z=\alpha,\beta$
the relevant real parts up to sign are $\Re(z^4)/(\mathrm N z)^2$.
Multiply the tests by $((\mathrm N\alpha)^2(\mathrm N\beta)^2)^2$
and use exact integer square roots.

The [enumeration](small_gaps.py) takes $F\le2^{23}$,
$3n<k\le9n$. Up to units take odd positive real and even
imaginary coordinates, coprime in each Gaussian integer.
Multiplication by a unit preserves $S(z)$ and the cosine
test. Simultaneous conjugation preserves the divisibilities
and the real parts, so we take a positive imaginary part for
$\gamma$. Both signs are included for $c,d$, and the unit
is included separately. Each of $C,D$ is at most $2^{23}/5$,
and $65P^n\le2^{23}$. The check includes composite norms.
Of the triples of factors with the given exponents, 31,363
pass (3) and none passes the determinant test. This proves (1).

## 2. A certificate on a region of slopes

Use integer Laurent expressions
$$
     J=\sum_v c_v\Im(w^v),\qquad \sum_j v_j\equiv0\pmod2.
$$
Fix an integer $A>0$ for the whole region. At each group
use the [local parameters and series](README.md#2-an-identity-for-a-whole-unbounded-interval)
of that group for $2\mathrm iJ$. An $X^xQ^y$ term has weight
$(2\alpha_i-1)x+y$ in units of $2u n_i$ at
$p^u\parallel P_i$. On a bounded interval cancel every
coefficient whose weight at **either** endpoint is below $A$.
On a half-line $(b,\infty)$ cancel every term with $x<0$
identically, and for $x\ge0$ cancel every term of weight
below $A$ at $b$. The finite check for $x<0$ uses the degree
bound (2) in the linked proof, unchanged for any $A$.
All the coefficients have denominators that are powers of two.

Consequently $J$ has order at least $2u n_i A$ at every
such place. It is rational with no other possible denominators.
As in the [marked group argument](README.md#3-forcing-a-contradiction-at-a-marked-group),
the imaginary part of any rational circle square occurring
here is divisible by 8 at 2 and by 3 at 3. Thus
$$
       J\in24F^{2A}\mathbf Z.
$$
The certificate verifies
$$
              \sum_v |c_v| < 24(2^{23})^{2A}
$$
using a triangle inequality even before collecting like
terms. Since the phases have complex absolute value one, (1)
forces $J=0$.

Mark a target group with a **strict** lower slope bound
$\alpha_i>b$ and no upper bound. At that group the only term
that can have weight exactly $A$ is $X^0Q^A$. Indeed positive
$x$ gains strictly from the lower endpoint. The checker
clears a common power of two in this coefficient row. The gcd
of its values over the certified expressions for the region
is nonzero with prime divisors among
$$
                       2,3,7,11,19,23,31,43 .
$$
No such prime divides $P_i$, whose primes are all $1\bmod4$.
Hence at each prime of this nonempty group at least one of
the expressions has a unique term of least order with unit
coefficient. That expression cannot vanish, a contradiction.

## 3. Covering the regions

Take the 20 [placements up to exchanges](README.md#1-keeping-the-signed-phases).
Sort slopes only after fixing this representative. In the first
two steps $i,j$ are distinct groups with bounded intervals.
Mark the third group. Include both assignments to unequal
intervals and only $i<j$ when the intervals agree.

| Assumption | Slope at $i$ | Slope at $j$ | Target slope | Regions |
| --- | --- | --- | --- | ---: |
| $\alpha_{(2)}\le7$ | $[3,5]$ or $[5,7]$ | $[5,7]$ | $>5$ | 180 |
| $7<\alpha_{(2)}\le9$ | $[3,5]$, $[5,7]$ or $[7,9]$ | $[7,9]$ | $>7$ | 300 |

Indeed one may choose the group of largest slope as target
in each step. The earlier $\alpha_{(2)}>5$ supplies strictness
in the first step, and the first exclusion supplies it in the
second. The smaller two slopes belong to the displayed ranges,
including ties. Write $U_i=w_0 w_{i+1}$ and $M=\prod_j w_j$.
For these steps `joint` takes selected monomials
$U_i^a U_j^b M^t$. Each has even exponent sum.

It remains to exclude $\alpha_{(1)}\le6$ with both other slopes
above nine. For each of the three choices of $i$ with smallest
slope, use $[3,4],[4,5],[5,6]$ there and $(9,\infty)$ at
both other groups. Mark $(i+1)\bmod3$. These give another
$20\cdot3\cdot3=180$ regions. Here `projected` uses the
[pair products and determinant](README.md#5-the-pair-determinant)
of group $i$. The verifier expands each expression and checks
all the cancellations, including the absence of poles in $X$
at both other groups. The choice of monomials in either
construction requires no spanning assertion.

## 4. Reproduction

Run at the repository root with Python and python-flint. We used
Python 3.14.4 and python-flint 0.9.0. The command includes (1).
The [earlier slope checks](README.md#6-coverage-and-reproduction)
are separate inputs.

~~~sh
python3 -B research/hadamard-intermediate/bands.py
~~~

The [verifier](bands.py) checks the exact set of 660 regions
against [the records](bands.jsonl), one JSON array per line.
It verified 715 Laurent expressions in the stated environment.
The first field is the triple of exceptional slots. For a joint
basis the next fields are $i,j$, the two pairs of endpoints,
the target lower endpoint and the three size arguments of
`joint`. For a projected basis they are $i$, its endpoints,
the other lower endpoint and the two size arguments of
`projected`. Both formats finish with the gain $A$ and the
list of compressed integer coefficient vectors.

For compression, let $W$ be the integral matrix of forbidden
coefficient rows in the selected basis. Store just the free
coordinates in the column order of modular row reduction.
The verifier applies the corresponding nullspace matrices over
several prime fields, then uses the Chinese remainder theorem
and centered lifts to recover candidate integer vectors.
Each is checked with **integer** matrix multiplication against
$W$, then with the size and leading-coefficient checks of §2.
Thus the correctness of a witness does not rely on uniqueness
of the modular reconstruction or on the lattice reduction used
to find it.
