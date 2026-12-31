# Two reciprocal Padé approximants with opposite errors

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

This is the approximation lemma for the [two partial sides](README.md).
It gives explicit polynomials of every degree, an exact block of zero
coefficients, the sign and relative size of each real error, and a
common denominator. All rising factorials $(b)_j$ start at $b$.

## 1. The missing block

For $d\ge2$ and $a=0,1$ (also for $(d,a)=(2,2)$) take
$$
 \begin{aligned}
 A&=2d+a,\\
 R_i&=\binom di\frac{(2d+a)_i(d+a-i+1/2)_i}{(1/2)_{2i}},\\
 P(s)&=\sum_{i=0}^d R_i s^{d-i}(1+s)^{2i},\\
 q(s)&=\sum_{k=0}^{A-1}
   \frac{(-1)^k(1/2)_{k-2d}}{k!}(A-k)_d(a+k+1/2)_d\,s^k .
 \end{aligned}                                                     \tag{1}
$$
For a negative subscript use $(1/2)_{-j}=(-1)^j/(1/2)_j$.
Then $P(s)=s^{2d}P(1/s)$ has strictly positive coefficients, and
$$
               \frac{P(s)}{\sqrt{1+s}}-q(s)=O(s^{3d+a}) .           \tag{2}
$$
In particular the $d$ coefficients with $A\le k<A+d$ all vanish.

Here is a derivation. Set $c=2d-1/2$, $f(j)=j(j-c)$ and $X=f(k)$.
Factoring $(-1)^k(1/2)_{k-2d}/k!$ from the coefficient of $s^k$
on the left before subtracting $q$, the summand with $i=d-j$
becomes
$$
 (-1)^j\binom dj(A)_{d-j}(A-c+j)_{d-j}
                  \prod_{l=0}^{j-1}(X-f(l)).
$$
This follows from the binomial series. For $k<j$ the product is zero.
The sum is
$$
          \prod_{l=0}^{d-1}(f(A+l)-X)=(A-k)_d(A-c+k)_d .
$$
Indeed for the analogous product of length $m$, the expansion in
the same basis has the displayed coefficients with $d$ replaced by
$m$ and $A,c$ held fixed. For the induction step multiply by
$f(A+m)-X$, using
$f(A+m)-f(j)=(A+m-j)(A+m+j-c)$. The two contributions combine by
$$
 \binom mj(A-c+m+j)+\binom m{j-1}(A-c+j-1)
                    =\binom{m+1}j(A-c+m),
$$
since $j\binom mj=(m-j+1)\binom m{j-1}$. This proves (1)–(2).

## 2. The sign of the error

Use the probability measure $d\mu(y)=dy/(\pi\sqrt{y(1-y)})$ on
$(0,1)$. Integration with $y=\sin^2\theta$ gives
$\int (1+sy)^{-1}d\mu=(1+s)^{-1/2}$ for $s>0$. Polynomial division
of $P(s)$ by $1+sy$, or the finite geometric series, gives the
exact remainder
$$
 \frac{P(s)}{\sqrt{1+s}}-q(s)
   =(-1)^a s^A I(s),\qquad
 I(s)=\int_0^1 \frac{y^a P(-y)}{1+sy}\,d\mu(y).                     \tag{3}
$$
In fact the tail starting at $A$ of $s^j/(1+sy)$ equals
$s^A(-y)^{A-j}/(1+sy)$, and reciprocity of $P$ gives the result.
By (2),
$$
          \int_0^1 y^{a+j}P(-y)\,d\mu(y)=0,\qquad 0\le j<d.        \tag{4}
$$
Hence $P(-y)$ has at least $d$ sign changes in $(0,1)$. Otherwise,
multiplying by the product of the corresponding linear factors gives
a nonzero function of constant sign in (4). Reciprocity and degree
now give exactly $d$ simple roots $0<b_i<1$ and their reciprocals.
With $G(y)=\prod_i(y-b_i)$ we have
$$
 P(-y)=(-1)^d C\,G(y)\prod_i(1-b_i y),\qquad C>0 .
$$

Subtract from $1/(1+sy)$ the polynomial of degree $<d$ interpolating
it at the $b_i$. The error is $G(y)/(G(-1/s)(1+sy))$. By (4)
$$
 I(s)=\frac{C s^d}{\prod_i(1+s b_i)}
      \int_0^1 \frac{y^a G(y)^2\prod_i(1-b_i y)}{1+sy}\,d\mu(y)>0 .
$$
For $s\ge1$ each $(1+b_i/s)/(1+s b_i)\ge1/s$, and the ratio
$(1+y/s)/(1+sy)\ge1/s$ gives
$$
                          I(s)\ge s^{d-1} I(1/s).                  \tag{5}
$$
These inequalities are useful even at points very close to a zero
of a single auxiliary function.

## 3. Two real estimates

For $0<s<(1+\sqrt2)^4$ we have
$$
                           |q(s)|\le 2P(s).                       \tag{6}
$$
When $a=0,1$, the coefficients of $q$ are positive by (1). For
$a=0$ use (3). For $a=1$ the tail starting at $2d$ instead of
$2d+1$ is
$$
               s^{2d}\int_0^1 P(-y)/(1+sy)\,d\mu(y)>0 .
$$
For the sign, use (4) with weight $y$ and interpolate
$1/(y(1+sy))$ at the $b_i$. Its $d$th derivative has strict sign
$(-1)^d$ on $(0,1)$, as seen from $1/y-1/(y+1/s)$.
The interpolation error therefore has the sign of $(-1)^d G(y)$.
The integral converges at both ends. By (1) the last coefficient
of $q$ divided by the leading coefficient $R_d$ of $P$ equals
$$
             \frac{(1/2)_{2d}}{(2d)!}\prod_{i=1}^d
                  \frac{i(2d+i+1/2)}{(i+1/2)(2d+i)}<1 .
$$
Thus $q(s)<P(s)/\sqrt{1+s}+R_d s^{2d}\le2P(s)$.
For $(2,2)$ the coefficients in ascending order are
$(56,252,330,143,195/16,-17/32)$. Use (3) for the upper bound,
and $q(s)\ge-17s^5/32>-56s^4$ for the lower one.

For $a=1$ and any $s>0$ a second useful bound is
$$
                           0<I(s)<P(1)/40.                         \tag{7}
$$
Indeed $R_1\ge30$, $R_2/R_1\ge1/2$ by (1), so
$P(1)\ge361$ and $\sum_i R_i<P(1)/7$. Each term with $i\ge1$
in $y P(-y)$ has absolute value at most
$R_i y(1-y)^2\le4R_i/27$. The $i=0$ term has size at most one.
Thus $I(s)/P(1)\le1/361+4/(27\cdot7)<1/40$.

## 4. Clearing denominators

For $a=0,1$ a common denominator of the $R_i$ and the coefficients
of $q$ is
$$
                    D=2^{2d}\binom{4d+2a}{2d+a}.                   \tag{8}
$$
The $R_i$ are integral at two. For the coefficient of $s^k$ in $q$
we have $k\le2d$ and the order at two is at least
$$
      2d-k-d+v_2(d!)-v_2(k!)\ge -2d
$$
by (1) and integrality of $(A-k)_d/d!$. The last lower bound
is smallest at $k=2d$, where $v_2((2d)!)=d+v_2(d!)$.

For odd primes it suffices to clear the $R_i$ by the binomial
coefficient in (8). The series for $1/\sqrt{1+s}$ has only powers
of two in its denominators. For an odd prime power $p^j=m=2h+1$,
write $v=i\bmod m$, $b=d\bmod m$, $b'=(d+a+h)\bmod m$, using
least nonnegative residues. In the count of multiples of $m$,
$\binom di$ contributes $[v>b]$ and the half-integer numerator
in (1) contributes $\lfloor i/m\rfloor+[v>b']$. The other rising
factor contributes at least $\lfloor i/m\rfloor$, while the
denominator contributes $2\lfloor i/m\rfloor+\lfloor(2v+h)/m\rfloor$.
The binomial coefficient in (8) contributes $[(2d+a)\bmod m>h]$.

To compare these counts write
$\{b,b'\}=\{l,l+h+e\}$ with $0\le l\le h$, $e=0$ or $1$.
Then $(2d+a)\bmod m=2l+e$. If $2l+e\le h$, the floor is zero
for $v\le l$ and at most one for $v\le l+h+e$.
If $2l+e>h$, it is at most one for $v\le l$ and at most two
everywhere. This proves (8), summing over $j$.

## 5. A uniform bound

For $a=0,1$ we have
$$
          \sum_{i=0}^d R_i 36^i<60(d+1)\,88^d.                    \tag{9}
$$
In fact
$$
 R_i36^i=9^i\binom di\binom{2d+a+i-1}i
                 \binom{d+a-1/2}i
                 \frac{i!^2}{(1/4)_i(3/4)_i}.
$$
The final ratio is at most $6(i+1)$ by induction (for $i\ge1$
one can use $6i$). Replace the third binomial by $\binom{d+a}i$.
The sum of the remaining positive products is bounded by the
product of the sums of the three binomial series at $5,9/25,5$
respectively, since $5^2(9/25)=9$. This gives the upper bound
$6(d+1)(75/8)^{2d+a}$, proving (9).
