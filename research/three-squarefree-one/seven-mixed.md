# A forbidden ratio between a side and the diagonal

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

**Theorem.** At any coefficient corner of a proper grid of nine
positive rational squares, a diagonal line $i$ and a neighboring
line $b$ cannot have either ratio
$$
                  w_i/w_b\in\{(11+6\sqrt2)/7,(9+4\sqrt2)/7\}
$$
for any endpoint signs. Together with the
[neighboring-line calculation](seven-side.md) this excludes the
first ratio between **any** two lines at such a corner, irrespective
of support or height. In particular $p=7$ is impossible in
the [first sign table](README.md#1-the-three-orientations).

We use a curve over the field of eighth roots of unity. Its rank
bound is two. Comparing four reductions at 137 gives more
conditions than the two independent formal directions can satisfy.

## 1. Five binary forms for the first ratio

Write $A+B\sqrt2=(3-\sqrt2)w_i$ and $J=x/7$ as in the
[previous note](seven-side.md#1-five-rational-squares).
Here $x$ is the starting corner root. We again have
$$
      2B^2-A^2=7,\qquad Z_i/J=3A+2B,\qquad Z_b/J=3A-2B .
$$
Now the third endpoint $z_j$ is on a side, so
$z_j^2/J^2=49+24AB$. The midpoint between $z_i,z_b$
has square divided by $J^2$ equal to $9A^2+4B^2$. The
midpoints of $x,z_j$ and $z_i,z_j$ give $49+12AB$
and $A^2+18AB+9B^2$ respectively.

**Rational-point assertion.** For coprime integers $a,b$ with
$b>0$, the five forms
$$
 \begin{aligned}
     F&=14b^2-7a^2,& M&=9a^2+4b^2,\\
     Z&=F+24ab,& Y&=F+12ab,& W&=a^2+18ab+9b^2
 \end{aligned}                                                   \tag{1}
$$
are all squares only for
$$
            \xi=a/b=\xi_0=-1/2\qquad\text{or}\qquad \xi_1=5/4.
$$
Taking $a/b=A/B$ gives (1) by homogeneity. Both indicated
values of $\xi$ give $|3A-2B|=7$ and hence repeat a square.
We prove the assertion below.

## 2. Three square roots

Write $\omega=\zeta_8$, $s=\omega-\omega^3=\sqrt2$ and
$\mathrm i=\omega^2$. Use the field $K=\mathbf Q(\omega)$.
From $F$ we get $2b^2-a^2=7j^2$ for a positive integer $j$.
Then $a,j$ are odd and $b$ is even by reduction modulo 4
and 8. At 3 the equation gives $a^2+b^2+j^2=0\bmod3$,
so all three are units. At 7 we have $a\equiv\pm3b$ with
$b$ a unit. The minus sign would give $Z\equiv-9b^2$,
a nonsquare. Thus $a\equiv3b$.

We claim
$$
 \frac{a+s b}{-1+2s}\in\mathbf Q(s)^{*2},\qquad
 \frac{3a+2\mathrm i b}{-3+4\mathrm i}\in\mathbf Q(\mathrm i)^{*2},
 \qquad W\in\mathbf Q^{*2}.                                    \tag{2}
$$
In the first quadratic field the conjugates of $a+s b$ are
coprime by parity and primitivity. The norm is $-7j^2$ and
the prime of odd order over 7 is the one with $s=-3\bmod7$,
as for $-1+2s$. The quotient has even ideal orders and is
totally positive since $-s<a/b<s$ in the positive embedding.
Use the norm Euclidean ring $\mathbf Z[\sqrt2]$ and that
totally positive units are squares. In the Gaussian ring
the conjugates of $3a+2\mathrm i b$ are coprime by the same
parity and primitivity, using $3\nmid b$. Their product $M$
is a square. Thus $3a+2\mathrm i b$ is a unit times a square.
Its real part is odd, excluding the units $\pm\mathrm i$.
Also $-3+4\mathrm i=(1+2\mathrm i)^2$. This proves the second
condition. The third is in (1) and $W$ cannot vanish
because its two roots in $\xi$ are irrational.

Set
$$
       (\rho_1,\rho_2,\rho_3,\rho_4)=
       (-s,-9-6s,-9+6s,-2\mathrm i/3).
$$
By (2) the expression
$$
                     \prod_{k=1}^4\frac{\xi-\rho_k}{\xi_0-\rho_k}
                                                                   \tag{3}
$$
has a square root which is a product of an element of
$\mathbf Q(s)$ and one of $\mathbf Q(\mathrm i)$. Indeed (3)
is $(2/b)^4$ times the product of the three entries of (2).

## 3. The rank-two projection

Let $z=1/(\xi+s)$, $z_k=1/(\xi_k+s)$ for $k=0,1$ and put
$$
  r_j=\frac1{\rho_{j+1}+s}\quad(1\le j\le 3),\qquad
          D=\prod_{j=1}^3(z_0-r_j),\qquad e_j=r_j/D .
$$
The product $\prod_j(z-r_j)/D$ equals (3) times $(z/z_0)^4$.
It therefore has a square root $u$ with the same product
property. We have points
$$
  P=(z/D,u/D),\qquad Q_k=(z_k/D,u_k/D)
$$
on the elliptic curve $E:\ y^2=\prod_j(x-e_j)$ over $K$, where
$$
        u_0=1,\qquad
        u_1=\frac{23}4(z_1/z_0)^2(1+s)\frac{4+\mathrm i}{1+2\mathrm i}.
$$
The latter choice follows by taking $(a,b)=(5,4)$ in (2).

The third line of the [rank certificate](seven-side.gp) gives

~~~text
["mixed", 13, 30, 26, 2]
~~~

Run it with PARI/GP 2.17.3 from the repository root.

~~~sh
gp -q research/three-squarefree-one/seven-side.gp
~~~

The [full 2-descent argument](seven-side.md#3-two-elliptic-curves-of-rank-at-most-one)
applies unchanged with the following data. The class number
is certified to be one. The field has no real places and
has two complex places, which impose no constraints. The
single prime above 2 has ramification index four. Use the
ninth power of that prime for its unit squares, and require
dimension six for the local image. At odd primes the required
dimension is two. The two global square classes give 30 binary
coordinates for the 13 finite primes and the two unit classes.
The local constraints have rank 26. After subtracting two
for $E(K)[2]$, the rank is at most two.

## 4. The four places over 137

Set $l=137$. The four roots of $\omega^4+1$ modulo $l$ in
the order used below are $10,41,96,127$. Reducing (1) leaves
the projective residues
$$
                       0,\ 54,\ 68,\ 104,\ 106,\ 116,\ \infty .
$$
Also require (3) to be a square at the four places. This leaves
just $68,104$, the reductions of $\xi_0,\xi_1$. These lists
are obtained by taking $(a,b)=(0,1),\ldots,(136,1),(1,0)$
and checking membership in the squares of $0,\ldots,68$.
For (3) use
$\prod_j (a-b\rho_j)(\xi_0-\rho_j)$, whose factors in the
second parenthesis are all units at these places.

Fix $k$ with $\xi\equiv\xi_k\bmod l$. The point $P$ reduces
to $\sigma_j Q_k$ at each of the four places, with
$\sigma_j=\pm1$. These signs satisfy
$$
                            \prod_j\sigma_j=1 .                  \tag{4}
$$
Indeed $u/u_k$ lies in $\mathbf Q(s)^*\mathbf Q(\mathrm i)^*$.
The four places pair the two images of $s$ with the two
images of $\mathrm i$ in all possible ways. The four values
of this product arranged in a two-by-two matrix have zero
determinant. All are units, so the same identity holds for
their reductions $\sigma_j$, proving (4).

Write $T=-x/y$ for the formal parameter on $E$. The table
contains the lifts of $\omega$ modulo $l^2$, the common
reduction order $n_j$ of $Q_0,Q_1$ at each place and
the two values $T(n_jQ_k)/l\bmod l$. All the displayed
models have good reduction and $D,z_k,u_k$ are units.

| $\omega\bmod l$ | Lift | $n_j$ | $k=0$ | $k=1$ |
|---:|---:|---:|---:|---:|
| 10 | 15628 | 64 | 121 | 9 |
| 41 | 12919 | 76 | 75 | 66 |
| 96 | 5850 | 16 | 1 | 23 |
| 127 | 3141 | 36 | 80 | 78 |

For a direct calculation substitute each lift in §3 and
use the chord law up to $(n_j-1)Q_k$ modulo $l^2$. All
slopes after the initial doubling have unit denominators
through this multiple. Check the last point reduces to
$-Q_k$ and use
$$
 T(n_jQ_k)\equiv
      \frac{x(Q_k)-x((n_j-1)Q_k)}{2y(Q_k)}\pmod{l^2}.
$$
This follows from translation at $-Q_k$ as in the
[split-prime comparison](seven-side.md#4-a-split-prime-comparison).

Put $N=\operatorname{lcm}_j n_j=10944$. Multiplying the last
two columns by $N/n_j$ gives the vectors of $T(NQ_k)/l$
at the four places modulo $l$,
$$
    U_0=(4,114,136,71),\qquad U_1=(32,51,114,11).
$$
They are independent. In particular the subgroup $B_0$ of
$E(K)$ formal at all four places has rank exactly two and
the image of its reduction map $T/l\bmod l$ is
$\langle U_0,U_1\rangle$. In fact $B_0$ is torsion-free
and finitely generated of rank at most two. The map is
additive and kills $lB_0$, and the two points $NQ_k$
supply the lower bound. Moreover the leading residue vector
of any nonzero point of $B_0$, after removing the minimum
of its four depths, lies in the same span. Indeed the
kernel of the reduction map is exactly $lB_0$ by dimension.
Multiplication by $l$ increases each depth by one with
unchanged leading residue since $[l]T=lT+O(T^3)$.

## 5. Comparing rational parameters

At the four places the derivatives of the formal parameter
of $P-Q_k$ at $\xi_k$ on the branch through $Q_k$ are
$$
 V_k=-z_k^2/(2u_k),\qquad
 V_0=(69,112,69,112),\qquad V_1=(122,20,26,136)\pmod l .
$$
This uses $dx/(2y)$ and $dz/d\xi=-z^2$. The local expansions
in $\xi-\xi_k$ are integral since the denominators and the
ordinates of the comparison points are units. On the opposite
branch the derivative changes sign.

Negate $P$ globally if needed to make the first sign positive.
For coordinatewise multiplication by a sign vector write
$\sigma V$. If the signs are mixed, $NP\in B_0$ still holds,
and its vector $T(NP)/l\bmod l$ is
$$
             \sigma U_k+ N\,\frac{\xi-\xi_k}{l}\,\sigma V_k .
$$
Here the same scalar occurs at all four places since $\xi$
is rational. This vector must belong to
$\langle U_0,U_1\rangle$. However the determinants with
rows $U_0,U_1,\sigma V_k,\sigma U_k$ are as follows modulo 137.

| $k$ | $++--$ | $+-+-$ | $+--+$ |
|---:|---:|---:|---:|
| 0 | 91 | 30 | 16 |
| 1 | 40 | 29 | 68 |

These are precisely the mixed patterns allowed by (4).
All are impossible.

Thus $P-Q_k$ itself lies in $B_0$. If $\xi\ne\xi_k$, its
leading residue vector is a nonzero scalar multiple of $V_k$.
But the minors in the first three columns of $U_0,U_1,V_k$
are 82 and 89 modulo 137 respectively. This excludes both
directions and proves $\xi=\xi_k$, completing the first case.

## 6. The second ratio

For $w_i/w_b=(9+4s)/7$, put $A+Bs=(2s-1)w_i$. Then
$A^2-2B^2=7$, $Z_i/J=A+4B$ and $Z_b/J=-A+4B$.
The five squares in (1), in the same order, become
$$
 F=7a^2-14b^2,\quad M=a^2+16b^2,\quad
 Z=F+16ab,\quad Y=F+8ab,\quad W=4a^2+12ab+b^2 .
$$
The new comparison values are $\xi_0=-3$ and $\xi_1=5/3$.
Both give $|-A+4B|=7$. We give the data and the changes
to the argument above to prove these are the only possibilities.

Now $a^2-2b^2=7j^2$ forces $a,b,j$ odd. Indeed even $a$
would give order one at 2 on the left, and odd $a$ gives
odd $j$ and then odd $b$ modulo 8. At 7 we must have
$a\equiv-3b$, as the other choice gives $Z\equiv6b^2$.
It follows that $(a+sb)/(-3+s)$ has even ideal orders and
positive norm. Up to a sign it is a square in $\mathbf Q(s)$,
so it has a square root in
$\mathbf Q(s)^*\mathbf Q(\mathrm i)^*$ even for negative sign.
Also $(a+4\mathrm i b)/(-3+4\mathrm i)$ is a Gaussian square
by the odd real part and coprimality. Use
$$
    (\rho_1,\rho_2,\rho_3,\rho_4)
            =(-s,-(3+2s)/2,-(3-2s)/2,-4\mathrm i).
$$
With these roots (3) equals $b^{-4}$ times the product
of the two new ratios and $W$, giving the same product
property. Section 3 applies with $u_0=1$ and
$$
         u_1=-51\omega^3+\tfrac{833}5\omega^2-187\omega+\tfrac{476}5 ,
$$
as can be checked by squaring. The fourth line of the same
certificate gives $[\text{mixed9},10,24,20,2]$.

Use $l=113$. Checking (1) with the new forms leaves
$0,14,51,53,77,110,\infty$, and (3) leaves $77,110$,
the two comparison residues. All denominators used locally
are units. The orders of $Q_0,Q_1$ can now differ. The
corresponding table gives $n_{j,k}$ and
$T(n_{j,k}Q_k)/l$ in the order $k=0,1$.

| $\omega\bmod l$ | Lift | Orders | Leading residues |
|---:|---:|---:|---:|
| 18 | 6346 | $50,50$ | $4,84$ |
| 44 | 10779 | $10,30$ | $25,31$ |
| 69 | 1990 | $54,54$ | $97,70$ |
| 95 | 6423 | $50,50$ | $27,75$ |

Taking the least common multiple $N=1350$ gives
$$
 \begin{aligned}
 U_0&=(108,98,52,51), & U_1&=(8,39,55,104),\\
 V_0&=(18,18,104,104),& V_1&=(27,32,111,76).
 \end{aligned}
$$
The two minors for the constant signs are 66 and 36 modulo
113. The mixed determinants in the order of §5 are
$(35,65,13)$ and $(23,91,112)$. They are all nonzero,
so the same argument gives the claimed exclusion.
