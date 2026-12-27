# Comparing the two exceptional gaps with a full third row

**Proposed computer-assisted proof, 2026-12-27. AI-generated and unrefereed.**

Use the [Gaussian normalization](../one-wide-row/README.md#1-normalization)
of a primitive magic square of nine distinct positive squares. Suppose
there are three nonempty groups of split primes with pairwise coprime
bases $P,Q,R$ and center root $P^k Q^\ell R$. The first two index rows
each have three extreme magnitudes and one strictly intermediate
magnitude. The last row is full. Write

$$
\begin{array}{c|c|c|c|c}
\text{base}&\text{extreme}&\text{intermediate}&\text{gap power}&\text{slope}\\ \hline
P& k & k-n & D=P^n & \alpha=k/n\\
Q& \ell & \ell-r & C=Q^r & \beta=\ell/r
\end{array}
$$

The exponents of individual primes in each base scale that row,
up to orientation. No coprimality within either pair of indices is needed.

**Theorem.** Under these assumptions,

$$
 C<D^{16},\qquad D<C^{16},\qquad
 \alpha<32\beta-13/2,\qquad \beta<32\alpha-13/2 .
$$

**At $\beta=2$ the stronger bound $\alpha<15$ holds.**
The short [slope-two argument](#5-a-second-slope-of-two) needs only
Sections 1 and 2 below to give $\alpha<16$. A
[quadratic height inequality](vieta.md) improves this to 15 and
also gives, at all slopes,

$$
 \alpha <16\beta-3+3\sqrt{32\beta-21/4}
$$

and the same bound after interchange. There is also a separate
[all-slopes exclusion](../variable-width/) of normalized widths $(k,2,1)$.

Thus if the first slope tends to infinity, the second must do
so as well, and $k\log P/(\ell\log Q)$ must tend to one.
The comparison leaves open simultaneous growth.
The argument uses the [four-sign-pair reduction](../two-wide-full/)
and, for the general large slopes, the explicit
[aligned](../one-wide-row/aligned.md) and
[mixed](../one-wide-row/mixed.md) approximations. These inputs are
themselves proposed results. The main change here is that the small
expansion parameter has primes from **both** wide groups. We keep
track of the resulting denominators at the other group.

## 1. Projecting the full phase

Let $X,Y,Z$ be the Gaussian circle phases for $P,Q,R$. For instance,
$X=(\gamma/\bar\gamma)^2$, where $\gamma$ has norm $P$ and is
coprime to its conjugate. For $p^u\parallel P$, the two valuations
of $X$ above $p$ are $\pm2u$, and $Y,Z$ are units there. The same
holds cyclically. The phases have absolute value one, and their
products have odd denominators.

Invert columns to make the first row positive, recording signs on the
offsets. The four phases have the form

$$
 W_j=X^k B^{-[j=o]}Y^{y_j}Z^{z_j},\qquad B=X^n,\qquad z_j=\pm1.
$$

Here $o$ is the first exception and $|y_j|$ equals $\ell$ except
once, where it equals $\ell-r$. The offsets in center-one units are
$a,b,a+b,a-b$ in physical order, and each is $\pm\Im W_j$.
By the [four-sign-pair theorem](../two-wide-full/), the pairs
$(z_j,\operatorname{sgn}y_j)$ run through all four possibilities.
Indeed orienting the full row positive instead gives the pairs
$(z_j,z_j\operatorname{sgn}y_j)$, an equivalent condition.
Everything below applies directly on these four-pair patterns.

Set $U=X^{2k}$. Invert both phases with $z_j=-1$ and write $v_j$
for the columns $(1,1),(1,-1),(-1,0),(0,-1)$ with all offset and
inversion signs included. The sum of the resulting phases times $v_j$
is real. Its determinant with its conjugate vanishes. The common $Z$
cancels, giving [Long's projection][projection]

$$
 U f+g-U^{-1}f^*=0,\qquad
 f=\sum_{z_i=1,\ z_j=-1}\det(v_i,v_j)
       B^{-[i=o]-[j=o]}Y^{y_i+y_j}.                     \tag{1}
$$

A star inverts circle variables. The same-sign pairs give $g$, with
$B$ exponents in $[-1,1]$. Write $f=f_0(Y)+B^{-1}f_1(Y)$.
Both $f_i$ are binomials. Their two $Y$ exponents differ by the same
positive integer $d_0$, the difference of the two indices in the
$z$-pair away from $o$.

In fact $f\ne0$ at the proposed point. Otherwise
$f_0 f_0^*-f_1 f_1^*=0$. The coefficient of $Y^{d_0}$ here is the
difference of the products of the two coefficients in each binomial.
Its absolute value is 1 or 3 if one coefficient is doubled. If they
are all units, the products must have opposite signs. Indeed the
matrix of the four cross minors is nonsingular, since its determinant
up to sign is the product of the two within-pair minors. Equal
products would make the two rows proportional. In all cases the
highest coefficient is a unit at every $q\mid Q$, impossible at a
pole of $Y$.

At a pole of $X$ over $p^u\parallel P$, (1) gives
$\operatorname{ord} f\ge (4k-2n)u$. At the conjugate place the
lower bound is $-2nu$. The width in $Y$ of $f$ is $4\ell-r$, by
adding the widths of the two $z$-pairs. Thus the rational norm
$f f^*$ has denominator dividing $Q^{2(4\ell-r)}$. Its absolute
value is at most 25, since just one of the six minors has magnitude
two. We obtain

$$
                   D^{4(\alpha-1)}\le 25 C^{8\beta-2}.        \tag{2}
$$

In particular $C<D^{16}$ gives $\alpha<32\beta-13/2$ by $D\ge5$.
Interchanging the groups supplies the reverse inequalities.

## 2. A square root with a specified expansion

Pair the two columns at each fixed sign of $z$. In each pair divide
the phase with positive $y_j$ by the one with negative $y_j$.
The resulting phases have no $Z$ component. Give the quotients the
signs making them products of phases with the prescribed imaginary
parts. More explicitly, for offsets $u_i\Im W_i,u_j\Im W_j$ with
$u_i,u_j\in\{1,-1\}$ use $u_i W_i$ and $-u_j W_j^{-1}$.

The pair without the $Y$ exception has product $\Xi$, the other
$\Xi s$. Since the $X$ exception occurs exactly once,

$$
 s=\pm B^{\pm1}Y^{-r},\qquad
 v=\Xi s^d=\pm Y^{2\ell-dr},\qquad d\in\{0,1\}.               \tag{3}
$$

Here $d=1$ when the $X$ exception is in the pair without the $Y$
exception. In particular $v$ is a unit at $P$ and $s$ has a pole of
order $2nu$ at one place over each $p^u\parallel P$. At such a place

$$
                  v\equiv\pm1,\ \pm2,\ \pm1/2\pmod{\pi^2}.    \tag{4}
$$

Indeed $v$ is up to sign the ratio in the pair away from the $X$
exception. The three ordinary integer offsets are units modulo $p$,
and the exceptional offset vanishes to order at least $2nu$. Setting
that offset to zero in $a,b,a+b,a-b$ gives the listed ratios up to
sign. In the ratio of the two ordinary offsets, use the common $X$
pole in $W_j-W_j^{-1}$, or the two inverse terms at the other
place. The pole terms give the phase ratio or its inverse to the
required precision. This is the [ordinary-pair comparison][normal].

Put $x=\Re\Xi$, $y=\Re(\Xi s)$. The paired determinant gives a
rational $W$ with the following squares. In the aligned cases
the exception named in the table is the $Y$ exception.

| Pairing | $W^2$ | Bound for $\lvert W\rvert$ |
| --- | --- | ---: |
| Aligned, corner | $4(x^2+4y^2-1)$ | 4 |
| Aligned, edge | $4(4x^2+y^2-1)$ | 4 |
| Mixed | $4((x-y+1)^2+4(1+x)(1-y))$ | 10 |

For the mixed pairing use the ordinary slots $a,a+b$ and the other
slots $b,a-b$ after physical exchanges. Signs of the quotients in
(3) include the corresponding offset signs. The determinant follows
by using $c^2+2xcd+d^2=1-x^2$ for two sines with angle-sum cosine
$x$, and similarly for $y$. Subtract the two normalized binary
quadratic forms of value one at $(a,b)$. Their difference is
isotropic, so its negative determinant is square. The explicit roots
and the sign calculation are in [the aligned derivation][aligned]
and [the mixed derivation][mixed].

Set $t=s^e$, where $e=2$ for aligned pairs and $e=1$ for mixed
pairs, and $q=2\beta/e$. At each pole of $Y$ over $p^u\parallel Q$,
measure orders in units of $2eru$, so $t$ has order 1 and $\Xi$
order $-q$. Write $O_Q(x)$ for order at least $x$ at every such
place. Let $F(0)>0$. With one global choice of sign,

$$
 W=\Xi F(t)+G(t)+O_Q(q-\delta),                              \tag{5}
$$

| Pairing | $F(t)^2$ | $G(t)$ | $\delta$ |
| --- | --- | --- | ---: |
| Aligned, corner | $1+4t$ | 0 | 0 |
| Aligned, edge | $4+t$ | 0 | 0 |
| Mixed | $1-6t+t^2$ | $6(1-t)/F(t)$ | 1 |

For clarity, the common-sign argument in the linked derivations only
uses the reduction of the exceptional offset and $y/x\equiv0$ at the
chosen poles. In the aligned formulas take the corner pair first.
At a corner exception arrange it at $b$, so $b/a$ reduces to zero.
At an edge exception $b/a$ reduces to the fixed sign prescribed by
that edge. The displayed determinant root there divided by $\Xi$
therefore reduces to a fixed sign times 1 or 2, respectively.
In the mixed formulas the reduction is $2b/a-1$, again a fixed
sign. The extra $B$ factors are units at $Q$ and are already included
in the two signed products. This gives the same choice at every
divisor prime, also for composite groups.

In the aligned cases the square expands as

$$ W^2=\Xi^2 F(t)^2+6+\Xi^{-2}F(1/t)^2. $$

In the mixed case it expands as

$$
 W^2=\Xi^2 F(t)^2+12\Xi(1-t)+24-6(t+t^{-1})
           +12\Xi^{-1}(1-t^{-1})+\Xi^{-2}F(1/t)^2.
$$

Subtracting the approximate square and dividing by the sum proves
(5). The series have dyadic coefficients and converge at all these
places. The other places over $Q$ follow by conjugation.
The square shows that $W$ is integral outside $P,Q$, is even at 2,
and at a pole of $s$ over $P$ has at most the pole order of $s$.
More precisely,

$$
 W/s\equiv \begin{cases}
  \pm c_1 v & d=0,\\
  \pm F(0)/v & d=1
 \end{cases}
 \pmod{\pi^2},                                               \tag{6}
$$

where $c_1=2$ for an aligned corner and 1 otherwise. Square both
sides and use (3). The leading square is a unit, so exactly one of
the signs works locally. No common sign at $P$ is required.

[projection]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
[normal]: ../one-wide-row/README.md#comparisons-at-an-exceptional-group
[aligned]: ../one-wide-row/aligned.md#1-the-square-condition
[mixed]: ../one-wide-row/mixed.md#1-the-square-root

## 3. Comparing gap powers at finite slopes

Suppose $C\ge D^{16}$. We first exclude $2\le q\le20$ in the
mixed case and $1\le q\le51$ in either aligned case. Including
the lower endpoints in the numerical checks is harmless.
The [checker](verify.py) uses a strict rational upper bound
$L(N)$ for $\log_5 N$, the smallest multiple of $1/64$ with
$5^{64L(N)}>N^{64}$.

### Two unequal truncations

Write $F_j=[t^j]F$ and $F_{\le j}=\sum_{i=0}^j F_i t^i$.
For aligned pairs take $j=1,2,3$ and for mixed pairs $j=2,3$.
Let $S$ clear the denominators through $F_j$ and form

$$
 E=S\big(W-\Xi F_{\le j}(t)-\Xi^{-1}F_{\le j-1}(1/t)-G(0)\big).
$$

It is nonzero. Its difference from its conjugate is
$-S F_j(\Xi t^j-\Xi^{-1}t^{-j})$, with $F_j\ne0$ and
$\Xi t^j=v s^{ej-d}$ having nonzero valuation over $P$.

For $|q-j|\le1/2$, the orders of $E$ at the two places over a prime
of $Q$, in the units of (5), are at least $1-|q-j|$ and $-|q-j|$.
For the first bound the two truncation errors have orders $j+1-q$
and $q-j+1$, and the other errors have order at least 1.
For the second, interchange the truncations.
At the two places over a prime of $P$, in units of the pole order
of $s$, the pole orders are at most $ej$ and $\max(1,e(j-1))$.
Put

$$
 h=ej+\max(1,e(j-1)),\qquad
 N=S\big(W_{\max}+G(0)+2\sum_{i<j}|F_i|+|F_j|\big),
$$

where $W_{\max}$ is the bound in Section 2. Thus the rational norm
$E\bar E$ gives

$$
 C^{2e(1-2|q-j|)}\le N^2 D^{2h}.
$$

Consequently the interval
$|q-j|\le1/2-(h+L(N))/(32e)$ is impossible.

### Symmetric approximations

Each record of [intervals.jsonl](intervals.jsonl) is
`[type,b,gap,middle,rows]`, with types $0,1,2$ for mixed, aligned
corner, aligned edge. Write $l$ for the gap and $m$ for the middle
index in this calculation. A row $[A_0,\ldots,A_a]$ means
$A=\sum_{i=-a}^a A_{|i|}t^i$. We require $e(b-a)\ge2$.
The checker forms

$$
 H=[AF]_{[-a,b]},\qquad
 J=[AG]_{[-a,0]}+[AG]_{[-a,-1]}(1/t)
$$

by truncation at zero. It checks all coefficients are integers,
$[t^j]AF=0$ for $b<j\le b+l$ and $[t^j]AG=[t^{-j}]AG$
for $1\le j\le m$. Hence

$$
 E=A(t)W-\Xi H(t)-\Xi^{-1}H(1/t)-J(t)
$$

is rational. Take $K>0$ with $b+K\le q\le b+l+1-K$. In the mixed
case also require $K\le m+1$. Then the order at $Q$ is at least
$K$. Indeed the first approximation
error has order at least $b+l+1-q$, the reflected term has order
at least $q-b$ and the remaining error from (5) has order at least
$q-\delta-a\ge q-b$. The middle error has order at least $m+1$
or vanishes identically. At $P$ the pole order is at most $eb$ in
units of the pole order of $s$.

At least one row of each record has $E\ne0$. At a pole of $s$ over
$p\mid P$, suppose all the rows vanish. If $d=0$ or $e(b-a)>2$,
the highest potential pole comes only from $\Xi H$. Thus $p^2$
divides all the coefficients $H_b$. If $d=1$ and $e(b-a)=2$, divide
by $s^{eb-1}$, multiply by $v$ and apply (4) and (6). Then $p^2$
divides every numerator of

$$
            H_b z + H_{-a} \pm A_a F(0)
            \qquad \text{for one } z\in\{1,4,1/4\}
$$

with the same sign at this prime for all rows. The checker excludes
every such common square divisor with $p\equiv1\pmod4$.

Use the maximum over the rows of

$$
 N=W_{\max}\|A\|_1+2\|H\|_1+\|J\|_1,
$$

where the norm is the sum of absolute coefficients. A nonzero $E$
then gives $C^{2eK}\le N D^{2eb}$. Taking

$$
               K=\frac{b+L(N)/(2e)}{16}
$$

contradicts $C\ge D^{16}$. The checker verifies the conditions on
$K$ and merges the resulting closed rational intervals with those
from the unequal truncations.

| Type | Unequal | Symmetric | Covered $q$ |
| --- | ---: | ---: | --- |
| Mixed | 2 | 10 | $[2,20]$ |
| Aligned corner | 3 | 13 | $[1,51]$ |
| Aligned edge | 3 | 15 | $[1,51]$ |

The records were found by solving the two linear coefficient
conditions and shortening integral vectors with lattice reduction.
Only the supplied coefficients and the stated arithmetic checks
enter the proof.

## 4. Larger slopes

We detail the changes to the earlier approximants. In each application
the local expansion at $Q$ is (5). The new cost is the denominator
over $P$. The unit-circle hypotheses on $t$ in the earlier arguments
hold by (3), since $t$ has nonzero valuations and cannot be real.

### Mixed, $q\ge20$

Use [Sections 2–4 of the mixed argument](../one-wide-row/mixed.md#2-turning-two-approximations-into-one)
with its $H=q$, $s_0=t$. Write $j=\lfloor q/2\rfloor+1$ for its
local index $r$, and use

$$
 K=\lfloor(j-3)/2\rfloor,\qquad a=K-1,\qquad b=K+j+1.
$$

Here $j\ge11$, $a\ge1$, $b\le q-K$ and $a+2j+1\ge q+K$.
These are the index conditions for its approximation and four-row
interpolation, including the injectivity proof. In particular at
least one of the four rational expressions

$$
 E=(t+t^{-1}-6)\big(AW-\Xi H(t)-\Xi^{-1}H(1/t)-J\big)
$$

is nonzero, using $H,J$ for the linked note's polynomials $B,R$.
It has order at least $K-1$ over $Q$. At $P$ the pole order in units
of the pole of $s$ is at most $b+1$. Indeed the degrees of $A$ and
$(t+t^{-1}-6)J$ are at most $b-1,b$, the exponents of $H$ lie
in $[1-b,b]$, and $\Xi=v s^{-d}$. In particular the possible extra
pole of $\Xi^{-1}$ at a pole of $s$ is absorbed by the lower
endpoint $1-b$. Thus

$$
                    C^{2K-2}\le D^{2(b+1)}|E|.
$$

For $j\ge51$ the linked estimates give $|E|<625^{2K-2}$ and
$(b+1)/(K-1)<4$. Hence even $C\ge D^8$ is impossible.
For $11\le j\le50$ the checker evaluates the same four rows
using the two moment sequences in Section 3 of that note. It
substitutes $u=y/(1-y)^2$ by the binomial theorem and takes primitive
integer coefficients $d_i$ of the resulting polynomial. It verifies
the bound of Section 4 in the form

$$
 |E|\le256b\sum_{i=a}^b |d_i|6^i
       <5^{16(2K-2)-2(b+1)} .
$$

This contradicts $C\ge D^{16}$ throughout the mixed range.

### Aligned, $q\ge51$

Use [Sections 2–6 of the aligned argument](../one-wide-row/aligned.md#2-three-rows)
with its $H=q$, $t_0=t$. Write $h=\lfloor q\rfloor$,
$K=\lfloor(h-3)/6\rfloor\ge8$ and $j=h-K$ for its local index
$r$. Use the same derivative cutoff $J$ as in that proof and write
$C_*=256$ for a corner or $2^{23}$ for an edge.

At least one of the three rows at some derivative order $i\le J$
has nonzero transported value $E_i$. To check the nonvanishing
argument, the primitive integral minimal polynomial of $t=s^2$
now has leading and constant coefficients $(DC)^4$. Indeed $t$
is nonreal, $t\bar t=1$, and $t+t^{-1}$ has denominator exactly
$(DC)^4$ by (3) and disjointness. If all the values vanished, the
determinant multiplicity argument there would force
$(DC)^{4(J+1)}$ to divide the odd part of its first coefficient
$T_*$, whereas the first inequality in (9) there already precludes
$C^{4(J+1)}$ for $C\ge C_*$. Our assumption gives $C\ge5^{16}>C_*$.

At $Q$, $E_i$ has order at least $K-i$ in units of (5).
At $P$ the transported polynomial supports lie in $[-j-i,j+i]$,
and $W,\Xi^{\pm1}$ cost at most one pole of $s$. Thus the
Gaussian integer divisibility and size estimates there give

$$
 C^{4(K-J)}
 \le D^{4(j+J)+2}|E_i|
 <D^{4(j+J)+2} C_*^{4(K-J)} .
$$

Here we used the bound at $J$ for every $i\le J$. For $K<128$
the cited finite calculation gives $J\le1$ at a corner and $J=0$
at an edge. For $K\ge128$ it takes $J=\lfloor K/16\rfloor$.
Using $j\le5K+8$ gives

$$
 \frac{j+J+1/2}{K-J}\le
 \begin{cases}
 8 & \text{corner},\\
 97/16 & \text{edge}.
 \end{cases}
$$

Since $256<5^4$ and $2^{368}<5^{159}$, the last size estimate
contradicts $C\ge D^{16}$. This completes the general comparison.

## 5. A second slope of two

Assume only Sections 1 and 2, and set $\ell=2r$. Then
$v=\pm Y^{(4-d)r}$. Grade monomials $s^i v^j$ by
$w(i,j)=(4-d)j-i$. This gives the pole order over $Q$ in units of
$2ru$ at $p^u\parallel Q$. Over $P$, only $s$ contributes.

The [six-multiplier calculation](twice.py) uses a Laurent polynomial
$A(s,v)$ with $A^*=\epsilon A$ and an integer $l=1$ or 2.
Expand the square of Section 2 in $s,v$, using $\Xi=v/s^d$.
The formal square root $W_+$ starts with $F(0)\Xi$, of grade 4.
Each lower grade $j$ follows by subtracting the square so far at
grade $j+4$ and dividing by $2F(0)\Xi$. All coefficients are dyadic.
This gives the expansion of the chosen $W$ at the poles of $Y$,
since the terms have decreasing integral grades, the leading term
is a unit times the specified power, and (5) fixes the branch.

Take the nonnegative grades of $A W_+$, completing the negative
grades by $H^*=\epsilon H$. The checker verifies consistency at
zero, integral coefficients, an even constant coefficient, and
agreement of $H$ and $A W_+$ in every grade above $-l$.
Put

$$
 E=(A W-H)/2,\qquad
 h=\max(1+\deg_s A,\deg_s H),\qquad
 N=(W_{\max}\|A\|_1+\|H\|_1)/2.
$$

The value $E$ is real or purely imaginary. It is integral at 2,
since $W$ is even and conjugate pairs in $H$ contribute twice a
real or imaginary coordinate of odd denominator. At a pole of $s$
over $P$, the coefficient of $s^h$ in the numerator reduces to

$$
 [s^{h-1}]A\cdot(W/s)-[s^h]H .
$$

For each of (4) and both signs in (6) the checker excludes
divisibility of this coefficient by the square of a split prime
at that place. Thus $E\ne0$. At both places over $Q$ the order
is at least $l$ in the grade units. Consequently

$$
                    C^{2l}\le N D^{2h}.
$$

| Pairing | $d$ | $l$ | $h$ | $N$ | Lower bound $D_0$ for $D$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mixed | 0 | 2 | 4 | 269388 | 5 |
| Mixed | 1 | 1 | 2 | 772 | 5 |
| Aligned corner | 0 | 1 | 2 | 8 | 5 |
| Aligned corner | 1 | 1 | 2 | 10 | 5 |
| Aligned edge | 0 | 1 | 3 | 513 | 17 |
| Aligned edge | 1 | 1 | 2 | 513 | 5 |

For the improved floor, $d=0$ puts the two exceptions in the
same pair, hence both on edges in that line. At a prime of $P$
the ordinary offsets are squares modulo the prime and include
two in ratio $\pm2$. Thus the prime is $1\bmod8$ and at least 17.

If $\alpha\ge16$, then (2) gives $D^{60}\le25 C^{14}$.
Combining the inequalities would give
$D^{60l-14h}\le25^l N^7$. In every line $60l>14h$ and the
reverse strict inequality holds already at $D_0$.
This proves the slope-two claim.

## Reproduction

Run the following exact arithmetic calculations from the repository
root with Python 3.11 or newer and the standard library.

~~~sh
python3 -B research/near-full/verify.py
python3 -B research/near-full/twice.py
~~~

For the upstream finite parts see the reproduction instructions
in the [four-pair](../two-wide-full/), [mixed](../one-wide-row/mixed.md)
and [aligned](../one-wide-row/aligned.md) notes. The last two are
only needed for the larger-slope arguments in Section 4.
