# An exponent of 31/10 from all nine squares

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** No bound on the center primes, exponents or ranks is
assumed. The computation checks rational coefficients of three
auxiliary functions. It uses no enumeration of possible grids.

**Theorem.** If the least entry of a proper magic square of positive
integer squares is $M$, the greatest entry is **less than $M^{31/10}$**.

The [seven-entry argument](defects.md) uses two integer defects $D,N$
and a square $R^2$. Here we first rule out the smallest values of the
defects. We then write the six roots near the large end of the grid in
two variables. A linear form in those roots gives an odd integer. If
the grid is too large relative to its least entry, cancellation in its
Taylor series makes that integer smaller than one in absolute value.

## 1. Notation and inputs

Divide the positive roots by their common gcd. As the result has
exponent greater than one it suffices to treat primitive grids.
Write $x<a<b<c$ for the four corner roots in coefficient order,
listed by size. The midpoint identities are
$$
 \begin{array}{lll}
 2m^2=x^2+a^2,&2n^2=x^2+b^2,&2e^2=x^2+c^2=a^2+b^2,\\
 2r^2=a^2+c^2,&2s^2=b^2+c^2.&
 \end{array}
$$
The roots are odd and $x\ge7$ by the
[least-entry argument](least-entry.md). Put $P=x^2$, $L=a^2$,
$$
 \begin{aligned}
 Y&=bn+am-ce,& N&=9P^2-8Y^2,\\
 D&=(c-b)^2-2(e-n)^2,& K&=cn-be,\qquad U=8K^2.
 \end{aligned}
$$
We use the following results from [§1 of the second norm argument](defects.md#1-two-small-integers-and-a-second-square-condition)
and the earlier $c<x^{7/2}$. The integers $Y,N,D,K$ are positive,
$4\mid D$, and
$$
 D<\frac{P L^2}{2c^4},\qquad
 D N^2<\frac{9P^7}{2c^4},\qquad U=D(D+4P).                    \tag{1}
$$
For $C=(5P^2-N-U)/4$ one has
$$
 4Yam=3PL+C,\qquad N L^2+(6PC-8P Y^2)L+C^2=0,                \tag{2}
$$
with discriminant $Y^2R^2$ for a positive integer $R$ given by
$$
                  R^2=2((P^2+U-N)^2+4NU).
$$
In particular $R,K,D$ are even and $P,N,Y$ are odd.

## 2. A gap for the two defects

We claim
$$
                           N\ge97,\qquad D\ge28.               \tag{3}
$$

First $N\equiv1\bmod16$. If $N=1$, then $3P+2Y\sqrt2$ is a
positive integral unit of norm one, hence a power of $3+2\sqrt2$.
Its rational part $3x^2$ contradicts the
[Pell square quotient lemma](quotients.md) with lower index 1.
This is the only use here of that computer-assisted lemma.
Values 17 and 65 are impossible modulo 3. Also $3\nmid x$ since
2 must be a quadratic residue at every prime of $x$. If $3\mid N$
then $3\mid Y$ and $N/9\equiv P^2+(Y/3)^2\not\equiv0\bmod3$.
This excludes 33 and 81.

For 49 work modulo 5. Here $P$ is a unit for the same reason.
Every other corner square is $\pm P$, since zero would give
a nonsquare mean with $P$. By $P+c^2=a^2+b^2$ either zero or
two of the others are $-P$ (the equality of signs modulo 5
is also an integer equality). A value $-P$ contributes zero
to $Y$, and a value $P$ contributes $\pm P$. Thus $5\nmid Y$,
whereas $N=49$ would imply $5\mid Y$.

For $D$ write
$$
 u_0=(c-b)/2,\quad v_0=(e-n)/2,\quad H_0=(c+b)/2,\quad
 H_1=(e+n)/2,\quad d_0=D/4=u_0^2-2v_0^2.
$$
Then $2(K/2)^2=d_0(P+d_0)$. For $d_0=2$ this would make $P+2$
a square. The value 4 has the wrong order at two since $P$ is odd.
The values 3 and 6 have order one at 3, impossible for a norm
$u_0^2-2v_0^2$. The value 5 is impossible modulo 8.

It remains to exclude $d_0=1$. The equalities
$H_0u_0=2H_1v_0$ and $K/2=u_0H_1-H_0v_0$ then give, with $k=K/2$,
$$
  H_1=ku_0,\quad H_0=2kv_0,\quad 2k^2=P+1,\quad
  u_0^2=2v_0^2+1=H_0^2/(P+1)+1.
$$
Put $z=s-H_0$. This is a positive integer since $s^2=H_0^2+u_0^2$.
Thus $2v_0^2+1\ge2H_0+1$, so $v_0\ge2k$ and $H_0\ge2(P+1)$.
Also
$$
 z<\frac{u_0^2}{2H_0}=\frac{H_0}{2(P+1)}+\frac1{2H_0}<H_0/P.
$$
Direct substitution yields
$$
                 (H_0-z)^2-Pu_0^2=2z^2-P-1 .
$$
Since $H_0<c<P^{7/4}$ and $P\ge49$, this gives
$$
  |H_0-z-xu_0|\le\frac{\max(2z^2,P+1)}{H_0-z}
       <\frac{\max(2P^{-1/4},1/2)}{1-1/P}<1 .
$$
The integer on the left must vanish. Now $H_0=z+xu_0$ and
$u_0^2=2H_0z+z^2$, so $(u_0/z-x)^2=P+3$. An integer that is
a rational square is an integer square, but $P+3$ lies strictly
between $x^2$ and $(x+1)^2$. This proves (3).

## 3. Two coordinates at the large end

Assume towards a contradiction that $c\ge x^{31/10}$. Then (1) gives
$DN^2<(9/2)P^{4/5}$. By (3), $P>2^{19}$.
Define the positive real parameters
$$
 W=\frac{2\sqrt2 K}{P},\qquad v=\frac{N}{P^2},\qquad
 u=\frac DP=\sqrt{4+W^2}-2.
$$
We have $u<(9/2)P^{-1/5}/97^2<1/25000$ and
$v<\sqrt{9/56}\,P^{-8/5}<1/10000$, so $W=\sqrt{u(4+u)}<1/75$.
Take the indicated positive roots
$$
 T=\frac{4Y}{3\sqrt2 P}=\sqrt{1-v/9},\qquad
 S=\frac{R}{\sqrt2 P^2}=\sqrt{(1+W^2-v)^2+4vW^2}.
$$

In (2) use the larger root. Indeed $L/P>2$ by the first
inequality in (1) and $c^2\ge P^{31/10}$. The two possible
values of $L/P$ are
$$
                   \frac{3+v+3W^2\pm3ST}{4v}.
$$
The larger exceeds $1/v$ and the product is
$(5-v-W^2)^2/(16v)<2/v$, proving the choice. Consequently
$$
 f=\frac34(1+W^2-v+ST)=v(L/P-1).
$$
The second useful coordinate is
$$
 g=\frac{(2+u)(12f-v(1-v+W^2))}{24T}-\frac{Wv}{2}
    =\frac{Wv s^2}{P}.                                       \tag{4}
$$
For verification put $H=bc+2ne$. The midpoint equations give
$KH=P(ce-bn)=P(am-Y)$ and $4Ps^2=(D+2P)H-2P^2$.
Use (2) to write
$H/P=(12(L/P-1)-(1-v+W^2))/(6TW)$, proving (4).

Since $c^2-s^2=(L-P)/2$, we have
$$
                 Wv c^2/P=g+Wf/2<8/5.
$$
Indeed $S\le1+W^2+v$, $f\le3(1+W^2)/2$ and
$g+Wf/2\le f((2+u)/(2T)+W/2)$, with $T>99/100$.
It follows that
$$
 Z=\frac{W\sqrt P}{2}=\sqrt{D(1+u/4)}>5,\qquad
      ZN<\frac45 P^{2/5},\qquad s<\frac{P^{7/4}}{\sqrt{ZN}}.   \tag{5}
$$

Put $d=Wf/(2g)$ and $h=Wv/g$. These are $(c^2-b^2)/(2s^2)$
and $P/s^2$ respectively. For $(X_0,\ldots,X_5)=(s,b,c,n,e,r)$
the six ratios $X_\nu/s$ are
$$
 \left(1,\sqrt{1-d},\sqrt{1+d},
 \frac{\sqrt{1-d+h}}{\sqrt2},\frac{\sqrt{1+d+h}}{\sqrt2},
 \frac{\sqrt{1+3d+h}}{\sqrt2}\right).                         \tag{6}
$$
Let $F_\nu$ be the corresponding radical **without** the divisor
$\sqrt2$, and put $\epsilon_\nu=[\nu\ge3]$.

## 4. An odd integer

Choose the [coefficient list](grid_forms.json) for the indicated
interval. Each row $[\nu,k,l,m,i,j,a]$ contributes
$$
            a X_\nu K^k Y^l R^m D^i N^j P^{M-k-l-2m-i-2j}
$$
to an integer $J$. Here $M$ denotes the degree of the form, distinct
from the least entry in the theorem. All powers are nonnegative,
$k,l,m\in\{0,1\}$ and $k+l+m-\epsilon_\nu$ is even.
The sum of the coefficients for $k=m=i=0$ is odd in every list.
Thus $J$ is odd.

On dividing by $sP^M$ the same row contributes
$$
 a\,\frac{3^l2^{(k+l+m-\epsilon_\nu)/2}}{4^{k+l}}\,
    F_\nu W^k T^l S^m u^i v^j
$$
to a function $F(W,v)$. This follows from (6) and the definitions
in §3. Denote its Taylor coefficients by $F_{ij}$.
They are rational, with $F_{00}=0$ in all three lists.

For $t=\max(i,j)\ge1$ put
$$
          \Delta_{ij}=\frac i2+2j-M-\frac74-\frac{2t-1}{5}.
$$
By (5) the absolute contribution of one Taylor term to $J$ is at most
$$
 |F_{ij}|\,2^i P^{-\Delta_{ij}}(4/5)^{t-1}
             97^{-(i-j)_+}5^{-(j-i)_+},                       \tag{7}
$$
where $n_+=\max(n,0)$. Indeed before applying (5) the remaining
factor after the elementary powers of $2,P$ is
$Z^{i-1/2}N^{j-1/2}$. For $i\ge j$ write it as
$(ZN)^{i-1/2}/N^{i-j}$, and for $i<j$ use the analogous form
with $Z$ in the denominator. We round $t-1/2$ down to $t-1$
only in the factor $(4/5)^{t-1/2}$.

For the interval $B\le\log_2 P\le C_1$ define
$$
    e_{ij}=\left\lfloor\min(B\Delta_{ij},C_1\Delta_{ij})\right\rfloor.
$$
If $C_1=\infty$ take the lower endpoint when $\Delta_{ij}\ge0$,
and require $F_{ij}=0$ otherwise. In (7) we may now replace
$P^{-\Delta_{ij}}$ by $2^{-e_{ij}}$.

## 5. Controlling every omitted term

All indicated analytic branches exist on a neighborhood of the
closed complex polydisk $|W|\le1/4,\ |v|\le1/16$, using the positive
constant terms. Indeed
$$
 |u|<0.016,\quad |T-1|<0.004,\quad |S-1|<0.15.
$$
For the last estimate $|S^2-1|\le 2(1/16+1/16)+(1/16+1/16)^2$.
Use $|\sqrt{1+w}-1|\le1-\sqrt{1-|w|}$ from the binomial series.
The formulas give $|f-3/2|<0.22$, $|g-3/2|<0.28$. For instance,
subtract $f$ from (4) and use
$|(2+u)/(2T)-1|\le(0.016+0.008)/(2\cdot0.996)$.
Thus $|d|<0.18$, $|h|<0.013$, so $3|d|+|h|<0.6$ and every
$F_\nu$ has modulus below two. With $L_1=\sum |a|$ we obtain
$|F|\le16L_1$ on the polydisk. Cauchy's inequality gives
$$
                     |F_{ij}|\le16L_1\,4^i16^j.
$$
Let $b_0$ be the bit length of $L_1$. The absolute bound (7)
is therefore at most $16L_1\,2^{-q_{ij}}$ for
$$
 q_{ij}=e_{ij}-3i-4j+6(i-j)_++2(j-i)_+.
$$
Here we used $97>2^6$ and $5>2^2$. Wherever finite, $q_{ij}$
increases by at least one when either index increases by one.
For the $i$ increment the two possible slopes before the floor
are at least $B/2-5$ and $B/10+3$. For $j$ they are at least
$2B-10$ and $8B/5-2$. All exceed one since $B\ge19$.

Take a rectangle $0\le i<I,\ 0\le j<J_0$ such that $q_{I,0}$
and $q_{0,J_0}$ are finite and at least $b_0+16$. Outside it the
two geometric sums together contribute less than
$8\cdot16\cdot2^{-16}=1/512$. This also covers the unbounded
interval since $\Delta$ increases with both indices.

## 6. Exact rational checks

Use [grid_height.py](grid_height.py) with python-flint 0.9.0.
The last column is the ceiling of $2^{20}$ times the sum of
the rational upper bounds (7) **inside** the rectangle. The
input lists are in the order of the table.

| $\log_2 P$ | $M$ | Rows | $b_0$ | $I$ | $J_0$ | Ceiling |
|---|---:|---:|---:|---:|---:|---:|
| $[19,48]$ | 5 | 89 | 62 | 51 | 8 | 2669 |
| $[48,73]$ | 10 | 318 | 146 | 98 | 10 | 21 |
| $[73,\infty)$ | 14 | 588 | 245 | 156 | 13 | 1 |

~~~sh
python3 -B research/progression-descent/grid_height.py
~~~

To reproduce the computation independently, work in
$\mathbb Q[W,v]/(W^I,v^{J_0})$. Form $u,T,S,f,g,d,h$ by §3 and
the six radicals in (6). In each division, match coefficients
starting at the nonzero constant term of the divisor. For a root
$B^2=A$ with constant one, solve for each new coefficient of $B$
by subtracting the already known products and dividing by two.
Sum the rows in §4, check vanishing where required, and add (7)
with the indicated powers of two. The script uses univariate
series in $W$ as coefficients of powers of $v$.

For context, the coefficients were obtained by linear algebra.
We imposed homogeneous vanishing conditions on the Taylor terms
with the largest weights, took integer combinations of a basis of
the solutions, and reduced the basis with scales reflecting (7).
We retained forms with odd parity. These choices affect the cost
of finding a form but play no role in verifying it.

In every interval the finite sum is below $1/2$. Including the
tail gives $|J|<1$, contradicting oddness. This proves the theorem.
