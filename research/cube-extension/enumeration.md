# A disk algorithm for vertex cubes

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Use the [cube notation](README.md#1-the-local-parameter-and-axial-square-roots)
for a primitive grid of nine distinct positive squares. The small
vertex and center root are
$$
        U_s=\frac{x+\mathrm i y}{x-\mathrm i y},\qquad
        N=x^2+y^2,\qquad e=N^2 .
$$

**Theorem.** There is a deterministic exhaustive algorithm for
grids with a vertex equal to the cube of another. The following
are upper bounds on its bit complexity, up to powers of the
logarithm of the input bound.

| Unchanged slot | Through $N\le X$ | Through $e\le Y$ |
|---|---|---|
| Corner | $X^{1/96}$ | $Y^{1/192}$ |
| Edge | $X^{1/384}$ | $Y^{1/768}$ |

This is an algorithmic bound. The dimensions and constants are
large, and no completed search is claimed. The inputs from earlier
work include the [cube reduction](../hadamard/cube-relations.md) and the
[local series](../hadamard/cube-balance.md#1-signs-and-local-series).
The algorithm does not require a prime count in any row.

The idea is to subdivide one smooth local branch at three. For
each disk, short integer combinations of many independent functions
give an exact equation for any grid of the required height there.
One polynomial in the small vertex slope then suffices for that disk.

## 1. A degree-six equation and why the full degree is available

Fix the slot profile and relation signs. Use $t=s_Bs_Cs_D Z_A$,
$V_j=s_j W_j^{s_j}$, so $V_B V_C V_D=t^{-1}$.
In this section take $t$ indeterminate over $K=\mathbf Q(\mathrm i)$
and write $z=V_B$. Put
$$
   D=\frac{t^2-t^{-2}}{2\mathrm i},\qquad
   b=\frac{z-z^{-1}}{2\mathrm i},\qquad
   P=(tz)^{-1},\qquad \rho=(P+P^{-1})/2 .
$$
The offsets in slots $A,B$ are $D,b$. The other two are
$(D_C,D_D)=(D+b,D-b)$ for a corner, and half these for an edge.
Since $P=V_CV_D$, the norm equations give
$1-\rho^2=D_C^2+2\rho D_C D_D+D_D^2$. Thus
$$
 \begin{aligned}
 F&=1-\rho^2-\lambda b^2(1-\rho)-\lambda D^2(1+\rho),\\
 \Phi(t,z)&=-\frac{8z^3}{\lambda t}F=0,\qquad
 \lambda=\begin{cases}2&\text{corner},\\ 1/2&\text{edge}.\end{cases}
 \end{aligned}                                                   \tag{1}
$$
This polynomial in $z$ is monic of degree six with coefficients
in $K[t,t^{-1}]$ and constant term $t^{-2}$.

Given $t,z$ on a grid we can recover $V_C,V_C^{-1}$ by solving
$$
          V_C-V_C^{-1}=2\mathrm iD_C,\qquad
          P V_C^{-1}-P^{-1}V_C=2\mathrm iD_D .
$$
Indeed $P=\pm1$ would force one of $D,b$ to vanish. The same
argument applies formally to the six [row expansions](../hadamard/cube-balance.md#1-signs-and-local-series).
In particular the six Laurent series for $z$ are distinct, since
equality of two would recover the same $V_C,V_D$ and the same
three orders. They are exactly the six roots of (1).

**Both sextics are irreducible over $K(t)$.** Any monic factors
would have coefficients in the integrally closed ring
$\mathbf Z[\mathrm i,1/2,t,t^{-1}]$. Specialize modulo 41 at
$\mathrm i=9,\ t=11$. For a corner and an edge respectively we get
$$
 \begin{aligned}
 z^6+22z^5+26z^4+24z^3+39z^2+24z+20,\\
 z^6+14z^5+26z^4+16z^3+39z^2+22z+20 .
 \end{aligned}
$$
Both have constant gcd with $z^{41^j}-z$ for $j=2,3$, excluding
every factor of degree at most three. For verification, the four
remainders in increasing coefficient order, first $j=2$ then
$j=3$ for each polynomial, are
$$
 (36,13,3,34,6,27),\quad(24,23,9,10,2,6),\quad
 (29,28,6,30,39,18),\quad(12,0,15,31,20,30).
$$
Since specialization preserves the degrees of monic factors,
this proves irreducibility.

Put $L=K(t)[z]/(\Phi)$, with $V_C,V_D$
recovered as above. All six series are embeddings of $L$. Identities
in these phases can be checked in any one of the embeddings.

## 2. Independent square roots

Start with three roots $Z_j^{s_j}$, of radicands $s_j V_j$,
$j=B,C,D$. In addition, for a corner use one rational root of
$F_A(+)$, and for an edge use rational roots of $F_C(+),F_D(+)$,
where
$$
 \begin{aligned}
   F_A(\delta)&=R_A+\delta(R_C-R_D)/2&&\text{for a corner},\\
   F_j(\delta)&=R_j+\delta(R_A-R_B)/2\quad(j=C,D)&&\text{for an edge}.
 \end{aligned}
$$
Here $\delta=\pm1$, $R_A=(t^2+t^{-2})/2$ and
$R_j=s_j(V_j+V_j^{-1})/2$. These extra roots exist on a grid
by the [outer product identity](../free-support/full-labels.md#2-a-product-identity)
and the [cube gcds](../hadamard/cube-relations.md#3-the-outer-gcds).

The radicands are independent modulo squares in $L$. The first
three have independent order parities on the six rows, since one
slot at a time is deficient. Every product of them has the same
order parity at rows 2 and 4, and likewise at rows 3 and 5.
For a corner, $F_A(+)$ has different order parities on rows 2 and 4
by the cancellation in [the third-sign argument](third-sign.md#3-independence-of-the-square-classes).
In detail, the $R_A$ and $-R_D/2$ terms have leading magnitudes
$1/2$ at order $-2$, with cancellation on just one row. The
opposite form has order $-2$ there. The product of both forms
has odd order by the product identity since $C$ is deficient.

For an edge and rows 2, 4 put $\alpha=-1,+1$ respectively.
When $s_B=-\alpha$, the term $(R_A-R_B)/2$ has order $-2$
and dominates $R_C$. For $s_B=\alpha$ it starts with
$-t^{-1}/2$ by [the next coefficient](third-sign.md#2-the-extra-root).
Thus one of $F_C(\pm)$ has order $-1$ there. The product of
these forms has even order on both rows, since both physical
edges have even orders. Indeed the product is $(1+u)^2/(4u)$
with $u=W_A W_B^{\pm1}$, which is not identically $-1$ by row 0.
So $F_C(+)$ has different parities on rows 2 and 4. In contrast,
$F_D(+)$ has even order on both since one partner has order $-2$
and their product has even order. Exchanging $C,D$ and reversing
$B$ proves the reversed pattern on rows 3 and 5.
This proves independence.

The multiquadratic extension $L_0$ therefore has degree 16
over $L$ for a corner and 32 for an edge.

### Individual outer lines

We can gain one further independent root for **each** of the
corners used above. Write $X_j=\Re Z_j+\Im Z_j$ and
$Y_j=\Re Z_j-\Im Z_j$, using $Z_j^{-1}$ for its conjugate.
These have squares $1+D_j,1-D_j$ respectively. Use the indicated
endpoint roots $p,q$ for the progression with middle root $X_j$.

| Profile | $j$ | $p$ | $q$ |
|---|---|---|---|
| Corner | $A$ | $X_C$ | $X_D$ |
| Edge | $C$ | $X_A$ | $X_B$ |
| Edge | $D$ | $X_A$ | $Y_B$ |

For such a line let
$$
       T_j=\frac{(1+\mathrm i)p+(1-\mathrm i)q}{2},\qquad
       \bar T_j=X_j^2/T_j .
$$
On a grid $T_j$ is a square in $K$ by the
[line class calculation](../free-support/full-labels.md#2-a-product-identity),
since the line gcd is one and $e=N^2$. The endpoint signs here
are the normalized ones, with $X_l,Y_l$ one modulo four.
In fact the [signed progression calculation](../hadamard/outer-classes.md#1-signed-classes-on-the-four-outer-progressions)
gives both $(2X_j\pm(p+q))/4$ as rational squares, since
the positive square gcd has positive signed class. In particular
$X_j>0$.

These $T_j$ are independent modulo squares in $L_0$. Reversing
$p$ takes $T_j$ to $-\mathrm i\bar T_j$, while reversing $q$
takes it to $\mathrm i\bar T_j$. We use the independent phase
flips in $L_0$ fixing all axial roots.

For a corner the simultaneous flip of $C,D$ negates $T_A$.
If $Q^2=T_A$ in $L_0$, this involution would send $Q$ to
$\pm\mathrm i Q$. Applying it twice gives $-Q$, impossible.

For an edge, $\mathrm i$ is nonsquare in $L_0$. It is already
nonsquare in $K((t))$, hence in $L$. If it became square in
$L_0$, its square class in $L$ would be a nonempty product of
the five defining classes. The parity argument above gives every
such product odd order on at least one row, whereas $\mathrm i$
has order zero everywhere. Now if $Q^2=T_j$ for $j=C$ or $D$,
the flip $\sigma_B$ of $B$ would give
$(Q\sigma_B(Q)/X_j)^2=\mathrm i$, a contradiction.

Finally suppose $Q^2=T_C T_D$. The same flip must send $Q$
to $\pm\mathrm i X_C X_D/Q$. Flipping $C$ fixes both forms
and sends $Q$ to $\pm Q$, while negating $X_C X_D$. Thus the
two compositions disagree, contradicting commutativity.

For real-valued columns use a real or imaginary part $h_j$ of
a Gaussian square root of $T_j$. Its square is
$$
       h_j^2=\frac{X_j+\delta_j(p+q)/2}{2},
                         \qquad \delta_j\in\{1,-1\}.
$$
Here $X_j$ is the norm of that square root and $\delta_j$
selects the part. Each radicand has the same square class as
$T_j$ in $L_0$, since multiplying a square root of $T_j$ by
$(1+X_j/T_j)/2$ or $(1-X_j/T_j)/(2\mathrm i)$
gives these two roots. The factors are nonzero since $p\ne q$
on a grid. For each line at least one part is a unit at three
since their squared sum is a unit.

Thus after adjoining the $h_j$ the field $L'$ has degree
**$R=32$ for a corner and $R=128$ for an edge** over $L$.
Denote by $H_\alpha$ the $R$ products of subsets of all the roots
in these two successive extensions. These form a basis over $L$.
On a grid
$$
              \overline{H_\alpha}
                  =\epsilon_\alpha V^{-a_\alpha}H_\alpha ,
$$
where $a_\alpha$ records the three phase roots in the subset,
and $\epsilon_\alpha=\prod_j s_j^{a_{\alpha,j}}$.
The extra roots are real.

## 3. The columns and their heights

Take an integer $w\ge17$. For each $H_\alpha$ use the real and
imaginary parts of
$$
          H_\alpha M,\qquad
          M=t^{-j}(t^2V_l)^u,\quad
          17\le j\le w,\quad l=B,C,D,\quad u=1,2 .
$$
There are $n=12R(w-16)$ columns. For integer coefficients
$\mathbf c\ne0$ let their sum be $J$. Pair coefficients as
Gaussian integers so that
$$
     2J=\sum_\alpha H_\alpha
       \sum_M (c_{\alpha M} M+
               \epsilon_\alpha\bar c_{\alpha M} V^{-a_\alpha}M^{-1}).
                                                                    \tag{2}
$$
This expression is **nonzero in $L'$**. For a nonzero block take
its highest nonzero layer $j$. The inverse terms have order at
least $j'-8-6>0$ on every layer $j'\ge17$. At order $-j$ the
two multipliers for a fixed $l$ give the coefficients
$\ell_l,\ell_l^2$ on the two rows with $v_l=-2$, and vanish on
the others. The two values of $\ell_l$ are distinct and nonzero
by [the leading matrices](../hadamard/cube-balance.md#2-turning-orders-into-height-bounds).
Thus the block has a pole on some row. Now apply the basis property.

On a grid the value may vanish. It satisfies
$$
           N^{2w+12}J\in\mathbf Z,\qquad
           |J|\le 4\sqrt n\,\|\mathbf c\|_2 .                     \tag{3}
$$
Indeed on a row for $p^g\parallel N$ the monomial and its inverse
have order at least $-2wg$. Each phase root costs at most $2g$
and each axial root also costs at most $2g$ since its radicand
is a linear combination of real parts of order at least $-4g$.
Each $h_j$ costs at most $g$ for the same reason applied to
the endpoint and middle roots. Away from $N$ all coordinates
are integral. At two use $R_j\equiv1\bmod8$ for the axial
roots and Gaussian integrality of $T_j$ for its square root.
The absolute values of the phases are one and each real root
has magnitude at most $\sqrt2$.

## 4. One smooth branch at three

On a grid $3\mid y$, $Z_A=U_s^2$ is one modulo three and
each $W_j$ is one modulo three. Indeed the
[cube congruences](../hadamard/cube-relations.md#4-congruences-and-size)
give $d_3(L_{\rm gcd})=1$ for the outer gcd product, so
[the signed comparison](../hadamard/common-parts.md#4-the-two-factors-and-reduction-at-three)
gives all $R_j=1$ modulo three. The offsets vanish modulo
three since both $1\pm D_j$ are squares there.
Put $S=s_Bs_Cs_D$. Write
$$
          t=k+\mathrm i m,\qquad k=S\sqrt{1-m^2},\qquad
          \Im V_B=b,\qquad D_A=2km .
$$
Use the offsets $b,D_C,D_D$ of §1 as the imaginary coordinates
$y_j$ of $V_j$, and take real coordinates $s_j\sqrt{1-y_j^2}$.
All square roots in these expressions start at one. The equation
$\Im(V_B V_C V_D)+m=0$ has derivatives in $b,m$ at the origin
given by
$$
 \begin{aligned}
    S(s_B+s_C-s_D),\quad &1+2(s_C+s_D) &&\text{for a corner},\\
    S(s_B+(s_C-s_D)/2),\quad &1+s_C+s_D &&\text{for an edge}.
 \end{aligned}
$$
If the first derivative is zero modulo three then $s_C=-s_D$,
so the second is a unit. Use the first unit derivative to solve
for its variable, leaving the other as parameter $u\in3\mathbf Z_3$.
The real product equation follows too by the norm and the initial
sign. Coefficient comparison divides by units, and successive
lifting gives the unique solution in this residue class.

The three phase roots reduce to signs, and the axial radicands
reduce to one. For each $h_j$ try all choices of $\delta_j$
giving a radicand one modulo three, which suffices by the unit
choice in §2. Try all initial root signs. For every choice the
series of the columns have coefficients in $\mathbf Z_3$, using
ordinary pairs of coordinates for Gaussian arithmetic. First lift
each initial root modulo three to a square root $h_0$ of the
constant term at the working precision by Hensel's lemma. Each
higher coefficient is then obtained by division by $2h_0$.
The expansions converge on $3\mathbf Z_3$, and some choice
gives every actual grid.

## 5. One exact equation on each disk

Take $X\ge2$ integral, $w=17+\lceil\log_2 X\rceil$, and choose the
least positive integer $a$ with
$$
          3^{a(n-1)/2}>
              4\sqrt n\,2^{(n-1)/4} X^{2w+12}.                    \tag{4}
$$
Raising to the fourth power makes this an integer comparison.
For each class $u_0\bmod 3^a$ divisible by three, take the Taylor
coefficients $f_{\ell j}$ of the columns about $u_0$. Construct the
lattice of integer coefficient vectors satisfying
$$
        \sum_\ell c_\ell f_{\ell j}=0\bmod 3^{a(n-j)},
                       \qquad 0\le j<n .
$$
Its determinant is at most $3^{an(n+1)/2}$ by multiplying the
indices of the individual congruences. For every grid in this
disk, $J$ has order at least $an$ at three. Indeed the coefficients
of all higher powers are integral and $u-u_0$ is a multiple of
$3^a$. To compute the required coefficients it suffices to translate
the expansions at zero through degree $an+n$ modulo $3^{an}$,
since $3\mid u_0$.

By lattice reduction as detailed below we obtain a nonzero vector
with
$$
            \|\mathbf c\|_2\le 2^{(n-1)/4} 3^{a(n+1)/2}.
$$
Thus (3) and (4) give an integer $N^{2w+12}J$ of absolute
value strictly less than $3^{an}$ and divisible by $3^{an}$.
It follows that $J=0$ on every grid of height $N\le X$ in the disk.

For clarity, intersect the congruences one at a time in the
current basis. Divide out any common power of three up to the
current modulus, omit a vacuous condition, and use one unit
coefficient to eliminate the others by column subtraction.
Multiply the pivot column by the remaining modulus. This gives
a basis with polynomial bit lengths in $n,a$.

The short-vector bound here uses the usual LLL reduction with
parameter $3/4$. One elementary implementation fully size-reduces
the basis in order, rounding the Gram–Schmidt coefficients against
the earlier vectors in reverse order. With Gram–Schmidt lengths
$r_j$, swap an adjacent pair whenever
$r_{j+1}^2+\mu_{j+1,j}^2 r_j^2<3r_j^2/4$, then repeat.
Here $\mu_{j+1,j}$ is the coefficient on the $j$th orthogonalized
vector. For the matrix $B_j$ of the first $j$ basis columns put
$D_j=\det(B_j^\mathsf{T}B_j)$ and $D_0=1$. The product of all
the $D_j$ is a positive integer. It is unchanged by reductions
and multiplied by less than $3/4$ by a swap, since only the
prefix ending at $j$ changes. Its initial bit length is polynomial
by Hadamard's inequality on the polynomial-bit-length basis just
constructed. Thus there are polynomially many passes.
All $r_j^2=D_j/D_{j-1}$ and their reciprocals are bounded by the
initial product. This bounds the
lengths after size reduction by numbers of polynomial bit length.
During one pass each subtraction increases the length by at most
a factor of polynomial bit length by the same bounds on projections
and the already reduced vectors. Exact Gram–Schmidt coefficients
can be computed using Gram matrix minors, so all operations take
polynomial bit time. At termination $r_{j+1}^2\ge r_j^2/2$.
Since $\prod r_j$ is the determinant, the first vector has length
at most $2^{(n-1)/4}$ times its $n$th root, as used above.

## 6. Extracting every candidate on the disk

Take the norm of (2) first over the sign changes of the $h_j$,
then over the sign changes of the generators of $L_0$ over $L$.
At each step eliminate even powers by their radicands before
proceeding to the next step. Substitute the rational functions for the other
phases from §1. Clear denominators to obtain a polynomial $B(t,z)$.
Only powers of $t,z$ and the linear system determinant up to constants
need clearing. Indeed $V_C^{-1}=V_C-2\mathrm iD_C$ and likewise
for $V_D$. All these denominators are nonzero on a grid.

Take the resultant in $z$ of $B$ with (1) after clearing powers
of $t$. The resultant is nonzero as a polynomial in $t$. This
follows from the irreducibility in §1 and the nonzero element
in §3, whose field norm is nonzero. Every grid
in this disk supplies a root of the resultant since one factor
of the product vanishes there.

Substitute $t=S((1+\mathrm i r)/(1-\mathrm i r))^2$ for $r=y/x$.
This nonconstant substitution preserves nonvanishing. Clear
denominators and take a nonzero real or imaginary component,
obtaining an integer polynomial. All degrees are $O(w)$ since
$R$ is fixed. The polynomial operations, including the resultant
by a Sylvester determinant, take polynomial time in $\log X$.
The lattice coefficients have polynomial bit length and the
resulting polynomials have polynomially bounded coefficient bit
lengths by expansion or determinant bounds.

### A denominator bound for vanishing on a grid

The same elimination gives a useful separate estimate. Let $H$
be the sum of absolute values of the integer coefficients in §3.
For a fixed choice of the radical extension and column types,
there is a constant $C$ such that
$$
                  J=0\text{ on a grid}\quad\Longrightarrow\quad
                  N\le C H^{6R}.                               \tag{5}
$$
Here $J$ must be nonzero in the function field. The estimate
also holds for the other fixed towers of square roots used in
[outer-branches.md](outer-branches.md) and
[fibre-signs.md](fibre-signs.md), with their respective degrees
$R$ over $L$.

Indeed, before the slope substitution each layer changes only
a power of $t$. Express $2J$ as a sum of fixed functions times
Laurent polynomials in $t$ whose combined coefficient sum is
$O(H)$. Taking the norm down to $L$ is homogeneous of degree
$R$ in these polynomials, with fixed coefficients in $L$.
Clear the fixed denominators as above and shift powers of $t$.
The resulting $B$ has bounded degree in $z$ and coefficient
sum $O(H^R)$ by submultiplicativity. In the Sylvester determinant
exactly six rows come from $B$. Thus the nonzero resultant in
$\mathbf Z[\mathrm i][t]$ has coefficient sum $O(H^{6R})$,
including the fixed factors needed to clear scalar denominators.
Every step uses a fixed number of products except for the
initial sums over the layers.

On a grid $t=\pm(x+\mathrm i y)^2/(x-\mathrm i y)^2$ in lowest
terms. Indeed $\gcd(x,y)=1$ and $N$ is odd. A common Gaussian
prime of $x+\mathrm i y,x-\mathrm i y$ would divide both $2x$
and $2y$. The denominator therefore has absolute value $N$.
If $J$ vanishes, this denominator divides the leading coefficient
of the resultant by the rational root theorem, proving (5).
In particular $H\le 2^{C_1 w^2}$ rules out vanishing for large
$N$ and $w\le c\sqrt{\log N}$ with $c>0$ sufficiently small.

### Recovering the rational slopes

Here are elementary details for finding the rational slopes at
polynomial cost. A nonzero constant gives no candidates.
Pass to the squarefree part by a polynomial gcd with the derivative,
and clear denominators. These operations have polynomial bit cost,
for instance by linear elimination on the coefficient vectors of
monomial multiples of the two polynomials. The monic combination
of least degree using multipliers of degrees below the respective
other degrees is the gcd by Bézout's identity. For a constant
derivative the gcd is one.

Choose a prime avoiding the leading coefficient and discriminant
of the squarefree polynomial. A prime of polynomial size suffices.
Indeed the product of the distinct primes through $2m$ raised to
$\lfloor\log_2(2m)\rfloor$ is at least
$\binom{2m}{m}\ge4^m/(2m+1)$ by the factorial valuation formula.
Thus trial division through a polynomial in the bit length of
the excluded integer suffices. Enumerate all roots modulo this
prime and lift each simple root to a modulus $M>2X$ by the unit
derivative. Every rational root has denominator prime to the
chosen prime. For each lifted residue $r_0$ take the lattice
$y=r_0 x\bmod M$. If this lattice contains a vector of squared
length at most $X$, its first reduced vector has squared length
at most $2X$. Indeed in dimension two any nonzero vector has
length at least $\min(r_1,r_2)\ge r_1/\sqrt2$ by §5.
Two independent vectors of squared length at most $2X$ would
have determinant at most $2X$, impossible since it must be
divisible by $M$. Hence only the primitive direction of the
first reduced vector need be tried, in both orientations.

Finally reconstruct the offsets. At the candidate $t=k+\mathrm i m$
write $z=u+\mathrm i b$, $\rho=ku-mb$. Reduce $F$ in (1) using
$u^2=1-b^2$ to $A(b)+C(b)u$. Then
$A(b)^2-(1-b^2)C(b)^2$ is a sextic with leading coefficient
$\lambda^2(m^2+k^2)=\lambda^2$. Substitute $b=j/N^4$ and
find the integer roots $|j|\le N^4$ by the same procedure or by
binary search on monotone intervals obtained recursively using
first forward differences. Each gives all four offsets.
Check the nine squares, distinctness, primitivity and the original
vertex equation directly. There are only polynomially many
candidates in $\log X$ per disk.

## 7. Complexity

There are boundedly many profiles and initial signs. Apart from
the number of disks, the costs above are polynomial in $\log X$
since $n,a=O(\log X)$. By minimality in (4),
$$
      3^a\ll X^{(4w+24)/(n-1)}
           = X^{1/(3R)}\exp(O((\log X)/w))
           \ll X^{1/(3R)} .
$$
This proves the table using $R=32,128$ and $e=N^2$.
The [additional independent roots for a corner](outer-branches.md#5-a-corner-with-at-least-one-square-outer-gcd)
also allow $R=64$ or $128$ when seeking only corners with
one or both of the outer gcds at $B$ square, respectively.
