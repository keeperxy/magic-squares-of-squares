# Denominators 325 and 533

**Proposed computer-assisted proof, 2026-12-29. AI-generated research, unrefereed.**

**Theorem.** No vertex of a primitive magic square of nine distinct
positive squares can have least denominator 325 or 533.

These two denominators each have two primitive representations by
an odd square plus an even square. The
[composite calculation](composite-cm.md) treats the first column
of representations below. We treat the second, writing
$n=M^2+N^2$, $A=M^2-N^2$, $B=2MN$ and $J=B^2-A^2$.

| $n$ | First pair | Second pair $(M,N)$ | $(A,B)$ for the second | $J$ |
|---:|---:|---:|---:|---:|
| 325 | $(17,6)$ | $(1,18)$ | $(-323,36)$ | $-7\cdot41\cdot359$ |
| 533 | $(23,2)$ | $(7,22)$ | $(-435,308)$ | $-127\cdot743$ |

Run the [certificate](paired_composite.gp) from the repository root
with PARI/GP 2.17.3 or 2.19.1 in a fresh session.

~~~sh
gp -fq -s512M research/hadamard/paired_composite.gp
~~~

## 1. Two simultaneous reference pairs

Take coprime integers $m,l$ with $m$ odd, $4\mid l$ and
$m^2+l^2$ square. For each sign put
$$
 h_\epsilon=-4AB+\epsilon n^2,\quad d_\epsilon=5n^2-8\epsilon AB,
 \qquad H_\epsilon=J(m^2-l^2)+(h_\epsilon+n\sqrt{d_\epsilon})ml .
$$
Assume both norms $\mathrm N H_\epsilon$ are nonzero squares.

The [aligned matrix](aligned-matrix.md#2-matrix) has the following
blocks. Each $d_\epsilon$ is squarefree. At 533 the prime five
appears separately in the two discriminant blocks.

| $n$ | Common | Positive sign | Negative sign |
|---:|---|---|---|
| 325 | $7,13,41,359$ | $401,1549$ | $257,1693$ |
| 533 | $13,41,127,743$ | $5,17,109,269$ | $5,113,617$ |

The two extra rows in each case correspond to 13 and 41.
The nullity is three in both cases. Thus the two classes
$[JH_\epsilon]$ must be the reference pair at $l/m=0$ or the
reference pair at $l/m=B/A$. This permits **choosing the sign
separately for the two reference pairs**.

## 2. Real quadratic descent

Use [the dyadic calculation](../prime-vertices/README.md#5-the-dyadic-calculation)
with the sign conventions there, so
$$
 J_0=-J,\qquad t=-l/m,\qquad
 \alpha=(h_\epsilon+n\sqrt{d_\epsilon})/(2J_0).
$$
Since $m^2+l^2$ is square,
$$
     \left[\frac{1-t^2+2\alpha t}{1+t^2}\right]=[JH_\epsilon] .
$$
Write $k$ for a representative at the chosen reference $t_0$.
Its class is checked by constructing a square root in the
corresponding real quadratic field.

| $n$ | $\epsilon$ | $h_\epsilon$ | $d_\epsilon$ | $k$ | $t_0$ | Hilbert ranks | basis dimensions |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 325 | $+1$ | 152137 | 621149 | 1 | 0 | 2, 4 | 15, 25 |
| 325 | $-1$ | $-59113$ | 435101 | 2267653297 | $36/323$ | 2, 6 | 15, 23 |
| 533 | $-1$ | 251831 | 348605 | 1 | 0 | 3, 7 | 14, 20 |
| 533 | $-1$ | 251831 | 348605 | 155158264105 | $308/435$ | 3, 7 | 14, 20 |

The conductor parameter $f=n$ is divisible by $5^2$ at 325.
The [shared verifier](../prime-vertices/descent.gp) and the
argument in §5 there apply unchanged. The restriction on conductor
multiplicities in the earlier list construction is unnecessary
because §1 above supplies the classes.

In detail the curve $y^2=x^3-k^2(1+\alpha^2)x$ has the point from
$q^2=k(1-t^2+2\alpha t)/(1+t^2)$. With $r^2=1+\alpha^2$ the
four dimensions for the Kummer coordinate $[x-kr]$ are
$(2,2,2,3)$ in every row. This gives injection modulo doubling
at the unique dyadic place and excludes the formal class
$[1-4kr]$. Since $t,t_0\in4\mathbf Z_2$, $k\equiv1\bmod4$ and
$\alpha$ is a dyadic unit, the formal argument gives $t=t_0$.
This leaves just the two reference parameters in each case.

## 3. Application to the grid

Complex conjugation is allowed by reversing all signs. For
$U=(A+\mathrm i B)/n$ the only column in the
[four-norm matrix](../free-support/vertex-norms.md#1-statement) is
359 or 743, respectively, and $(-359/13)=(-743/13)=-1$.
Thus $|J|/L$ is square. The [edge denominator test](edge-denominator.md)
makes $m^2+l^2$ square. Indeed $\operatorname{sf}(325)=13$ has
no prime divisor one modulo eight. At 533 the only such divisor
is $41\equiv9\bmod16$, excluded by equation (2) there.
The [aligned squares](uniform-aligned.md#5-neither-reference-point-can-occur-in-a-proper-grid)
supply both norm conditions and exclude both references, proving
the theorem.
