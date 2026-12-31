# The four factors at an unchanged corner

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Use the [cube notation](README.md#1-the-local-parameter-and-axial-square-roots)
with unchanged corner $A$. Write the smaller vertex in lowest terms as
$$
 U_s=\frac{a+\mathrm i b}{N}=\frac{(x+\mathrm i y)^2}{N},\quad
 N=x^2+y^2,\quad K=a^2-b^2,\quad S=s_Bs_Cs_D .
$$
Here $x$ is odd and $12\mid y$ by the [slope calculation](../hadamard/cube-height.md#2-intersecting-the-slope-conditions).
Use **full** positive central pair gcds $G_j$ and put $g_\epsilon$
equal to the outer progression root gcd with midpoint offset
$-\epsilon S D_B$, for $\epsilon=\pm1$. The other two outer gcds
are one, so their fourfold product is $L=g_+g_-$.

**Theorem.** Every prime of $K$ is **one modulo 24**. Both $a+b$
and $a-b$ are positive, and the signed angle of $U_s$ is in
$(-\pi/8,\pi/8)$. There are four pairwise coprime positive factors
$$
       a+\epsilon b=g_\epsilon^2 E_\epsilon .
$$
Neither outer gcd can be one, and neither can absorb its entire
factor. More precisely, for each of the four numbers $P=g_\pm,E_\pm$,
$$
      P>N^{1/6}/100,\qquad
      \log P=\tfrac13\log N+O(\sqrt{\log N}).
$$
The first inequality uses fixed finite witnesses. Independently, a
short formula in §3 gives $L^7>N^2/264$ without those witnesses.
Further congruences are
$$
 g_\pm\equiv1,\qquad E_\pm\equiv a\pm b\equiv G_C\equiv G_D,\qquad
 G_B\equiv N\pmod{48}.
$$

## 1. The sign of a prime of K

Write $t=S Z_A=k+\mathrm i m$ and $V_j=r_j+\mathrm i D_j$.
We have
$$
       k=S K/N^2,\qquad m=S\,2ab/N^2,\qquad
       D_A=2km,\qquad V_BV_CV_D=\bar t .
$$
For a prime $q\mid K$, the [cube congruences](../hadamard/cube-relations.md#4-congruences-and-size)
give $q\equiv\pm1\bmod24$. In particular $q\nmid6N$ and two is
square modulo $q$. Here $W_A=t^2=-1$, so $R_A=-1$ and
$D_C=-D_D$ modulo $q$. This gives $R_C=\pm R_D$.
Both
$$
                  R_A\pm(R_C-R_D)/2
$$
are rational squares by the [outer product identity](../free-support/full-labels.md#2-a-product-identity).
They reduce either to $-1,-1$ or to $-1\pm R_C$. In the second
case $1\pm R_C$ are twice squares by $W_C=Z_C^2$, and at least
one is nonzero. Thus $-1$ is square and $q\equiv1\bmod24$.

Both $a\pm b$ are one modulo four. With all their primes one
modulo four they must be positive. Hence $a>|b|$. The two rational
squares above are positive over the reals, giving $R_A>0$.
Since $W_A=U_s^4$ this proves the angle bound and gives
$$
           K>N^2/\sqrt2,\qquad a\pm b>N/2 .                       \tag{1}
$$

Modulo $q$ put $w=D_B$, so $D_C=w$ and $D_D=-w$. The norm equations
give $V_C\in\{V_B,-V_B^{-1}\}$ and $V_D\in\{V_B^{-1},-V_B\}$.
Since $m=\pm1$ here, their product with $V_B$ must be $-m\mathrm i$.
If $V_B$ has zero real part this forces $w=-m$. Precisely then
all three slots $B,C,D$ have offsets $\pm1$ and $q$ divides
one outer gcd. Otherwise only $V_C=V_B$, $V_D=-V_B$ is possible,
and $V_B^3=m\mathrm i$. Its nonzero real part gives
$1-4w^2=0$ and the imaginary part gives $w=m/2$.
We obtain the following two possibilities.

| Divisor | $D_B\bmod q$ | $(r_B,r_C,r_D)\bmod q$ |
|---|---:|---|
| $L$ | $-m$ | $(0,0,0)$ |
| $K$ outside $L$ | $m/2$ | $(r,r,-r)$, $r^2=3/4$ |

If $q\mid a+\epsilon b$, then $m\equiv-\epsilon S$. In the first
row the disappearing midpoint is therefore at $-\epsilon S D_B$.
The [exact order at an outer gcd](../hadamard/cube-relations.md#3-the-outer-gcds)
is $v_q(K)=2v_q(L)$. This proves the factorization and the pairwise
coprimality, since $\gcd(a+b,a-b)=1$.

## 2. Characters at the four factors

At any $q\mid K$, each of $W_B,W_C,W_D$ has order four or twelve
by §1. Thus each $Z_j$ for $j=B,C,D$ has order eight or 24 in a
split component. Its quadratic character is $(-1)^{(q-1)/8}$.
Since $e=N^2$ and $eZ_j$ has the Gaussian square class of $G_j$
by the [center character calculation](../hadamard/edge-denominator.md#1-local-character-rules),
$$
             \left(\frac{G_j}{q}\right)=(-1)^{(q-1)/8}.          \tag{2}
$$

For every $p\mid G_C G_D$, table (5) of that calculation gives
$p\equiv1\bmod8$, $(2/p)_4=1$ and $(g_\epsilon/p)=1$.
In fact $G_A=1$ fixes the common full corner character and the
two unit outer gcds fix $(2/p)_4$. The argument uses only one
deficient slot and applies also to even gcd orders.
By quadratic reciprocity $(G_C/g_\epsilon)=1$ in Jacobi symbols.
Multiplying (2) with multiplicities gives $g_\epsilon\equiv1\bmod16$.

At each such $p$ choose $\mathrm i$ with $x=-\mathrm i y\bmod p$.
Then $a+\epsilon b=2x^2(1+\epsilon\mathrm i)\bmod p$, so its
character is $(-1)^{(p-1)/8}$ since $(2/p)_4=1$. Reciprocity and
(2) again give $a+\epsilon b\equiv G_C\equiv G_D\bmod16$.
Here $u\mapsto(-1)^{(u-1)/8}$ is multiplicative for $u\equiv1\bmod8$.
All these quantities are one modulo 24 by §1 and the cube
congruences. Combining the moduli and using $N=G_BG_CG_D$
proves the stated congruences.

## 3. The two local expansions

To work at either $a+\epsilon b$ we may conjugate all the phases
to make $m=1\bmod q$. The same choice works for the whole factor.
Continue to write $w=D_B$, set $z=r_B$ and
$$
    \rho=\Re(V_CV_D)=kz-mw,\qquad
    F=(1-\rho)(1+\rho-2w^2)-8k^2m^2(1+\rho).
$$
We have $F=0$. Indeed the norm equations give
$1-\rho^2=D_C^2+2\rho D_CD_D+D_D^2$. Substitute $D_C=2km+w$,
$D_D=2km-w$.

**At $q\mid E_\epsilon$**, use $k$ as parameter, of order
$v_q(E_\epsilon)$. With $r^2=3/4$ as in §1 use the roots
$m=\sqrt{1-k^2}$, $z=\sqrt{1-w^2}$ starting at $1,r$.
The derivative of $F$ in $w$ at $k=0,w=1/2$ is $-9/2$.
Thus $F=0$ determines $w$ successively. Take the square roots for
$r_C,r_D$ starting at $r,-r$. The first terms are
$$
\begin{aligned}
 w&=\tfrac12+\tfrac r3 k-\tfrac{11}{12}k^2+O(k^3),\\
 z&=r-\tfrac16k+\tfrac{29}{72r}k^2+O(k^3),\\
 r_C+r_D&=-\tfrac2r k-\tfrac{16}{9}k^2+
          (1/r+10/(3r^3)-4/r^5)k^3+O(k^4),\\
 r_C-r_D-2z&=-4k^2/r^3+O(k^3).
\end{aligned}
$$

**At $q\mid g_\epsilon$**, let $h=v_q(g_\epsilon)$. Then $k$
has order $2h$ and $z,r_C,r_D$ all have order $h$.
Indeed the [leading conic and linear relation](../hadamard/cube-relations.md#3-the-outer-gcds)
give, on dividing by $q^h$ and reducing, $2z^2=r_C^2+r_D^2$
and $z+r_C-r_D=0$ in the scaled variables. They cannot all
vanish, and these equations preclude any single zero since $q\nmid6$.
Use $z$ as parameter, $w=-\sqrt{1-z^2}$ and $m=\sqrt{1-k^2}$.
Substituting $k=z^2 u$ gives
$$
     F/z^4=\tfrac34-16u^2+O(z).
$$
Write $\delta^2=3$, choosing $\delta$ so that $u=\delta/8\bmod q$.
The derivative in $u$ is $-4\delta$ at $z=0$. Thus the series
for $k$ is determined. The two square roots for $r_C/z,r_D/z$
start at $(-1-\delta)/2,(1-\delta)/2$, respectively, by the norm
equations and the linear relation.

All series in the two constructions are over
$\mathbf Z[1/6,\sqrt3]$. In each residue field either choice of
$\sqrt3$ lifts uniquely once its residue is fixed. Each recursion
divides by a unit at $q$, so evaluation converges to the actual
coordinates by uniqueness with those residues.

For an immediate bound take
$$
        J=9(r_C+r_D)+k(26r_B-r_C+r_D)+20k^2 .
$$
The first expansion gives order at least four, and the second
gives order at least one. The expression has pole order at most
three in $t$ at every center row, with coefficient $-1/2$ at
order $-3$ on row 0. Thus $N^6 J$ is a nonzero integer by the
[row series](../hadamard/cube-balance.md#1-signs-and-local-series).
Here $J$ is unchanged by conjugation, so both signs of $m$ work.
Since $|J|\le66$,
$$
         L(K/L^2)^4\le |N^6J|\le66N^6 .
$$
Now (1) gives $L^7>N^2/264$.

There is a reciprocal character rule between the two kinds of factors.
Put $E=E_+E_-$ and $(3/q)_4=3^{(q-1)/4}\bmod q$. Then
$$
          (E/q)=(3/q)_4\quad(q\mid L),\qquad
          (L/q)=(3/q)_4\quad(q\mid E).
$$
For the first formula compare $k=S L^2 E/N^2$ with
$k/z^2=\delta/8\bmod q$ on the outer branch. For the second use
$R_B\pm(R_C-R_D)/2$, of Gaussian square class $L$ by the
[outer product identity](../free-support/full-labels.md#2-a-product-identity).
Modulo the split prime $q\mid E$ at least one of these is a unit,
equal up to sign to $r$ or $2r$ by §1. Since $-1,2$ are squares
and $4r^2=3$, its character is $(3/q)_4$. In particular if both
outer gcds are squares, three must be a fourth power at every
prime of $E$.

## 4. Bounding each factor separately

For either sign $\epsilon$, use the conjugation of §3 at its factor
$a+\epsilon b$. Take an integer combination $J$ of real and imaginary
parts of $V^e$, with sum of absolute coefficients $H$. If every
exponent used satisfies $|v\cdot e|\le w_0$ on the six center rows,
then $N^{2w_0}J$ is an integer bounded in absolute value by
$H N^{2w_0}$. Conjugating interchanges the two places of each
center prime. Choosing the place where the new $t$ has positive order
therefore preserves the row and leading constants.

If $J$ vanishes through degree $d-1$ in one of the expansions of §3,
then $P^d\mid N^{2w_0}J$ for the corresponding factor $P$. Both
choices of the quadratic coefficient are covered by vanishing over
$\mathbf Q(\sqrt3)$. We use two sums for each line below.

| $P$ | $w_0$ | $d$ | $H$ less than | Center row used |
|---|---:|---:|---:|---:|
| $E_\epsilon$ | 4 | 12 | $2\cdot10^{10}$ | 0 |
| $g_\epsilon$ | 10 | 48 | $10^{39}$ | 2 |

On the listed row the coefficients of $t^{-w_0}$ in $2J$ are
Gaussian dyadic numbers. The gcd of their two norms after clearing
dyadic denominators has no odd divisor. Thus at least one $J$ is
nonzero at a grid, since that row contains a prime. This yields
$$
 E_\epsilon^{12}< 2\cdot10^{10}N^8,\qquad
 g_\epsilon^{48}<10^{39}N^{20}.
$$
The first inequality gives $E_\epsilon<8N^{2/3}$, and the second
gives $g_\epsilon^2<50N^{5/6}$. Applying (1) to each product gives
$g_\epsilon>N^{1/6}/4$ and $E_\epsilon>N^{1/6}/100$. Even the
[previous height bound](../hadamard/cube-height.md) suffices to make
both greater than one.

Run the [exact verifier](fibres.py) of the [finite sums](fibres.json)
from the repository root. It also checks the [edge witness](edge-factors.md).

~~~sh
python3 -B research/cube-extension/fibres.py
~~~

Each corner record gives three exponents, a bit selecting real or
imaginary part in that order, then one integer coefficient for each
sum. For the edge the bit gives the exponent of an extra phase,
as explained in [the edge proof](edge-factors.md#3-forcing-two-separate-odd-cubes-at-every-height).
The verifier constructs the indicated series by coefficient comparison.
It rescales the series variable by a fixed integer and multiplies
the phases by two before taking products, restoring a common
power of two in each column. This speeds up exact arithmetic.
The sums can be found by imposing the vanishing conditions on all
allowed monomials, discarding redundant columns and reducing the
integer kernel. Only direct evaluation enters verification.

## 5. Balance without a height cutoff

Here is a general interpolation argument for these finite expansions.
Use the six [high monomials per layer](../hadamard/cube-balance.md#2-turning-orders-into-height-bounds)
$$
                  t^{-j}(t^2 V_l)^i,\quad l=B,C,D,\quad i=1,2
$$
for $9\le j\le w_0$. Use both real and imaginary parts. There
are $12(w_0-8)$ variables. At a chosen expansion above impose
vanishing through degree $d-1$ with $d=6(w_0-9)$. This takes at
most $2d$ rational equations, leaving at least twelve free variables.

The entries after a common denominator is cleared are of size
$2^{O(w_0)}$. Indeed both recursions in §3 are implicit equations
with invertible linear part over $\mathbf Q(\sqrt3)$. At the second
expansion first use $k=z^2u$ and divide out the indicated powers of
$z$. The series converge on a small complex disk for either choice
of $\sqrt3$ by the implicit function theorem. Powers of unit phases
with exponents $O(w_0)$, and their inverses, are bounded there by
$2^{O(w_0)}$ on a smaller disk. Cauchy's estimate gives the size
bound for all the coefficients needed. To see the denominator bound,
subtract the constant solutions and invert the linear part. These
equations can be taken polynomial by including the square roots as
unknowns. After division by $z^4$ in §3, one can use unknowns
$(1-m)/z^4$ and $(1+w)/z^2$ to make the division polynomial.
In the resulting recursions for the zero-constant series, each
monomial either contains the parameter or is at least quadratic in
the unknowns. If $D$ clears the fixed coefficients, the coefficients
of positive degree $j$ have denominators dividing $D^{2j-1}$ by
induction. Products of $O(w_0)$ series then require at most
$D^{O(w_0)}$ through the prescribed degree, enlarging $D$ for their
constant terms.

As in [the signed interpolation](README.md#6-asymptotic-balance-of-the-signed-products),
counting integer inputs and outputs gives a nonzero integer vector
with $H\le 2^{O(w_0^2)}$. At its highest occupied layer the
two-by-two leading matrices of the center rows are nonsingular.
The real and imaginary columns contribute to separate parts of
the Gaussian leading coefficient. Consequently some row has a
nonzero leading coefficient. Its numerator norm is at most
$2^{O(w_0^2)}$. If $J=0$ this norm would be divisible by the
square of that row product, which is greater than $N^{2/7}/49$
by [row balance](../hadamard/cube-balance.md). Take $w_0$ asymptotic
to a sufficiently small positive constant times $\sqrt{\log N}$.
For large $N$ this proves $J\ne0$.

Thus for each of the four factors
$$
       \log P\le\frac{2w_0}d\log N+O(w_0)
                  =\tfrac13\log N+O(\sqrt{\log N}).
$$
Since $g_\epsilon^2 E_\epsilon>N/2$, each corresponding lower
bound follows from the other upper bound. Enlarging the constant
covers bounded $N$.

## 6. The common divisor of the two offsets

Put $G=\gcd(N^4D_A,N^4D_B)$. Let $P,Q$ be the products of the
prime powers of $N$ on the rows with $v_B=2,-2$ respectively,
so $N=G_B P Q$. For $j=C,D$ take $H_j=\rho_j Z_j^{s_j}$ with
$\rho_j$ a Gaussian unit satisfying $\rho_j^2=s_j$. Write
$$
 H=H_CH_D=(X+\mathrm i Y)/n,\qquad
 J=H_C/H_D=(U+\mathrm i V)/n'
$$
in lowest terms with positive denominators. Since $HJ=V_C$ and
$H/J=V_D$, we have
$$
\begin{aligned}
 n&=P^3Q,& n'&=G_B^4 P Q^3,& nn'&=N^4,\\
 N^4 D_A&=YU,& N^4 D_B&=XV,&
 Z_A W_B^{s_B}&=s_Cs_D\,\bar H^2 .
\end{aligned}
$$
Indeed the exponents in the denominators of $H,J$ at $p^g\parallel N$
are $g|v_C+v_D|,g|v_C-v_D|$. We claim
$$
 \boxed{\quad
      2^{[s_C=s_D]} G\,L\,G_B^2=|XY|,\qquad
      \gcd(Y,K)=L,\qquad \gcd(U,K)=K/L .
 \quad}                                                        \tag{2a}
$$

At a prime of $K$ outside $L$, §1 gives $r_C-r_D\ne0\bmod q$.
As $N^4(r_C-r_D)=-2YV$, both $Y,V$ are units. Thus
$v_q(U)=v_q(K)$ and $q\nmid G$. At $q\mid L$, the formulas in
§3 give exact order $h=v_q(L)$ for both $r_C-r_D$ and $r_C+r_D$.
Also $X,V$ are units since $D_B=\pm1\bmod q$. Now
$N^4(r_C+r_D)=2XU$ gives $v_q(U)=v_q(Y)=h$.

For an odd prime away from $NK$ dividing $X$ to order $j$,
$D_B$ vanishes modulo $q^j$ and $H^2$ is real modulo $q^j$.
The phase equation above forces $\Im Z_A$, hence $D_A$, to
vanish there too. Thus $U$ is divisible by $q^j$, $V$ is a unit
and $v_q(G)=j$. If instead $q^j\parallel Y$, then $D_A$ vanishes
modulo $q^j$, hence so does $\Im Z_A$ since $\Re Z_A$ is a unit.
The same phase equation forces $D_B$ to vanish modulo $q^j$.
Now $V$ is divisible by $q^j$ and $U$ is a unit. These exhaust
the remaining odd primes of $G$, since $\gcd(U,V)=1$.

No center prime divides $G$, since $A$ is full. At primes of $n$
both $X,Y$ are units. At $p^g\parallel G_B$ both $U,V$ are units
and $N^4D_B$ has order $2g$ by deficiency. Thus $X$ has order
$2g$ there and $Y$ is a unit.

At two take the imaginary part of
$Z_A W_B^{s_B} W_C^{s_C} W_D^{s_D}=1$ modulo $2^{j+1}$, where
$j=\min(v_2(D_A)-1,v_2(D_B))$. The real parts are one modulo four
and $D_A=2\Re Z_A\Im Z_A$, giving
$$
       D_A/2+(s_B+s_C-s_D)D_B=0\bmod 2^{j+1}.
$$
The odd coefficient forces $v_2(D_A)=v_2(D_B)+1$. For equal signs
$X,U$ are odd and $Y,V$ even by the choice of $\rho_j$. Hence
$v_2(Y)=v_2(G)+1$. For opposite signs $Y,V$ are odd, so
$v_2(X)=v_2(G)$. This proves (2a).

It follows that
$$
       \tfrac76\log N-O(\sqrt{\log N})\ \le\ \log G\
                \le\ \tfrac43\log N+O(\sqrt{\log N}).
$$
In fact §5 gives $\log L=\tfrac23\log N+O(\sqrt{\log N})$,
and row balance gives $\log(n/G_B)=\log N+O(\sqrt{\log N})$.
It remains to bound $|\Im H^2|=2|XY|/n^2$ from below.

Write $x_1=X/n$, $y_1=Y/n$. Then $|D_A|\le |y_1|$ and
$|D_B|\le |x_1|$. Since $|\Re Z_A|>1/\sqrt2$,
$$
     |m|\le |D_A|\le |y_1|,\qquad
     |m|\le |\Im H^2|+|D_B|\le3|x_1|.
$$
Thus $|m|\ll|\Im H^2|$ because $\max(|x_1|,|y_1|)\ge1/\sqrt2$.
As $\Im H^2\to0$, the phase equation also gives $D_B\to0$,
so $t$ and all three $V_j$ approach real signs.

At each of these finitely many points the coordinate $m$ is a
local parameter. Indeed put $k=\lambda_0\sqrt{1-m^2}$ and take
real parts of $V_j$ to be $\lambda_j$ times the square roots
starting at one, with imaginary parts $w,2km+w,2km-w$.
Here $\lambda_B\lambda_C\lambda_D=\lambda_0=\pm1$.
The derivative in $w$ of $\Im(V_BV_CV_D)+m$ at zero is
$\lambda_0(\lambda_B+\lambda_C-\lambda_D)\ne0$.
The series have rational coefficients. Use the interpolation
in §5 with $d=12(w_0-9)$ rational equations at this one point.
For the resulting nonzero sum $J_0$, the analytic expansion on
a fixed small disk and the maximum principle give
$$
             N^{-2w_0}\le |J_0|\le 2^{O(w_0^2)}|m|^d .
$$
Indeed the phases and their inverses are bounded on the disk
and the exponent sizes are $O(w_0)$. Taking $w_0$ as in §5
gives $\log|\Im H^2|\ge-(\log N)/6-O(\sqrt{\log N})$ near
these points, and away from them the bound is immediate by
compactness. Substitution into (2a) proves the claim.
