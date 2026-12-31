# A shared side cannot take a fifth of both exponents

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

In a primitive magic square of nine distinct positive squares let
$x=p^kq^\ell$ be one of the two largest coefficient corners, where
$p,q$ are different primes. Suppose that both primes occur in the
gcd $G$ on one side. Write the roots in coefficient order as
$$
      \begin{pmatrix}x&y_t&t\\ B&e&C\\ E&F&D\end{pmatrix},
      \qquad G=(x,t)=p^gq^h,\qquad 0<g<k,\quad 0<h<\ell .
$$
The strict inequalities follow from the
[full-power exclusion](../full-double-support/). The two
remaining lines at $x$ are primitive.

**Theorem.** At every height,
$$
                    \boxed{\min(g/k,h/\ell)<1/5.}
$$
We give one homogeneous polynomial of degree six per sign
pattern. Its value is odd. If both shares are at least one fifth,
the value has a divisor larger than its absolute upper bound.
This argument includes equality and requires no earlier bound on
the shares. The finite certificate checks only polynomials.

## 1. Two local parameters

All roots are odd. Normalize by the central root and write
$$
 T=t^2/e^2,\qquad U=x^2/t^2,\qquad X=TU=x^2/e^2,
 \qquad (b,c,d,a,f)=(B,C,D,E,F)/e,\qquad Y=t y_t/e^2 .
$$
At $r=p,q$ let $s=\operatorname{ord}_r G$,
$n=\operatorname{ord}_r x$ and $w=n-s>0$. The six roots
$e,B,C,D,E,F$ are units, since $2e^2=x^2+D^2$ and $r\nmid D$,
and the other five squares follow from the progression equations.
Thus $T,U$ have orders $2s,2w$. The identity $d^2=2-X$ gives
$r\equiv\pm1\bmod8$. Choose $\rho^2=2$ in $\mathbb Z_r$ with
$\rho\equiv d\bmod r$.

With $R(v)=\sqrt{1+v}$ the power series of constant one, the
normalized roots have expansions
$$
\begin{aligned}
 b&=\epsilon_b R((U-1)T/2),&
 c&=\epsilon_c R((1-U)T/2),\\
 d&=\rho R(-UT/2),&
 a&=\epsilon_a\rho R(-T/2),\\
 f&=\epsilon_f\rho R(-(1+U)T/4),&
 Y&=\epsilon_y (T/\rho) R(U).
\end{aligned}                                                     \tag{1}
$$
These follow by squaring. Choose the signs of $B,C,E,F,y_t$
so all five signs in (1) are positive at $p$. At $q$ we have
$\epsilon_a=-\epsilon_b$. Indeed the progression equations give
$$
               (Ee-BD)(Ee+BD)=x^2(x^2-t^2)/2.
$$
If the signs agreed at both primes then $Ee+BD$ would be a unit
at both, forcing $x^2G^2\mid Ee-BD$. This is impossible since
$0<|Ee-BD|<4x^2$.
We allow all 16 possibilities for
$(\epsilon_b,\epsilon_c,\epsilon_f,\epsilon_y)$ there.

## 2. The certificate

Each block of [the coefficient file](side-fifths.txt) begins
with these four signs at $q$ and gives a polynomial $P$.
A signed integer followed by letters denotes its product with
the corresponding factors, in the following notation.

| Letter | x | t | y | b | c | d | a | f |
|---|---|---|---|---|---|---|---|---|
| Factor | $X$ | $T$ | $Y$ | $b$ | $c$ | $d$ | $a$ | $f$ |
| Degree | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 |

Every term has degree at most six. Thus $N=e^6P$ is integral,
with unused degrees filled by factors of $e$. For example a
term $-13$ followed by the letters $\mathtt{xbc}$ contributes
$-13x^2BCe^2$. The coefficient sum in each block is odd, so
$N$ is odd. The largest sum of absolute coefficients is
$14\,731\,543$. As each root is below $\sqrt2 x$ in absolute
value, this gives
$$
                  0<|N|<8\cdot15\,000\,000\,x^6.              \tag{2}
$$

At each prime the following coefficients of $P$ vanish under (1):
$$
              [U^iT^j]P=0\qquad (0\le j<J_i),\qquad
 \begin{array}{c|rrrrr}
 i&0&1&2&3&4\\\hline
 J_i&17&13&9&5&4 .
 \end{array}                                                   \tag{3}
$$
Run [the verifier](side-fifths.py) from the repository root
with Python 3.8 or later.

~~~sh
python3 -B research/partial-double-support/side-fifths.py
~~~

It verifies the degree, parity, size, sign coverage and (3).
For integer arithmetic it substitutes $U=4u$, $T=16v$ and uses
$$
         R(4z)=1+\sum_{k\ge1}(-1)^{k-1}
                            \frac{\binom{2k}k}{2k-1}z^k .
$$
All series arguments in (1) have zero constant term. Since
the required exponents form a downward closed set, higher
monomials may be discarded throughout. Both coordinates in
$1,\rho$ are checked exactly.

## 3. The divisor is too large

For fixed $j$ the coefficient $[T^j]P$ has the form
$A_j(U)+R(U)B_j(U)$ with $\deg A_j\le j$ and
$\deg B_j\le j-1$. Indeed each $T$ from the first five
radicals in (1) contributes at most one power of $U$.
Each $Y$ supplies a factor $T$ times $R(U)/\rho$ up to sign,
and pairs of $R(U)$ multiply to $1+U$.

For $j<3$, (3) gives order at least five in $U$. Then
$A_j^2-(1+U)B_j^2$ has degree at most four and is divisible
by $U^5$, hence is zero. Since $1+U$ has a simple zero,
both polynomials vanish. Consequently **every** surviving
monomial $U^iT^j$ has $j\ge3$.

Suppose $n\le5s$ at both primes, so $w\le4s$. We claim
$$
                    (j-3)s+(i-3)w\ge2\min(s,w) .              \tag{4}
$$
For $i\le3$ use $j\ge17-4i$ in (3) and $w\le4s$,
giving a lower bound $2s$. For $i=4$ we have $j\ge4$,
giving $s+w$. For $i\ge5$ use $j\ge3$ to obtain $2w$.

The series coefficients are integral at both odd primes and
the series converge since $s,w>0$. By (4),
$$
       \operatorname{ord}_r N\ge6n+4\min(s,w)\ge6n+4.
$$
Therefore $x^6(pq)^4\mid N$. But $(pq)^4\ge(7\cdot17)^4>
8\cdot15\,000\,000$, contradicting (2).
