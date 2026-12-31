# An intermediate edge on the missing Hadamard direction

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the [signed offsets](common-parts.md#1-statement) of a primitive
grid of nine distinct positive squares with center $e^2$. Suppose
$p^k\parallel e$ has one intermediate index in the edge slot $d$.
All other rows are full, in three distinct directions of common
parity $\epsilon$. Orienting positively at $a$, suppose the missing
direction and the exceptional row have the forms
$$
     (1,-\epsilon,\eta,-\eta),\qquad (k,-\epsilon k,\eta k,-\eta m),
     \qquad \eta=\pm1,\quad 0<|m|<k .
$$
Thus the missing direction has opposite edge signs and coincides
with one completion of the exceptional row. The integer $m$ is
signed. Let $N$ be the full block of direction
$(1,-\epsilon,-\eta,\eta)$. Assume that $N$ is a prime power.
The remaining two blocks may have arbitrarily many prime factors.

**Theorem.** The product $L_b$ of the outer root gcds at
$1\pm a$ is nonsquare for
$$
                 -k<m\le 9k/11,\qquad m\ne0.
$$
This covers every negative index. The endpoint $9k/11$ on
the positive side is included.
The [second calculation](steep-edge.md) handles $9k/11<m<k$,
completing the exclusion under these hypotheses.

For four distinct center primes in this configuration the hypothesis
on $N$ is automatic. Interchanging $a,b$ and negating $d$ switches
the edge sign comparison and exchanges the axes. Thus when the
missing direction has equal edge signs the conclusion applies to
the product at $1\pm b$. The [balanced case](https://github.com/keeperxy/magic-squares-of-squares/blob/e1fb4a7f8d1d87ed87a3a1b202d48def02aff13b/research/hadamard/edge-three.md) has
$m=0$ in this notation.

## 1. Two local parameters

Suppose $L_b$ square. Let $\lambda=\pi/\bar\pi$ for a Gaussian
prime of norm $p$ oriented as above. Write $\rho=\gamma/\bar\gamma$
for the similarly oriented ratio at $N$. Choose odd real parts.
As in [the balanced case](https://github.com/keeperxy/magic-squares-of-squares/blob/e1fb4a7f8d1d87ed87a3a1b202d48def02aff13b/research/hadamard/edge-three.md#1-the-phases-and-a-common-normalization),
the dot products give
$$
 u=Z_a Z_b^{-\epsilon}(Z_c/Z_d)^\eta=\lambda^{3k+m},\qquad
 x=Z_a Z_b^{-\epsilon}(Z_d/Z_c)^\eta=\lambda^{k-m}\rho^4 .
$$
Take $R_j=\Re Z_j^2$ and $T=h_0/Z_a$ where
$h_0^2=R_a-\eta(R_c-R_d)/2$. The
[axial product identity](../free-support/full-labels.md#2-a-product-identity)
gives this nonzero rational $h_0$ without a fullness assumption.
At the unique pole of $\rho$ the other two vertices are units, so
$T^2$ reduces to one by the
[axial identity](axial-poles.md#2-a-pole-of-order-three).
Choose the sign so $T$ reduces to one. For $\eta=-1$ the identities
are used after negating $b$ and swapping $c,d$.

Introduce two independent parameters at the place of $\pi$ by
$$
 X=\mu x,\qquad t=\pm\lambda^{k+m}/\rho^2,\qquad
 U=Xt^2=\mu u,\qquad \mu\in\{1,-1,\mathrm i,-\mathrm i\}.
$$
Their orders are $k-m,k+m$. Put $h=t^2=u/x$. As $U^4=u^4$,
$X^4=x^4$ and $UX^3=ux^3$, the
[four integral functions](axial-full.md#1-four-integral-functions)
in the form
$$
 Y=y/x^2,\qquad S=Z/(ux^3)=\frac{1+1/(UX^3)}{T},\qquad
 V=W/x^2=S\tau,\qquad
 \tau=\frac{Y-(1-h)^2}{1+1/(UX^3)}
$$
satisfy
$$
\begin{aligned}
 Y^2&=1+4U^4+6h^2+h^4+4/X^4,\\
 S^2&=1+h+\frac{(h-1)Y+h^3-h^2+5h-1}{2U^2 X^2}.
\end{aligned}                                                    \tag{1}
$$
The support of $N$ gives $u\ne\pm x$ and $ux^3\ne-1$.
By the [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity),
$y/(ux)$ is real, since its square is a rational square. Thus
$$
      \bar Y=Y/t^4,\qquad
      \bar\tau=\tau/(X^4t^6)=\tau t^2/U^4 .
$$
Use the basis, indexed from zero,
$$
 \mathcal B=\left(1,Y,S,V,S\bar S,V\bar S/(X^2t^3),V\bar V\right).
$$
The last three entries are real. By the integral function formulas
all entries are integral away from $2pN$ and have absolute values
bounded by $1,4,4,7,16,28,49$ respectively.

## 2. Simultaneous expansion at the intermediate prime

At the zero of $\lambda$ put
$$
 y_0=X^2Y,\qquad s=X^3t^2 S,\qquad s'=t\bar S,\qquad
 q=\tau/(X^2t^2).
$$
Then (1) and conjugation give
$$
\begin{aligned}
 y_0^2 &=4+X^4(1+6h^2+h^4+4X^4h^4),\\
 s^2 &=X^6h^2(1+h)+((h-1)y_0+X^2(h^3-h^2+5h-1))/2,\\
 (s')^2&=1+h+(X^2y_0(1-h)+X^4(1-h+5h^2-h^3))/2,\\
 q&=(y_0-X^2(1-h)^2)/(1+X^4h).
\end{aligned}
$$
Multiplying $\mu$ by $\mathrm i$ negates $y_0$. Choose $y_0\equiv-2$,
so both remaining squares reduce to one. Negate $\mu$ if necessary
to have $s\equiv1$, then choose the sign of $t$ so $s'\equiv1$.
These three operations preserve $U/X$, (1), and the previous
choices whenever used in that order. We have
$$
                  XV=sq,\qquad X^2t^5\bar V=s'q.
$$
This gives power series for each basis entry and its conjugate
after multiplying by the indicated monomial.

| Entry | $1$ | $Y$ | $S$ | $V$ | $S\bar S$ | $V\bar S/(X^2t^3)$ | $V\bar V$ |
|---|---|---|---|---|---|---|---|
| Multiplier | $1$ | $X^2$ | $X^3t^2$ | $X$ | $X^3t^3$ | $X^3t^4$ | $X^3t^5$ |
| For the conjugate | $1$ | $X^2t^4$ | $t$ | $X^2t^5$ | $X^3t^3$ | $X^3t^4$ | $X^3t^5$ |

## 3. The certificate checks

For each polynomial in [the coefficient file](edge_intermediate.json)
include the term $X^i\sum_{n=0}^d c_n t^{j+n}\mathcal B_l$
for the row $[i,j,l,[c_0,\dots,c_d]]$. Denote the sum by $H$ and
put $F=(H+\bar H)/2\in\mathbf Q$.

At two the original phases are one modulo four and $T$ is a
unit. Thus $4\mid Y^2$ by (1), so $2\mid Y$. The numerators
$1+1/(UX^3)$ and $Y-(1-h)^2$ over $T$ give $2\mid S,V$.
Since $X\equiv\mu$ and $t\equiv1\bmod2$, the two checks for
$l=0$ in [the verifier](edge_intermediate.py) give $H\equiv1\bmod2$
in the Gaussian integers at two. Indeed the full sum and the
sum at even $i$ are both odd. Thus $F$ is an odd rational at
two and in particular nonzero.

At the pole of $\rho$ take $z=t$. The value $U$ is a unit.
Keep $Y$ with its monic equation (1) after setting $X=U/z^2$,
and expand $S$ with constant term one, as required by the sign
of $T$. Since $\bar Y$ has pole order at most four, the conjugate
of (1) bounds the pole order of $\bar S$ by five. Write
$2F=A+D\bar S$ by the formulas for $\tau,\bar\tau$ and the
reality of the last three entries. The verifier checks that $A$
has order at least zero and $D$ at least five by exact expansion,
reducing powers of $Y$ by (1). Thus $F$ is integral here and,
by rationality, also at the conjugate place.

At the zero of $\lambda$ a check $(b,a,g)$ asserts that each
nonzero Laurent term $X^i t^j$ of $2F$ from §2 satisfies
$bi+aj\ge g$. Substitute $X=z^b Q$, $t=z^a$ with $Q$
an indeterminate, so no two monomials become equal. The verifier
checks vanishing below degree $g$ by truncating the power series
after the last needed degree. All series in both checks have only
powers of two in their denominators. They converge at the
indicated odd primes and specialize to the required square roots
by the choices of residues. Keeping $Y$ by a monic equation at
the pole of $\rho$ requires no restriction on its residue.

The checks interpolate. If $(k-m,k+m)=\sum_i r_i(b_i,a_i)$
with $r_i\ge0$, then every term has order at least
$\sum_i r_i g_i$. Thus an integer lower bound $g\ge0$ obtained
in this way makes $F$ a nonzero integer divisible by $p^g$.
We compare $p^g\le |F|\le |H|$ with the absolute coefficient
sum weighted by the basis bounds in §1.

## 4. Two bounds on the base prime

At a single deficient edge with every other row full one has
$$
          p\ge73,\qquad k-|m|\ \text{odd}\ \Longrightarrow\ p\ge2857.
$$
This uses neither the sign pattern of the full rows nor an axial
square. The ordinary offsets $a,b,c$ have ratios $1,1,2$ modulo
$p$ after clearing denominators and dividing by the first one.
They are all nonzero squares, so $p\equiv1\bmod8$. Since the slots
$a,c$ are full at every prime, the
[fourth-power comparison](../global-gaussian/hard-edges.md#1-a-congruence-when-the-same-slot-is-omitted)
gives $2^{(p-1)/4}\equiv1\bmod p$. Indeed the ratio of their
oriented phases at $p$ is a square unit by the even differences
of the exponents, and the leading terms give $2$ up to a sign
after squaring. The verifier checks the first bound.

Suppose $k-|m|$ odd. Then $p\equiv1\bmod3$ by the
[central gcd congruence](common-parts.md#1-statement) since the
central gcds at $c,d$ are $1,p^{k-|m|}$. We claim that $p$ is
a square modulo every $q=7,17,31,47$. All four primes are outside
the center. Indeed three are inert. A full row at seventeen would
make $b/a,1+b/a$ nonzero fourth powers as above and $1-b/a$ a
nonzero square, which direct enumeration excludes.

In the norm-one group modulo $q$, all $W_j=Z_j^2$ are squares.
They are fourth powers precisely when $e/g_j$ is a square modulo
$q$, where $g_j$ is the central gcd at $j$. For example, take
a Gaussian parameter $\alpha$ with norm $e/g_j$ and
$Z_j=\alpha/\bar\alpha$. For inert $q$, raising $Z_j$ to
$(q+1)/2$ gives the quadratic character of its parameter norm.
For split $q$ the same assertion with $(q-1)/2$ follows by
taking the quotient of the two coordinates. This proves the
criterion since the cyclic group has order divisible by four.

Thus $W_a,W_b,W_c$ all lie in the same class of squares modulo
fourth powers. If $p$ is a nonsquare then $W_d$ lies in the other
class. The verifier lists the imaginary coordinates in each
class. Neither assignment allows $a,b,a+b$ in the first list
and $a-b$ in the other. Checking the primes $p<2857$ with
these tests proves the second bound.

## 5. The intervals

Put $B=k-m$ and $A=k+m$. These are positive integers of the same
parity and the required interval is $A\le10B$, with $A\ne B$.
Each polynomial passes the following checks from §3, in the
order of the coefficient file. Its weighted sum $C$ is strictly
below $73^{13}$. For polynomials B and E the bound is $73^{12}$.
For $N_5$ it is also below $2857^6$.

| Polynomial | Checks $(b,a,g)$ |
|---|---|
| A | $(3,1,5)$ |
| B | $(3,1,0),(2,1,6),(5,3,9)$ |
| C | $(5,3,5),(3,2,5),(4,3,3)$ |
| D | $(4,3,2),(1,1,3)$ |
| E | $(1,1,0),(2,3,6)$ |
| F | $(2,3,5),(1,2,6),(3,7,8)$ |
| G | $(1,3,5),(3,7,5)$ |
| $N_4$ | $(3,1,1),(4,1,5),(9,2,5)$ |
| $N_5$ | $(9,2,7),(5,1,6)$ |
| $P_4$ | $(1,3,3),(1,4,6),(2,9,5)$ |
| $P_5$ | $(2,9,6),(1,5,4)$ |
| $P_j$, $j=6,\ldots,10$ | $(1,j-1,2),(1,j,4)$ |

For $B\ge5A$ the extra check of §6 gives order at least $6A$
with $N_5$. Then $p^{6A}>C$ by §4, using the stronger prime
bound if $A=1$.

For $B<5A$, first take $k\ge33$. Every check with $g>0$ has
$5g\ge b+a$. Interpolating adjacent positive checks therefore
gives order at least $(B+A)/5=2k/5\ge13$. Their intervals
cover the required range except for two gaps. On $2<B/A<3$
polynomial B gives order at least $6(3A-B)$. On $1<A/B<3/2$
polynomial E gives order at least $6(A-B)$. Both lower bounds
are at least twelve by parity, giving $p^g>C$ in all cases.

For $k<33$ the verifier takes every remaining pair $(B,A)$.
It checks each applicable ray and interpolates each applicable
pair of adjacent checks. It rounds the resulting order down,
using $p\ge73$ for even $B$ and $p\ge2857$ for odd $B$.
For all but ten pairs this already gives $p^g>C$ with at
least one polynomial. The exceptions and checks used in §7 are

| $(B,A)$ | Polynomial | Order |
|---|---|---:|
| $(1,5)$ | $P_5$ | 4 |
| $(1,7)$ | $P_7$ | 4 |
| $(1,9)$ | $P_9$ | 4 |
| $(2,10)$ | $P_5$ | 8 |
| $(2,12)$ | $P_6$ | 8 |
| $(2,14)$ | $P_7$ | 8 |
| $(2,16)$ | $P_8$ | 8 |
| $(2,18)$ | $P_9$ | 8 |
| $(2,20)$ | $P_{10}$ | 8 |
| $(4,38)$ | $P_{10}$ | 12 |

## 6. Every steeper negative slope

It suffices for $N_5$ to satisfy the check $(5,1,6)$ and have
no negative powers of $X$ in $2F$. Indeed for $B\ge5A$ this gives
$$
          Bi+Aj=A(5i+j)+(B-5A)i\ge6A
$$
for every nonzero term of the expansion from §2.

Here is a finite test for the negative powers. Put $h=t^2$,
$R=1-h^2$ and substitute $X=zR$. As $R$ is a unit at $t=0$,
this preserves vanishing of every coefficient of a power of $X$.
In the notation of §2 write
$$
      s=\sqrt{1-h}\,s_0,\qquad s'=\sqrt{1+h}\,s_1,\qquad
      D=X^2=z^2R^2.
$$
The two remaining roots $s_0,s_1$ have constant term one in
$z$, with
$$
\begin{aligned}
 s_0^2&=-y_0/2+z^2R(1+h)
          \big(D^2 h^2(1+h)+(h^3-h^2+5h-1)/2\big),\\
 s_1^2&=1+z^2R(1-h)
          \big(y_0(1-h)+D(1-h+5h^2-h^3)\big)/2.
\end{aligned}
$$
This follows by dividing the squared expressions for $s,s'$
by $1-h,1+h$. Thus after removing the displayed radicals the
series have coefficients in $\mathbf Z[1/2,t,t^{-1}]$, with no
truncation in $t$.

Let $M$ be the largest pole order in $X$ allowed by the monomials
and the multipliers of the basis. Multiply $2F$ by $X^M$,
substitute as above and work modulo $z^M$. The verifier groups
terms by the removed factor, one of
$1,\sqrt{1-h},\sqrt{1+h},\sqrt{1-h}\sqrt{1+h}$.
The four sums vanish separately, proving the required condition.

## 7. A residue test for the ten remaining pairs

For each pair with the indicated polynomial and order $g$,
$$
          F=p^g J,\qquad J\text{ odd},\qquad
          |J|\le C/p^g.
$$
The verifier enumerates the primes $p\le\lfloor C^{1/g}\rfloor$
satisfying the necessary tests of §4. In all cases we require
$p\equiv1\pmod8$ and $2^{(p-1)/4}\equiv1\pmod p$. For odd $B$
we also require $p\equiv1\pmod3$ and $p$ square modulo
$7,17,31,47$.

Choose $p=x_0^2+y_0^2$ with $x_0$ odd and both coordinates positive.
Take $\lambda=(x_0+\mathrm i y_0)/(x_0-\mathrm i y_0)$.
Conjugating all quantities if needed preserves the equations
and $F$, and we run through all $\mu\in\{1,-1,\mathrm i,-\mathrm i\}$.

For each prime $q\equiv3\pmod4$ through 331 work over
$\mathbf F_q[\mathrm i]$. Every phase is a unit here and
$Y,S,V$ are integral, since $q$ is inert. Conjugation reduces
to $\mathrm i\mapsto-\mathrm i$. We have
$$
     U=\mu\lambda^{B+2A},\qquad t=\pm\lambda^A\rho^{-2}.
$$
Thus $t$ lies in $\lambda^A$ times the squares in the norm-one
group. The sign is absorbed since $\mathrm i$ has norm one.
For each such $t$ set $X=U/t^2$, $h=t^2$, $D=U^4$. Take all
roots in the field satisfying
$$
\begin{aligned}
 Y^2&=1+4D+6h^2+h^4(1+4/D),\\
 S^2&=1+h+\frac{h^2}{2D}((h-1)Y+h^3-h^2+5h-1),\\
 V^2&=4D(1+h)-2h^3+10h^2-2h+2+2(h-1)Y .
\end{aligned}
$$
The first two equations are (1) of §1. The
third follows from [the square of $W$](axial-full.md#1-four-integral-functions)
by dividing by $x^4$. Impose also
$$
    h^2\bar Y=Y,\qquad
    V(1+h^3/D)=S(Y-(1-h)^2),\qquad
    V\bar S t/U^2\in\mathbf F_q .
$$
These are the conjugation and basis identities. The middle
equation involves no division by the factor $1+h^3/D$,
which might vanish modulo $q$.

To list the roots of $z$ over the field, first list all
$n\in\mathbf F_q$ with $n^2=z\bar z$. Then take all
$x,y\in\mathbf F_q$ with $2x^2=n+\Re z$, $2y^2=n-\Re z$ and
$2xy=\Im z$. This gives exactly the roots $x+\mathrm i y$
since $n=x^2+y^2$.

For fixed $q$ and polynomial, the possible residues depend
only on $U$ and the coset containing $t$. The verifier computes
all resulting real coordinates of $H$
using $X^it^j=U^it^{j-2i}$. For a fixed $p,B,A,\mu$ it removes
each signed odd $J$ as soon as $p^gJ$ has no such residue
for some $q$. It stores one bit per odd $J$ in ascending order.
The mask of allowed residues repeats every $q$ bits, so eight
copies of that mask occupy $q$ bytes and can be repeated to
cover the entire interval. No $J$ survives, completing the proof.

## 8. Reproduction

Run from the repository root with standard Python.

~~~sh
python3 -B research/hadamard/edge_intermediate.py
~~~

Each of the first sixteen lines gives the number of terms in
$H$ and its weighted sum in the order of §5. Each of the last
ten gives $B,A,g$, the prime bound $\lfloor C^{1/g}\rfloor$,
the number of candidate primes, the largest $\lfloor C/p^g\rfloor$
among them and the largest inert prime used.

~~~
1036 937257476646
1195 96868747693329
1126 8584005987
1328 146762743539
1158 102836481871931
1693 8078127643746218193
1733 127448793523075287
1263 73714619001
3523 2818842474738144
1764 34749738140434051585
1873 10505812965393330
1957 38619067391520915
2053 73882982700479221
2035 204080741279764240890
2167 272171184394712528548
2159 456209655809181368999058
1 5 4 10124 4 157 79
1 7 4 16486 4 1108 83
1 9 4 128443 39 4085085 211
2 10 8 100 2 13 103
2 12 8 118 3 47 103
2 14 8 128 3 91 107
2 16 8 345 7 253057 211
2 18 8 358 8 337488 227
2 20 8 906 13 565694025 331
4 38 12 93 2 19 59
~~~

The polynomials were found by solving rational linear equations
for cancellations at the two places, then reducing an integer
basis of solutions. The verifier uses only the supplied coefficients.
