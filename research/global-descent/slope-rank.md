# A square forces rank at least 318 on the slope Jacobian

**2026-12-27. Proposed theorem, unrefereed.** This strengthens
[Long's rank-312 argument][L] on the same genus-321 curve. It applies
at every height, with no assumption on the Gaussian rank, on the ranks
of the directional triples or on a height conjecture. The additional
classes come from the **two points at infinity** of the monic octics.
An explicit polynomial norm computes their logarithms at 3 even at
bad reduction.

See [the combined theorem](README.md) for the stronger all-height
bound using additional families of elliptic factors.

## Theorem

Write the squared entries in coefficient order as $E+ih u+jh v$
with $E=e^2$, nonzero $h$ and coprime integers $u,v$. Assume all nine
entries are distinct positive integer squares with primitive roots.
Put

$$
 S=\{\pm u,\pm v,\pm(u+v),\pm(u-v)\},\qquad
 C:\quad \mathbb Q(T)\big(\sqrt{1-cT}:c\in S\big),
$$

where $C$ denotes the smooth projective curve with that function
field. Then for $J=\operatorname{Jac}(C)$,

$$
 \dim_{\mathbb Q_3}\operatorname{span}_{\mathbb Q_3}
      \log_3 J(\mathbb Q)\ \ge\ 318,
 \qquad \operatorname{rank}J(\mathbb Q)\ge318.
 \tag{1}
$$

The lower bounds are **320** if $3\nmid uv$. They are also 320
if $9\mid uv$ and $9\mid h$. Section 4 gives a more precise test
on the individual factors. In particular at most three dimensions
of regular differentials on $C$ can annihilate the rational group
at 3, at most one in the two stronger cases.

These are necessary conditions. Even rank 321 or greater is possible
as far as this argument goes. A verified rank upper bound below
the applicable threshold rules out the slope, with no search over
the center.

## 1. The known classes, now at 3

The eight classes $1-cT$ are independent even over
$\overline{\mathbb Q}(T)$ by their distinct simple zeros.
The cover has degree 256 and nine branch points including infinity,
each of inertia two. Thus $g(C)=321$. For each subset $I\subset S$
of size at least three, use the quotient

$$
 D_I:\quad Y^2=f(T)=\prod_{c\in I}(1-cT),
 \qquad g_I=\left\lfloor (|I|-1)/2\right\rfloor .
$$

As in [Long][L], pullback on Jacobians is injective up to finite
kernel (compose with pushforward) and preserves independence of
logarithms. Its image has sign character $\prod_{c\in I}\epsilon_c$
because the hyperelliptic involution acts by negation. Distinct
characters give independent subspaces.

Modulo 3, if $3\mid e$ then the sum of each opposite pair of squares
is zero, forcing all roots divisible by 3. Thus $3\nmid e$. For a
unit center every opposite sum is $2\bmod 3$, forcing both entries
to be $1\bmod 3$. Consequently $3\mid h$ and $h/E\in3\mathbb Z_3$.
We may negate or exchange the two steps and divide the labels by
a 3-adic unit, multiplying the parameter by that unit. Use labels
$\{\pm s,\pm1,\pm(1+s),\pm(1-s)\}$ with

$$
 s=u/v=3w \quad\text{or}\quad s=u/v=1+3w,
 \qquad t=hv/E=3z\ne0,\qquad w,z\in\mathbb Z_3 .
$$

Here $v$ was chosen to be a unit and the sign of $u$ chosen if
necessary. In either chart $w\ne0$ by distinctness. These rational
changes do not change the curve or the rank.

On every $D_I$ take $Q_0=(0,1)$ and the two points above $T=\pm t$
with $Y\equiv1\bmod3$. Write $L_j(t)$ for the pairing of the
logarithm of $[Q_t-Q_0]$ with $T^j\,dT/Y$ for $0\le j<g_I$.
With $f(T)^{-1/2}=\sum b_kT^k$, $b_0=1$, all $b_k\in\mathbb Z_3$,
we have

$$
 L_j(t)=\sum_{k\ge0} b_k\,\frac{t^{k+j+1}}{k+j+1}.
 \tag{2}
$$

We also use (2), with opposite sign, in the disk at $(0,-1)$
and for arguments of positive valuation in finite extensions.
For clarity, the local charts at $(0,\pm1)$ are smooth over
$\mathbb Z_3$ since $2Y$ is a unit. The Abel–Jacobi map based at
the respective point extends there to the Néron model by the
[Néron mapping property][N]. The formal neighborhood maps into
the formal group, also on points over the maximal ideal of any
finite extension by base change of this morphism. The invariant
differential pulls back to the stated curve differential, so its
logarithm pairing is the primitive with zero constant. Formal
logarithms converge on the maximal ideal in characteristic zero.
After an overall scalar, integration of integral homogeneous terms
of degree $n-1$ introduces at worst a denominator $n$. Additivity
or multiplication into a smaller neighborhood identifies this with
the abelian logarithm. This uses no good-reduction hypothesis on
the Jacobian. Compare [Long's disk argument at 2][L] and
[Stoll, §3][St].

For genus at least two take the rows
$A=(L(t)-L(-t))/(2t)$ and $B=(L(t)+L(-t))/t^2$. For genus three
their coordinates, modulo 9, are

$$
 A\equiv(1+b_2t^2/3,\ b_1t^2/3,\ t^2/3),
 \qquad B\equiv(b_1,1,0).
 \tag{3}
$$

For genus two keep the first two columns. This follows by parity
in (2), since $n-1-v_3(n)\ge2$ for odd $n\ge5$ and
$n-2-v_3(n)\ge2$ for even $n\ge4$. Hence the first two columns
are independent modulo 3. For genus one $L_0(t)/t$ is a unit.
This gives the known 312 dimensions simultaneously at 3.

| $\lvert I\rvert$ | Number | Genus | Dimensions so far per factor |
| --- | ---: | ---: | ---: |
| 3 or 4 | 126 | 1 | 1 |
| 5 or 6 | 84 | 2 | 2 |
| 7 or 8 | 9 | 3 | 2 |

## 2. A logarithm from a norm at infinity

Use the reciprocal coordinate $X=1/T$, $y=X^4Y$. Each genus-three
curve becomes

$$
 y^2=F(X)=\prod_{c\in G\setminus\{d\}}(X-c),\qquad
 G=\{0,\pm s,\pm1,\pm(1+s),\pm(1-s)\}.
$$

The label $d$ is the omitted label, with $d=0$ for the eight-element
subset. The two points at infinity $\infty_\pm$ have $Y=\pm1$.
Use the rational class $D=[\infty_+-\infty_-]$. Write
$\alpha_j=2\langle\log_3 D,T^j\,dT/Y\rangle$.

Let $a\in\{-1,0,1\}$ be congruent to $d\bmod3$. Put

$$
 P=2(X-a)^6-1,\qquad Q=2(X-a)^2,\qquad N=P^2-Q^2F.
$$

Every residue occurs three times among the nine labels. Thus
$F\equiv (X^3-X)^3/(X-a)\pmod3$, and with $x=X-a$ this becomes
$x^2(x^2-1)^3$. It follows that $N\equiv1\pmod3$ and $\deg N\le11$.
We claim

$$
 \boxed{\quad \alpha_j=
 \sum_{n\ge j+1} b_{n-1-j}\,[X^n]\,\frac{\log N(X)}{3} .\quad}
 \tag{4}
$$

Use the 3-adically convergent log series at 1. Its nonconstant
coefficients are unchanged by dividing $N$ by its constant term.

Indeed let $m=\deg N$. Each finite root $X_i$ has negative
valuation since the constant term is a unit and all other terms
are divisible by 3. Above it the zero of $P+Qy$ is at
$y=-P/Q$, with $T_i=1/X_i$ of positive valuation and $Y\equiv-1$
in the residue field. The other conjugate factor is nonzero
there. Counting roots with multiplicity, the divisor of $P+Qy$ is

$$
 \sum_{i=1}^{m} Q_i+(6-m)\infty_- -6\infty_+ ,
$$

where $Q_i$ are these points. The pole at $\infty_+$ has order
six by the leading terms. Hence $\sum_i[Q_i-\infty_-]=6D$.
Pair with the logarithm and use (2) on the negative sheet.
Since $N(X)/N(0)=\prod_i(1-T_iX)$, its logarithm has coefficient
$-\sum_i T_i^n/n$ at $X^n$. This proves (4), including the factor
of 3. All sums converge, and (4) has integral values since
$\log N$ is divisible by 3.

## 3. Exact calculation modulo 9

For fixed chart and omitted label the expressions in (4) are
restricted power series in $w$ over $\mathbb Z_3$, that is, their
coefficients tend to zero 3-adically. Indeed $N=1+3M$ with
$M\in\mathbb Z[w,X]$, and the $k$th log term after division by 3
has valuation at least $k-1-v_3(k)$. Each term needs only finitely
many coefficients $b_i$, integral polynomials in $w$ over
$\mathbb Z_3$. Thus the following reductions are **coefficientwise**
in $w$, even when $w$ is a multiple of a high power of 3.

| $s$ | $d$ | $\alpha_0$ | $\alpha_1$ | $\alpha_2$ |
| --- | --- | ---: | ---: | ---: |
| $3w$ | $s$ | $3w$ | $4$ | $-3w$ |
| $3w$ | $1$ | $2$ | $1$ | $3$ |
| $3w$ | $1+s$ | $2$ | $1-3w$ | $3-3w$ |
| $3w$ | $1-s$ | $2$ | $1+3w$ | $3+3w$ |
| $1+3w$ | $s$ | $-2-3w$ | $-1+3w$ | $-1-3w$ |
| $1+3w$ | $1$ | $-2$ | $-1+3w$ | $-1+3w$ |
| $1+3w$ | $1+s$ | $-1-3w$ | $-1+3w$ | $4$ |
| $1+3w$ | $1-s$ | $0$ | $0$ | $-3w$ |

Here is an exact reproduction of the table using polynomial
arithmetic. It also specifies the finite calculation without
requiring any Jacobian software. In the first line use the
integer polynomials above before passing to residues. All
subsequent lines are over $(\mathbb Z/9)[w]$.

~~~text
M = (N - 1) / 3
R = M + 3*M^2 + 3*M^3
f_i = coefficient of X^(8-i) in F, for 0 <= i <= 8
b_0 = 1
for k = 1,...,32:
    b_k = 4 * sum(f_i * b_j * b_l for i+j+l=k, 0<=i<=8, 0<=j,l<k)
for j = 0,1,2:
    alpha_j = sum(b_(n-1-j) * coefficient(R,X^n) for n=j+1,...,33)
~~~

Indeed $R\equiv\log(1+3M)/3\bmod9$, using $-3/2\equiv3$ and
$k-1-v_3(k)\ge2$ for $k\ge4$. Its degree in $X$ is at most 33.
The recurrence comes from $f(\sum b_iT^i)^2=1$ and $-1/2\equiv4$.
For example at $s=3w,d=1$ this gives
$(\alpha_0,\alpha_1,\alpha_2)\equiv(2,1,3)$ independently of $w$.

## 4. Independence and the exceptional pair

Let $\Delta_d=\det(A,B,\alpha)$, using rows. It is a restricted
power series over $\mathbb Z_3$ in $w,z$ by (2)–(4). By (3),

$$
 \Delta_d\equiv
 (1+(b_2-b_1^2)t^2/3)\alpha_2+
 (b_1\alpha_1-\alpha_0)t^2/3\pmod9,\qquad b_1=-d/2 .
 \tag{5}
$$

* For $d=s$ in the first chart or $d=1-s$ in the second,
  $\Delta_d\equiv-3w\bmod9$. At $w=0$ the determinant is
  identically zero as a series in $z$. In fact $F$ and $N$ are
  then even, $\alpha_0=\alpha_2=0$, and $B$ has only its middle
  coordinate. This is a polynomial and power-series specialization,
  with no smoothness needed at the degenerate slope. Thus the
  remainder in the congruence is in $9w\mathbb Z_3\langle w,z\rangle$.
  Since $w\ne0$, $\Delta_d\ne0$.
* For $s=1+3w$ the other three rows have $\alpha_2$ a unit,
  so their determinants are nonzero.
* For $s=3w$, in order $d=1,1+s,1-s$, the determinants are
  congruent modulo 9 to
  $$
   3(1-z^2),\qquad 3(1-w-z^2),\qquad 3(1+w-z^2).
  $$
  They coincide **exactly** at $w=0$ by their defining series.
  Thus each pairwise difference is $3w$ times a unit, by the
  same coefficientwise division as above. At most one can vanish.
  If $3\mid w,z$, all three are nonzero.

There is a sharper test for a diagonal omission in this last chart.
Negate $s$ if needed so $d=1+s$. A zero determinant requires
$$
 v_3(s-3)=2v_3(t)-1,\qquad \frac{s-3}{t^2/3}\equiv-1\pmod3 .
 \tag{6}
$$
Indeed, at $w=1$ the octic has roots $-4,-3,\ldots,3$.
The map $X\mapsto-1-X$ fixing $y$ fixes both infinity points
and negates $dX/y$, hence $\alpha_2(1)=0$. The coefficientwise
table gives $\alpha_2/3=(1-w)$ times a unit congruent to one
modulo 3. By (2) the determinant has the exact shape
$\alpha_2+(t^2/3)V(w,z)$ with $V$ integral and restricted,
and (5) gives $V\equiv-1\bmod3$. It follows that
$(1-w)/z^2\equiv1\bmod3$, proving (6).

Negating all labels identifies the factors omitting $d$ and $-d$
over $\mathbb Q$ by $X\mapsto-X$, interchanging the two parameter
values. Hence independence holds in both members of each counted
pair. The eight noncentral omissions give at least six additional
dimensions, or eight in the indicated stronger cases. Together
with §1 this proves (1).

The $d=0$ octic has even $F$ for every slope. Its infinity class
does not supply the missing logarithm by this construction. In the
first chart a vanishing determinant for one of the three unit
omissions has not been ruled out. A zero determinant would only
concern these three classes at 3, and would give no upper bound on
the rational rank.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/slope-jacobian.md
[N]: https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=157
[St]: https://www.mathe2.uni-bayreuth.de/stoll/papers/uniform-bounds-2015-11-25.pdf#page=8
