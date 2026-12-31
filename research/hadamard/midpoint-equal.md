# Equal endpoint signs at a deficient midpoint

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [signed offsets and phases](common-parts.md#1-statement) of a
primitive grid of nine distinct positive squares with center $e^2$.
Suppose one prime power $p^k\parallel e$ has signed index $m$ at
$a$, with $|m|<k$, and full indices at $b,c,d$. The two endpoint
signs at $c,d$ agree. Orient at $c$, so the exceptional row is
$$
                   (m,\zeta k,k,k),\qquad \zeta=\pm1 .
$$
All other center primes are full with a common parity $\epsilon$.
Of the two matching directions $(1,-\epsilon,\pm1,\mp1)$,
assume one is absent and the other has a prime-power block $N$.
The two nonmatching directions may have any number of primes.

**Theorem.** The product $L_b$ of the two outer root gcds at
$1\pm a$ is nonsquare.

This extends the [zero-index result](split-x.md) to both signs
of every intermediate index on this midpoint. A single polynomial
also covers $m=0$. The proof uses the same functions as the
[intermediate edge argument](intermediate-edge.md) at a different
local expansion.

## 1. A unit and two small quantities

Suppose $L_b$ square. By negating $b$ and interchanging $c,d$
if needed, let $N$ have row $(1,-\epsilon,-1,1)$.
Take the Gaussian phase $\lambda=\pi/\bar\pi$ of the exceptional
prime with $v_\pi(\lambda)=1$ and the phase $\rho=\gamma/\bar\gamma$
of $N$ with $\mathrm N\gamma=N$. Choose odd real parts as usual.
With $\beta_1,\beta_2$ for the other two blocks (phase $1$ for an
absent block), the row exponents give
$$
\begin{aligned}
 Z_a&=\beta_1\beta_2\rho\lambda^m,&
 Z_b&=(\beta_1\beta_2/\rho)^\epsilon\lambda^{\zeta k},\\
 Z_c&=G/\rho,& Z_d&=G\rho,&
 G&=(\beta_1/\beta_2)\lambda^k .
\end{aligned}
$$
In particular
$$
 u=Z_a Z_b^{-\epsilon}Z_c/Z_d=\lambda^{m-\epsilon\zeta k},
 \qquad x=Z_a Z_b^{-\epsilon}Z_d/Z_c=u\rho^4 .
$$
Put $B=k-|m|\ge1$ and choose the place over $p$ where $u$
has a zero. Then $x$ has the same order $|m-\epsilon\zeta k|\ge B$.

Since $a=(c+d)/2=\Im(G^2)\Re(\rho^2)$ and $\Im(G^2)$ has order
$-2k$, we have $v_p(\Re(\rho^2))\ge2B$. Indeed $a=\Im(Z_a^2)$
has order at least $-2|m|$. Thus $\rho^4\equiv-1\bmod p$ at
the chosen place, which gives $p\equiv1\bmod8$ since $p$ splits.
In particular $p\ge17$. Set
$$
       X=\mu x,\qquad t=\rho^{-2},\qquad U=Xt^2=\mu u,\qquad h=t^2,
       \qquad\mu\in\{1,\mathrm i\}.
$$
At this place $t$ is a unit, $X$ has order at least $B$ and
$1+h$ has order at least $2B$.

## 2. The exceptional expansion

Use the [seven basis entries](intermediate-edge.md#1-two-local-parameters)
$\mathcal B$ there with $\eta=1$. The algebraic identities hold here
by [the equal-sign calculation](split-x.md#2-a-laurent-polynomial-vanishing-at-the-second-pole).
Indeed the vertex definitions and the square
$h_0^2=R_a-(R_c-R_d)/2$ are unchanged. At the pole of $\rho$
the two other vertices are units since their exponents at $N$ vanish
by orthogonality. Choose $T=h_0/Z_a$ reducing to one there.
The support at $N$ gives $u\ne\pm x$ and $ux^3\ne-1$.

Write $y_0=X^2Y$, $s=X^3t^2 S$, $s'=t\bar S$ and
$q=\tau/(X^2t^2)$ as in the
[local formulas](intermediate-edge.md#2-simultaneous-expansion-at-the-intermediate-prime).
In particular
$$
 \begin{aligned}
 y_0^2&=4+X^4(1+6h^2+h^4+4X^4h^4),\\
 q&=(y_0-X^2(1-h)^2)/(1+X^4h),\\
 (s')^2&=1+h+(X^2y_0(1-h)+X^4(1-h+5h^2-h^3))/2 .
 \end{aligned}
$$
Choose $\mu$ so that $y_0\equiv-2$ at the zero of $u$.
This is possible since $\mu=\mathrm i$ negates $y_0$ relative to
$\mu=1$, preserving all the displayed identities.
The local formulas give $s$ integral and $s'$ of order at least $B$.

Take the [polynomial](midpoint_equal.json) in the same row format
as in [the edge proof](intermediate-edge.md#3-the-certificate-checks).
A row $[i,j,l,[c_0,\ldots,c_d]]$ contributes
$X^i\sum_n c_n t^{j+n}\mathcal B_l$ to $H$. Put
$F=(H+\bar H)/2\in\mathbf Q$. The multipliers from the edge proof
rewrite each monomial of $2F$ as $X^I t^J$ times one entry of
$$
  (1,y_0,s,sq,ss',ss'q,ss'q^2)
  \quad\text{or}\quad
  (1,y_0,s',s'q,ss',ss'q,ss'q^2).
$$
Keep the factors $1,s,s',ss'$ separate. In each of the four
groups expand the remaining $y_0,q$ in $X$, with coefficients
in $\mathbf Z[1/2,t,t^{-1}]$, taking the constant term $-2$
for $y_0$. These series converge at the place in question.

For each group, the [verifier](midpoint_equal.py) checks that
all negative powers of $X$ vanish. For $0\le I<12$, let $r=1$
if the removed factor contains $s'$ and $r=0$ otherwise.
The coefficient of $X^I$ is divisible as a Laurent polynomial by
$$
                      (1+t^2)^{\lceil(12-I-r)/2\rceil}.
$$
Here the code clears powers of $t$ and performs exact repeated
division. The series are needed only through degree 11 minus
the least monomial exponent of $X$. Since $1+t^2$ has order
at least $2B$, each group including its removed factor has order
at least $12B$.

## 3. Integrality, nonvanishing and size

At the pole of $\rho$ the verifier uses the same formal test
as the edge proof with $t$ as the local parameter and $U$ a
unit. This gives integrality there, hence also at the conjugate
place by rationality. The same applies to the place over $p$
already treated. At all remaining odd places the integral formulas
for the basis entries apply. At two, $u,x$ are one modulo four,
$T$ is a unit, and $X,t$ are units. Thus $H$ is Gaussian integral
at two by the same formulas. Its real part $F$ is integral there.
Consequently $F$ is an integer divisible by $p^{12B}$.

At three the Gaussian norm-one group has order four. Hence
$X^4=1$ and $t=\pm1$ in the residue field, so $h=1$ and $U=X$.
The two basis equations give $Y^2=S^2=1$ and $V=-SY$ modulo
three. The verifier checks the real part of $H$ on all 32 tuples
$(X,t,Y,S)$ with these properties. It never vanishes.

Finally the sum of absolute coefficients weighted by the seven
basis bounds $1,4,4,7,16,28,49$ gives the contradiction
$$
  17^{12}\le p^{12B}\le|F|\le|H|\le19\,763\,217\,367\,184<17^{12}.
$$

## 4. Reproduction

Run from the repository root with standard Python.

~~~sh
python3 -B research/hadamard/midpoint_equal.py
~~~

The output gives nonzero terms, residue tuples, the bound for $H$
and the lower bound for $|F|$.

~~~
700 32 19763217367184 582622237229761
~~~
