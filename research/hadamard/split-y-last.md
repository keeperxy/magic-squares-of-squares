# The last relative sign at a deficient midpoint

**Proposed computer-assisted proof, 2026-12-30. AI-generated and unrefereed.**

**Theorem.** Consider a proper primitive grid with a single
exceptional row at $M=p^k$. This row has zero index at the corner
$a$ and full magnitude at $b,c,d$. All other rows are full of a
common parity. Suppose one matching block of the
[projection onto $a,c,d$](midpoint-axis.md) is empty and the
other is a prime power. Then the two outer progressions with
midpoints $1\pm a$ **cannot have a square product of root gcds**.
The nonmatching blocks may contain several primes.

In particular this excludes a square product on this axis for
**four distinct center primes of width one**, one of them
balanced and missing this corner. Indeed, the
[endpoint restrictions](../split-edge/) give three distinct full
directions of one parity. The [midpoint theorem](midpoint-axis.md)
requires both nonmatching blocks, leaving one matching block
empty and the other a prime power. The conclusion holds for
arbitrary exponents. It concerns only the axis through the
deficient corner.

## 1. The setup and the extra functions

Assume a square product. The [equal endpoint case](split-x.md)
and [opposite endpoints with exponents $(1,-3)$](split-y-13.md)
are excluded. In the [remaining orientation](split-y-31.md#1-local-signs),
write
$$
 M=\pi\bar\pi,\quad N=\gamma\bar\gamma,\quad
 \lambda=\pi/\bar\pi,\quad \rho=\gamma/\bar\gamma,\quad
 u=\lambda^3,\quad x=\rho^4/\lambda,\quad
 t=\lambda^4,\quad r=\pm\rho^2,\quad l=r^{-2}.
$$
Here $N>1$ is the product in the occupied matching block.
Use $T=h/Z_a$ and the functions $Y=y/x^2$, $S=Z/(ux^3)$ and
$V=W/x^2$ of that calculation. The three signs are now fixed.
$$
 \begin{array}{c|c}
 \text{place}&\text{residue}\\ \hline
 r=\infty & T\equiv1\\
 t=0 & T\equiv-1\\
 t=\infty & Tr^3\equiv1
 \end{array}
$$
The first chooses the sign of $h$, the second follows from
[the preceding certificate](split-y-31.md), and the last
chooses the sign of $r$.

A bar denotes complex conjugation. We have
$$
 \bar t=1/t,\qquad \bar r=1/r,\qquad \bar Y=r^4Y/t^2 .
$$
Indeed $y^2/(ux)^2=4(4\Re(ux)^2+\Re(u/x)^2-1)$ is a rational
square by the [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity),
so $y/(ux)$ is real. Put
$$
 \tau=V/S=\frac{Y-(1-t/r^2)^2}{1+r^{-6}} .
$$
Then $\bar\tau=\tau/(tr)^2$. In particular the last three entries of
$$
 \mathcal B=\left(1,Y,S,V,S\bar S,\frac{V\bar S}{tr},V\bar V\right)
$$
are real. These seven functions have complex absolute values at most
$1,4,4,7,16,28,49$ respectively and are integral away from $2MN$.
Here $r^6\ne-1$ since $r$ has a pole.

## 2. Two conjugate-paired polynomials

At two write $t=1+16A$, $r=\eta(1+8B)$ with $\eta=\pm1$ and
$A,B$ integral there. For this $\eta$ define
$$
                 P=F+\eta(t/r)\bar F .
$$
A row $[\eta,i,j,m,[c_0,\dots,c_d]]$ in
[the data](split_y_last.json) contributes
$t^i\sum_{h=0}^d c_h r^{j+h}\mathcal B_m$ to $F$ for that
sign, with zero-based indexing. We have $-5\le i\le6$ and
$-16\le j+h\le15$.

The [verifier](split_y_last.py) checks that $P$ has order at
least one in $t$ at $t=0$ and at least one in $1/r$ at $r=\infty$.
Since
$$
                 P=\eta(t/r)\bar P ,
$$
these two conditions also give integrality at the two conjugate
places. Thus $P$ is integral away from two and divisible by
$\pi^4$ and $\bar\gamma^2$ there. These coprime Gaussian integers
have absolute values $M^2,N$ respectively. This use of conjugation
permits negative powers of $r$ even on the $S,V$ terms.

### The zero of $t$

Here $Y\equiv-1$. Use the [same radicands](split-y-31.md#1-local-signs)
and [quartic identity](split-y-31.md#2-a-certificate-with-two-zeros).
Expand $I=1/T$ about $-1$. For the conjugate, use the expansion
at the other place with $1/t$ replaced by $t$ and $r$ by $1/r$.
Explicitly, putting $h_0=t/r^2$, the two unit series satisfy
$$
\begin{aligned}
 I^2&=\frac{2((1-h_0)^2-tr^4(1+h_0)^2)}
 {1-5h_0+h_0^2-h_0^3-2tr^4(1+h_0)-(1-h_0)Y},\\
 I_b^2&=\frac{2((1+h_0)^2-tr^4(1-h_0)^2)}
 {1-h_0+5h_0^2-h_0^3+2tr^{-8}(1+h_0)-(1-h_0)Y},
 \qquad I_b=r^3/\bar T\equiv1 .
\end{aligned}
$$
Use
$$
 \begin{aligned}
 S&=(1+r^{-6})I,& V&=(Y-(1-h_0)^2)I,\\
 \bar S&=(r^3+r^{-3})I_b,& t^2\bar V&=r(Y-(1-h_0)^2)I_b .
 \end{aligned}
$$
The program verifies that $t^8P$ vanishes through degree eight
in $t$ as a formal series with Laurent coefficients in $r$.

### The pole of $r$

Set $z=1/r$. Retain $Y$ with its monic equation, take $S$
with constant term one and use $V=S\tau$. Write $P=A_0+D_0\bar S$
by using $\bar V=\tau z^2\bar S/t^2$ and $\bar Y=z^{-4}Y/t^2$.
The pole order of $\bar S$ in $z$ is at most five, by the
[bound at the zero of $r$](split-y-13.md#3-the-certificate-at-odd-primes)
or the equation for $S^2$ at that zero. The program checks
$$
                  z^{21}\mid z^{20} A_0,\qquad
                  z^{26}\mid z^{20} D_0
$$
in the formal series ring reduced by the monic equation for $Y$.
At both places the specified unit roots are uniquely determined
modulo the truncation order by squaring and their constant terms.
Only powers of two occur in denominators of the Laurent
coefficients. In particular these checks specialize at every
allowed odd prime.

## 3. Nonvanishing at two

Use the [convergent expansions](split-y-31.md#3-at-two)
about $(Y_0,S_0)=(4,2),(4,-2),(-4,2),(-4,-2)$.
For conjugates use $1/t,1/r$ with the **same** constants,
since these rational coefficients are fixed by conjugation.
Equivalently replace $A,B$ by $-A/(1+16A),-B/(1+8B)$.
This preserves the bound of at least $n$ on the 2-adic
valuation of every coefficient of degree $n$, normalized by
$v_2(2)=1$. Products and sums also preserve it.

The following table gives pairs $(b,v)$ in the indicated order.
Through total degree seven, the verifier checks that $B^b$ divides
each term of $P$, the coefficient of $B^b$ has valuation $v$ and
all other coefficients have strictly greater valuation.

| $\eta$ | Pairs |
|---|---|
| $+1$ | $(0,5),(0,5),(0,7),(0,7)$ |
| $-1$ | $(0,4),(0,4),(0,5),(2,7)$ |

For the last entry $B^2$ divides the **entire** series. Indeed,
at $r=-1$ we have the exact section
$$
          Y=-(1+t)^2,\qquad S=-2,\qquad V=2(1+t^2).
$$
The verifier checks both $P=0$ and its first derivative in
$R=-r$ at $R=1$ identically on this section. The formulas
in the function named section are obtained by differentiating
[the three equations](split-y-31.md#1-local-signs). For the
conjugates evaluate at $1/t$ and negate the derivatives since
the derivative of $1/R$ at one is $-1$.

For clarity, these are rational function identities with a small
degree bound. The values and first derivatives of $Y,S,V$
have denominator dividing $(1+t)^2$ and numerator degree at
most six, since both $1+Y$ and $Y'$ are divisible by $t$
on the section. The conjugate derivatives thus have powers
between $-4$ and $2$ in their numerators over the same denominator.
For products only one derivative is taken. Multiplication by
$t^{16}(1+t)^2$ therefore makes both tests polynomials of degree
less than 48, even with the shifts in §2. Testing $t=1,\ldots,48$
suffices.

All terms of degree greater than seven have coefficient valuations
at least eight. Since $B\ne0$, factoring out $B^b$ now gives
$P\ne0$ and $v_2(P)=v+bv_2(B)\ge v$.

## 4. Bound and enumeration

Twice the weighted coefficient sum for $F$ bounds $|P|$.
The two certificates give
$$
 \begin{aligned}
    2^5 M^2N&\le |P|\le102813512 &&(\eta=1),\\
    2^4 M^2N&\le |P|\le150983626 &&(\eta=-1).
 \end{aligned}
$$
In particular $M^2N<10\,000\,000$. Since $M\ge5$ this implies
$MN<2\,000\,000$. This range was already checked in the
[preceding enumeration](split-y-31.md#4-finite-check), which
uses only the vertex exponents and the aligned determinant.
The verifier repeats this smaller range for convenience.

~~~sh
python3 research/hadamard/split_y_last.py
~~~

There are 63,669 individual Gaussian parameters, 475,504 coprime
pairs and 749,816 nonnegative signed trials. None is a square.
This excludes the last relative sign and proves the theorem.

**Odd balanced exponent.** In the four-prime application with
$k$ odd, the denominator of the missing full direction therefore
exceeds $10^8$. Otherwise the [signature theorem](variable-denominators.md)
would put individually square outer gcds at the inactive corner
$a$, since its central gcd $M$ is the only nonsquare one.
The denominator is $M$ or $M^3$, so $M>464$ unconditionally
for odd $k$, and $M>10^8$ when the dot product has magnitude one.
