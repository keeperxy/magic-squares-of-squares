# A tenth power at a balanced corner

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** Use the [one-balanced hypotheses](README.md) with
a corner omitted. The full directions may each contain arbitrarily
many primes. Write $P=p^k$ for the balanced prime power.

**Theorem.** At every height,
$$
  \boxed{\quad e>\max(2^{-27}P^9,\ 2^{-116}P^{10}).\quad}
$$
With $m=1$ in the [index convention](bounds.md#1-indexing-the-comparisons)
we also have
$$
  \boxed{\quad e>\max(2^{-42}P^{12},\ 2^{-216}P^{17}).\quad}
$$
Thus the number of grids with $e\le H$ is at most
$H^{1/10+o(1)}$, and $H^{1/17+o(1)}$ for $m=1$, by summing
the [uniform completion bound](../four-prime-endpoints/count.md)
over $P$. The [elementary bounds](advance.md) can give better
constants at smaller $P$.

The proof constructs Laurent polynomials of small degree in
the three full phases and high order on the selected branch at
$p$. We check that for every possible grid at least one such
polynomial is nonzero. When the three ordinary signs coincide,
some residue classes require a second local expansion, this time
at 11 and along a curve of degenerate grids.

## 1. Corner coordinates

Take $b$ as the omitted slot, $c=a+b$, $d=a-b$. Use the
[ordinary phases](advance.md#1-putting-the-ordinary-triple-in-one-form)
$V_i=r_i W_i^{r_i}$ for $i=a,c,d$, with balanced row
$(r_a,0,r_c,r_d)$. We may interchange $c,d$ by reversing $b$.
For $m=1$ this lets us take $z=a$ or $z=c$. Use the following
alignment numbers only in this note and its script.

| Alignment | Case | Actual full phases |
|---|---|---|
| 3 | $m=3$ | $X_a,X_c,X_d$ |
| 0 | $m=1$, $z=a$ | $Z,X_c,X_d$, with $X_a=1$ |
| 1 | $m=1$, $z=c$ | $Z,X_a,X_d$, with $X_c=1$ |

Let $\pi$ be the Gaussian place of the ordinary poles,
$R=\bar\pi^k/\pi^k$ with a generator of odd real part,
$T=X_a X_c X_d$. For $m=3$ put $Z=1$. Otherwise $Z$ is the
phase of $Q_z$ oriented with all three ordinary signs opposite
to $r$. Let $\epsilon$ complete $r$ at $b$ to a full row of the
given parity, and $V_b=\epsilon W_b^\epsilon$. As in
[the edge product](advance-edge.md#1-five-cases-and-two-phase-equations),
the rows in the $X_i$ agree with this completion at $b$, and
the rows in $Z$ disagree. Thus
$$
          V_i=r_i R^2 X_i^4/(Z^2 T^2)\quad(i=a,c,d),\qquad
          V_b=\epsilon T^2/Z^2.
$$

For $i=c,d$, $V_i/V_a$ reduces to 1 at $\pi$. Let
$\lambda_i$ be the eighth root of unity congruent to $X_i/X_a$
there, so $\lambda_i^4=r_a r_i$. Such roots lift uniquely since
$p$ is odd. Put
$$
 \begin{gathered}
   L_c=X_c/(\lambda_c X_a),\quad L_d=X_d/(\lambda_d X_a),
   \quad \gamma=\lambda_c\lambda_d,\quad \sigma=r_c r_d=\gamma^4,\\
   Y=(L_c/L_d)^2,\qquad J=(L_c L_d)^{-2},\quad
   v=X_a^4,\qquad t_0=\epsilon r_a R^{-2}.
 \end{gathered}
$$
Here $Y,J$ both reduce to 1 at $\pi$. With
$C=r_a R^2/(Z^2\gamma^2 X_a^2)$ we have
$$
     V_a=CJ,\quad V_c=CY,\quad V_d=C/Y,\quad
     V_b=\epsilon\gamma^2 X_a^6/(J Z^2).
$$
Use $V_i-V_i^{-1}=2\mathrm i D_i$ and put
$\Sigma=Y+Y^{-1},\ \Delta=Y-Y^{-1}$. The equations
$c+d=2a$, $c-d=2b$ become
$$
 \begin{aligned}
   \Sigma(1-\sigma t_0^2 Z^4 v)&=2(J-\sigma t_0^2 Z^4 v/J),\\
   \Delta(1+\sigma t_0^2 Z^4 v)&=2t_0(\sigma v^2/J-JZ^4/v).
 \end{aligned}                                                    \tag{1}
$$

## 2. Three power series systems

For alignment 3 put $t=t_0$, $w=v$. For alignments 0 and 1 put
$t=\sigma t_0$ and take $w=\sigma Z^4$ and $w=r_a r_d Z^4$,
respectively. In the following equations the line number is
the alignment.
$$
 \begin{array}{c|l|l}
 &\text{sum}&\text{difference}\\ \hline
 3&\Sigma(1-\sigma t^2w)=2(J-\sigma t^2w/J)
     &\Delta(1+\sigma t^2w)=2t(\sigma w^2/J-J/w)\\
 0&\Sigma(1-t^2w)=2(J-t^2w/J)
     &\Delta(1+t^2w)=2t(1/J-Jw)\\
 1&\Sigma(1-t^2wJ/Y)=2J-2t^2w/Y
     &\Delta(1+t^2wJ/Y)=2t(J/Y^2-wY)
 \end{array}                                                      \tag{2}
$$
Indeed $v=1$ in alignment 0. In alignment 1,
$L_c^4=Y/J$ and $X_c=1$, giving $v=r_a r_c J/Y$.

Regarding $w$ as a unit, solve for $Y,J$ with constant terms
one in $t$. At each positive degree the difference equation
gives the new coefficient of $Y$ with multiplier two.
The new coefficient of $\Sigma$ uses only earlier ones since
$YY^{-1}=1$. The sum equation gives the new coefficient of $J$
with multiplier two. For instance in alignment 1 the products
$\Delta J/Y$ and $\Sigma J/Y$ equal $J-J/Y^2$ and $J+J/Y^2$.
All the coefficients lie in $\mathbf Z[1/2,w,w^{-1}]$.
The series give the actual values at $\pi$ by uniqueness
modulo successive powers of $\pi$, since $t$ has order $2k$.

Use the following global Gaussian phases. All square and fourth
roots in the computation have constant term one and also give
the unique roots with this reduction at $\pi$.

| Pattern | $(r_a r_c,r_a r_d)$ | $A$ | $B$ | Exponents $(u,v')$ of $L_c,L_d$ in $A^j B^n$ |
|---|---|---|---|---|
| mixed | $(-1,+1)$ | $L_c^2$ | $L_d$ | $(2j,n)$ |
| reverse | $(+1,-1)$ | $L_c$ | $L_d^2$ | $(j,2n)$ |
| equal | $(-1,-1)$ | $L_c/L_d$ | $L_c L_d$ | $(j+n,n-j)$ |
| plain | $(+1,+1)$ | $L_c$ | $L_d$ | $(j,n)$ |

Only alignment 1 needs 'reverse', by the interchange in §1.
For 'equal' both the quotient and product of the two primitive
eighth roots are Gaussian. In the other patterns each primitive
eighth root occurs to an even power. This proves the claimed
rationality over $\mathbf Q(\mathrm i)$. The table can be read
from $L_c^4=Y/J$, $L_d^4=1/(YJ)$, or for 'equal' from
$A^2=Y$, $B^2=1/J$.

## 3. Vanishing at the balanced prime

Use tuples $(n,j,l,h)$, lexicographically nonnegative, with
$0\le n\le N$, $|j|\le 2N$, $|l|\le N$, $|h|\le H_0$. Form
$$
            M=A^j B^n w^l t^h,\qquad F_{njlh}=M+\bar M .
$$
The three actual full exponents are as follows, in a suitable order.
$$
   \begin{array}{c|c}
      3 &(u,v',4l-u-v')\\
      0 &(u,v',4l)\\
      1 &(-u-v',v',4l)
   \end{array}
$$
Keep only tuples with the three magnitudes at most $N$.
In alignment 3 also impose $l+h\equiv0\bmod3$.
We have $|F_{njlh}|\le2$, and $(e/P)^N F_{njlh}\in\mathbf Z[1/p]$
since each full phase and its inverse are integral after multiplication
by their own block norm.

As in [the edge construction](advance-edge.md#3-exponents-heights-and-integral-series)
form the integer coefficient matrix of $16^{H_0} F_{njlh}$
at $t=16q$, keeping all $q^a w^b$ with $a<L$. For alignment 3
store the series coefficient of order $i$ multiplied by $w^i$
and undo the shift when forming the matrix. This replaces
$t/w,tw^2,t^2w$ by $16q,16qw^3,256q^2w^3$ in the recurrence.
The other alignments require no shift. All integer halvings are
checked. The terms of a column have opposite exponents with
scalings $2^{4(H_0\pm h)}$ after substituting for $t$.

The [shared code](advance_jets.py) selects relations as in
[the edge proof](advance-edge.md#4-checking-a-nonzero-value-modulo-11).
We can limit the number of extra pivot columns to save time.
Only the direct verifications are used. Keep integer vectors
$c$ annihilated by the entire matrix with
$2\sum |c_{njlh}|<2^I$. It suffices to show at least one
corresponding trace sum is nonzero at each grid. Indeed the
chosen sum times $(e/P)^N$ is then a nonzero integer divisible
by $P^{2L}$, since the series has order at least $L$ in $t$
and the factor $16^{H_0}$ is a unit at $\pi$. This proves
$$
                     e> 2^{-I/N} P^{1+2L/N}.                    \tag{3}
$$

## 4. Residue classes at 11

Enumerate $t,A,w,B$ in the norm-one group of order 12 of
$\mathbf F_{11}[\mathrm i]$. All the global phases are units
at the inert prime. Take $t$ a square, since $-1$ is a square
in this group. Take $w$ in the coset of fourth powers specified
in §2. For 'mixed', $A$ must be a nonsquare, for 'reverse' $B$
must be a nonsquare, and for 'equal' $AB$ must be a nonsquare.
Indeed $\pm\mathrm i$ is a nonsquare in this group and each
indicated element is $L_c^2$ or $L_d^2$ with the corresponding
$\lambda_i^2=\pm\mathrm i$.

Recover $Y,J$ by the formulas in §2. Keep the tuples satisfying
both equations (2). For each tuple test whether any retained
trace sum has nonzero reduction. This succeeds except for
certain 'plain' tuples, all verified to have
$$
        A=B=1,\qquad
        w^3=1\text{ in alignment 3},\qquad
        w=1\text{ in alignments 0 and 1}
                        \quad\text{modulo }11 .
$$

## 5. A second expansion at the degenerate residues

In alignment 3 lift the residue of $w$ to a cube root of unity
$\zeta$ in the completion at 11 and divide both $w,t$ by
$\zeta$. Equations (2) are preserved and so are the monomials by
$l+h\equiv0\bmod3$. The new $t$ still reduces to a square.
Thus in all cases $A,B,w$ reduce to 1, and $t$ reduces to
one of the six roots of $t^6=1$ in $\mathbf F_{11}[\mathrm i]$.

For 'plain' put $D=A^4$, $E=B^4$, $M_0=D$ in alignment 1 and
$M_0=1$ otherwise. Clearing (2) gives the two polynomials
$$
 \begin{aligned}
   f&=(D+E)(M_0-t^2w)-2M_0+2t^2wDE,\\
   g_3&=w(D-E)(1+t^2w)-2t(w^3 DE-1),\\
   g_0&=(D-E)(1+t^2w)-2t(DE-w),\\
   g_1&=(D-E)(D+t^2w)-2t(E-wD^2),
 \end{aligned}
$$
where we use $f=0$ and just the relevant $g_i=0$. At the
solution $A=B=w=1$ the Jacobian in $(B,w)$ has rows
$$
       (4(1+t^2),0),\qquad (-4(1+t)^2,\nu t),
       \quad \nu=-6\text{ in alignment 3 and }2\text{ otherwise}.
$$
The determinant is a unit at 11 in all six cases. Set
$A=1+(24t(1+t^2))^2 u$ and solve for $B,w$ as series starting
at 1. The factor multiplying $u$ is a unit. The script computes
the coefficients as integer polynomials in $t$ by the displayed
triangular system, verifying exact division at each step.
The specialized series exist to all orders over the local ring
by the same unit Jacobian. They evaluate to the actual solution
because $u$ is divisible by 11 and the lifts are unique.
Moreover $u\ne0$ as $X_c/X_a$ is nontorsion by the disjoint
supports, with at most one phase equal to 1.

Multiply each trace sum by a monomial clearing the four negative
exponents, using their largest magnitudes on the selected columns.
This is a unit at 11. Expand in $u$ through degree 14 for
alignment 3, degree 16 for the other alignments with $L=22$,
and degree 22 for those with $L=32$. For each of the six possible
residues of $t$ the script verifies that some sum has a first
nonzero polynomial coefficient whose value there is nonzero
modulo 11. The script checks this simultaneously by taking the
gcd of $t^6-1$ with these leading coefficients over $\mathbf F_{11}$
and verifying that this gcd is constant. All earlier coefficients
vanish **identically** over $\mathbf Z[t]$. Thus the sum is a nonzero power of $u$ times
a unit, or is itself a unit. This completes the nonvanishing proof.

## 6. Reproduction

Use python-flint 0.9.0 with assertions enabled to run
[the corner certificate](advance_corner_jets.py) in this directory.
~~~sh
python3 -B advance_corner_jets.py
~~~
The columns are pattern, alignment, order $L$, matrix dimensions,
number of retained vectors, residue tuples, tuples needing §5
and bit bound $I$. The parameters $(N,H_0)$ are $(8,14)$ for
$L=36$, $(4,5)$ for $L=20$, $(6,8)$ and $(6,6)$ respectively
for the two $L=24$ rows, $(4,8)$ for $L=32$, and $(4,5)$
for $L=22$ except $(4,3)$ for its 'plain' rows.
~~~
mixed 3 36 1425 3159 11 96 0 928
equal 3 36 1425 3159 4 48 0 240
plain 3 20 350 335 40 288 18 52
mixed 3 24 592 842 16 96 0 162
equal 3 24 525 644 4 48 0 66
mixed 1 32 900 1046 10 80 0 864
equal 1 32 900 1148 10 80 0 360
reverse 1 32 900 1148 10 80 0 664
mixed 0 32 900 1148 10 80 0 552
equal 0 32 900 1046 10 80 0 304
plain 1 32 900 2066 12 160 6 864
plain 0 32 900 2066 12 160 6 864
mixed 1 22 432 677 39 80 0 88
equal 1 22 432 743 40 80 0 88
reverse 1 22 432 743 40 80 0 88
mixed 0 22 432 743 39 80 0 88
equal 0 22 432 677 40 80 0 88
plain 1 22 375 851 12 160 6 168
plain 0 22 375 851 12 160 6 168
~~~

For $m=3$ the first five rows give both bounds by (3), with
$e>2^{-13}P^{11}$ in the 'plain' case. The other rows give the
two stated bounds for $m=1$. The latter imply the uniform
tenth power directly. For the uniform ninth power use the twelfth
power if $P\ge32$, and $e>P^7/14$ otherwise.
