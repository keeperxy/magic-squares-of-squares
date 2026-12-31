# A quartic character test at 41 for the two shared powers

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use $x=PQR$ and the [remaining cases](README.md), with $P,Q$
shared and $R$ free. In the mixed case take $P$ on the side, and
when both powers are on the diagonal take equal orders at $P$.
Write $D=(z_1,z_2)$ for the other diagonal gcd. The
[character of 3](../three-primitive-characters/all-gcds.md#1-results)
already gives $R G_3\equiv\pm1\bmod24$ and $D\equiv G_3\bmod24$.
Here we split the squares modulo 41 into two types using the
prime generators in $\mathbf Z[\sqrt2]$. The result works for
arbitrary exponents of the three primes.

## 1. The character and the test

For a power $S=s^e$ of a split odd prime $s\ne41$, choose
$\pi\in\mathbf Z[\sqrt2]$ with $|N(\pi)|=s$ and put
$\alpha_S=\pi^{2e}/S$. Reduce at $\sqrt2=17\bmod41$ and define
$$
             \alpha_S^{10}=9^j,\qquad
             k(S)=\min(j,4-j),\quad 0\le j<4 .
$$
Here 9 has order four. The choice of generator has no effect.
The ring is norm Euclidean, conjugation inverts $\alpha_S$, and
the unit $1+\sqrt2$ reduces to 18 of order five. In particular
$k(S)=1$ exactly when $(S/41)=-1$. For a square $S\bmod41$ the
two possible values are 0 and 2.

**Suppose $41\nmid x$.** The following matrices have rows indexed
by $k(P)=0,1,2$ and columns by $k(Q)=0,1,2$. Each entry lists
the permitted digits for $k(R)$. For example $02$ allows 0 and 2.
$$
 \begin{array}{c|c|c}
 \text{different sides}&\text{side and diagonal}&
                 \text{both on diagonal}\\ \hline
 \begin{pmatrix}01&01&01\\01&02&12\\01&12&12\end{pmatrix}&
 \begin{pmatrix}01&2&12\\01&012&12\\01&0&01\end{pmatrix}&
 \begin{pmatrix}01&2&12\\2&12&2\\12&2&01\end{pmatrix}
 \end{array}                                                       \tag{1}
$$
In particular when all three powers are squares modulo 41, put
$a=k(P)/2$, $b=k(Q)/2$, $c=k(R)/2$. Then in the same order
of cases we have respectively
$$
             c=ab,\qquad c=(1-a)b,\qquad c=a+b\bmod2 .          \tag{2}
$$
In every case $41\mid D$ **if and only if** all three powers are
squares modulo 41 and $k(R)=2$.

For example in the mixed case $k(P)=0$, $k(Q)=1$ forces
$k(R)=2$ even though the ordinary quadratic character does not
distinguish 0 from 2.

## 2. Reduction to three labels

For any unit $w$ at the chosen place write $w^{10}=9^j$ and
denote the reduction of $j\bmod4$ up to sign by $[j]\in\{0,1,2\}$.
For a line element $w_i$ the square $u_i=z_i^2/x^2$ equals
$(w_i-w_i^{-1})^2/4$. The possibilities are
$$
 \begin{array}{c|l}
 [j] & u_i \\ \hline
 0 &0,1,8\\
 1 &4,9,20,31,36\\
 2 &32,39,40 .
 \end{array}
$$
One can check the rows by taking $w=1,\ldots,20$ in the field,
as negating $w$ changes neither quantity. Put $u=u_1,v=u_2$.
We need $u_3=u+v-1$ and $u+u_3,v+u_3$ squares, including zero.
Up to exchanging the sides the complete list consists of
$(1,v,v)$ for the eleven tabulated values of $v$, and
$$
 (0,0,40),\quad(31,31,20),\quad(20,20,39),\quad
 (4,39,1),\quad(9,32,40).
$$
Indeed for each unordered pair from the three rows one need only
keep $u+v-1$ in the rows and check that $2u+v-1,u+2v-1$ belong to
$$
 \{0,1,2,4,5,8,9,10,16,18,20,21,23,25,31,32,33,36,37,39,40\}.
$$
Thus the admissible triples of labels up to exchanging the first
two entries are
$$
                   000,002,011,022,111,112,120,122.               \tag{3}
$$
Precisely $002$ corresponds to $41\mid D$.

In the [orientation at $R$](README.md#1-the-free-power-and-the-signs),
write $A,B,C$ for exponents modulo four of the three generators
at $P,Q,R$, with their signs chosen according to the places of
positive order in the indicated columns. Thus
$[A]=k(P),[B]=k(Q),[C]=k(R)$. The three exponents of
$w_1,w_2,w_3$ before taking labels are as follows.
$$
 \begin{array}{c|ccc}
  & w_1&w_2&w_3\\\hline
  P\text{ on side 1},\ Q\text{ on side 2}
          & B+C&A+C&-A-B+C\\
  P\text{ on side 1},\ Q\text{ diagonal}
          & B+C&\sigma A-B+C&A+C\\
  P,Q\text{ diagonal}
          & A+B+C&A-B+C&C
 \end{array}                                                       \tag{4}
$$
Here $\sigma=1$ for equal orders at $P$ and $-1$ for opposite
orders. Indeed writing each $w_i$ as a product of the three
generators with exponents $0,\pm1$ leaves a unit. Its tenth
power is one modulo 41, giving (4).

For clarity, (1) can be read from (4) by the following rule for
each cell $(i,j)$. For $c=0,1,2$, substitute $(A,B,C)=(\pm i,\pm j,c)$.
Keep $c$ if one choice, after taking labels and sorting the first two
labels, occurs in (3). Simultaneous negation allows $C=c$.
Both choices of $\sigma$ give the same matrix. Formula (2) follows
by restricting to even labels. For the label triple $002$ the
first two exponents in (4) must be 0 and the third 2 modulo four.
For different sides this gives $(A,B,C)=(2,2,2)$, and for the
mixed case it gives $(0,2,2)$. For two diagonal powers it gives
$C=2$, $2B=0$ and $A+B=2$, hence $(0,2,2)$ or $(2,0,2)$.
This proves the assertion about $D$.

## 3. When 41 itself is present

The free power $R$ cannot be a power of 41. Otherwise $z_1,z_2,z_3$
are units there. Dividing the corner and midpoint equations by
$z_3^2$, the nonzero squares $u,v$ for $z_1,z_2$ must satisfy
$u+v=1$ with both $1+u,1+v$ squares, impossible by the list in §2.

When 41 is shared, the following congruences hold modulo four.
Only characters of the other two powers occur.

| Location of the two powers | Power at 41 | Congruence |
| --- | --- | --- |
| Different sides, exchanging $P,Q$ if necessary | $P$ | $k(Q)\equiv2k(R)$ |
| Side and diagonal, opposite orders at $P$ | $P$ | $k(Q)\equiv2k(R)$ |
| Side and diagonal, equal orders at $P$ | $P$ | $k(Q)=0$ |
| Side and diagonal | $Q$ | $k(P)+2k(R)\equiv2$ |
| Both on the diagonal | $P$ | $k(Q)=1$ |
| Both on the diagonal | $Q$ | $k(P)+k(R)$ is odd |

Indeed form the quotient of the other two lines at 41 for equal
orders, or their product for opposite orders. This is a unit at 41.
The [two-line identity](../full-double-support/README.md#1-the-two-primitive-lines)
shows its square reduces to $1$ for a shared side and $-1$ for
a shared diagonal, since the complementary product or quotient has
a pole after adding or subtracting its inverse. Thus the exponent
of its tenth power relative to 9 is 0 or 2 respectively. In (4)
take the difference or sum of the two relevant columns, cancelling
the factor at 41 **before** reduction. For instance the last
row of this table uses $2A+2C\equiv2\bmod4$.
