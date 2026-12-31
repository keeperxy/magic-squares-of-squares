# A common diagonal cannot take a seventh of both prime exponents

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

In a primitive magic square of nine distinct positive squares, take
one of the two largest coefficient corner roots $x=p^kq^\ell$,
with $p,q$ distinct primes. Suppose the opposite corner root $t$
has $G=\gcd(x,t)=p^gq^h$ with $g,h>0$.

**Theorem.** At every height,
$$
                     \boxed{\min(g/k,h/\ell)<1/7.}
$$
In particular $x=G^6$ and $x=G^7$ are impossible. For $G=pq$
this excludes $(k,\ell)=(2,6),(2,7),(3,6)$ and their reversals.

We use the [local expansions from the fifth-share proof](diagonal-fifths.md#1-the-center-and-the-two-local-parameters).
The bound on the shares in that proof is unnecessary here.
The key is to allow **different series at the two primes** when
one of $k/g,\ell/h$ is small. When both ratios are large, we
can instead allow low powers of $T$ paired with high powers of $U$.
The certificate checks eight polynomials and uses no grid search.

## 1. The two ranges

Suppose $k/g,\ell/h\le7$. Both ratios exceed one by the
[full-power exclusion](../full-double-support/). Exchange the
primes if necessary to make $k/g\ge\ell/h$. The following ranges
cover the possibilities.

| Range | $k/g$ at $p$ | $\ell/h$ at $q$ |
|---|---|---|
| Mixed | $(1,7]$ | $(1,3]$ |
| High | $[3,7]$ | $[3,7]$ |

In coefficient order write the roots and parameters as
$$
 \begin{pmatrix}x&d&c\\a&e&f\\z&b&t\end{pmatrix},
 \qquad U=x^2/t^2,\qquad T=t^2/z^2,\qquad X=TU .
$$
By the [corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
all roots are odd, $0<t<x$ and $(x,zc)=1$. We have
$$
\begin{gathered}
          z^2+c^2=x^2+t^2=2e^2,\\
          2a^2=x^2+z^2,\quad 2d^2=x^2+c^2,\qquad
          2b^2=t^2+z^2,\quad 2f^2=t^2+c^2 .
\end{gathered}
$$
Thus $|e|<x$ and the six roots $z,c,a,b,d,f$ have absolute
value below $\sqrt2 x$.
At $r=p,q$ put $n=\operatorname{ord}_r x$ and
$s=\operatorname{ord}_r G$. Thus $U,T$ have orders $2(n-s),2s$.
Both primes are $1\bmod8$ since $c/z,z/a$ reduce to square
roots of $-1,2$ respectively.

Recall the sign choice. Arrange $a/z\equiv d/c$ modulo $p$,
so $a/z\equiv-d/c$ modulo $q$. Indeed at a prime of agreement
$2ad+zc\equiv2zc$ is a unit. Agreement at both would give
$x^2G^2\mid 2ad-zc$ by $(2ad-zc)(2ad+zc)=x^2(2x^2+t^2)$,
whereas $0<|2ad-zc|\le a^2+d^2+(z^2+c^2)/2<3x^2$.
Choose the sign of $e$ and, if necessary, interchange $(z,a,b)$
with $(c,d,f)$ to make $e/t$
agree with $a/z$ at both primes. This works since each of
$e/t,a/z,d/c$ reduces to a square root of $1/2$.

Take $\rho^2=2,\ \iota^2=-1$ locally with
$\rho\equiv z/a,\ \iota\equiv c/z\bmod r$.
Write $R(y)=\sqrt{1+y}$ with constant term one. Then
$$
\begin{aligned}
 a/z&=R(X)/\rho, & b/z&=\epsilon_b R(T)/\rho,
     & c/z&=\iota R(-X-T),\\
 d/z&=\epsilon_d\iota R(-2X-T)/\rho,
     & e/t&=R(U)/\rho, & f/z&=\epsilon_f\iota R(-X-2T)/\rho .
\end{aligned}                                                   \tag{1}
$$
Choose the signs of $b,f$ so all three signs at $p$ are positive.
At $q$, $\epsilon_d=-1$ and the four possible pairs
$(\epsilon_b,\epsilon_f)$ label the forms in each range.

## 2. The required orders

For each range and sign pair we specify a homogeneous integer
form $N$ of degree $2m$. Set $\eta=\iota$ for $(-,+)$ and
$\eta=1$ otherwise. At $r$ write
$$
                      H_r(U,T)=\frac{4N}{\eta z^{2m}}
$$
using (1). These series have rational coefficients integral at
both odd primes, since the coefficients of $R$ can be found
recursively by squaring and dividing by two. They converge since
$n>s>0$. The certificate below
gives the following conditions on every nonzero term $U^iT^j$.

| Range | Prime | Required inequalities |
|---|---|---|
| Mixed | $p$ | $j\ge m,\quad i+j\ge2m+2,\quad 6i+j\ge7m+2$ |
| Mixed | $q$ | $j\ge m,\quad i+j\ge2m+2,\quad 2i+j\ge3m+2$ |
| High | both | $2i+j\ge3m+2,\quad 6i+j\ge7m+2$ |

To see why these conditions suffice, put $y=n/s$. We need
$$
                    j+(y-1)i\ \ge\ my+2\min(1,y-1).           \tag{2}
$$
In the mixed range the respective rows impose (2) at
$y=1,2,7$ and $y=1,2,3$. In the high range the endpoints
$3,7$ suffice. Both sides are affine on each intervening interval.
Multiplying (2) by $2s$ gives
$$
      \operatorname{ord}_r(U^iT^j)\ge2mn+4\min(s,n-s)\ge2mn+4 .
$$
Since $4/(\eta z^{2m})$ is a unit, we obtain
$$
                            x^{2m}(pq)^4\mid N.                \tag{3}
$$

## 3. The finite certificate

Each block of [the data](diagonal-sevenths.txt) starts with its
range, its two signs at $q$ and $m$. A row $w,\ j,\ c_0,c_1,\ldots$
uses a squarefree product $w$ of letters from $a,b,c,d,e,f$,
with $1$ for the empty product. Let $\delta$ indicate the presence
of $e$ and let $\nu$ count the other letters. The row contributes
$$
             \sum_{i=0}^{j-\delta}
                 c_i\,w\, z^{2m-2j-\nu} t^{2j-2i-\delta}x^{2i}  \tag{4}
$$
to $N$. For example the first data row contributes
$58368 z^{12}t^2+29184 z^{12}x^2$.

Upon dividing by $z^{2m}$, each coefficient in (4) multiplies
$U^iT^j$ and the corresponding ratios in (1), using $e/t$
for $e$. Let $a_0,b_0$ count the letters in $abdef,cdf$
respectively. Each $a_0$ is even, and $b_0$ is odd precisely for
$(-,+)$. Thus after multiplying by $4/\eta$ the constant factor
is $2^{2-a_0/2}(-1)^{\lfloor b_0/2\rfloor}$ times the product
of the local signs. In particular the factors at $q$ can change
sign from word to word. This lets us impose the two mixed rows
separately on the same integer polynomial.

The [verifier](diagonal-sevenths.py) checks each inequality by
requiring zero coefficients at all violating indices with
$0\le i\le2m-2$. We justify this finite cutoff.

* In the high range, $i\ge2m-1$ alone implies both inequalities
  since $m\ge4$.
* In the mixed range, for fixed $j<m$, the coefficient of $T^j$
  has the form $A(U)+R(U)B(U)$ with degrees at most $j,j-1$.
  Indeed (4) starts with $i\le j-\delta$, and each power of $T$
  from the five other radicals in (1) brings at most one power
  of $U$. The check gives order at least $2m-1$ in $U$.
  Multiplication by $A-R(U)B$ shows that $A^2-(1+U)B^2$ vanishes
  identically, as its degree is at most $2j\le2m-2$. Since
  $1+U$ has a simple zero, both $A,B$ vanish. Thus $j\ge m$
  for every surviving term. With this bound $i\ge2m-1$ implies
  the remaining inequalities.

For integer arithmetic the verifier substitutes $U=4u,T=4v$
and expands each radical by
$$
           R(4W)=1+\sum_{k\ge1}
                     (-1)^{k-1}\frac{\binom{2k}k}{2k-1}W^k .
$$
The indices being checked are closed under decreasing either
index, so all products can be truncated to them. Every $W$ has
positive total order. To find the forms we used the monomials
in (4) as columns and the required zero coefficients as linear
equations. In the mixed range both signs of the product at $q$
were allowed among the columns. In the high range we kept only
words with positive sign product there. LLL on the integer kernels
gave short vectors. Verification needs only exact substitution.

## 4. Nonvanishing and size

The coefficient sum is odd in every block, so each $N$ is odd.
In (4) the $2j$ factors from $x,t,e$ have absolute value at most
$x$, and the other $2m-2j$ factors have absolute value below
$\sqrt2 x$. Thus $|N|\le B_0 x^{2m}$ with
$B_0=\sum_{w,j,i}2^{m-j}|c_i|$. Run the verifier from the
repository root with Python 3.9 or later.

~~~sh
python3 -B research/partial-double-support/diagonal-sevenths.py
~~~

| Range | Signs | Degree | Terms | Coefficient sum | $B_0$ |
|---|---|---:|---:|---:|---:|
| Mixed | $(+,+)$ | 14 | 321 | 207,313 | 11,602,698,313 |
| Mixed | $(+,-)$ | 14 | 315 | 151 | 1,446,845,996 |
| Mixed | $(-,+)$ | 14 | 321 | 517,183 | 40,567,946,204 |
| Mixed | $(-,-)$ | 14 | 321 | 1,152,381 | 44,586,635,673 |
| High | $(+,+)$ | 16 | 164 | 22,009 | 608,214,361 |
| High | $(+,-)$ | 16 | 165 | 4,451 | 147,302,417 |
| High | $(-,+)$ | 22 | 307 | 3,281,565 | 176,367,743,928 |
| High | $(-,-)$ | 20 | 244 | 112,697 | 216,704,721,878 |

All eight bounds are below $(17\cdot41)^4=236010384481\le(pq)^4$,
since $p,q$ are distinct primes congruent to one modulo eight.
This contradicts (3) for the nonzero integer $N$.
