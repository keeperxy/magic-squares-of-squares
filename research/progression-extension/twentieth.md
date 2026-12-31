# A strict one-twentieth bound for two side gcds

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [two-side setting](two-sides.md). The root $x=p^k q^j$
of either of the two largest coefficient corners of a primitive
grid of nine distinct positive squares has exactly two distinct
prime divisors. Suppose the progression gcds of its two incident
sides are $A=p^a>1$ and $B=q^b>1$, respectively.

**Theorem.** At every height,
$$
                       \min(a/k,b/j)<1/20 .
$$
If the pair of lines primitive at $p$ has the same relative
sign at both primes, then $a/k<1/20$ independently of $b/j$.
The analogous assertion holds upon exchanging the sides.
With two sign changes the [follow-up proof](both-sides.md) also
bounds the larger fraction by $\max(a/k,b/j)<2/9$.

Write $P=p^k$, $Q=q^j$, $M=AB$, $\rho=2k/a-1$ and
$\sigma=2j/b-1$. The [trace bounds](partial.md) give
$\rho,\sigma\ge2$ and exclude agreement for both pairs.
Keep $t,W,X,Z,Y,e,f,D$ from [the earlier proof](two-sides.md).
Here $X=t^{-1}$ and $Z=Y^{-1}=t/w_3^2$.
The two sign cases use different pairs of orders for $X,Z$.

## 1. Two changes, at least one slope at most 23

Assume $\rho,\sigma\le39$. If both are at most 23 use the
[earlier proof](two-sides.md). For
$2\le\rho\le23\le\sigma\le39$ use precisely its columns and
verification on four more rectangles, with all four choices of
signs in each. We may exchange the sides before choosing the
orientations. The first array in the [data](two_changes.json)
contains the sixteen new rows. These prove $M<2^{18}$.

## 2. Two changes, both slopes in $[23,39]$

Here we use the common square root suggested by Uwe Schwarz's team
for the seven incident roots. It gives a smaller certificate on this
rectangle. With $\delta,\epsilon\in\{1,-1\}$ put
$$
   J=\epsilon(w_2+\delta/w_1)/w_3,\qquad
   J^2=\frac{1+6XZ+X^2Z^2}{1+X^2}+2\delta Z .
$$
Over $p$ the term $w_2/w_3$ is a unit and $1/(w_1w_3)$ has
positive order. Over $q$ their roles are reversed. The displayed
identity forces the unit terms to reduce to $\pm1$, so one can
first choose $\epsilon$ and then $\delta$ to select the square
root with constant term 1 at **both** places.

Conjugation takes $J$ to $\delta J/Z$. Use the rational columns
$$
        J^i\big(t^rY^l+\delta^i t^{-r}Y^{i-l}\big),
        \quad i=0,1,\quad 0\le r\le27,\quad i-1\le l\le1 .
$$
When $r=0$ require $2l\ge i$, and take the constant column
only once. Use lexicographic order on $(i,r,l)$. The second
array in the data gives three vectors for $\delta=-1$ and three
for $\delta=1$. The [verifier](two_changes.py) checks the same
interpolation test as before. Multiply by $X^{27}Z$ and check
the substitutions $X=4T$, $Z=4zT^m$ for $m=23,39$ through degree
$L-1$ where $L=9+27+m$ and $1\le z\le1+\lfloor(L-1)/m\rfloor$.
Each vector gives an integer divisible by $M^9$.

Since $w_1^{-1},w_2<\sqrt3+\sqrt2$, the numerator of $J$ has
absolute value below 7. A single term $J^it^rY^l$ is bounded
in absolute value by $7^i6^{|r-l|}3^{|2l-i|}$. The verifier
uses this for both terms with their own exponents. Each sum of
bounds weighted by the absolute coefficients is below $2^{145}$.
For nonvanishing it takes all triples $w_i$ of norm $-1$ modulo
3, with either sign of $w_3$ already allowed, which absorbs the
possible sign $\epsilon$. For both $\delta$, each of the 20
resulting tuples $(t,Y,J)$ has a nonzero value on at least one
vector. Thus $M<2^{18}$ here too.

For §§1–2 the finite complement is exactly the earlier
[prime-power calculation](two-sides.md#5-the-finite-complement)
extended to $3a/2\le k\le20a$ and $3b/2\le j\le20b$.
No trace gives the required integer square.

## 3. One change, a bound for the other slope

Suppose now that lines 2 and 3, primitive at $p$, have the same
relative sign at $p$ and $q$. Assume $k\le20a$. By the
[trace bounds](partial.md) and [norm bounds](sign-norm.md),
$$
    8a\le k,\quad \rho\le39,\quad B>2A^4/5,\quad
    B^{(\sigma-1)/2}=Q/B<8(P/A)^2\le 8A^{38}.
$$
Hence $\sigma<24$. Otherwise $B^{23}<64A^{76}$, impossible
since $7^{16}>64(5/2)^{23}$.

In the order table of the norm bounds replace only the place
above $p$ by its conjugate. The orders of $w_1,w_2,w_3$ are
$(-k+a,-k,-k)$ above $p$ and $(j,b-j,-j)$ above $q$.
The resulting normalized orders are

| Place | $X$ | $Z$ | $W$ | $U=ZW=(w_2/w_3)^2$ |
|---|---:|---:|---:|---:|
| over $p$, divided by $a$ | $1$ | $\rho$ | $-\rho$ | $0$ |
| over $q$, divided by $b$ | $\sigma$ | $1$ | $1$ | $2$ |

At both places $e,f$ are units by
[the square identities](two-sides.md#2-two-series-variables).
Choose their global signs for constant terms $\sqrt2,1$
respectively above $q$. Only this place needs a series expansion.

## 4. One change, a bound for $A$

Use columns consisting of
$$
      (\sqrt2)^c t^r U^l W^i e^u f^v
$$
and their conjugates. For $s=u+v$, conjugation introduces
$(-1)^c$ and takes $(r,l,i)$ to $(s-r,-s-l,s-i)$, because
$w_3^2=tW/U$. For a fixed triple use one term only, with $c=0$.
The [data](single_change.json) specify an interval for $\sigma$,
a target $g$, the list of columns $(r,l,i,u,v,c)$ and a list
of integer coefficient vectors. The last three indices are binary.

Take $d=\max|r|$ and $h=\max(-2l-i)$ over **both** terms of
all columns. Every term has $|i|\le1$, so at $p$ each vector
has normalized order at least $-d-\rho$, independently of $l$.
This is the benefit of using $U$.

At $q$ take $V=Z/W$ with constant term 1, so that
$$
 V=\frac{1+6XZ+X^2 Z^2}{1+X^2}-Z^2/V,\qquad
           U=Z^2/V,\quad W=Z/V.
$$
Thus the factor $t^r U^l W^i$ becomes
$X^{-r}Z^{2l+i} V^{-l-i}$. The
[interpolation check](single_change.py) multiplies the full sum
by $X^dZ^h$, uses $X=4zT^m$, $Z=4T$ for each endpoint $m$
and checks vanishing below $L=md+h+g$ for
$1\le z\le1+\lfloor(L-1)/m\rfloor$. This proves normalized order
at least $g$ by the same coefficient argument as in
[the earlier proof](two-sides.md#3-integer-values-with-large-divisors).
The parameters are

| $\sigma$ | $g$ | $d$ | $h$ | Columns | Vectors |
|---|---:|---:|---:|---:|---:|
| $[2,4]$ | 16 | 6 | 20 | 386 | 3 |
| $[4,8]$ | 14 | 4 | 18 | 237 | 3 |
| $[8,24]$ | 18 | 3 | 24 | 243 | 3 |

For nonvanishing reduce the three norm $-1$ elements and both
midpoint choices modulo 3 as before. This gives 64 tuples
$(t,U,W,e,f)$. At least one vector on the relevant interval
gives a nonzero value $G$ on each tuple. Since the values are
rational and integral away from $pq$,
$$
                       B^g\le A^{d+\rho}|G|.
$$

For the real check put $R=3147/1000$, $S=2415/1000$. Then
$w_1^{\pm1},w_2^{\pm1}<R$, $w_3^{\pm1}<S$ since
$\sqrt3+\sqrt2<R$, $\lambda<S$. Also $|E|,|F|<3465/1000$
since $2\sqrt3<3465/1000$. Factoring out
$(\sqrt2)^c E^u F^v$ leaves the positive factor
$w_1^{i-r} w_2^{r+2l+i} w_3^{-2l-s}$ and, when there are two
terms, $(-1)^c$ times its reciprocal. The positive factor and
its reciprocal are bounded by
$$
                  K=R^{|i-r|+|r+2l+i|} S^{|2l+s|}.
$$
Hence the verifier uses $K+(-1)^c/K$ for the pair and $K$ for
a single term, including the common factors with the above bounds
and $\sqrt2<1415/1000$. Let $C$ be the maximum sum of column
bounds weighted by absolute coefficients on one interval. The
verifier checks
$$
             4g-d-39>0,\qquad C(5/2)^g<512^{4g-d-39}.
$$
Since $B>2A^4/5$ and $\rho\le39$, this proves $A<512$.

## 5. One change, the remaining prime powers

The pair primitive at $q$ has a sign change. By
[the trace argument](partial.md#2-two-relative-sign-patterns),
with $n=2k-a$, $D_0=p^n$, there are integers $u,v$ with
$$
 u^2-2v^2=D_0^2,\quad D_0<u<4D_0,\quad p\nmid uv,\quad B^2\mid v.
$$
For each $A=p^a<512$ and $8a\le k\le20a$ take a generator
$\alpha$ of norm $p$ in $\mathbf Z[\sqrt2]$. The
[finite verifier](single_change.gp) finds and checks one for
every required prime. Multiply $\alpha^n$ by a power of
$\lambda^2$ to obtain $\beta$ with
$\lambda^{-1}<\beta/\sqrt{D_0}<\lambda$. For
$\beta=x_0+y_0\sqrt2$, $x_0>0$, this bound is equivalent
to $2|y_0|<x_0$.

At the two places over $p$, both $u+v\sqrt2$ and $\beta^2$
have orders $2n,0$ in some order. We may conjugate the former
to match them. The quotient is a positive unit of norm one, so
$$
                u+v\sqrt2=(\beta\lambda^i)^2 .
$$
Here $|i|\le2$, since $|\log((u+v\sqrt2)/D_0)|<3\log\lambda$
by $\cosh(3\log\lambda)>4$. Write
$\beta\lambda^i=c+d\sqrt2$. Then $\gcd(c,d)=1$, since its norm
is $\pm p^n$ and it is a unit at one place over $p$.
Consequently $B^2$ divides $c$ or $d$. Factor both absolute
values, verify the primes and products, and for each prime
$q\equiv\pm1\bmod8$ of multiplicity $m$ test
$5q^{\lfloor m/2\rfloor}>2A^4$. No case passes. This proves
the single-change assertion, and together with §§1–2 proves
the theorem.

## Reproduction

Run the earlier verifier and the three supplementary checks
with standard Python, assertions enabled, and PARI/GP.

~~~sh
python3 -B two_sides.py
python3 -B two_changes.py
python3 -B single_change.py
gp -fq -s256M single_change.gp
~~~

For the earlier output see [its reproduction section](two-sides.md#reproduction).
The new two-change lines count vectors and give the bit lengths and
orders as in that proof. The two common-root lines give the sign,
columns, vectors, bit length and tuples. The finite line gives the
cutoff, last slope, primes, pairs, traces, integral traces and square
hits. Each single-change line gives the interval, $g,d,h$, columns,
vectors, bit length and tuples. The last line counts powers $A$,
choices $(A,k)$, traces and survivors.

~~~

2 4 23 39 4 122/8 124/8 124/8 122/8
4 8 23 39 6 174/11 175/11 175/11 174/11
8 15 23 39 8 208/12 208/12 208/12 208/12
15 23 23 39 6 193/11 191/12 191/12 193/11
common -1 138 3 145 20
common 1 138 3 145 20
finite 262144 39 1966 8363 10310304 28303 0
2 4 16 6 20 386 3 129 64
4 8 14 4 18 237 3 91 64
8 24 18 3 24 243 3 163 64
49 685 1615 0
~~~
