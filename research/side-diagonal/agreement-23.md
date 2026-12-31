# Agreement of the other side and the diagonal at bounded diagonal exponent

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [side and diagonal hypotheses](README.md#1-the-three-patterns)
for a primitive grid of nine distinct positive squares. Thus
$x=p^kq^\ell$ is one of the two largest coefficient corners,
$z_1,z_2$ are the neighbors, $z_3$ is the opposite corner and
their gcds with $x$ are $A=p^g,1,B=q^h$ respectively, with
$0<g<k$, $0<h<\ell$. Put $n=k/g$, $m=\ell/h$, $\nu=2m-1$.

**Theorem.** Suppose lines 2 and 3 agree. Then
$$
          1<m\le1024\quad\Longrightarrow\quad
                    \boxed{\log\log x<2315}.
$$
The logarithms in the conclusion are natural. There is no upper
bound assumed on $n$ and no integrality assumption on $m,n$.
The bound does not decide existence below it.

The [diagonal series](../diagonal-series/) give four columns with
a bounded loss at the side prime. This allows a first auxiliary
polynomial at the diagonal prime alone. We treat separately a
small $A$ by a comparison of square roots at zero and infinity.
For large $A$ the [monomial section argument](toric.md) applies
after changing the hexagon.

## 1. Two valuations

Use base-two logarithms throughout the proof unless otherwise
specified. Write $a_0=\log_2 A$, $b_0=\log_2 B$. By the
[sign argument](README.md#3-agreement-of-2-and-3),
$$
                 A^4<(100/41)B,\qquad k-g\ge4 .
$$
Use the elements $w_i=(\pm z_i+\sqrt2 y_i)/x$ of norm $-1$
with orders
$$
      (-k+g,-k,-k)\quad\text{over }p,\qquad
      (\ell,-\ell,-\ell+h)\quad\text{over }q .
$$
These are the conjugates of the order rows of the sign argument.
Take $(i,j,b)=(2,1,3)$ in the
[diagonal identities](../diagonal-series/#2-two-further-midpoints-with-no-denominator-at-q).
In place of their $A,B$ write $J,K_0$ to avoid ambiguity. Put
$$
 \begin{aligned}
    X&=w_3/w_2,\qquad W=w_1/w_3,\qquad V=XW,\qquad S=w_2w_1,\\
    J&=1-X^2+V^2,\qquad K_0=1-W^2+V^2,\\
    3V+L&=SJ,\qquad 3V-L=K_0/S,\qquad L^2=9V^2-JK_0 .
 \end{aligned}
$$
At the chosen place over $q$ the orders of $X,W$ are $h,\nu h$.
At the chosen place over $p$ they are $0,g$, and $S$ has order
$-2k+g$. Hence $K_0$ is a unit there, $3V-L$ has order
$2k-g>g$ and $3V+L$ has order $g$ since $p\nmid6$. In particular
$$
                   \operatorname{ord}_p J=2k .                  \tag{1}
$$
The conjugate orders of $J$ at $p,q$ are $-2g,-4\ell$
respectively. At the chosen place over $q$ it is a unit.
At both real embeddings $|J|<128$ by the bounds on $X,V$ in
the diagonal proof. Taking its norm gives
$$
       \log_2 x < a_0+3m b_0+7 .                                \tag{2}
$$
Thus it suffices to contradict $b_0\ge10^{1000}$, which we now
assume. Indeed otherwise $\log_2 x<4000\cdot10^{1000}$.

At the chosen place over $p$ all eight diagonal columns
$1,L,Y_i,Y_i',Y_j,Y_j',Z,LZ$ are integral. In fact the two
additional midpoint quantities $e_i,e_j$ have orders at least
$-k$. Using (1) in their definitions gives lower bounds
$0,g,g,0$ for the four $Y$ columns, respectively. All columns
are integral away from $p,q$. At the chosen place over $q$
they have exactly the local series and branch choices of
the diagonal proof, with prime and exponent labels exchanged.
In particular $L$ reduces to a square root of $-1$ and the
unprimed $Y$ columns may both be chosen to reduce to one.

For $1<\nu\le3$ use the first row of the
[diagonal certificates](../diagonal-series/#4-the-finite-certificates).
The nonvanishing test modulo five there uses only the grid
identities and possible reductions, all valid here. Some rational
form $F\ne0$ has order at least $4h$ over $q$ and
$|F|<1887^4$. Its terms including reflections all have
$W$-exponent at least $-6$, as checked by
[the supplementary script](agreement_23.py).
Thus $A^6 F$ is a nonzero integer divisible by $B^4$.
This contradicts $B^4<1887^4 A^6$ together with the bound
on $A$ and the assumed $b_0$.

## 2. A quartic that stays irreducible on the required curves

Use just $1,L,Y,Y'$ with $Y=Y_i$, $Y'=Y_i'$. We have
$$
 \begin{aligned}
  Y^2&=K_0^2(1+X^2)+(V^2+W^2)(3V-L)^2-4VK_0(3V-L),\\
  Y'&=(3V+L)Y/K_0 .
 \end{aligned}                                                    \tag{3}
$$
These columns are independent over $\mathbf Q(X,W)$ and remain
independent over $K(T)$, $K=\mathbf Q(\sqrt2)$, after
$$
       X=\alpha T^d,\qquad W=\beta T^r,\qquad
       \alpha,\beta\in K^\times,\qquad r>2d>0                     \tag{4}
$$
with integral exponents. Indeed $L^2$ has constant term $-1$
at $T=0$, so is nonsquare. Write $s=X^2$, $t=W^2$. Multiplying
the first expression in (3) by its version with $L$ negated
gives $K_0^2 D(s,t)$, where
$$
 \begin{aligned}
 D(s,t)&=s^4t^4 D(1/s,1/t),\\
 [t^0]D&=(1+s)^2,\quad [t^1]D=4(s^3-9s^2-3s-1),\\
 [t^2]D&=4s^4+18s^3+108s^2+18s+4 .
 \end{aligned}
$$
The remaining two coefficients follow by reversal. A related
comparison occurs in the [diagonal boundary argument](../diagonal-boundary/). A rational
square root of $D$ after (4) would be a polynomial. At zero its
expansion, up to sign, starts
$$
       1+s+t(-2-4s-14s^2+O(s^3))+O(t^2).
$$
At infinity use the same expression with $s,t$ inverted and
multiply by $s^2t^2$, again up to sign. In degree $4d+2r$
the two coefficients would be $-14\alpha^4\beta^2$ and
$-2\alpha^4\beta^2$ up to sign. Indeed $4d<4d+2r<4r$,
so neither error in the expansion in $t$ can contribute.
This is impossible. Hence $Y^2$ is not a square in the
quadratic extension generated by $L$, by taking its norm.
This proves independence after (4). It also proves generic
independence, since a polynomial relation linear in the four
columns with nonzero polynomial coefficients would specialize
with a nonzero coefficient at $d=1$ and sufficiently large $r$.

## 3. The first auxiliary polynomial

Assume $3<\nu\le2047$. Use
$$
      a=\lceil64\nu\rceil,\qquad b=64,\qquad
      F=F_0+F_1 L+F_2 Y+F_3 Y',
$$
where each $F_j$ has integral coefficients on the Laurent box
$X^i W^l$, $|i|\le a$, $|l|\le b$. Require formal weight at
least 20 in the variables $X,W$ with weights $1,\nu$ at the
chosen place of $q$ and also for the conjugate of $F$ at that
place. The series are those of §1. For the conjugate expression
use inversion of $X,W$ and
$$
           \bar L=-V^{-2}L,\qquad
           \bar Y=V^{-3}Y',\qquad \bar Y'=V^{-3}Y .
$$
Kill every lower monomial separately, in each of the two rational
coordinates of $\mathbf Q(\mathrm i)$, accounting for both choices
of square root of $-1$. The shifts start no lower than
$(-a-3,-b-3)$. Cover each tested point by the unit square above
and to its right after shifting the indices to nonnegative ones.
The triangle containing them gives a total condition count at most
$$
    4\frac{(a+24+\nu(b+4))^2}{2\nu}
       < 2\cdot141^2\nu < 16ab < 4(2a+1)(2b+1) .
$$
Thus a nonzero coefficient vector exists.

Here are explicit size bounds for this step. After shifting indices
the required series have total degree below $300000$. On the closed
complex bidisk of radius $1/64$, $|J-1|,|K_0-1|<1/1000$.
Hence $|L^2+1|<1/100$ and $|L|<2$. By (3),
$|Y^2-1|<1/10$ and $|Y'|<8$. These bounds give analytic branches
throughout this bidisk, so Cauchy's estimate bounds the coefficients
of degree $l$ by $8\cdot64^l$. Denominators divide $16^l$.
Indeed multiplying both variables by four makes $L$ an integral
series over the Gaussian integers by the binomial series, since
$L^2+1$ has no constant term. With that replacement the nonconstant
terms of $Y^2$ are divisible by four by (3), giving the same
integrality for $Y$ and then for $Y'$. This even gives $4^l$.
These series converge at the chosen odd prime and agree with
the specified roots by their reductions.

There are fewer than $2\cdot10^8$ rows and columns each. Clearing
by $16^{300000}$ gives integer entries below $2^{10^8}$ in
absolute value. Take maximal independent rows and pivot columns
and one additional column. The signed minors give a nonzero
solution of coefficient size below $2^{10^{20}}$.

Remove the common Laurent factor of the four $F_j$ over
$\mathbf Q$, normalized by any monomial of its support as
in [the weighted proof](weighted.md#3-common-factors-and-specialization).
In detail take a primitive integral gcd $D_0$. For any exponent
pair $(i,l)$ in its support use $D_0 X^{-i}W^{-l}$ as divisor. This leaves integral quotients
and keeps their supports in the same box, since the extrema
of each exponent add in products and the divisor contains the
constant monomial. The divisor has formal weight at most zero
also after inversion. Formal weights add under multiplication,
since the two lowest-weight parts have nonzero product, so
neither required order can decrease.
All quotient coefficients are below $2^{10^{30}}$ in absolute
value. Indeed after shifting minima to zero, substitute
$X=T$, $W=T^{2a+1}$, preserving coefficients in the box.
The univariate products have degree below $4\cdot10^7$.
Their roots are bounded by $1+2^{10^{20}}$ and the leading
coefficient of each integer factor divides that of the product.
The coefficient bound follows by expanding the factors.

Continue to call the resulting expression $F$. Both real absolute
values at the grid are below $2^{10^{31}}$ by the bounds on the
ratios and columns from the diagonal proof. At both places of
$p$ the orders are at least $-(b+3)g$ by §1 and the conjugation
formulas. Elsewhere away from $q$ the expression is integral.
Hence if nonzero its absolute norm gives
$$
                  20b_0\le67a_0+10^{31},
$$
contradicting $4a_0<b_0+2$ and $b_0\ge10^{1000}$. Thus $F=0$
at the grid.

After multiplying by $K_0$, take the product over the two
signs of $Y$ and then both signs of $L$, using (3). Clear
Laurent exponents by a monomial. This gives
$$
                0\ne R(X,W)\in\mathbf Z[X,W]
$$
vanishing at the grid. It is nonzero by §2 and is still nonzero
as a polynomial in $T$ under every substitution (4) with
$\gcd(d,r)=1$. Indeed the kernel of (4) over $K$ on the Laurent
ring is generated by $W^d-\beta^d X^r/\alpha^r$, by reducing
powers of $W$ modulo $d$. It cannot divide all four coefficients
after the gcd removal, since adjoining its distinct conjugate
if necessary would give a common rational divisor. Use §2 again.
The degrees of $R$ in either variable are below $10^7$ and its
coefficient absolute values below $2^{10^{33}}$. These bounds
follow by multiplying four factors from the box and using
(3) and the quadratic for $L$ to reduce products. More explicitly
the two successive products are the norm over $L$ of
$$
        K_0^2(F_0+L F_1)^2-
          (K_0F_2+(3V+L)F_3)^2Y^2 .
$$
The degree widths increase beyond $8a,8b$ by less than 200.
Even bounding each coefficient by the sum of absolute coefficients
of the product, using fewer than $2\cdot10^8$ terms per $F_j$,
gives the claimed size.

## 4. Two least terms and the small side case

At the chosen place over $q$ two distinct terms of $R$ have
the same least order. The order difference of their nonzero
integer coefficients, times $\log_2 q$, has absolute value
at most $10^{33}$. Since $b_0\ge10^{1000}$ and $\nu>3$, the
exponent differences have opposite signs. Reducing the ratio
to lowest terms gives integers
$$
       2d<r<10^7,\quad d>0,\quad\gcd(r,d)=1,\qquad
       |d\nu-r|b_0\le10^{33}.                                    \tag{5}
$$
In particular $r/d>2$ even if $\nu$ is arbitrarily close to 3.

Suppose first $a_0<10^{500}$. Put $e=W^d/X^r$ and choose
$du+rv=1$ with $|u|,|v|<10^7$. Set $\xi=X^u W^v$, so
$$
                      X=e^{-v}\xi^d,\qquad W=e^u\xi^r .
$$
The integer $D_e=p^{dg}q^{|d\nu-r|h}$ has logarithm less
than $10^{508}$ by (5), and clears $e$ and $1/e$ since the
conjugate orders reverse. At both real embeddings $|e|,|1/e|$
are below $2^{10^8}$ by the bounds on $X,W$.
Consequently
$$
                     D_e^{10^{15}} R(e^{-v}T^d,e^u T^r)
$$
is a nonzero polynomial by §3. It has algebraic integer
coefficients of absolute value below $2^{10^{525}}$ at both
embeddings. Indeed the powers of $e$ have absolute exponent
below $2\cdot10^{14}$, and there are at most $10^{14}$ terms.
It vanishes at $\xi$. But
$|d(u+v\nu)-1|=|v(d\nu-r)|<1/2$, so the order of $\xi$ at
the chosen place times $\log_2 q$ is at least $b_0/(2d)$.
After removing a power of $T$, the nonzero constant
coefficient must have at least this order. Its absolute norm
would then have logarithm at least $b_0/(2d)>10^{990}$,
contradicting the two real bounds.

## 5. The remaining hexagon

Now $a_0\ge10^{500}$. Form the nonzero polynomial
$R(X,W)R(-X,W)$ in $X^2,W$. Substitute
$$
                        X^2=(1-J)/(1-W^2)
$$
and clear the denominator. The result is a nonzero polynomial
in $W,J$, vanishing at the grid since $W$ has positive order
at $p$. Its degrees are below $10^9$ and the coefficient sizes
below $2^{10^{35}}$ by the binomial theorem.
At $p$ use orders $g,2k$ from (1). As before there are two
least terms, and hence a positive rational approximation to
$2n$ with numerator and denominator below $10^9$ and absolute
error at most $10^{35}/a_0$. Here $n-1\ge7/2$ follows from
$p^{7g-2(k-g)}<7$ in the sign argument, so the approximation
is strictly above two.

Write the corresponding approximations to $n,m$ as
$$
 n_0=\frac{U}{U-u},\qquad m_0=\frac{v}{v-w}=\frac{r+d}{2d}.
$$
Here $u,v$ are new labels unrelated to the Bézout coefficients.
We can take $0<u<U<10^{10}$, $0<w<v<10^{10}$, with the
pairs $U,u$ and $v,w$ coprime. Thus
$$
       |n-n_0|a_0<10^{36},\qquad |m-m_0|b_0<10^{36}.              \tag{6}
$$
Use the conjugates of the places in §1. For
$T_1=w_1^2,T_2=w_2^2,T_3=-w_3^2$ take
$$
             a_1=(u,-v),\qquad a_2=(U,v),\qquad a_3=(U,w).
$$
They approximate the orders in precisely the sense of (9) in
[the monomial construction](toric.md#5-a-small-monomial-in-three-units),
with error below $2\cdot10^{36}$. As there, let
$\Lambda=\sum\mathbf Z a_i$, take a primitive relation
$\sum\lambda_i a_i=0$ and choose $\sum\lambda_i b_i=1$.
All minors are nonzero and the same bounds
$|\lambda_i|<10^{21}$, $|b_i|<10^{43}$ hold. Use
$c=\prod T_i^{\lambda_i}$, $d_i=c^{b_i}$ and
$\chi(a_i)=T_i/d_i$. Then
$$
           P=\sum_i(d_i X^{a_i}+d_i^{-1}X^{-a_i})-6
$$
vanishes on the character $\chi$. Here $X^z$ denotes a
monomial in the lattice. The order errors for $c$ times the
logarithms of the respective primes are below $10^{59}$.
The bounds (10)–(11) there remain valid, with the same
$10^{105}$ coefficient exponent after clearing denominators
and $10^{150}(1+\|z\|_\infty)$ error. Indeed each $d_i$ has
order error below $10^{102}$ on that scale. The real bounds
and the representation by the three lattice generators are
unchanged.

There is no rectangular factor of positive area with sides
parallel to the axes. To see this, adapt
[the section lemma](sections.md). With $s_0=u/U$, $t_0=w/v$,
the absolute values in the primitive relation are proportional
to
$$
                      1-t_0,\quad 1+s_0t_0,\quad 1+s_0.
$$
They obey the strict triangle inequalities since
$(1-s_0)(1-t_0)>0$. Thus the node argument of §1 there gives
at most three singularities in the torus of $\Lambda$, all
ordinary nodes. The six vertices are $\pm a_i$, with horizontal
edge length $U+u$ and vertical edge length $v-w$.
The lattice projects onto both axes, so the primitive steps
along either axis have length $I=[\mathbf Z^2:\Lambda]$.
In particular $I\le v-w$. A rectangular factor would have
dimensions $Ii,Ij$ with $i,j\ge1$ and $Ij\le v-w<v$.
The four axis edges have binomial initial forms, so the
boundary and intersection calculation of §2 of the section
lemma applies unchanged. It gives
$$
                     2I(iv+jU-Iij)\le3I .
$$
But $i(v-Ij)+jU\ge U\ge2$, a contradiction.

We can now apply [the polygon argument](polygon.md) with one
change of scale. Its lower bound (2) and the analogue for $q$
are both greater than $10^{490}$ here, since
$a_0,b_0\ge10^{500}$ and $U,v<10^{10}$. This is the only
use of comparability of the logarithmic sizes in that argument.
In detail the least and greatest coordinate faces of a factor
through $\chi$ must each have two or more points, since the
per-term errors there are below $10^{162}$ and the coefficient
cost is at most $2\cdot10^{130}$. An additional edge exists by
the rectangle exclusion. The lattice count and coefficient
bounds in §§2–3 there therefore give a second polynomial with
positive order in all four directions. In §4 replace the two
lower bounds $L_0/10^{15}$ by $10^{489}$, since the errors
are below $10^{202}$. This exceeds both the real norm cost
$2\cdot10^{242}$ in evaluation and $2\cdot10^{300}$ in the
final resultant. This contradiction proves the theorem.

## 6. Reproduction

Run from the repository root with standard Python and assertions
enabled.

~~~sh
python3 -B research/diagonal-series/verify.py
python3 -B research/side-diagonal/agreement_23.py
~~~

Of the diagonal verifier only the first interval's order, real
bound and nonvanishing are used. Its residual norm search is not
used. The second program checks both pole bounds, the norm
identity of §2 on an interpolation grid, the conflicting
coefficients and the elementary dimension margins in §3.
The auxiliary polynomial in §3 is an existence argument and
need not be constructed.
