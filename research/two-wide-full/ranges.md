# Bounding the intermediate entries with simultaneous residues

**Proposed computer-assisted proof, 2026-12-27. AI-generated and unrefereed.**

Use the notation of the [sign-pair proof](README.md). In the three
remaining patterns the two wide rows have widths $k,l$ and exceptional
magnitudes $m,n$. Put
$$
 \lambda=\frac{k-m}{2k},\qquad \mu=\frac{l-n}{2l}.
$$
We prove $\max(\lambda,\mu)\le1/8$, equivalently
$m/k,n/l\ge3/4$. No prime-size or width cutoff is used.

## 1. Coverage

The following open rectangles give the intervals on which the
monomial degrees are checked, allowing the two axes to be interchanged.
We use each rectangle only at the stage specified below. A record with
two witnesses requires a common solution of their residue conditions.

| Label | First interval | Second interval | One witness | Two witnesses |
|---|---|---|---:|---:|
| `both` | $(1/4,1/2)$ | $(1/4,1/2)$ | 18 | 0 |
| `one` | $(0,1/4)$ | $(1/4,1/2)$ | 19 | 5 |
| `next` | $(0,1/4)$ | $(1/5,1/4)$ | 14 | 10 |
| `deep` | $(0,1/5)$ | $(1/6,2/9)$ | 20 | 4 |
| `border` | $(1/6,2/9)$ | $(1/6,2/9)$ | 18 | 0 |
| `seventh` | $(0,1/6)$ | $(1/7,1/6)$ | 12 | 12 |
| `eighth` | $(0,1/7)$ | $(1/8,2/13)$ | 10 | 14 |
| `tie` | $(1/8,2/13)$ | $(1/8,2/13)$ | 18 | 0 |

If either parameter equals $1/4$, its row has intermediate magnitude
exactly half its width. Dividing by the gcd then gives width two.
The [variable-width theorem](../variable-width/README.md) excludes
this for all disjoint groups, including a full last row. The first
two rectangles now exclude either parameter being greater than
$1/4$. The third excludes either being
greater than $1/5$ in the remaining open square. If the larger is
now above $1/6$, use the fourth rectangle with this parameter in
the second interval. The case when both equal $1/5$ is covered by
the fifth rectangle. Thus both parameters are at most $1/6$ using
only the width-two boundary input.

Equality at $1/6$ gives an intermediate magnitude two thirds of the
width and hence normalized width three. Using also the
[$(k,3,1)$ theorem](../variable-width/README.md) makes the bound
strict. The sixth rectangle therefore applies whenever either
parameter still exceeds $1/7$.

Now both parameters are at most $1/7$. If the larger exceeds $1/8$,
put it in the second interval of the seventh rectangle. When both
equal $1/7$, use the last rectangle. This completes the coverage.

For the opposite and same positions in the [table](README.md), row
interchange combined with row switches and column permutations preserves
the pattern. This follows for the opposite positions by interchanging
columns 1 and 2, and for the same position by interchanging columns 0
and 3 and negating both rows. All six choices of corner pair are always
included. For adjacent positions the two placements of the unequal
intervals are treated separately.

## 2. Two representatives for each integer

Use $U_1,U_2,U_3$, the signed ratios to the first phase from
[Section 3](README.md#3-six-more-patterns). A line of
[ranges.jsonl](ranges.jsonl) is
`[label, pattern, switch, corners, witnesses]`. A switch of 1 reverses
the two intervals. Each witness is a pair $F,G$ of integral Laurent
polynomials, written as terms $[a,b,c,q]$ for $qU_1^aU_2^bU_3^c$.
The checker verifies $F=G=F^*$ modulo the projected equation $H$.
They thus give the same real rational value.

For the first row write $D(t)=(d_1,d_2)$ as in the sign-pair proof.
The actual degree of the term in $X$, divided by $k$, is
$$
              (1-2\lambda)d_1+2\lambda d_2 .
$$
For each term of $F$ this is checked to be nonpositive at both
endpoints. In the open interval it is therefore strictly negative
unless $D(t)=(0,0)$. The same check applies to $G$ at $Y$. The
[binomial reduction](README.md#regularity-and-residues) gives an
integer $j$ and two dyadic rationals $r_X,r_Y$ such that
$$
         P^2\mid\operatorname{num}(r_X-j),\qquad
         Q^2\mid\operatorname{num}(r_Y-j).                  \tag{1}
$$
This works for any nonempty sets of primes in the two groups. Each
representative with constant coefficient $c_0$ gives the bound
$|j-c_0|\le\sum_{t\ne0}|c_t|$. Take the intersection of both intervals.

There is an extra filter on the primes in (1). Suppose the leading
binomial at a pole of $X$ has unequal coefficient magnitudes. One
has magnitude two, so both corners are among the extreme $X$ indices.
The exception is an edge and every $p\mid P$ is $1\bmod8$. For
the difference of the two leading exponents, take the pair of degree
coefficients in the *other* row. If both are even, the corresponding
monomial is $\pm Y^{2a}$ for some integer $a$. Modulo the chosen
Gaussian prime it is a fourth power since $Y$ is a square and $-1$
is a fourth power. Yet the leading binomial makes it $\pm2$ or
$\pm1/2$. Consequently $2^{(p-1)/4}\equiv1\pmod p$. The same filter
is used with the groups interchanged.

### A larger modulus for two of the intervals

For $d=6,8$, consider the interval $(1/d,2/(2d-3))$. We use it only
after proving both parameters at most $1/(d-1)$. Every term of
strict negative degree then has degree **at most $-2$** at the
actual parameter $z=g/(2w)$, where $g$ is the positive gap and $w$
the width. Indeed $(d-1)g\le2w<dg$, so $g\ge2$ by parity. Every
monomial has degree $ag+2bw$ for integers $a,b$, since all the
indices are congruent to $w$ modulo $2w$ except for one change by
$\pm g$, and the powers on the four phases sum to zero. Testing
the two endpoints gives $a+db\le0$ and $2a+(2d-3)b\le0$.

* If $b>0$, the degree is at most $b(2w-dg)\le-2$ by parity.
* If $b=0$, a negative degree is at most $-g$.
* If $b<0$, the degree is at most $(a+(d-1)b)g$, and the integer
  $a+(d-1)b$ is at most $b/2<0$.

In the projected equation the next degree below the leading
binomial is also lower by at least $g$. Therefore (1) holds with
the **fourth power** of the base on this axis.

### Cancelling the remaining degree in the sixth rectangle

For $1/7<z<1/6$ one has $6g<2w<7g$ and $g\ge3$. The endpoint
tests give $a+7b\le0$, $a+6b\le0$. If $b<0$ the degree is at most
$b(2w-6g)\le-2$. If $b=0$ any negative degree is at most $-g$.
For $b>0$ the degree is at most $b(2w-7g)\le-b$. Thus the only
possible degree $-1$ requires $(a,b)=(-7,1)$. The checker requires
this pair to be absent in the supplied representative. In the
coordinates of Section 2 it would give $(d_1,d_2)=(2,-5)$ since
the degree is $d_1w+(d_2-d_1)g$. This again justifies using the
fourth power on this axis.

## 3. Congruences at 2 and 3

Remove the signs $s=(1,s_1,s_2,s_3)$ in $U_j=s_j W_j/W_0$ and let
$q_j$ be the imaginary part of $W_j/W_0$ divided by eight modulo
eight, with $q_0=0$. On these unsigned phases this quantity is
additive by the product formula, since the real parts are $1\bmod32$.

To include all possibilities, take $k$ and $m$ times
$\operatorname{Im}X/8$ independently modulo eight, and likewise $l,n$
times $\operatorname{Im}Y/8$. Use the marked rows to form the three
differences from column 0. For a row with an exceptional edge restrict
the two residues to even values. In fact its base $P$ or $Q$ is then
$1\bmod8$. In a Gaussian integer of such norm the even coordinate is
divisible by four, so the imaginary part of the fourth power is
divisible by 16.

For each choice of signs impose the necessary condition
$$
       \sum_{a<b} d_{ab}s_as_b(q_a-q_b)\equiv0\pmod8 .
$$
This is obtained by taking half the imaginary part of $H=0$ and
dividing by eight. For $q=(q_1,q_2,q_3)$ put
$\sigma_t=\prod_{a=1}^3s_a^{t_a}$. The term $U^t$ has real part
$$
        \sigma_t\big(1-32(t\cdot q)^2\big)\pmod{256}.
$$
Indeed, for the unsigned monomial write its real part as $1+32z$
and its imaginary part as $8v$. The norm equation gives
$z+16z^2=-v^2$, which suffices modulo eight. All witnesses must use
the same $q,s$.

At 3 the imaginary parts are multiples of three. By the norm equation
the real parts are $\pm1\bmod9$. Thus the joint residues modulo nine
come from evaluating the witnesses at a common triple of signs,
independent of the choice at 2.

## 4. Inert primes

Use $p=7,11,19,23,31,43,47$. All phases are units in
$\mathbf F_p[i]$ and squares in the norm-one group. Multiplying by
a sign preserves membership since $-1=i^2$. The group of squares is
formed explicitly by enumerating the norm-one points and squaring.
A generator is verified against the whole list.

The placement reduction in the sign-pair proof replaces the original
two rows of equations by the signed prototype, which has the same
two-dimensional row space over the rationals. Indeed the maximal
minors agree up to a common factor after signs, so expressing each
column relative to any two independent ones gives identical
coefficients. The signed phases therefore satisfy the prototype
equations exactly before reduction. In prototype order their imaginary
parts have the form $a,b,a+b,a-b$. Enumerate the four phases for all
such pairs $a,b$ in the finite field. Subtract the exponent of the
phase in slot 0 from those of the other three to get the exponents
of the signed ratios. Evaluating the real parts of each witness at
the same triple gives the allowed joint residues modulo $p$.

## 5. Checking all possible integers

For each witness separately project the allowed residue tuples onto
its coordinate. If $j$ belongs to the bounded interval $[L,B]$ and
$r_X=A/D$, then either $r_X=j$ or a divisor prime of $P$ is at most
$$
          \sqrt{\max(|A-DL|,|A-DB|)}.
$$
Generate the progressions $j\equiv A/D\bmod p^2$ for the primes
in this range passing the edge and fourth-power restrictions. When
the larger modulus of Section 2 applies, use the fourth root in the
size bound and $p^4$ in place of $p^2$ in the progression. Include
$r_X$ itself if it is an integer in the interval. This enumeration may
instead use $r_Y$ if it gives fewer candidates. Filter by the individual
residue conditions and record the possible divisor primes from (1)
on both axes. A zero numerator leaves the primes on that axis
unrestricted. For a long progression the checker first intersects it
with the progressions for distinct primes on the other axis by the
Chinese remainder theorem. The zero numerators are checked separately.

For two witnesses, require each joint residue tuple to occur in its
permitted set. For each value in the first list, the verifier uses a
bit for each value in the second list and intersects the bit sets
allowed by the moduli. For the surviving pairs the prime lists
must also intersect separately on the two axes, with two distinct
primes available since $P,Q$ are coprime. A single witness uses the
same checks with one coordinate. The [exact verifier](ranges.py) checks
that no permitted tuple remains.

The search for the witnesses used the cyclic differences of the
[sign-pair proof](README.md#how-the-witnesses-were-found) with the
degree inequalities at both endpoints of each interval. Powers up to
fifteen were used in the initial multipliers. Lattice reduction
shortened the resulting rational subspaces after clearing denominators.
For the sixth rectangle a linear combination was chosen to cancel
the $(-7,1)$ terms after binomial reduction. Subtracting multiples
of $H$ then removes these terms entirely. Only the explicit identities
and integer checks above enter the proof.
