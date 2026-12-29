# An integer obstruction with two nonmatching majority directions

**2026-12-29. AI-generated proposed proof, unrefereed.** The proof is
at all heights. It uses a finite certificate of polynomial identities,
coefficient inequalities and congruences. No search for grids up to
a cutoff is involved.

## 1. Statement

Consider a primitive magic square of nine distinct positive squares
with center root $e$. Use the [signed convention](../hadamard/common-parts.md#1-statement)
and the [matching signs](../free-support/axial-boundary.md#1-results).
Assume the following.

* All center primes are full and the four occupied directions have a
  three-to-one parity split, with majority parity $\epsilon$.
* The product of the two outer root gcds on the lines with midpoints
  $1\pm a$ in the normalized array is square. The axes may be
  interchanged, reversing $d$.
* Both nonmatching directions of the majority parity occur. The
  remaining majority direction is matching, with a coherent axial
  sign. The minority direction is matching.

**Proposed theorem.** No such grid exists.

The [second certificate](remaining/) permits any three majority
directions with at least one coherent matching block, covering
the other five cases. Together they imply that **neither axis**
has square product for a three-to-one split with exactly four
prime divisors. Indeed at least one of the three majority
directions is matching on a given axis, and its sole prime gives
coherence.

The [extension to intermediate indices](intermediate.md) also
allows each prime to lie between the minority direction and any
of the three majority directions. The prescribed sign must agree
at **every** prime incident to the chosen majority direction,
even when it is the farther endpoint. The proof works with
arbitrary exponents and includes zero indices.

This first certificate excludes cases **b and c** in the [three-to-one table](../free-support/three-to-one.md#4-a-finite-calculation-on-the-special-fiber).
The minority block can have any mixture of signs. There are no limits
on the number of primes in any block or on their exponents. The only
coherence condition is automatic if that matching majority direction
has just one prime.

The method is to construct functions integral at odd primes, as in the
[one-parity argument](../axial-integers/README.md). Local signs at two
specify one or two of the functions. For each of them a forced power
of two exceeds its real absolute value, forcing an exact zero. The
functions have no simultaneous zero on any relevant branch at three.

### Consequence for the distinguished corner

Use the [minority row and distinguished slot](../full-parity-split/README.md#1-three-simultaneous-quotients).
Suppose the distinguished slot is a corner, so both edge flips
occur among the majority directions. With exactly four prime
divisors, **both products of opposite outer gcds are nonsquares**.

Indeed choose either pair and call its midpoints $1\pm a$. If the
minority row has equal edge signs, the [earlier corner argument](../full-parity-split/axial.md#4-consequence-for-a-corner-slot)
applies. Otherwise the two edge flips have equal edge signs and
the single corner flip preserves the opposite edge signs. These are
precisely the hypotheses of §1, since the corner-flip block consists
of one prime power. This proves the assertion for either pair.

## 2. Coordinates

Write the entries as $e^2(1+ma+nb)$ and use $c=a+b,d=a-b$.
For $j=a,b,c,d$ write $Z_j^2=R_j+\mathrm i j$, so $R_j^2=1-j^2$.
For $p^k\parallel e$ choose the Gaussian place where
$v(Z_j)=-kn_j$, $n_j\in\{1,-1\}$, with $n_a=1$.
At a nonmatching direction $X$ one has $n_c=n_d$, and at a
matching direction $Y_\delta$ one has $n_c=-n_d=\delta$.
By negating $b$ and interchanging $c,d$, arrange that the matching
majority direction is $Y_+$. This reflection replaces the row by
$(n_a,-n_b,n_d,n_c)$ and reverses parity. From here on, $\epsilon$
denotes the majority parity after this normalization. Case b has minority $Y_+$, case c
has minority $Y_-$.

Define
$$
\begin{aligned}
 A&=\Re Z_a,& R&=R_a,& B&=\epsilon R_b,&
 w&=(R_c+R_d)/2,& D&=(R_c-R_d)/2,\\
 x&=R+D,&y&=R-D,& S&=1-xy,& W&=a^2+w^2.
\end{aligned}
$$
The [axial factorization](../free-support/full-labels.md#2-a-product-identity)
makes $x,y$ rational squares. Choose $p_0^2=x$ with
$p_0/Z_a\equiv-1$ at the matching majority primes by coherence.
There is no sign choice to make for a root of $y$.
The [elementary identities](../hadamard/axial-gap.md#1-an-integer-for-every-numerator)
give
$$
\begin{gathered}
 2A^2=1+R,\quad wD=-ab,\quad S=a^2+D^2,\quad SW=a^2,\\
 w^2=xyW,\quad B^2=S+w^2,\quad
 R^2=1-SW,\quad D^2=S(1-W).
\end{gathered}                                                    \tag{1}
$$
Here $ab\ne0$ so $wD\ne0$, $S>0$, $xy>0$, $R>0$ and all
divisions below are defined. Both $S,W$ are in $[0,1]$.
Introduce
$$
 z=2Ap_0,\qquad G=4SBw,\qquad H=G/z.
$$
With $N=4-(x+y)^2$ the polynomial identities are
$$
\begin{aligned}
 z^2&=Z=x(2+x+y),& H^2&=U=y(2-x-y)(4S^2+xyN),\\
 G^2&=F=ZU=xyN(4S^2+xyN),& W&=N/(4S).
\end{aligned}                                                    \tag{2}
$$

## 3. Certificate format and affine integrality

Each function is $f=\sum_{k=0}^{15}P_k(S,W) V_k$ in the ordered list
$$
\begin{aligned}
 V=\big(&1,R,D,RD,\ z,Rz,Dz,Dz(1-R)/S,\\
       &(1+R)H/S,H,DH/S,RDH/S,\ G/S,RG/S,DG/S,RDG/S\big).
\end{aligned}                                                    \tag{3}
$$
In [coefficients.txt](coefficients.txt) each header starting with
a hash gives the case, majority parity $\epsilon$, dyadic sign $i$
and exponent $m$. Each subsequent line begins with $k,j$ and gives
the coefficients of $W^j$ in $P_k$ in ascending powers of $S$.
Omitted coefficients are zero.

The entries of (3) are integral at every prime away from $2e$.
Indeed $G/S=4Bw$ and
$$
\begin{aligned}
 (Dz(1-R)/S)^2&=2x(1-R)W(1-W),\qquad H^2=8y(1-R)SB^2,\\
 ((1+R)H/S)^2&=8y(1+R)WB^2,\qquad
 (DH/S)^2=8y(1-R)(1-W)B^2.
\end{aligned}
$$
The signed roots are integral there and so is $p_0$ by its square.
These formulas also give real bounds, using $x,y\le2$ and
$|R|,|B|,|D|,|w|\le1$. In order, the following suffice.
$$
 |V_k|\le M_k,\qquad M=(1,1,1,1,3,3,3,3,6,6,6,6,4,4,4,4).      \tag{4}
$$

## 4. Integrality at center primes

Write $u\sim v$ when $u/v$ has residue one. Fullness gives
$R_j\sim\mathrm i n_j j$ with each offset of order $-2k$.

* At $X$ we have $w\sim\mathrm i n_c a$, $D\sim\mathrm i n_c b$,
  and $B\sim\mathrm i b$. Thus $x,y$ have order $-2k$ by the
  full poles of $c,d$. Also $x+y$ and $x-y$ have that order,
  $S$ has order $-4k$, $z$ has order $-2k$, and
  $G\sim-xy(x^2-y^2)$.
* At $Y_\delta$ we have $w\sim\mathrm i\delta b$,
  $D\sim\mathrm i\delta a$, so $W$ has order $-4k$ by
  $a^2-b^2=cd$. Then $S$ and $xy$ are units by (1).
  At $Y_+$ the orders of $x,y$ are $-2k,2k$, and at $Y_-$ they
  are reversed. The ratio $B/w$ has leading sign $-1$ at the
  matching majority, and $\delta$ at the minority.
  In particular at the matching majority $z\sim-x$ and
  $H\sim-x^2y$, by the choice of $p_0$ and $G\sim-4xy a^2$.
  At the case b minority $G\sim-x^3y$, so either $z\sim-x$
  or $H\sim-x^2y$, since $z^2\sim x^2$. At the case c
  minority $G\sim xy^3$ and $z$ is a unit.

Let $L$ be the maximum degree in $W$ among the $P_k$. The checker
substitutes (2) in (3) and clears the common denominator, writing
$$
 4S(4S)^L f = A_0+zA_1+HA_2+GA_3
$$
with $A_j$ polynomials in $x,y$. The table gives the verified upper
bounds on formal pole degrees. Use weights $(1,1)$ for $X$,
$(1,-1)$ for $Y_+$ and $(-1,1)$ for $Y_-$. One unit of weight
corresponds to pole order $2k$.

| Branch | Expressions | Bounds in order |
| --- | --- | --- |
| Both $X$ | $A_0+GA_3$, $ZA_1+GA_2$ | $2L+2,2L+3$ |
| b, $Y_+$ with $z\sim-x$ | $A_0+zA_1$, $A_2+zA_3$ | $0,-1$ |
| b, $Y_+$ with $H\sim-x^2y$ | $A_0+HA_2$, $A_1+HA_3$ | $0,-1$ |
| c, $Y_-$ | $A_0+GA_3$, $ZA_1+GA_2$ | $0,0$ |
| c, majority $Y_+$ | $A_0+zA_1+HA_2+GA_3$ | $0$ |

In the first and fourth rows the second expression is divided by
$z$, and in the second and third it is multiplied by $H$ and $z$
respectively. This proves integrality given the bounds.

**Finite checks for the first four rows.** For $P+qQ$ with
$q^2=F_0$ and specified leading term $g$, check that the highest
part of $F_0$ is $g^2$. When the bound $b_0$ does not follow
termwise, check that the highest part of $P$ equals $-g$ times
that of $Q$, and that
$$
 \deg(P^2-F_0Q^2)\le b_0+\deg P.
$$
Since $P-qQ$ has formal degree $\deg P$, this proves the bound.

At $X$ one can take $1/x$ as parameter and $y/x$ as unit coordinate.
At $Y_+,Y_-$ take $1/x,1/y$ respectively and $r=xy$ as unit
coordinate. Formal cancellation over the rational function field in
the unit coordinate specializes at the actual prime. Indeed the
coefficients of the series for each radical after removing the
parameter power require only division by twice its leading
coefficient, by the square root recursion. These divisors are units
by the leading terms above. The expansions converge at the given
parameter, and the leading signs identify the actual roots. This
also handles zeros of the leading coefficient of $Q$ at specialization.

**Finite check for the last row.** Put $t=1/x$, $r=xy$,
so $y=rt$. For the chosen signs, $z=-u/t$ and $H=-rv/t$ where
$u,v$ have constant coefficient one and
$$
 u^2=1+2t+rt^2,\qquad
 v^2=(1-2t+rt^2)\big(1+(4-2r-4/r)t^2+r^2t^4\big).
$$
This follows from (2). Let $n$ be the largest of the four initial
degrees of $A_j$ plus the respective shifts $0,1,1,2$.
Substitute $t=4rT$ to keep coefficients integral. The checker
takes the two square roots recursively and verifies vanishing modulo
$T^n$ of
$$
 t^n(A_0-uA_1/t-rvA_2/t+ruvA_3/t^2).
$$
The same unit argument applies.

## 5. Real bound and dyadic divisibility

**Real check.** For each function, $|f|<2^m$ on the grid.
To prove this using (4), check the entire unit square in $(S,W)$
on four boxes. Substitute
$$
 S=\frac{a_0+(a_0+1)s}{2(1+s)},\qquad
 W=\frac{b_0+(b_0+1)t}{2(1+t)},\qquad a_0,b_0\in\{0,1\}.
$$
Clear both denominators to exponent $n$, the maximum of the two
degrees over all $P_k$. In each position of the resulting
$(n+1)\times(n+1)$ array, the sum of the absolute coefficients
weighted by $M_k$ is strictly less than the corresponding
coefficient for the constant $2^m$. This proves the bound for
$s,t\ge0$, also at infinity by leading coefficients.

**Dyadic check.** We have $a=16u$, $b=16v$ with $u,v\in\mathbf Z_2$
by [the full-row dyadic bound](../four-prime-endpoints/quartic.md#5-the-center-and-the-gaussian-imaginary-coordinates).
Use roots $1\bmod4$ for $R_j=\sqrt{1-j^2}$ and
$A=\sqrt{(1+R)/2}$ and let $p_0=i\sqrt{x}$ with the same root
convention, $i=\pm1$. Simultaneous negation of $A,p_0$ leaves
(3) unchanged. Locally evaluate
$$
 z(1-R)/S=WA p_0/((1+R)/2),\qquad H/S=2Bw/(Ap_0).
$$
Only even total degrees occur in the resulting power series in $u,v$.
In degree $2k>0$ coefficients of $R_j$ have order at least $6k+1$
since $v_2\binom{1/2}{k}\ge1-2k$. The next radicands have order
at least $6k$ in that degree and hence their roots have order at
least $4k+1$ there. Products, sums and inverses at unit constant
terms preserve the weaker bound $4k$ for every coefficient of (3)
and of $f$. These series converge on $\mathbf Z_2^2$.

Thus $f$ modulo $2^m$ is represented by a polynomial of total degree
at most $d_0=\lfloor(m-1)/2\rfloor$. The checker verifies zero
at every pair of nonnegative integers with $u+v\le d_0$, keeping
eight extra bits in the square roots to cover the loss from taking
halves and lifting square roots. The coefficients in the basis
$\binom{u}{j}\binom{v}{k}$ are mixed forward differences using only
these values, so the polynomial vanishes modulo $2^m$ on all of
$\mathbf Z_2^2$.

Consequently, for the case, majority parity and dyadic sign of the
grid, **each** indicated $f/2^m$ is a rational integer of absolute
value below one. All those functions vanish.

## 6. Nonvanishing at three

The center primes split, hence $3\nmid e$. At three,
$a,b\equiv0$ by the square conditions $1\pm a,1\pm b$.
The four $R_j$ agree modulo three by the
[phase factorization](../hadamard/common-parts.md#2-denominators-and-a-norm-identity).
Indeed the exponents have the same parities by fullness, so squaring
the phases in the norm-one group of order four gives identical
elements. Thus $D\equiv0$ and $R\equiv1$ since $R+D$ is a
nonzero square modulo three.

If $A\equiv-1\bmod3$, negate $A,p_0$ simultaneously. This preserves
$z=2Ap_0$ and all the functions (3). Use roots $1\bmod3$ for
$R_j,A$ and a local sign for $p_0$ as
at two. Formula (3) gives integral power series in $a,b$ with only
even total degrees, using the same two local fractions. For each
function let $i$ be its dyadic sign.

* At the opposite local sign $-i$ it suffices that the constant
  term be nonzero modulo nine, since all other terms vanish modulo
  nine. At least one function per group passes this check.
* At $i$ all constant terms vanish exactly. Except in the special
  case below, the quadratic parts have no simultaneous primitive
  zero modulo nine. To check this, evaluate the functions modulo
  81 at three times the twelve directions $(1,t)$ for $0\le t<9$
  and $(3t,1)$ for $0\le t<3$. These cover primitive pairs modulo
  nine up to unit scaling. A nonzero value means the quadratic part
  is nonzero modulo nine, since all higher terms vanish modulo 81.
  The local root of $1+c$ with $9\mid c$ is $1+41c\bmod81$.
  Now for $l=\min(v_3(a),v_3(b))\ge1$ finite, at least one
  quadratic value has order at most $2l+1$, below the minimum
  $4l$ for the remaining terms.

**Special case.** In case c with $\epsilon=i=-1$ and local sign
$i$, the checker verifies that $f$ is divisible by $a^2$ as a
power series and that $f(3,0)$ is nonzero modulo 27. Thus $f/a^2$
has unit constant term and $f$ cannot vanish since $a\ne0$.

For the divisibility work modulo $a^2$ in $\mathbf Z_3[[a,b]]$.
Then $R=1$, $D^2=S=0$, $w=R_b$, $Bw=-W$ and $z=-2-D$.
The two local fractions give $z(1-R)/S=-W$ modulo $D$ after this
reduction, and $H/S=2W-WD$. Hence (3) reduces to $V^{(0)}+DV^{(1)}$
with
$$
\begin{aligned}
 V^{(0)}&=(1,1,0,0,-2,-2,0,0,4W,0,0,0,-4W,-4W,0,0),\\
 V^{(1)}&=(0,0,1,1,-1,-1,-2,-W,-2W,0,2W,2W,0,0,-4W,-4W).
\end{aligned}
$$
The two dot products with $(P_k(0,W))_k$ vanish identically as
polynomials in $W$, as checked by exact arithmetic.

This rules out simultaneous vanishing and proves the proposed theorem.

## 7. Reproduction

Run [verify.py](verify.py) with assertions enabled in Python with
`python-flint` (checked with 0.9.0).

~~~sh
python3 -B research/axial-mixed/verify.py
~~~

Each output mask records passage of the twelve quadratic checks in
the stated order in its low twelve bits, or all twelve for the
special argument. The high bit records the opposite-sign check.
The bitwise union for every group must be `0x1fff`. The eleven
exponents are 53 to 76. The search used linear constraints on
the formal expansions and lattice reduction on the resulting
functions using local evaluations. Only the finite checks described
above are required for verification.
