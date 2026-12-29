# Integer obstruction for the other five three-to-one cases

**2026-12-29. AI-generated proposed proof, unrefereed.** This is an
all-height argument using a finite certificate. It makes no search
for magic squares up to a height cutoff.

## 1. Statement

Consider primitive magic squares of nine distinct positive squares
with center root $e$. Assume the following.

1. Every center prime is full and the four occupied directions
   have a three-to-one parity split.
2. On one axis the product of the two opposite outer root gcds is
   square. Use midpoints $1\pm a$ after possibly interchanging $a,b$
   and negating $d=a-b$.
3. At least one matching majority block is coherent in the sense of
   [the axial signs](../../free-support/axial-boundary.md#1-results).

**Proposed theorem.** No such square exists.

The [first certificate](../README.md) handles cases b and c of the
[three-to-one table](../../free-support/three-to-one.md#4-a-finite-calculation-on-the-special-fiber).
Here we prove the remaining cases a1, d1, d−1, e and f. Both
arguments allow arbitrary exponents and any number of primes in
each block. A single prime in the chosen matching majority block
suffices for coherence. No sign hypothesis on any other block is
used. In particular either sign for a square root of the other
axial factor is allowed.

As in the first certificate we construct a rational integer from a
grid and give a strict bound on its absolute value. Here the bound
can exceed one. The integer must also satisfy congruences modulo
81 and 5. For each possible local class at least one of the
integers either has no allowed value or is forced to be zero
despite a nonzero leading term at three.

## 2. Signs and functions

We use [the coordinates and identities](../README.md#2-coordinates)
of the first certificate. Orient each direction by $n_a=1$.
Reflect $b$ if needed, interchanging $c,d$, so the specified coherent
matching majority is $Y_+$. This reverses parity when performed.
Write $\epsilon$ for the majority parity **after** this step. Take
$p_0^2=x$ with $p_0/Z_a\sim-1$ on that block, where $\sim$ means
that the ratio has residue one. In particular
$$
\begin{gathered}
 A=\Re Z_a,\quad R=R_a,\quad B=\epsilon R_b,\quad
 w=(R_c+R_d)/2,\quad D=(R_c-R_d)/2,\quad x=R+D,\quad y=R-D,\\
 S=1-xy,\qquad W=a^2+w^2,\qquad N=4-(x+y)^2,\qquad
 C=xyN=4Sw^2,\\
 z=2Ap_0,\qquad Z=z^2=x(2+x+y),\qquad
 G=4SBw,\qquad H=G/z,\qquad J=Sw/z .
\end{gathered}
$$
In case a1 let $\alpha=n_c$ at the minority $X$. In the other
four cases let $\alpha=n_c$ at the only majority $X$. We leave
$w,B$ unchanged. Each row of the next table lists the leading signs
for which we check integrality. The $X$ column records the pair
$(w/R,B/D)$ **divided by** $\alpha$. The $Y_+$ column records
$(z/x,B/w)$ and the $Y_-$ column records $B/w$.

| Case | $X$ | $Y_+$ | $Y_-$ |
| --- | --- | --- | --- |
| a1 | $(+,+),(-,-),(+,-)$ | $(-,-)$ | absent |
| d1 | $(+,+),(+,-)$ | $(-,-)$ | $+$ |
| d−1 | $(+,+),(-,+)$ | $(-,-)$ | $+$ |
| e | $(+,+)$ | $(-,-),(-,+),(+,+)$ | $+$ |
| f | $(+,+)$ | $(-,-)$ | $+,-$ |

Indeed $R_j\sim\mathrm i n_j j$ at the chosen Gaussian place.
At an $X$ this gives $w/R\sim n_c$, $B/D\sim n_c$ on the
majority and $B/D\sim-n_c$ on the minority. At a $Y_\delta$,
$B/w\sim-\delta$ on the majority and $B/w\sim\delta$ on the
minority. The chosen sign of $p_0$ gives $z/x\sim-1$ at the
specified majority. If there is a second majority $Y$, it is
$Y_-$, so the list exhausts the five cases.

Use $f=\sum_{k=0}^{31}P_k(S,W)V_k$. The first sixteen entries
are [the original list](../README.md#3-certificate-format-and-affine-integrality).
Append the four groups
$$
 w(1,R,D,RD),\quad B(1,R,D,RD),\quad
 \frac{2J}{S}(1+R,S,D,RD),\quad Bz(1,R,D,D(1-R)/S).
$$
They are integral away from $2e$. For the third group use
$$
 (2J)^2=2y(1-R)S,\quad
 (2J(1+R)/S)^2=2y(1+R)W,\quad
 (2JD/S)^2=2y(1-R)(1-W).
$$
Here $0\le S,W,R\le1$, $0<x,y\le2$, and $|w|,|B|,|D|\le1$.
The real bounds on the appended entries are respectively
$1,1,3,3$ throughout each group.

## 3. Formal checks at center primes

Let $L$ be the maximum degree in $W$ and put $M=2L+2$.
Substitute $W=N/(4S)$, $R=(x+y)/2$, $D=(x-y)/2$ and write
$$
 4S(4S)^L f = A_0+zA_1+HA_2+GA_3 + wA_4+BA_5+JA_6+zBA_7.
$$
The eight coefficients $A_j$ are polynomials in $x,y$.
Here degree means the formal pole degree in
$t$, one unit corresponding to pole order $2k$ at a center
prime $p^k\parallel e$.

**At $X$.** Take $x=1/t,y=r/t$. Fullness makes $r$ and $1\pm r$
units. We have $S$ of degree two and $z,w,B$ of degree one.
With $U=2tw$ and $V=2tB$, using the signs from the table
multiplied by $\alpha$, the roots are determined by
$$
 U^2=\frac{r(4t^2-(1+r)^2)}{t^2-r},\qquad
 V^2=4(t^2-r)+U^2,
$$
with respective leading terms $\pm(1+r),\pm(1-r)$.
Check the two bounds
$$
\begin{aligned}
 \deg(2A_0+2SA_3UV/t^2+(A_4U+A_5V)/t)&\le M,\\
 \deg(2ZA_1+2SA_2UV/t^2+(SA_6U+ZA_7V)/t)&\le M+1 .
\end{aligned}
$$
Adding the second expression divided by $z$ to the first gives
twice the cleared numerator.

**At $Y$.** Take $x=1/t,y=rt$ at $Y_+$ and $y=1/t,x=rt$ at
$Y_-$. Here $r=xy$ and $S=1-r$ are units by
[the center orders](../README.md#4-integrality-at-center-primes).
In particular $w$ has degree one. For $V=B/w$ use
$$
 V^2=1+\frac{4(1-r)^2t^2}{r(4t^2-(1+rt^2)^2)},\qquad G=CV .
$$
At $Y_+$ also take $U=tz$ with $U^2=1+2t+rt^2$.
The leading signs of $U,V$ are given by the table. Check
$$
\begin{aligned}
 \deg(ZA_0+ZA_1U/t+CA_2UV/t+ZCA_3V)&\le2,\\
 \deg(ZA_4+ZA_5V+SA_6U/t+ZA_7UV/t)&\le1 .
\end{aligned}
$$
The first expression plus $w$ times the second equals $Z$ times
the cleared numerator, and $Z$ has degree two.

At $Y_-$ the radical $z$ is a unit. Check
$$
 \deg(A_0+CA_3V),\ \deg(ZA_1+CA_2V)\le0,\qquad
 \deg(A_4+A_5V),\ \deg(SA_6+ZA_7V)\le-1.
$$
The four expressions combine with multipliers $1,1/z,w,w/z$.

**Finite algorithm.** For each sum let $n$ be the maximum initial
degree of the polynomial terms including the indicated powers of
$1/t$, and let $l$ be the requested bound. If $n>l$, multiply by
$t^n$, substitute $t=4r(1-r^2)T$ at $X$ or $t=4rT$ at $Y$,
and check exact vanishing modulo $T^{n-l}$. The checker computes
the square roots recursively with exact polynomial division in
$\mathbf Z[r]$. All scaling factors are units at the indicated
prime. The unscaled expansions there have integral coefficients
since the constant denominators and twice the leading root
coefficients are units. Thus they converge, with the specified
leading terms determining the roots. This proves the claimed
bounds after specialization, hence integrality.

## 4. The small integer

The header of each function in [coefficients.txt](coefficients.txt)
gives the case, $\alpha$, $\epsilon$, the dyadic sign $i$ and
two positive integers $m,K$. Each subsequent line gives $k,j$
then the coefficients of $W^j$ in $P_k$ in ascending powers of $S$.
Omitted coefficients are zero.

Follow [the real and dyadic checks](../README.md#5-real-bound-and-dyadic-divisibility)
with two changes.

* Use the extended real bounds of §2 on the same four boxes with
  the constant $K2^m$. As before the checker tests strict
  coefficient inequalities after clearing positive denominators.
* Use $2J/S=w/(Ap_0)$ for the additional entries near the
  dyadic origin. This unit denominator preserves the same power
  series estimate. Indeed $16\mid a,b$ in $\mathbf Z_2$, all $R_j$
  are $1\bmod4$, and after simultaneous sign choice for $A,p_0$
  one has $A\equiv1\bmod4$ and $p_0\equiv i\bmod4$. Negating both
  leaves $z$ and all the functions unchanged. For $a=16u,b=16v$
  the term of total degree $2k$ has coefficients divisible by
  $2^{4k}$, and odd degrees are absent. The checker verifies
  divisibility by $2^m$ on the finite triangle
  $u,v\ge0$, $u+v\le\lfloor(m-1)/2\rfloor$ of integer pairs.
  The binomial basis argument gives divisibility everywhere.

Consequently each function in the group of the grid gives
$$
      n=f/2^m\in\mathbf Z,\qquad |n|<K\le405 .
$$

## 5. Congruences and nonvanishing

**At five.** We have $5\nmid e$. Otherwise, by fullness, reducing
the unnormalized entries at five gives four nonzero squares
proportional to $a,b,a+b,a-b$ with a common scaling factor.
The ratio $b/a$ would be $\pm1$, a contradiction.
The square conditions $1\pm a,1\pm b$ give $5\mid a,b$.
The norm-one group at five has order four, so all $R_j$ agree
modulo five by the same full phase argument as
[at three](../README.md#6-nonvanishing-at-three).
Here $S=D=0$, $W=1$ modulo five.

When the common sign is positive, the entries reduce to their
values at the origin with $A=1$ and either $p_0=1$ or $p_0=-1$,
by simultaneous negation if necessary. When the sign is negative,
$R=w=-1$, $B=-\epsilon$, $z=0$, $G/S=4\epsilon$.
All the entries involving $z,H,J$ vanish in the residue field
by their square identities, including the ones with $S$ in the
denominator. Write $r_5$ for the residue of $f$ in the indicated
one of these three classes.

**At three.** We use the [same phase argument](../README.md#6-nonvanishing-at-three).
Here $3\nmid e$, $3\mid a,b$, all $R_j$ are $1\bmod3$ and
we may take $A\equiv1\bmod3$ by simultaneous negation of
$A,p_0$. Let $s=\pm1$ be the residue of $p_0$. For each sign,
$f$ has an integral power series in $a,b$ over $\mathbf Z_3$
with only even total degrees. Its constant and quadratic terms
are
$$
          c_0+Q(a,b)=c_0+q_1a^2+q_2ab+q_3b^2.
$$
The checker uses the exact constant at the origin and computes
$Q\bmod9$ by subtracting $c_0$ from the values modulo 81
at $(3,0),(0,3),(3,3)$ and dividing by nine. Higher terms vanish
modulo 81. All local roots with radicand $1+h$, $9\mid h$, are
computed as $1+41h\bmod81$ before sign choices.

Put $l=\min(v_3(a),v_3(b))\ge1$. Up to a common unit modulo nine,
$(a,b)/3^l$ is one of twelve pairs $(u,v)$, namely $(1,t)$
for $0\le t<9$ or $(3t,1)$ for $0\le t<3$. Thus
$$
             f\equiv c_0+9\lambda Q(u,v)\pmod{81},
       \qquad \lambda\in\{0,1,4,7\}.
$$
For $l\ge2$ take $\lambda=0$ and for $l=1$ take the square of
the common unit.

**Local exclusion.** There are $2\cdot3\cdot12\cdot4=288$
classes per group. For each class check all integers $|n|<K$ against
the two residues for $2^mn$. If none fits, the class is excluded.
If $c_0=0$ and both residues are zero, we have $405\mid n$ and
hence $f=0$. In that situation any of the following checks proves
that $f$ cannot vanish.

1. $Q(u,v)\ne0\bmod9$.
2. The series is divisible by $b$ and
   $q_2u+q_3v\ne0\bmod9$.
3. The series is divisible by $a$ and
   $q_1u+q_2v\ne0\bmod9$.
4. The series is divisible by $a^2$ and $q_1\ne0\bmod9$.

Indeed after removing the certified factor of degree $j=0,1,2$,
the leading value has order at most $(2-j)l+1$, strictly below
$(4-j)l$ for the rest. The removed factors are nonzero since
$ab\ne0$.

For divisibility by $b$, specialize the cleared expression of §3
at $b=0$ in the original coordinates. Then $x=y=w=R$,
$S=1-R^2$, $B=\epsilon$, $Z=2R(1+R)$ and $G=4SR\epsilon$.
Check that the part independent of $z$ and the remaining part
multiplied by $z$ both vanish identically as polynomials in $R$.
The clearing factor remains nonzero as a series in $a$.

For divisibility by $a$ or $a^2$, work modulo $a^2$ in
$\mathbf Z_3[[a,b]]$. We have
$$
 R=1,\quad D^2=S=0,\quad w=R_b,\quad B=\epsilon w,\quad
 W=w^2,\quad z=s(2+D).
$$
Here $D$ is a multiple of $a$ and $w$ has no linear term in $a$
since changing its sign interchanges $R_c,R_d$. Use the local
fractions
$$
 z(1-R)/S=Wz/(1+R),\qquad H/S=4Bw/z,\qquad 2J/S=2w/z.
$$
Compute the constant and linear coefficients in $D$ of the
resulting list. Their dot products with $(P_k(0,w^2))_k$ are
polynomials in $w$. Vanishing of the first gives divisibility
by $a$, and vanishing of both gives divisibility by $a^2$.

The finite checks exclude all 288 classes in each group. This
proves the proposed result.

## 6. Verification

Run [verify.py](verify.py) with assertions enabled in Python with
`python-flint` (checked with 0.9.0).

~~~sh
python3 -B research/axial-mixed/remaining/verify.py
~~~

The 58 functions have $40\le m\le73$ and $1\le K\le36$.
The checker prints the number of excluded classes for each
function and requires the union to cover every class in each of
the forty groups. The search used linear constraints on expansions,
lattice reduction and local evaluations. Verification uses only
the explicit certificate and the exact checks above.
