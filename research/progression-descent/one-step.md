# Excluding one unit step between two progressions

**2026-12-29. Proposed AI-generated proof, unrefereed.**
Use a primitive proper grid of positive integer roots in coefficient
order. At a corner of root $x$, take the two neighboring corner
roots $z_1,z_2$, the opposite one $z_3$, and the three corresponding
midpoint roots $y_1,y_2,y_3=e$. Thus
$$
     x^2+z_i^2=2y_i^2,\qquad z_1^2+z_2^2=x^2+z_3^2=2e^2 .
$$
The two remaining roots square to $2e^2-y_1^2$ and $2e^2-y_2^2$.
Write $\lambda=1+\sqrt2$, $q=\lambda^2$ and
$w_i=(z_i+\sqrt2 y_i)/x$.

**Theorem.** For any distinct $i,j$,
$$
                       w_iw_j\ne q,\qquad w_i/w_j\ne q.
$$
Thus two incident lines cannot be one unit step apart, allowing
independent conjugations and signs. At **either of the two largest
coefficient corners** the three incident lines occupy three
different unit orbits. This last assertion needs no assumption
on the progression gcds.

Indeed at those two corners $x\ge e$, so
$1<w_i<\sqrt2+\sqrt3$. All products and ratios are below
$q^2$, and equality of two elements would repeat a corner.
When the incident lines are primitive, this forces three distinct
strings of local signs up to reversal by the
[orbit criterion](README.md#1-interpretation-at-primes-away-from-the-center).
In particular such a corner has at least three distinct prime factors.

The proof compares points in a common subgroup on two particular
elliptic curves. The mixed case uses only eight entries. The
neighboring case uses all nine.

## 1. The two representations

Assume a forbidden equality. After interchanging indices and
possibly replacing one $w_i$ by $1/w_i$ we have two positive
elements with product $q$. Inversion just negates the corresponding
$z_i$ and keeps $y_i$ positive. Dividing by $\lambda$ makes the
elements conjugate and of norm one. The two signed endpoint roots
and the two positive midpoints therefore have the form
$$
                A+2B,\ A-2B,\qquad A+B,\ A-B,\qquad
                x^2=A^2-2B^2.                                \tag{1}
$$
In fact $(z_i+\sqrt2 y_i)/\lambda$ has integral coordinates and
equals $A+B\sqrt2$ for the first element. Here $A>0$, $B\ne0$
and $\gcd(A,B)=1$ since a common prime divides $x$ and all
corner roots, hence all roots. They are all odd at the level of
the original nine roots by the midpoint equations. Also $3\nmid e$
since otherwise the two opposite corner pairs vanish modulo 3.
It follows that $x$ and every corner root are prime to 3.
Every prime of $x$ sees 2 as a square at a primitive incident
line. In particular $x\ge7$, since $x=1$ is excluded by the
[least-entry estimate](least-entry.md).

## 2. Two elementary descents and the denominator subgroup

The two curves used below are
$$
 E_M:\ Y^2=X(X^2-4X+36),\qquad
 E_N:\ Y^2=X(X+3)(X+8).
$$
Both have rational rank at most one. Here are the details using
the [standard 2-isogeny descent][D]. For coefficients $a,b$
in $Y^2=X(X^2+aX+b)$ the partner has coefficients
$-2a,a^2-4b$. A candidate square class $d$ on the first curve
is a signed squarefree divisor of $b$ with
$$
             v^2=d u^4+a u^2 t^2+(b/d)t^4,\qquad \gcd(u,t)=1.
$$
Use the same test for the partner. The product of the two
image sizes is $2^{2+\mathrm{rank}}$. The class homomorphism
is $X$ modulo squares at points with $X\ne0$, is $b$ at
$(0,0)$ and is trivial at infinity.

* On $E_M$ the classes are positive, and $d=3,6$ both fail
  modulo three if $3\nmid ut$. If $3\mid ut$ the right side
  has order one. This leaves at most two classes. The partner
  has $b'=-128$, hence at most four.
* On $E_N$ there are at most eight. Its partner has $a'=-22$,
  $b'=25$ and admits no negative abscissa. For $d=5$ the form
  $5u^4-22u^2t^2+5t^4$ is a nonsquare modulo three when
  $3\mid ut$. Otherwise it is 6 modulo nine, by lifting
  $u,t\equiv\pm1\bmod3$ and noting that both first derivatives
  vanish modulo three at those residues. This leaves only
  the trivial class on the partner.

For either integral equation, the identity and the points with
root denominator of $X$ divisible by a specified integer $D$
form a subgroup. The root denominator is the positive square
root of the denominator in lowest terms. At $p^k\parallel D$ the
condition is membership in the $k$-th formal subgroup by the
parameter $-X/Y$, as in the
[parallel progression calculation](../three-offsets/parallel-progressions.md#1-gcds-and-the-generator-of-the-two-rows).
We use this at the primes of the common denominator. For the
height estimates below we use the [canonical height][NT] with
$\widehat h(nR)=n^2\widehat h(R)$. A fixed scaling of $X$ changes
the naïve log height by a bounded amount, so the limit after
iterated duplication is unchanged. Whenever the lower estimate
for every nonidentity member is positive, this subgroup is
torsion-free. If it contains our points, it is then infinite
cyclic by the rank bound and finite generation.

## 3. A neighboring line and the diagonal

Take the two endpoints in (1) to be $z_1,z_3$ after the permitted
signs. Put $Z=z_2$, and write $r$ for the midpoint root of
$z_1,z_3$. Thus
$$
      Z^2=x^2-8AB,\qquad
      r^2=A^2+4B^2=x^2+6B^2.
$$
Only one root beyond the original seven has been used. On $E_M$
take points
$$
            X(Q)=2Z^2/x^2,\qquad X(P)=36A^2B^2/(x^2r^2).
$$
Indeed $Y(Q)=8Z(A^2+2B^2)/x^3$. For $P$ put
$u=2r^2/x^2$. Then $X(P)=u+2-8/u=(6AB/(xr))^2$
and $X(P)^2-4X(P)+36=(u+8/u)^2$. Both root denominators
are divisible by $x$, since $x$ is prime to $6ABZ$.

For a finite point write $X/6=u/v$ in lowest terms, $v>0$,
and use $H=\max(|u|,v)$. Before cancellation duplication gives
$$
        [3(u^2-v^2)^2:4uv(3u^2-2uv+3v^2)] .
$$
Here $u\ge0$. The maximum is between $H^4$ and $16H^4$.
For the lower bound use the numerator when the smaller coordinate
is at most $H/2$ and the denominator otherwise. Only 2 and 3
can cancel, by reducing at $u=\pm v$. The order of 3 in the
gcd is at most one since when both coordinates are units the
denominator is a unit. At 2 cancellation requires both odd, and
$3u^2-2uv+3v^2=3(u+v)^2-8uv$ has order two or three according
as $u+v$ has order one or higher. Thus at most 96 cancels.
Taking half the log, iterating and summing the geometric series gives
$$
      \tfrac12\log H-\tfrac16\log96\le\widehat h
                 \le\tfrac12\log H+\tfrac16\log16.             \tag{2}
$$
This includes duplication to infinity with $H(O)=1$.

Use the subgroup of §2 with $D=x$. Every nonidentity member has
$H\ge x^2$, hence positive height by (2). Write $Q=nR,P=mR$ for
its generator $R$. The class of $Q$ is 2 and that of $P$ is
trivial, so $n$ is odd and $m$ even. We have
$$
         H(Q)=\max(Z^2,3x^2)\le x^7
$$
by coprimality and the [seven-entry bound and its transfer](least-entry.md).
Consequently
$$
 \widehat h(Q)\le\tfrac72\log x+\tfrac16\log16
      <9(\log x-\tfrac16\log96)\le9\widehat h(R)
$$
for $x\ge7$. This forces $|n|=1$.

But $H(P)\le\max(6A^2B^2,x^2 r^2)\le H(Q)^2$.
Indeed $8|AB|=|x^2-Z^2|\le H(Q)$, $B^2\le |AB|$ and
$x^2\le H(Q)/3$. Since $H(Q)\ge147$, (2) gives
$$
 \widehat h(P)\le\log H(Q)+\tfrac16\log16
 <2\log H(Q)-\tfrac46\log96\le4\widehat h(Q).
$$
This contradicts $m$ nonzero and even.

## 4. Both neighboring lines

Now take $z_1,z_2$ as the two signed endpoints in (1). Then
$$
        e^2=A^2+4B^2,\qquad z_3^2=e^2+6B^2,\qquad
        x^2=e^2-6B^2.
$$
The remaining two roots $Y_\pm$ satisfy
$$
  Y_\pm^2=A^2\pm2AB+7B^2,\quad
  2e^2-Y_\pm^2=(A\mp B)^2,\quad
  4Y_\pm^2-3e^2=(A\pm4B)^2.
$$
Hence $X(P_\pm)=-4Y_\pm^2/e^2$ gives two distinct points on
$E_N$ by the last two squares. For either sign
$\gcd(e,Y_\pm)\mid5$. In fact it divides $A\mp B$ and is
coprime to $B$, and reducing $e^2=A^2+4B^2$ modulo it suffices.
Both points therefore belong to the subgroup with
$D=e/\gcd(e,5)$.

Here use $X=u/v$ in lowest terms, $H=\max(|u|,v)$. Duplication gives
$$
                  [(u^2-24v^2)^2:4uv(u+3v)(u+8v)].
$$
The maximum before cancellation is between $H^4/8^4$ and
$625H^4$. For $|u|\ge8v$ use the numerator. For $|u|\le8v$
use it again if $|u^2-24v^2|\ge v^2$. Otherwise
$4<|u|/v\le5$ and the denominator exceeds $v^4$.
At most $4\cdot600^2$ cancels. Indeed $u^2-24v^2$ is coprime to
$v$ and has gcd dividing $15\cdot40=600$ with
$(u+3v)(u+8v)$ by substitution. At a prime dividing $u$ that
can also divide the numerator, the order in $u^2-24v^2$ is
at most that in 24, since 24 has odd orders at 2 and 3.
These bounds combine prime by prime, using $24\mid600$. Thus
$$
          \tfrac12\log H-3.75<\widehat h
                      \le\tfrac12\log H+\tfrac16\log625,       \tag{3}
$$
since $\log(8^4\cdot4\cdot600^2)/6<3.75$.

Suppose $e>1000$. Every nonzero member of the subgroup has
height greater than $\log(e/5)-3.75>0$. Write $P_\pm=n_\pm R$
for its generator. Both indices are odd by the nontrivial
negative square class. Yet $H(P_\pm)\le8e^2$, so
$$
 \widehat h(P_\pm)\le\log e+\tfrac12\log8+\tfrac16\log625
         <9(\log(e/5)-3.75)<9\widehat h(R).
$$
Both indices are $\pm1$, contradicting distinct abscissas.

For the bounded remainder the following finite calculation uses
only the four squares $e^2,x^2,A^2,z_3^2$ and $\gcd(e,B)=1$.

~~~python
from math import gcd, isqrt

def square(n):
    return n >= 0 and isqrt(n)**2 == n

for e in range(1, 1001, 2):
    for b in range(1, e//2 + 1):
        if gcd(e, b) == 1 and all(square(e*e+j*b*b) for j in (-6, -4, 6)):
            print(e, b)
~~~

The only output is $(5,2)$, giving $A=3$, $x=1$ and
$\{|A+2B|,|A-2B|\}=\{7,1\}$. This repeats a corner.

[D]: https://alozano.clas.uconn.edu/wp-content/uploads/sites/490/2014/01/ALP-2-23-07.pdf#page=3
[NT]: https://doi.org/10.1007/978-0-387-09494-6
