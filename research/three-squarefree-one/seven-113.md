# Two square classes at seven rule out the numerator 113

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

Use the hypotheses of the [denominator-49 argument](seven-pair.md).
At a coefficient corner of a primitive grid assume $7\parallel x$
and $7\mid z_b$ for a neighbor $b$. Write $i$ for the diagonal
and $j$ for the other side, both primitive at $x$.

**Theorem.** For any endpoint signs,
$$
               \frac{w_i}{w_j}\ne\frac{113\pm72\sqrt2}{49}.
$$

Together with the [numerator 51 exclusion](seven-pair.md)
this eliminates $p=7$ from the
[second sign table](README.md#3-characters-from-the-shared-and-unshared-primes).
The proof uses the midpoint of $z_i,z_b$ and reduction in
$\mathbf Z[\sqrt2]$ at a single prime above 7.

## 1. Two norms

Write $s=\sqrt2$ and $xw_a=Z_a+s y_a$ with $Z_a=\pm z_a$.
By simultaneous inversion it suffices to exclude the plus sign.
Since $(9+4s)/(9-4s)=(113+72s)/49$, write
$$
                  xw_i=(9+4s)(A+sB),\qquad
                  xw_j=(9-4s)(A+sB).
$$
Here $A,B$ are integers. In fact
$$
 \begin{aligned}
      18A&=Z_i+Z_j,& 8A&=y_i-y_j,\\
      18B&=y_i+y_j,&16B&=Z_i-Z_j ,
 \end{aligned}
$$
and the right sides are even. Also $B>0$, and $A,B$ are
coprime since a common prime would divide $Z_i,y_i$ and
hence $x$. With $C=x/7$ we have
$$
        A^2-2B^2=-C^2,\qquad
        z_b^2-x^2=z_i^2-z_j^2=288AB.                             \tag{1}
$$
Thus $A$ is odd and reduction of the first equation modulo eight
shows that $B$ is odd. Moreover $3\nmid C$ since the primitive line $i$
would otherwise give a square root of 2 modulo 3.
Modulo three, $A^2+B^2\equiv2$, so $3\nmid AB$.

We have $7\nmid B$ since otherwise $A^2\equiv-C^2\bmod7$
with $C$ a unit. Now $49\mid A$ by (1).
Let $r$ be the midpoint root of $z_i,z_b$. We obtain a second
norm directly from $Z_i=9A+8B$ and (1),
$$
            r^2=16A^2+216AB+81B^2
                =(4A+27B)^2-2(18B)^2.                           \tag{2}
$$

## 2. Incompatible residues

Both elements
$$
                \frac{A+sB}{1+s},\qquad
                    4A+27B+18sB                                  \tag{3}
$$
are squares in $\mathbf Z[s]$. Indeed each has square norm by
(1) or (2), and both are totally positive. For the first use
$|A|<sB$ and the signs of $1\pm s$. For the second,
$4A+27B>0$ and the norm is positive.

In each case the conjugate factors are coprime. The first
numerator has odd norm and $(A,B)=1$. The second has odd norm
as well, and an odd prime ideal common to both factors would
divide $4A+27B$ and $18B$. This is impossible by $(A,B)=1$
and $3\nmid A$. The denominator $1+s$ is a unit.
Hence both ideals in (3) are squares. The ring is norm Euclidean
and every totally positive unit is an even power of $1+s$,
proving the claim.

Reduce (3) at $s=3\bmod7$. Since $7\mid A$, the two squares
reduce respectively to
$$
                       3B/4=6B,\qquad (27+54)B=4B
                              \quad\text{in }\mathbf F_7 .
$$
But $6$ is a nonsquare, $4$ is a square and $B$ is a unit.
This contradiction proves the theorem.
