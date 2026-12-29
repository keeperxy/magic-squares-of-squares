# An integer obstruction on the three-to-one intervals

**2026-12-29. AI-generated proposed proof, unrefereed.** This is an
all-height extension of [the first](README.md) and
[the remaining](remaining/README.md) three-to-one certificates.
We use additional finite checks in characteristic zero and at
two and three.

## 1. Statement

Consider a primitive magic square of nine distinct positive squares
with center root $e$. Use the [signed convention](../free-support/vertex-norms.md#1-statement),
with $c=a+b,d=a-b$. Suppose the product of the two outer root gcds
at midpoints $1\pm a$ is square, after exchanging the axes and
negating $d$ if needed. Choose a rational root $p_0$ with
$p_0^2=R_a+(R_c-R_d)/2$ and let the
other axial root have square $R_a-(R_c-R_d)/2$. The
[axial product identity](../free-support/full-labels.md#2-a-product-identity)
applies without any assumption of fullness.

For $p^k\parallel e$ choose a Gaussian place over $p$ and use
the four pole indices $-v_p(Z_j)$. By
[the local spectrum](../prime-support/block-balance.md#3-exact-local-valuation-spectrum)
all have absolute value at most $k$ and at least three have
absolute value $k$. A full row gives one projective sign vector.
For any other row use **both** vectors obtained by keeping the
three full signs and assigning either sign to the remaining slot.
Vectors are taken up to simultaneous reversal.

Choose three directions of one parity and one of the opposite
parity as in [the weighted statement](../free-support/weighted.md#1-statement).
Require that every vector just described belongs to this set.
Choose one matching majority direction and require coherence
at every prime having it as a vector, including as the farther
endpoint of an interval. This means that the
[axial sign](../free-support/axial-boundary.md#1-results) is the
same at all those primes. Empty blocks are allowed.

**Proposed theorem.** No such square exists. There is no restriction
on the absolute value of an intermediate index, on the number of
rows on any interval, or on signs outside the specified direction.

Reflect $b$ if needed, interchanging $c,d$, so that the specified
direction is $Y_+$. Write $\epsilon$ for the majority parity after
this normalization. Choose the sign of $p_0$ so that
$p_0/Z_a^{n_a}$ has residue $-1$ on that direction. This ratio
is a unit there also for intermediate rows, as verified below.
We keep all definitions of the first and remaining certificates,
including the signs $\alpha$ of the latter. They refer to the
chosen set of four directions even if some are unoccupied.

## 2. Integrality between two full directions

We give a local argument so that no properness or good reduction
assumption about a global compactification is necessary. It applies
to each function of [the first list](README.md#3-certificate-format-and-affine-integrality)
or [the extended list](remaining/README.md#2-signs-and-functions)
that passes the corresponding boundary checks.

Let $p^k\parallel e$. When all four slots are full the existing
calculation applies at this prime. Otherwise let $o$ be the exceptional
slot, choose another slot $h$ and work at the chosen Gaussian place,
with $\mathrm i\in\mathbf Z_p$. For $j\ne o$ write $n_j$ for the
sign such that $v_p(Z_j^{n_j})=-k$. In this section $D_j$ denotes
the offset of slot $j$, so $(D_a,D_b,D_c,D_d)=(a,b,c,d)$.

Put $t=Z_h^{-n_h}$. In a finite extension take $r^2=tZ_o$,
$s=t/r$, so $s^2=t/Z_o$. Both $r$ and $s$ have positive
valuation, even if $Z_o$ is a unit. We construct a family over
$T=\mathbf Z_p[[r,s]]$, writing the formal parameters by these
same letters and $t=rs$. Every series can be evaluated at the
chosen point. Set
$$
 Z_h^{n_h}=1/t,\quad Z_o=r/s,\qquad
 2\mathrm i t^2 D_h=n_h(1-t^4),\qquad
 2\mathrm i t^2 D_o=r^4-s^4.
$$
The two scaled offsets $t^2D_h,t^2D_o$ determine all four
$t^2D_j$ by linear equations over $\mathbf Z_p$, since any two
of the four offset forms have determinant $\pm1$ or $\pm2$.
For each remaining slot solve
$$
 n_j(\lambda_j^2-t^4/\lambda_j^2)=2\mathrm i t^2D_j,\qquad
 Z_j^{n_j}=\lambda_j/t .
$$
Choose $\lambda_j$ with the residue of the actual unit
$t Z_j^{n_j}$. The equation has that root in the residue field and
its derivative there is a unit. Hensel lifting gives the required
unit series in $T$, specializing to the actual solution by
uniqueness. This constructs all phases and the coordinates given
by them in $T[1/t]$.

At the generic divisor $r=0$ the exceptional pole sign is $-1$,
and at $s=0$ it is $+1$. All four offsets have pole order two on
each divisor. Indeed $t^2D_h$ specializes to a nonzero constant
there and $t^2D_o$ to a nonzero multiple of the fourth power of
the remaining parameter. Every nontrivial constant linear
combination survives. Thus the original full-direction calculations
apply on these divisors, with $k=1$ in the order formulas. One
can reverse all signs when normalizing $n_a=1$, replacing
$\mathrm i$ by $-\mathrm i$ at the same time. This replaces
$Z_j$ by $Z_j^{-1}$ and leaves $Z_j^{n_j}$ unchanged.

If the specified coherent $Y_+$ is one endpoint, choose the
orientation of that endpoint given by the chart. The identity
$$
 x=Z_a^{2n_a}+\tfrac12(Z_c^{-2n_c}-Z_d^{-2n_d})
$$
follows from $n_a=n_c=-n_d$. Dividing by $Z_a^{2n_a}$ gives
$1+\theta$ with $\theta$ in the maximal ideal of $T$, zero
along the corresponding divisor. Each correction is a product
of two inverse squares from distinct slots. For a surviving slot
$Z_j^{-n_j}=t/\lambda_j$, with $\lambda_h=1$. If the exceptional
slot occurs, $tZ_o^{-n_o}$ is $s^2$ or $r^2$, vanishing on
the chosen divisor. This proves both assertions about $\theta$.
Use
$$
             p_0=-Z_a^{n_a}\sqrt{1+\theta}
$$
with square root congruent to one. This has the required sign
on the divisor and specializes to the chosen $p_0$ of the grid.
The other endpoint allows either sign since it has the other
parity.

In this case $f$ belongs to the fraction field of $T$. It is
integral over $T[1/t]$ by the affine square identities for the
entries of both lists. In particular these identities remove
possible denominators $S$ and $z$ without assumptions about
their zeros. The ring $T[1/t]$ is integrally closed since $T$ is
regular local. Thus $f\in T[1/t]$. Its orders along both $r=0$
and $s=0$ are nonnegative by the boundary checks. Clearing a power
of $rs$ shows $f\in T$ by divisibility of power series.

If neither endpoint is the specified coherent one, adjoin either
root of $x$ in an algebraic closure of the fraction field. Both
signs are allowed on both endpoints. Use the same argument for
$$
   \frac{f(p_0)+f(-p_0)}2,\qquad
   \left(\frac{f(p_0)-f(-p_0)}2\right)^2 .
$$
These are in the base fraction field, are integral over $T[1/t]$
and have nonnegative orders on both divisors, using an extension
of the valuation if necessary. Hence both belong to $T$. All
specializations of these identities to the actual grid are valid
since the original divisions there are by nonzero quantities.
In either case the actual value of $f$ is $p$-integral.

## 3. Which dyadic classes are needed?

In $\mathbf Z_2$ write $a=16u+8d_a$, $b=16v+8d_b$ with
$d_a,d_b\in\{0,1\}$. This is possible since every normalized
entry is an odd square at two. We determine when a nonzero
residue can occur.

For a slot $j$ the phase factorization gives
$Z_j=\rho(\beta_j)$, where $\rho(z)=z/\bar z$, and the norm of
$\beta_j$ is $\prod_{p^k\parallel e}p^{|m_{pj}|}$, using signed
indices $m_{pj}$ or their negatives. Choose the factors with odd
real part as in [the phase calculation](../hadamard/common-parts.md#2-denominators-and-a-norm-identity).
For $\beta_j=x+\mathrm i y$ we have
$$
 D_j=\frac{4xy(x^2-y^2)}{(x^2+y^2)^2}.
$$
Thus $D_j/8\equiv y/2\bmod2$, the indicator that the norm
is $5\bmod8$. All center primes are $1\bmod4$.

At any center prime $p\equiv5\bmod8$, the exceptional slot if
present is $a$ or $b$. Indeed for $c$ or $d$ exceptional the other
edge offset is twice a corner offset up to sign modulo $p$ after
multiplication by $e^2$. Both are nonzero squares there, contradicting
the nonsquare 2. At such a prime an $X$ direction is impossible,
even as an endpoint. To see this use $n_a=1$ and $n_c=n_d$.
For a full row,
$$
       p_0^2=R_a+D\sim\mathrm i(a+n_c b),
$$
which is $\pm1/2$ times the leading square $Z_j^{2n_j}$ for
$j=c$ or $d$. If $b$ is exceptional, the same leading expression
reduces to $\mathrm i a$ and we may use the $a$ slot. If $a$ is
exceptional, the leading expression is $\mathrm i n_c b$ and we
may use the $b$ slot. Here an exceptional normalized offset and
its $R_j$ have strictly smaller pole order than $2k$. Since $-1$
is square and $2$ is nonsquare, all three cases are impossible.

Let $E=\sum_{p\equiv5\bmod8} k\bmod2$ over center primes, and
$h_j=\sum_{p\equiv5\bmod8}(k-|m_{pj}|)\bmod2$.
We just saw $h_c=h_d=0$. Hence
$$
 d_a=E+h_a,\qquad d_b=E+h_b,\qquad d_a+d_b=E
 \quad\text{in }\mathbf F_2.
$$
It follows that $d_a=h_b$, $d_b=h_a$. Two matching endpoints
have the same subscript if $b$ is exceptional and opposite
subscripts if $a$ is exceptional. The allowed classes are
therefore contained in the following list.

| Case | Possible $(d_a,d_b)$ |
| --- | --- |
| a1, d1, d−1 | $(0,0)$ |
| b | $(0,0),(1,0)$ |
| c | $(0,0),(0,1)$ |
| e, f | all four |

In particular the zero class follows automatically for every
case if all central pair gcds are squares. With both axial
products square, every prime $5\bmod8$ is impossible, since
exchanging axes interchanges matching and nonmatching directions.

## 4. Local series

**At two.** Use the same local formulas and root conventions as
in [the first real and dyadic check](README.md#5-real-bound-and-dyadic-divisibility)
and [its extension](remaining/README.md#4-the-small-integer).
Take $A\equiv1\bmod4$, $p_0\equiv i\bmod4$ by simultaneous
negation if needed, where $i=\pm1$. In the variables
$U=a/8,V=b/8$, the terms of total degree $2k>0$ of $R_j$
have coefficients of order at least $4k+1$, using
$v_2\binom{1/2}{k}\ge1-2k$. The next radicands, $(1+R_a)/2$
and $R_a+D$, have order at least $4k$ in that degree. In the
binomial expansion of their square roots the exponent of the
nonconstant part is at most $k$, giving order at least $2k+1$.
Products, sums and inverses at unit constant terms preserve the
weaker lower bound $2k$ for every coordinate and every function.
Odd total degrees are absent in $U,V$.

Now translate $U=d_a+2u,V=d_b+2v$. A term of degree $h$ in
$u,v$ coming from degree $2k\ge h$ has order at least
$2k+h\ge2h$. All series converge, so modulo $2^m$ the translated
function has degree at most $\lfloor(m-1)/2\rfloor$.
The same finite triangle and mixed forward difference argument
as before proves divisibility by $2^m$.

**At three.** We have $3\nmid e$ and $3\mid a,b$ by the entry
conditions. The [signed congruences](../hadamard/common-parts.md#4-the-two-factors-and-reduction-at-three)
for arbitrary Gaussian indices give
$$
 R_c\equiv R_d\equiv R_aR_b\pmod3 .
$$
Thus $D\equiv0$, and $R_a\equiv1$ by the nonzero square $R_a+D$
modulo three. There is a common sign $t$ of $R_b,R_c,R_d$,
which need not be positive. In the local series with all
$R_j\equiv1$, replace $b$ by $b'=tb$. This preserves the sum
of the two edge roots and multiplies their difference by $t$
when compared to the positive series at $(a,b)$. Thus the
actual $D$ equals the positive series at $(a,b')$, while the
actual $w,B$ equal $t$ times the positive series there. The
first sixteen coordinates agree with those at $(a,b')$ and the
last sixteen acquire the common factor $t$. As at two take
$A\equiv1\bmod3$ by simultaneous negation of $A,p_0$ if
necessary. Both signs of $p_0$ at three are allowed.

## 5. Finite checks

In cases b and c with $(d_a,d_b)=(0,0)$ use
[the first checker](verify.py). Its proof at three applies to
$(a,b')$ since only the first sixteen coordinates occur, and
its nonvanishing tests already allow every such pair.

For the other groups [intermediate.py](intermediate.py) uses
[the remaining certificate](remaining/coefficients.txt) for
the zero class together with the functions in
[intermediate.txt](intermediate.txt). The additional headers give
the case, $\alpha,\epsilon,i,d_a,d_b,m,K$, followed by coefficients
in [the existing format](remaining/README.md#4-the-small-integer).
The sign $\alpha$ is a dummy $+1$ in b and c, which use only
the first sixteen coordinates. The checker uses the respective
formal boundary test, the translated dyadic check above and
the real bound on four boxes. Thus
$$
          n=f/2^m\in\mathbf Z,\qquad |n|<K\le81 .
$$

At three the local classes number $2\cdot2\cdot12\cdot4=192$.
They use $t$, the sign of $p_0$, the primitive direction of
$(a,b')$ modulo nine and the scale $0,1,4,7$ of
[the quadratic check](remaining/README.md#5-congruences-and-nonvanishing).
For each sign $t$ multiply the last sixteen polynomials by $t$
and compute the resulting constant and quadratic terms exactly
as there. Check $2^mn\bmod81$ for all integers in the strict
bound. If the required residue is absent, exclude the class.
If the residue and constant term are both zero, then $81\mid n$
so $f=0$. In this case apply the same nonvanishing tests using
the quadratic form and, where certified, division by $a,b'$ or
$a^2$. No residue at five is used.

Run with assertions enabled in Python with `python-flint`.

~~~sh
python3 -B research/axial-mixed/verify.py
python3 -B research/axial-mixed/intermediate.py
~~~

The second checker uses 58 existing functions and 86 additional
ones in 96 groups. It recomputes the bounds and boundary checks
for all its functions. The union of the excluded classes in
each group is required to contain all 192 classes.

## 6. Consequence for one index defect at five

Suppose one product vertex $U_s$ has least denominator five.
The [phase factorization and common divisor theorem](../hadamard/common-parts.md)
give $|K_s|=7$, $L\mid 7$ and $d_3(L)=7$, hence $L=7$. Choose
the axis with both outer gcds one as the $a$ axis.

Every row away from five has dot product zero with $s$, so is
full and in the parity of $s$ but distinct from $s$ projectively.
At $5^k\parallel e$ the absolute dot product is one. The three
full coordinates contribute $\pm k$, since $\pm3k$ is too large
even after the fourth coordinate is added. Thus the remaining
coordinate has magnitude $k-1$, and completing it to cancel
the other three gives the endpoint of the parity of $s$.
This also works for $k=1$. In particular the majority endpoint
at five is distinct from $s$.

The exceptional slot is $a$. Indeed §3 forces both endpoints at
five to be matching and rules out any full $X$ at a prime
$5\bmod8$. Each prime $5\bmod8$ therefore has opposite full
indices on $c,d$, so it cancels in $Z_c^2Z_d^2$. At each prime
$1\bmod8$ the indices are full, hence its contribution is a
power of $\rho(\pi)^4$ with $4\mid\Im\pi$ after choosing the
real part odd. Thus $Z_c^2Z_d^2\equiv1\bmod32$. The imaginary
part is $cR_d+dR_c\equiv2a\bmod32$, since $R_c,R_d\equiv1\bmod4$
and $8\mid c,d$. Therefore $d_a=0$, excluding an exceptional
$b$ by §3. Also $d_b=1$ and $e\equiv5\bmod8$.

All three directions other than $s$ in its parity must occur,
counting the endpoint at five. Indeed there must be a nonmatching
direction. Otherwise $Z_cZ_d=1$ by the phase factorization, giving
$c=-d$. If at most two directions of that parity occurred, we
could complete them to three using an empty matching direction,
which satisfies coherence vacuously. Taking the other endpoint
at five as the minority gives a contradiction by §1.

Every matching direction among these three must have **both**
axial signs, again counting five at its endpoint. Otherwise it
would supply the coherent majority direction. It follows that
there are at least four distinct center primes if $s$ is matching,
and at least five if $s$ is nonmatching. The [two descents at denominator five](../vertex-five/)
exclude the remaining sign splittings without a coherence assumption.
