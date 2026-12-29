# Residual gcds and slopes at six Hadamard blocks

**2026-12-29. Proposed computer-assisted necessary conditions,
AI-generated and unrefereed.** Consider a primitive proper grid with
all center primes full and exactly four occupied directions, all of
one parity. Fix a block of prime norm
$p\in\{1217,2113,2593,3089,4993,7529\}$. No upper bound or
multiplicity restriction is imposed on the other three blocks.
No condition on the outer gcds is assumed.

Use [the Hadamard orientation](README.md#1-orientation) with the
Gaussian parameter $\alpha=x+\mathrm i y$ of norm $p$ from
[the block table](common_parts.py). Simultaneous conjugation
permutes opposite lines and negates both offsets, leaving their
ratio unchanged. Write $s=(1,s_b,s_c,s_d)$ for the tested row,
$$
 B+\mathrm i A=\alpha^8,\qquad n=p^4,\qquad
 U_s=\prod_j Z_j^{s_j}=(B+\mathrm i A)/n,\qquad K=B^2-A^2.
$$
Here $a,b,c=a+b,d=a-b$ denote the **integral** offsets, so
$\Im Z_j^2=j/e^2$.

## 1. The four gcds

Order the outer gcds by midpoint offset $+a,-a,+b,-b$ and sign
each gcd to be $1\bmod4$. Put
$k=1+s_c+s_d$ and $l=s_b+s_c-s_d$. The signed gcd tuple must
be one of
$$
\begin{aligned}
 &(B+kA, B-kA, 1, 1) &&\text{if } |k|=1,\\
 &(1, 1, B+lA, B-lA) &&\text{if } |l|=1.
\end{aligned}
$$

The [four-class certificate](outer-classes.md) first rules out
two nonsquare axes. If the opposite gcds of an axis have square
product, their coprimality makes both squares. Thus, for $r$
distinct prime factors of $K$, it remains to test $2\cdot3^r-1$
assignments. Choose an axis and assign each prime to its first
line, its second line, or neither. Count the all-empty assignment
only once. The [new certificate](residual_slopes.py) performs
the previous calculation and applies exactly the same two local
tests to these assignments at the primes in `EXTRA`. It checks
equality of the surviving square-class representatives with the
tuples displayed above in every row.

These representatives give the actual signed gcds. Indeed if
$q^v$ divides an outer gcd, the offsets after division by $e^2$
are $0,\pm1$ in the appropriate slots modulo $q^{2v}$. Thus one
$Z_j^2$ is $\pm1$ and the other three are $\pm\mathrm i$
modulo $q^v$, since the three disappearing roots are divisible
by $q^v$. Hence $q^v\mid K$ by taking the real part of $U_s^2$.
The product of the gcds therefore divides $|K|$, which is
squarefree in the six cases. In fact the tuples give product
$|K|$.

There is a reason for these residual patterns. For example, when
$|l|=1$, the degenerate grid
$Z_a=1$, $Z_b=Z_c=Z_d^{-1}=U_s^l$ at center root $n$ has the
specified vertex and the second tuple. Likewise $Z_b=1$,
$Z_a=Z_c=Z_d=U_s^k$ gives the first when $|k|=1$.
These grids repeat entries and fail fullness.

## 2. Center slopes

Work at the place $\mathrm i\mapsto i=-x/y\bmod p$ and write
$X_j,Y_j$ for the signed integer roots at offsets $+j,-j$. At this
place $e Z_j^{s_j}$ vanishes and $eZ_j^{-s_j}$ is a unit. Thus
$$
 Y_j=-i s_j X_j,\qquad
 eZ_j^{-s_j}=(1-i s_j)X_j,\qquad
 (eZ_j^{-s_j})^2=-2i s_j j \pmod p.
$$
The middle expression is a square by Gaussian factorization
and fullness. In particular $\chi_p(X_a)=\chi_p(1-i)$, which
is **negative for 7529**.

The four last expressions are fourth powers. Their product is
an eighth power, since the fixed Gaussian factor appears four
times in the same orientation and every other block appears
twice in each orientation by orthogonality. Since $p\equiv1\bmod8$,
$-1$ is a fourth power. Also $(-2i)^4$ is an eighth power and
$a=X_a^2\bmod p$ is a square. Thus
$$
 t=b/a,\quad 1+t,\quad 1-t
 \quad\text{are nonzero fourth powers,}\qquad
 t(1-t^2)\quad\text{is an eighth power.}
$$

For each such $t$, divide the eight signed integer roots by $X_a$
modulo $p$. Enumerate the three remaining positive-offset root
ratios with squares $t,1+t,1-t$, and obtain their opposite roots
from $Y_j=-i s_jX_j$. Apply the
[four line characters](outer-classes.md#1-signed-classes-on-the-four-outer-progressions)
to these ratios, restoring the factor $\chi_p(1-i)$. Require
simultaneous agreement with one tuple from §1. The results are
as follows. The signs in the third column denote the four gcd
characters, and the initial count is before this comparison.

| $p$ | Initial | Characters | Remaining $t$ |
|---:|---:|:---:|---|
| 1217 | 6 | `++++` | $\pm78$ |
| 2113 | 22 | `++++` | $\pm\{65,86,172\}$ |
| 2593 | 18 | `++++` | $\pm\{18,144\}$ |
| 3089 | 42 | `++++` | $\pm\{139,197,200,392,583,782,1367,1505\}$ |
| 4993 | 50 | `++++` | $\pm\{8,554,624,712,1630,1939\}$ |
| 7529 | 36 | `++--` | $783,2024,2586,2862,4543,5080,5290,6007,6157$ |
| 7529 | 36 | `--++` | $3533,3588,3827,4289,5171,5763,5962,6181,6865$ |

At 7529 the two lines use the same initial slopes. The first
requires $|l|=1$ and the second $|k|=1$.

## 3. Simultaneous projections

For $H_1=(+,+,-,-)$, $H_2=(+,-,+,-)$, $H_3=(+,-,-,+)$,
let $V_j$ be the vertex with row $sH_j$ (componentwise).
All three are units at the chosen place. In this residue field set
$$
 X=s_cV_2,\qquad Y=-s_dV_3,\qquad Z=s_bV_1.
$$
For instance $V_2V_3=Z_a^{2s_a}Z_b^{-2s_b}=s_bt$ by §2.
Using the other two products in the same way gives
$$
 XY=-t,\qquad ZX=1-t,\qquad ZY=-(1+t).
$$
Hence $X^2=t(1-t)/(1+t)$, $Y=-t/X$, $Z=(1-t)/X$.
There are only two simultaneous sign choices. The two
[mixed determinants](../four-prime-endpoints/README.md#2-a-square-from-the-two-mixed-pairs)
with first coordinates $A/n$ and $B/n$ have respective second
coordinates reducing to $(X-X^{-1})/(2i)$ and $(Y+Y^{-1})/2$.
For the latter exchange $c,d$ and negate $b$, which switches
the sign product and uses the real coordinates. For the aligned
pair recover $V_1=s_bZ$.

## Reproduction

From the repository root run

~~~sh
python3 -B research/hadamard/residual_slopes.py
~~~

The script checks the exact gcd tuples and prints the slope sets.
The function `slopes_for_prime(p)` returns the union over rows
after verifying the certificate for that prime.
