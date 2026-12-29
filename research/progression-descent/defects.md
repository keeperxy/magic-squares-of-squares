# A second norm and a sharper polynomial exponent

**2026-12-29. Proposed AI-generated proof, unrefereed.**
Use the seven positive integer roots in (1) of the
[least-entry argument](least-entry.md), taking primitive roots
first. Write $x$ for the least root and $z_3$ for the greatest.

**Theorem.** Under those hypotheses
$$
                        z_3<5000\,x^{16/5}.                    \tag{1}
$$
This strengthens $z_3<x^{7/2}$ at sufficiently large $x$.
There are no restrictions on primes, multiplicity or support.
Sections 1–2 alone give $z_3\ll x^{10/3}$ without the coefficient
calculation in §3. These bounds extend to arbitrary common scaling
since their exponents exceed one.

## 1. Two small integers and a second square condition

Put
$$
 P=x^2,\quad L=z_2^2,\quad
 Y=z_1y_1+z_2y_2-z_3e,\quad N=9P^2-8Y^2,\qquad
 D=(z_3-z_1)^2-2(e-y_1)^2 .
$$
Here $N$ denotes the integer norm in (5) of the least-entry
argument. By that proof $Y>0$, $N$ is positive odd, $D$ is
positive and divisible by four, and
$$
 N<3P^3/L,\qquad D< P L^2/(2z_3^4),\qquad
                 D N^2<9P^7/(2z_3^4).                       \tag{2}
$$
The second bound uses $1/\sqrt2<r<\beta<1$ in the notation
there and $1/(\beta(1+r)^2)<1/2$.

Let $K=z_3y_1-z_1e$ and $U=8K^2$. Directly,
$$
        U=D^2+4PD,\qquad
        (z_2y_2-Y)^2-K^2=(L-P)^2/2 .
$$
For the first identity $D+2P=4ey_1-2z_1z_3$ by the two midpoint
equations, so $(D+2P)^2-4P^2=8K^2$. The second identity follows by
factoring a difference of squares. Expanding it yields
$$
 4Y z_2y_2=3PL+C,\qquad C=-P^2+2Y^2-2K^2=(5P^2-N-U)/4.
$$
Squaring and using $2y_2^2=P+L$ gives
$$
           N L^2+(6PC-8P Y^2)L+C^2=0.
$$
Its discriminant is a square and equals
$2Y^2((P^2+U+N)^2-4NP^2)$. Dividing by $Y^2$ gives a rational
square which is integral, hence an **integer** square
$$
                  R^2=2\big((P^2+U-N)^2+4NU\big).             \tag{3}
$$
Take $R>0$.

## 2. A first approximation

Write
$$
 u=D/P,\quad v=N/P^2,\quad w=4u+u^2,\qquad
 S=R/(\sqrt2 P^2),\quad T=4Y/(3\sqrt2 P).
$$
By (3),
$$
                  S^2=(1+w-v)^2+4vw,\qquad T^2=1-v/9.         \tag{4}
$$
On $0<v\le u\le1/100$ one has
$$
 \left|S-(1+4u)T-u^2+\frac{17v}{18}\right|\le 30uv .
$$
Indeed $0<S-(1+w-v)=4vw/(S+1+w-v)\le 12uv$ and
$1-T-v/18=v^2/(162(1+T)^2)$.

It follows on multiplying by $18\sqrt2 P^2$ that the integers
$J=18R-24Y(P+4D)$ and $I=18D^2-17N$ satisfy
$$
                |J-\sqrt2 I|\le 1000 DN/P.
$$
The integer $I$ is odd, so $|J^2-2I^2|\ge1$.
Using $|J+\sqrt2 I|\le 2\sqrt2|I|+1000u N$ gives
$$
                       P\le10^6 DN(D^2+N).                   \tag{5}
$$
This already gives $D N^2\gg P^{1/3}$ since both $D^3N$
and $D N^2$ are at most $(D N^2)^3$. Outside the specified
range either $D>P/100$ or $N>PD$, which suffices as well.
Substitution in (2) gives the claimed intermediate exponent.

## 3. A weighted approximation certificate

The next step uses a rational approximation to $S/T$ near
$(0,0)$ in (4). We give the coefficients so it reduces to
multiplication of small-degree polynomials. Write
$A=\sum A_{ij}u^iv^j$ and $B=\sum B_{ij}u^iv^j$. Each line
below is one fixed $j$, increasing from zero, with $i$ starting
at zero in each line. Omitted coefficients vanish.

**A**
~~~
-77039608369203246240 -596313561456075144960 -1232046376170348523680 -297700151515648709760 -2386255884096637440
338121949408891445952 1078447054061285715168 475690092126215700672 25603764587669604960 132569771338702080
-4060314432047862215658 -13205123622479804433120 -21065780841440905764
217466098887764757919
~~~

**B**
~~~
-77039608369203246240 -904471994932888129920 -3694340230363852349760 -5822199217653117949440 -2425233238117040000160 -307245175052035259520 -2386255884096637440
410881579535361178512 2360683102036362444576 3695085269468991850176 2385655523546329526976 441116284468745074032 9064867281244676640
-4375728515322642860406 -28306416405306428228232 -56222850777014999091798 -13141085777145391776624
4035311973913524326494 -17887881913635081119564
~~~

Use the polynomial
$$
                  Q=A^2((1+w-v)^2+4vw)-B^2(1-v/9).
$$
Here are the coefficient checks needed. The weight of $u^i v^j$
is $i+2j$. The weights in $A,B$ are at most 6 and 7 respectively.
The absolute coefficient sums of $A,B$ are each below $2\cdot10^{23}$.
Those of $Q$ sum to less than $2\cdot10^{45}$.
There are no terms in $Q$ below $v^2$. The first nonzero
$u$-coefficients in three rows are

| $j$ | $i$ | $[u^iv^j]Q$ |
|---:|---:|---:|
| 2 | 10 | 567395736973801855751553249124454400 |
| 3 | 5 | 24908374159426214387841421267242676856582400 |
| 4 | 1 | 4574825327763625507599911115028472650494720 |

For example, to reproduce these checks with integers, form the
two ordinary two-dimensional convolutions $a=A*A$ and $b=B*B$.
For each index take
$$
 9Q_{ij}=9\left(\sum_{h=0}^4(1,8,18,8,1)_h\,a_{i-h,j}
 -2a_{i,j-1}+8a_{i-1,j-1}+2a_{i-2,j-1}+a_{i,j-2}\right)
 -9b_{ij}+b_{i,j-1}
$$
with missing indices zero. This also explains the construction.
One can solve the homogeneous linear conditions on $A,B$ obtained
by cancelling terms of $A S-B T$ of weighted degree
$2i+10j<40$ near the origin, then check the squared difference
as above. Only the displayed certificate is required.

## 4. An integer smaller than one

Suppose
$$
                  D N^2<\eta P^{3/5},\qquad\eta=10^{-14}.      \tag{6}
$$
Then $u<\eta$ and $v/u<\sqrt\eta$. In (5) the case $D^2\le N$
contradicts (6), so
$$
 P<2\cdot10^6 D^3N,\qquad
 D>(2\cdot10^6)^{-3/4}\eta^{-5/4} N^{7/4}.                    \tag{7}
$$
The second inequality follows by inserting
$P>(DN^2/\eta)^{5/3}$.

At these $u,v$, the table gives
$$
     0<Q\le 4\cdot10^{45}(u^{10}v^2+u^5v^3+uv^4).
$$
Indeed in each displayed row the tail beyond the first coefficient
costs at most $2\cdot10^{45}u$ times the first monomial.
The remaining rows together cost at most $2\cdot10^{45}v^5$,
which is less than $2\cdot10^{38}uv^4$. These errors leave
all three indicated contributions positive. Also $|AS+BT|>10^{20}$
by the common constant term, the bounds on the coefficient sums
and (4). Consequently
$$
 0<P^8|AS-BT|\le 4\cdot10^{25}
 \left(\frac{D^{10}N^2}{P^6}+
       \frac{D^5 N^3}{P^3}+\frac{D N^4}{P}\right).
$$
The first two fractions are below $\eta^{10}$ and $\eta^5$ by
(6) and $N\ge1$. The last is at most
$\eta^{5/3}(N/D)^{2/3}\le\sqrt{2\cdot10^6}\,\eta^{5/2}$
by (7). Thus the right side is below $1/10$.
But $3\sqrt2 P^8(AS-BT)$ is an integer by the weight bounds
and the definitions of $S,T$. This contradiction proves
$D N^2\ge10^{-14}P^{3/5}$. Equation (2) now gives (1).
