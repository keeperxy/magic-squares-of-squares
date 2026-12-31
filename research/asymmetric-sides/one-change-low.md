# One sign change through side slope 39

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the seven-root hypotheses and the one-change orientation of
[the two partial sides](README.md#1-separating-the-two-supports).
Write $A=p^g$, $B=q^h$, $\rho=2k/g-1$ and $\sigma=2\ell/h-1$.
Thus lines 1 and 3 agree, $A>2B^4/5$, and the
[partial-side estimate](../progression-extension/partial.md)
gives $\rho\ge2$. Both these facts only use the seven roots
and $z_3<x$.

**Theorem.** If $2\le\rho\le39$, then $A<2^{23}$.

The [full exclusion](one-change.md) uses this bound and deals
with the remaining slopes.

## 1. One square root

Use the [discriminant](unbounded.md#2-a-discriminant-with-a-second-order-error)
with
$$
 T=u=1/(w_1w_3),\quad R=X=w_1/w_2,\quad v=w_2/w_3,\qquad
 W=\frac{(1+R^2-R^2T^2)v}{RT}-3.
$$
At the chosen places the orders of $T,R,v$, divided by $g$ or
$h$, are $(1,\rho,0)$ and $(0,1,\sigma)$ respectively.
The opposite places have negated orders. These are units
elsewhere, and
$$
 \bar W=-W,\quad
 (TRW)^2=1-T^2+R^2(1+6T^2+T^4)+R^4(-T^2+T^4).
$$
Hence $W$ is integral away from $p,q$ and a unit at either
place over $q$, since $\sigma>1$ and $q\ge7$. Let $Z$ be
one of $\pm W$ such that at the chosen place over $p$,
$TRZ$ equals the power-series square root of the displayed
polynomial with constant term one. Such a sign exists since
the series has only dyadic denominators and converges there.

## 2. Forms and orders

Use [the list of integer vectors](one_change_low.json). Each
row specifies a closed interval $[l,m]$, the parameters $d,n,e$,
and a list of pairs $(\epsilon,\mathbf c)$ with $\epsilon=\pm1$.

| $[l,m]$ | $d$ | $n$ | $e$ | Number of vectors |
|---|---:|---:|---:|---:|
| $[2,3]$ | 4 | 2 | 2 | 1 |
| $[3,5]$ | 7 | 1 | 2 | 1 |
| $[5,7]$ | 7 | 1 | 2 | 2 |
| $[7,10]$ | 11 | 1 | 3 | 2 |
| $[10,14]$ | 11 | 1 | 3 | 1 |
| $[14,20]$ | 21 | 1 | 5 | 1 |
| $[20,28]$ | 27 | 1 | 7 | 3 |
| $[28,33]$ | 22 | 1 | 7 | 3 |
| $[33,39]$ | 26 | 1 | 9 | 3 |

Each vector forms a linear combination $F$ of the following
columns in the indicated order.
$$
          Z^b\big(T^i R^j+\epsilon(-1)^b T^{-i}R^{-j}\big).
$$
First take $b=0,1$. For each $b$ decrease $j$ from $n-b$
in steps of two while $j\ge0$, and for each $j$ increase $i$
from $-d+b$ to $d-b$ in steps of two. At $j=0$ omit $i<0$.
At $i=j=0$ omit the column if $\epsilon(-1)^b=-1$ and
otherwise take just $Z^b$. Thus $\bar F=\epsilon F$.

For either endpoint $t=l,m$ the [checker](one_change_low.py)
multiplies by $T^d R^n$ and expands $TRZ$ by the binomial
series. All exponents after expansion are nonnegative, by
the chosen supports. The checker verifies that the coefficient
of every $T^a R^c$ with
$$
                         a+tc<d+tn+e
$$
is zero. This finite truncation is exact since the polynomial
under the square root minus one has strictly positive weights.
By linearity of the weights every nonzero term satisfies
$a+\rho c\ge d+\rho n+e$ throughout the interval. Therefore
the order of $F$ at each place over $p$ is at least $eg$.
At each place over $q$ its order is at least $-nh$ directly
from $|j|\le n$. All other finite orders are nonnegative.

## 3. A nonzero value and the real bounds

Modulo three each $w_i$ lies in the field of nine elements
and has norm $-1$. Indeed the denominators are supported at
$p,q\ge7$. The checker enumerates all $4^3$ triples of such
elements, computing $T,R,v,W$ in this field. For either sign
of $Z$, at least one $F$ on each interval is nonzero modulo
three for each triple. Thus one may take $F\ne0$.

At both real embeddings,
$$
  |w_i|^{\pm1}<3147/1000\ (i=1,2),\quad
  |w_3|^{\pm1}<2415/1000,\quad
  |T|^{\pm1}<8,\qquad |R|^{\pm1}<6 .
$$
The first two bounds follow from $z_i<\sqrt2x$ and $z_3<x$.
The bound for $R$ follows from
$(R+R^{-1})/2\le(2y_1y_2+z_1z_2)/x^2<3$ using
$z_1^2+z_2^2<2x^2$. The discriminant identity gives
$$
 W^2=(T^{-2}-1)R^{-2}+T^{-2}+6+T^2+(T^2-1)R^2
       <2\cdot64\cdot36+2\cdot64+6<70^2 .
$$
Writing $F$ as a sum of individual terms $cT^i R^j Z^b$,
we thus have the same bound at both embeddings,
$$
  |F|\le C=\sum |c|(3147/1000)^{|i-j|+|j|}
                         (2415/1000)^{|i|}70^b .
$$
Every vector in the list satisfies
$$
  4e>n,\qquad C^4(5/2)^n<2^{23(4e-n)}
$$
by the rational arithmetic check. For the nonzero form the
norm bound is $A^e\le B^n C$. Hence
$$
    A^{4e-n}<(5/2)^n C^4<2^{23(4e-n)},
$$
which proves the theorem.

Run `python3 -B one_change_low.py` next to the JSON file.
Only the standard library is needed.
