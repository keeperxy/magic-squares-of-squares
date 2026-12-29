# A unit-orbit exclusion on every triangle of corners

**2026-12-29. Proposed AI-generated proof, unrefereed.**
This argument uses the computer-assisted
[two-index lemma](two-indices.md). No bound on heights, number
of primes, exponents, or progression gcds is assumed.

Join any two of the four coefficient corners, including opposite
corners. Every one of these six edges is a three-term progression
of squares. At a corner of root $x$, the edge to a root $a$ with
midpoint root $y$ gives the Pell element $a+\sqrt2 y$. Say that
two edges **match at $x$** when the corresponding elements are in
one orbit under conjugation and multiplication by norm-one units
of $\mathbb Z[\sqrt2]$. Signs are allowed.

**Theorem.** In a proper grid of nine squares the following hold.

1. In every triangle on three of the four corners, at most **one**
   vertex has its two triangle edges matching there.
2. The two endpoints of a side cannot both match that side to
   their respective diagonals.

The first assertion compares two moves with a common target
endpoint, the second two moves with a common target midpoint.
The order of the four roots is arbitrary.

## 1. Two necessary squares

Take two corners of positive roots $x,a$ with midpoint $y$.
Suppose each endpoint matches this edge to another. At $x$ the
target has a signed endpoint and positive midpoint
$$
      z=\epsilon U_m a+2V_m y,\qquad
      w=U_m y+\epsilon V_m a,                                \tag{1}
$$
where $q=3+2\sqrt2$, $q^m=U_m+V_m\sqrt2$, $m>0$ and
$\epsilon=\pm1$. Indeed the allowed signs and conjugation
permit replacing each positive element divided by $x$ by its
inverse, which negates its endpoint. Inverting both if necessary
makes the unit exponent positive, since a zero exponent would
repeat a corner. At $a$ the formula holds with $x,\delta,n$
in place of $a,\epsilon,m$.

For a line $L a+M x=N y$ with integral coefficients the quantity
$2(L^2+M^2)-N^2$ must be a square, since $x^2+a^2=2y^2$
makes it $((M a-L x)/y)^2$.

* For a common midpoint (the two diagonals), subtracting
  the two midpoint formulas gives the necessary square
  $2(V_m^2+V_n^2)-(U_m-U_n)^2=2U_mU_n-2$.
* For a common target endpoint, opposite target signs would
  give $2(U_m^2+U_n^2)-4(V_m+V_n)^2=4(1-2V_mV_n)<0$.
  Thus the two signed endpoints agree. Subtracting gives
  the necessary square $4(1+2V_m V_n)$.

In both cases $m=n$ would force $a=x$. Interchange the two
starting corners to ensure $m>n$. By the
[two-index lemma](two-indices.md), $m=n+1$.

## 2. A forced rational point

Take $(r,s)=(V_m,V_n)$ for a common midpoint and
$(r,s)=(U_m,U_n)$ for a common endpoint. Respectively
$U_m-U_n=V_m+V_n$ and $2(V_m-V_n)=U_m+U_n$.
In either case (1) gives
$$
             r(-\epsilon a/y)+s(\delta x/y)=r+s .
$$
The two signed ratios are on the circle of squared radius two.
The point $(1,1)$ is excluded by distinctness. The other
intersection has first coordinate positive and second negative,
since $r>5s$ by the explicit powers of $q$. Thus
$\epsilon=\delta=-1$ and, after a common rational scaling,
$$
            a=r^2+2rs-s^2,\quad x=r^2-2rs-s^2,\quad
            y=r^2+s^2 .                                      \tag{2}
$$

For a common midpoint put $z=U_m y-V_m a$. This is the center
root after scaling. The opposite side midpoint must square to
$$
                         F_0=2z^2-y^2.
$$
For a common endpoint put $z=2V_m y-U_m a=2V_n y-U_n x$.
If $x,a$ are opposite corners, then $z^2<2y^2$ is necessary.
But $x/y<1$ and $2V_n-U_n\ge7$ for $n\ge2$ by the recurrence.
For $n=1$, $x/y=89/149$ and $z/y=4-3x/y>\sqrt2$ as well.
Hence $x,a$ must be neighboring corners. The remaining corner
then requires one of
$$
                   F_+=z^2+a^2-x^2,\qquad F_-=z^2-a^2+x^2
$$
to be a square. All $F$ are integers in normalization (2), and
rational squares that are integers are integer squares.

## 3. A short gap between squares

Put $t=q^n$, $d=\sqrt2$, and write $\operatorname{Tr}$ for
the trace from $\mathbb Q(\sqrt2)$. In each row set
$T=\operatorname{Tr}(c_3 t^3+c_1 t)$.
With (2), direct expansion gives
$$
                     F-T^2=\operatorname{Tr}(c_2 t^2)+c_0
$$
with coefficients

| $F$ | $c_3$ | $c_1$ | $c_2$ | $c_0$ |
|---|---|---|---|---:|
| $F_0$ | $(7+5d)/8$ | $(-7-7d)/8$ | $6+4d$ | 4 |
| $F_+$ | $(7+5d)/4$ | $(21+5d)/4$ | $32+32d$ | $-64$ |
| $F_-$ | $(7+5d)/4$ | $(-43-27d)/4$ | $-224-160d$ | $-64$ |

For example, one can use
$U_n=(t+t^{-1})/2$, $V_n=(t-t^{-1})/(2d)$ and replace $t$ by
$qt$ for $m$. The trace uses $\bar t=1/t$.
For $n\ge5$ we have $t>6000$, $T>t^3$ and
$0<|F-T^2|<500t^2$ directly from the table. Thus
$0<|\sqrt F-T|<1/8$, impossible since $8T$ is an integer.

For $1\le n\le4$ the following are the exact positive remainders
$F-\lfloor\sqrt F\rfloor^2$ from (2) and the displayed $F$.

| $n$ | $F_0$ | $F_+$ | $F_-$ |
|---:|---:|---:|---:|
| 1 | 400 | 1083 | 628 |
| 2 | 13456 | 89088 | 29172 |
| 3 | 456976 | 3028480 | 36948643 |
| 4 | 15523600 | 102881280 | 10212502683 |

This finishes both exclusions.
