# The signed vertex exception at 17

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**

**Theorem.** Let $a^2+b^2=n^2$ be a primitive integer triple with
$n>0$ and $ab\ne0$. Suppose
$$
     n^2+a^2=34r^2,\qquad 5n^2+8a^2-12na=17s^2                 \tag{1}
$$
for integers $r,s$. Then $(n,a,|b|)=(5,3,4)$.

This settles the possible dependence of the three classes $2,D,C$
left in the [signed vertex argument](vertex-ranks.md). Here
$|K|=7$ and the [common divisor theorem](common-parts.md) would
force $L=7$. Thus (1) is impossible at a grid vertex with $|K|/L$
nonsquare. The argument does not require the existence of a grid.

The [certificate](vertex_17.py) uses only the Python standard library. Run
`python3 research/hadamard/vertex_17.py` from the repository root.
It checks rank upper bounds by elementary local enumeration, one
exact multiple and three finite reductions on elliptic curves over
$k=\mathbb Q(\mathrm i)$. No generators or index bounds are needed.

## 1. Two curves over the Gaussian field

The first equation in (1) forces $a$ odd, since $n$ is odd.
Write $n=m^2+l^2$, $a=m^2-l^2$ with $m,l$ coprime positive
integers of opposite parity. Indeed $(n\pm a)/2$ are coprime
integers of square product. Put $x=l^2/m^2$. Then (1) gives
$$
    m^4+l^4=17r^2,\qquad
    1+x^2=17(r/m^2)^2,\qquad 25x^2-6x+1=17(s/m^2)^2.             \tag{2}
$$
In particular 17 divides neither $m$ nor $l$. Modulo 17 these
two quadratics force $x=-4$.

The Gaussian integer $l^2+\mathrm i m^2$ has norm $17r^2$ and
is coprime to its conjugate, since its norm is odd and $m,l$ are
coprime. The factor above 17 is $1+4\mathrm i$ by the reduction
$x=-4$. Thus $x+\mathrm i$ has square class $1+4\mathrm i$ in
$k$ up to a unit. The unit class is $1$ for even $m$ and
$\mathrm i$ for odd $m$, since an odd-norm Gaussian square has
odd real and even imaginary part.

Take $c=1-4\mathrm i$ for even $m$, $c=4+\mathrm i$ for odd $m$.
By (2) the product $c(x+\mathrm i)(25x^2-6x+1)$ is a square
in $k$. Consequently
$$
 X=25c(x+\mathrm i)
$$
is the abscissa of a point on
$$
 E_c:\qquad Y^2=X(X-c(3+21\mathrm i))(X-c(3+29\mathrm i)).
$$
Indeed the right side equals $25^2 c^3(x+\mathrm i)(25x^2-6x+1)$.

| $m$ | $c$ | Nonzero roots of the cubic |
|---|---|---|
| even | $1-4\mathrm i$ | $87+9\mathrm i,\ 119+17\mathrm i$ |
| odd | $4+\mathrm i$ | $-9+87\mathrm i,\ -17+119\mathrm i$ |

## 2. Rank at most one on both curves

For either curve $E=E_c$ write $e_j$ for the three displayed
roots of its cubic $f(X)$.
Use the three square classes $[X-e_j]$ over $k$, replacing
the zero at $(e_j,0)$ by $[f'(e_j)]$ and taking three ones at
infinity. This embeds $E(k)/2E(k)$ into triples of classes with
square product. For clarity, the chord law gives the homomorphism
by evaluating $f$ minus the square of the line at each $e_j$.
For a line through $(e_j,0)$ first divide by $X-e_j$ and evaluate
there. Vertical lines give inverse points with identical classes.
For the kernel, take $r_j^2=X-e_j$ with $r_1r_2r_3=-Y$, and put
$u=\sum r_j$, $v=\sum_{j<k}r_jr_k$. Direct doubling shows that
$(X+v,-Y-uv)$ is a half. This works also at a root.

Each class is supported on the Gaussian unit $\mathrm i$ and
the primes
$$
               1+4\mathrm i,\ 1-4\mathrm i,\ 2-\mathrm i,\
               2+\mathrm i,\ 3,\ 1+\mathrm i .
$$
The certificate checks that these include all factors of the
root differences. At another prime a pole has even order by
the cubic, and for integral $X$ at most one factor can vanish,
so again all orders are even. Unique factorization now gives
$2^7$ candidates per class. Take every pair of classes, using
their product as the third.

Here are the local tests. At each listed prime $\pi$ put $k_0=1$
for odd primes and $k_0=5$ at $1+\mathrm i$. A local square class
is determined by valuation parity and the unit part modulo
$\pi^{k_0}$ up to unit squares. This follows by Hensel lifting
since $k_0>2v_\pi(2)$. At the inert prime 3 take the norm of the
residue down to $\mathbf F_3$ to test squareness. At the ramified
prime the unit squares modulo $\pi^5$ are exactly $\pm1$,
by squaring the 16 units.

Put $M=\max_{i\ne j}v_\pi(e_i-e_j)$. The certificate includes
the images at infinity and the three roots, then uses
$$
            X=e_j+\pi^h u,\qquad 1-k_0\le h<M+k_0,
$$
for all units $u$ modulo $\pi^{k_0}$. For negative $h$ it suffices
to use the root zero. Retain the triples whose product is a local
square. Indeed, given a point choose the root maximizing
$h=v_\pi(X-e_j)$. If $h\le-k_0$ the three classes agree and
are therefore trivial. If $h\ge M+k_0$ the other two classes
are fixed as at the root and determine the remaining class.
Otherwise varying $u$ by $\pi^{k_0}$ does not change any class,
by maximality of $h$. This proves completeness of the test.

| Gaussian prime | Local triples per curve | Surviving pairs, even $m$ | Surviving pairs, odd $m$ |
|---|---:|---:|---:|
| $1+4\mathrm i$ | 4 | 4096 | 4096 |
| $1-4\mathrm i$ | 4 | 1024 | 1024 |
| $2-\mathrm i$ | 4 | 256 | 256 |
| $2+\mathrm i$ | 4 | 128 | 64 |
| $3$ | 4 | 32 | 16 |
| $1+\mathrm i$ | 16 | 8 | 8 |

Thus $|E(k)/2E(k)|\le8$. Full rational two-torsion over $k$
and the Mordell-Weil theorem give $\operatorname{rank} E(k)\le1$.

## 3. Even $m$ forces the stated solution

Use the point $P=(425/4,425c/8)$ corresponding to $x=1/4$.
The prime 11 is inert and the curve has good reduction there.
Since 17 is nonsquare modulo 11, (2) gives $11\nmid m$.
Testing the six squares for $x$ modulo 11 against (2) leaves
only $x=3=1/4$. Thus our point reduces to $P$ or $-P$.
Negate it if necessary and write it as $P+Q$ with $Q$ in the
kernel of reduction.

In this kernel use the parameter $t=-X/Y$. Exact addition in
the certificate gives
$$
     31P\text{ in the kernel},\qquad
     t(31P)\equiv 11(5+6\mathrm i)\pmod{121}.                    \tag{3}
$$
For each nonzero kernel point $S$ write $h=v_{11}(t(S))\ge1$.
Its **leading residue** is $11^{-h}t(S)\bmod11$. Multiplication
by any nonzero integer preserves the line of this residue over
$\mathbf F_{11}$ in $\mathbf F_{121}$. Indeed the formal group at
good reduction has integral series and inversion sends $t$ to
$-t$, so $t([j]S)=j t(S)+O(t(S)^3)$. For $11\nmid j$ the
leading residue is multiplied by $j$ modulo 11. For $j=11$ the
valuation increases by one and the leading residue is unchanged,
since $3h>h+1$. This also proves there is no nonzero torsion in
the kernel.

By (3) and the rank bound, if $Q\ne0$ it has a nonzero multiple
equal to a nonzero multiple of $31P$. Its leading residue must
therefore lie on the line of $5+6\mathrm i$. But the chord formula
at $P$ gives
$$
    x(P+Q)-\tfrac14
     =\frac{X(P+Q)-X(P)}{25c}
     =\frac{2Y(P)}{25c}t(Q)+O(t(Q)^2)
     =\tfrac{17}4 t(Q)+O(t(Q)^2).
$$
Here $x(S)=X(S)/(25c)-\mathrm i$ and the expansion is integral
at 11. The coefficient is a nonzero rational unit, so the leading
residue of the difference lies outside $\mathbf F_{11}$. This
contradicts rationality of $x$. Thus $Q=0$, $x=1/4$, and
coprimality gives $m=2,l=1$ as claimed.

## 4. Odd $m$ is impossible

Here $c=4+\mathrm i$. Use the point
$$
                    B=(24+6\mathrm i,240-450\mathrm i).
$$
At the inert primes $p=7,11,19$ the curve has good reduction.
Counting points gives orders $N_p=52,124,364$, respectively,
over $\mathbf F_{p^2}$. In particular there is no nonzero
$k$-rational 13-torsion, by reduction at 11. Thus
$E_c(k)/13E_c(k)$ has dimension at most one over $\mathbf F_{13}$.
It is generated by $B$, since $4B$ reduces to a nonidentity
point at 7 while every 13-fold multiple reduces to a point
killed by 4.

For any point $R$ obtained from (2) there is consequently a
single $j\bmod13$ with $R-jB\in13E_c(k)$. At both 7 and 19
we must have
$$
             [N_p/13]R=[j][N_p/13]B
             \quad\text{in } E_c(\mathbf F_{p^2}).
$$
We enumerate the squares $x\in\mathbf F_p$ satisfying (2) and
both possible ordinates above $X=25c(x+\mathrm i)$. We include
$x=\infty$ when $p\mid m$ is possible. This requires 17 square
modulo $p$ by the first equation of (2), and then $R$ reduces
to the identity since $X$ has a pole.

| $p$ | $x$ | Possible $j\bmod13$ |
|---|---|---|
| 7 | 2 | $\pm3$ |
| 7 | 4 | $\pm2$ |
| 19 | 0 | $\pm4$ |
| 19 | 4 or 5 | $\pm5$ |
| 19 | $\infty$ | 0 |

The two sets are disjoint, excluding odd $m$ and completing the proof.
