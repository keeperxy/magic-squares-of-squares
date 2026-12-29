# A rational line test on four cells

**2026-12-29. AI-generated proposed proof, unrefereed.**
This is the arithmetic step in the [eight-point argument](eight.md).

Fix a triple $T_0$ in coefficient order. Let $d$ be a nonzero
rational entry vector vanishing on $T_0$. Choose four cells
$J$ outside $T_0$ and let $\lambda$ be a nonzero relation among
their four entry forms. All entries $d_j$ for $j\in J$ are
nonzero. Relabel these four cells locally by $1,2,3,4$.

**Lemma.** Suppose $u\in(\mathbf Q^\times)^4$ is such that
$z_j=u_j^2/d_j$ are pairwise distinct and the line spanned
by $u,d/u$ lies on the quadric $\sum\lambda_j x_j^2=0$.
Then $T_0$ contains the center. The four cells can be paired
so that on each pair the $d$ values are opposite and the
two $u$ values agree up to sign. The precise pairings are
given below.

## 1. Possible weights

Put $w_j=\lambda_j d_j$. The line condition is exactly
$$
          \sum w_j=\sum w_j z_j=\sum w_j/z_j=0.                 \tag{1}
$$
Every relation involves at least three cells. If one weight
vanishes, eliminating the third coordinate from the two
weighted means on the others forces
$w_1w_2(z_1-z_2)^2=0$ after reordering. Hence all weights are
nonzero. The product $\prod\lambda_j$ must be a square, since
a nondegenerate quadratic form in four variables containing
a rational totally isotropic plane is hyperbolic.

If two weights cancel, order the cells and scale $\lambda$ to
get $w=(1,-1,-c,c)$. From (1),
$$
              z_1-z_2=c(z_3-z_4),\qquad z_1z_2=z_3z_4 .
$$
For $c=\pm1$ the pairs coincide up to order or simultaneous
negation of both members of one pair. **The latter possibility
requires care.** If the differences agree and the products agree,
the second pair is either the first pair or $(-z_2,-z_1)$.
Only the negative alternative can preserve distinctness. It
forces rational squares in the ratios $-d_i/d_j$ for the
matched pairs. We handle it below using the actual entry forms.

## 2. A short list of configurations

Use labels $3i+k+4$ for the coefficient grid. Multiplying $d$
or $w$ by a common nonzero rational is harmless.

* For a horizontal outer triple take $d=1+i$. The other two
  rows have $d$ equal to 1 and 2. A choice of three cells in
  a single row gives a zero weight. For two cells in each row,
  order each pair by increasing column, with column spacings
  $a,b\in\{1,2\}$ respectively. Then $c=2a/b$ in §1. The
  negative alternative at $c=1$ is impossible since all $d_j$
  have the same sign.
* For the central horizontal triple take $d=i$. The same
  grouping gives $c=-a/b$. When $a=b$ the only surviving
  possibility matches the first cell of one row to the first
  of the other, and likewise for the second cells. Here and
  below the matched $u$ values agree up to sign. When $a\ne b$
  interchange rows and change the sign of $d$ if needed so
  $a/b=2$.
* For a diagonal take $d=i+k$, with $T_0=246$. Here is the full
  calculation, up to reflections preserving the triple as a set.
  The determinant column is modulo rational squares. To reproduce
  a row take the alternating three-column minors of the matrix
  with columns $(1,i,k)$ for the four listed cells, then multiply
  each minor by its corresponding $d_j$ to obtain $w$ up to
  scale. Rows in one group allow a permutation and an overall
  sign on $d$.

| Choices of $J$ | Representative | $w$ on the representative | $\prod\lambda_j$ |
| --- | --- | --- | --- |
| 0135, 0137, 1578, 3578 | 0135 | $(-4,2,1,1)$ | 1 |
| 0138, 0578 | 0138 | $(-3,1,1,1)$ | 3 |
| 0157, 0357, 1358, 1378 | 0157 | $(4,-3,-2,1)$ | 3 |
| 0158, 0378 | 0158 | $(1,-1,-1,1)$ | 1 |
| 0178, 0358 | 0178 | $(-2,1,-1,2)$ | 1 |
| 1357 | 1357 | $(-1,1,-1,1)$ | 1 |

In the two rows with all absolute weights equal the surviving
pairs are interchanged by the reflection $(i,k)\mapsto(-k,-i)$.
This follows directly by pairing equal weights with opposite
$z$ in §1. For 0178 reorder as $1,7,0,8$ to get
$d=(-1,1,-2,2)$ and $c=2$.

## 3. Excluding the remaining rows

In the cancelling cases with $|c|\ne1$, put
$$
 a=c\,d_1/d_3,\qquad b=d_1^2/(d_3d_4),\qquad h=d_3/d_4,
 \qquad t=u_3/u_1 .
$$
Here $a,b$ are new quantities, independent of the spacings
used in §2. By the product relation and the difference relation,
$$
 (1-at^2)u_1^2=(bt^2-ah)u_4^2,\qquad
 v^2=(1-at^2)(bt^2-ah),\quad v=(1-at^2)u_1/u_4 .
$$
Neither factor vanishes since $a^2h=c^2b$ and $c^2\ne1$.
Consequently
$$
 X=-ab t^2,\qquad Y=-ab t v,\qquad
 Y^2=X(X+b)(X+c^2b).
$$
Over $\mathbf Q$, scaling $b$ by a square gives an isomorphic
curve. The outer and central cases have $b>0$ square,
$|c|=2$ or $4$. The diagonal case has $-b$ square and $c=2$.
By §4 the latter curve has no such point with $Y\ne0$.
For positive $b$ we must have $X/b=\pm c$, so
$t^2=\pm d_3/d_1$. This excludes the outer case. In the central
case we get $t^2=1$ and $u_1^2=u_4^2$ from the displayed
relation ($a=2,b=h=1$). The product identity gives
$u_2^2=u_1^2$, contradicting distinct $z_1,z_2$.

For 0135 let $(A,B,C,D)$ denote the squares of the four $u$
coordinates. Using $d=(-2,-1,-1,1)$, (1) gives
$$
   2(A-B)=C-D,\qquad 8/A-2/B-1/C+1/D=0 .
$$
If $A=B$ the second equation fails, and $A=4B$ is likewise
impossible. Thus $CD/(AB)=(A-B)/(A-4B)$. Both $x=A/B$ and
$(x-1)(x-4)$ are rational squares, contradicting §4 on the
curve $y^2=x(x-1)(x-4)$ since $x\notin\{0,1,4\}$.
This proves the lemma subject to the following small descent.

## 4. The three elliptic calculations

For $(s,n)=(1,2),(1,4),(-1,2)$ use the curve
$$
       y^2=x(x+s)(x+sn^2)=x^3+a x^2+b x .
$$
Its two-isogenous curve has coefficients
$a'=-2a$, $b'=a^2-4b=(n^2-1)^2$. We use the standard
two-isogeny descent (Silverman, *The Arithmetic of Elliptic
Curves*, [Chapter X, §4][Si]). On either curve the image of
the abscissa in square classes, taking $1$ at the origin and
$b$ at $(0,0)$ for the unprimed curve, has representatives
among the signed squarefree divisors $m$ of $b$. They require
a solution
$$
      v^2=m r^4+a r^2 q^2+(b/m)q^4,\qquad \gcd(r,q)=1 .
$$
Use the primed coefficients on the other curve. The product
of the two image sizes is $4\cdot2^{\mathrm{rank}}$, by
composing the two isogenies to get doubling. We bound it by
four in every case.

* For $s=1$ the primed image is positive, since the nonzero
  roots of its cubic are $(n\pm1)^2$. The class $3$ on that
  side is impossible. The coefficient triples for its quartic
  are $(3,-10,3)$ and $(3,-34,75)$. Opposite parities give
  $3$ modulo eight and two odd arguments give $12$ modulo
  sixteen. Thus the primed image has size at most one for
  $n=2$ and at most two for $n=4$. The unprimed image has
  size at most four, and for $n=4$ the class $2$ fails
  modulo five. Indeed $2r^4+17r^2q^2+8q^4$ is $2$ or $3$
  modulo five for a primitive pair, giving size at most two.
* For $s=-1,n=2$ the unprimed image is positive. The class
  $2$ fails since $2r^4-5r^2q^2+2q^4$ is $2$ modulo three.
  The primed image has size at most four.

To finish, the curves in the order listed have respectively
$8,8,8$ points modulo seven and $8,16,16$ modulo eleven,
including infinity. These counts follow by substituting the
residue classes of $x$. Both primes are good. Injecting
prime-to-residue-characteristic torsion at these two primes
bounds the torsion order by eight. For $s=1$ the four points
with $x=\pm n$ and the four points killed by two account for
all eight. For $s=-1$ there is no rational point of order
four. A nonzero two-torsion point could be doubled to from
a rational point only if the differences of its abscissa
from the other two roots were both squares. This fails at
each of $0,1,4$. The criterion follows also by translating
each of the other two roots to zero and applying the
abscissa homomorphism. This gives exactly the point lists
used in §3.

[Si]: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=350
