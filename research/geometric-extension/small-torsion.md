# Two torsion tests on the constant CM curve

This note supplies the torsion facts used at the
[zero-step fibers](zeros.md). We work on
$\mathcal E:y^2=x^3-x$ in characteristic zero.

## 1. Orders and abscissas of small degree

Let $P$ be a torsion point of order $n>2$ with $x(P)=X$.
We claim that either of the hypotheses
$$
 [\mathbf Q(X):\mathbf Q]\le2,\qquad
 z=X^2\in\mathbf R,\quad [\mathbf Q(z):\mathbf Q]\le2
$$
implies $\varphi(n)\le4$.

For every unit $k$ modulo $n$ a Galois conjugate of $P$ is
$\pm[k]P$. Indeed choose a prime $l\equiv3\bmod4$ and
$l\equiv\pm k\bmod n$ by
[Dirichlet's theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=1).
One sign always gives compatible residue classes, prime to
the joint modulus. At such a prime $\mathcal E$ has good
reduction with $l+1$ points since $x$ and $-x$ cancel in
the quadratic character sum. Thus
[the Frobenius equation](https://gregoryberry.net/wp-content/uploads/2024/01/Silverman-Arithmetic-of-Elliptic-Curves.pdf#page=159)
is $\Phi_l^2=[-l]$. Lift the arithmetic Frobenius squared
to the decomposition group and use injectivity of good
reduction on prime-to-$l$ torsion.

The abscissas $x([k]P)$ are distinct modulo $k\sim-k$.
When $X^2$ is real, the squares of these abscissas are
also distinct modulo this equivalence. Otherwise
$[\mathrm i]P=[a]P$ for some integer $a$, since
multiplication by $\mathrm i$ negates the abscissa.
Complex conjugation sends $P$ to $[\epsilon]P$ for some
$\epsilon\in\{\pm1,\pm\mathrm i\}$ since $\bar X=\pm X$.
Conjugating $[\mathrm i]P=[a]P$ and cancelling the unit gives
$[-\mathrm i]P=[a]P$, impossible for $n>2$.
This proves the claim.

Here is the entire list of possible orders together with the
irreducible factors in $z=X^2$ of degree at most two for points
of exact order $n$. The last column gives the degrees of the
other factors.

| $n$ | Factors of degree at most two | Other degrees |
| --- | --- | --- |
| 3 | $3z^2-6z-1$ | |
| 4 | $z+1,\ z^2-6z+1$ | |
| 5 | $5z^2-2z+1$ | 4 |
| 6 | $z^2+6z-3$ | 4 |
| 8 | | 4, 8 |
| 10 | $z^2-2z+5$ | 4, 4, 8 |
| 12 | | 8, 16 |

For reproducibility this is the exact PARI/GP calculation
using the [division-polynomial recursions](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=123).
The initial vector omits the factor $2y$ at even indices.
The last loop removes factors of proper divisors, in increasing
order of the index, before changing variables.

~~~gp
V=vector(12)
w=4*x*(x^2-1)
V[1]=V[2]=1
V[3]=3*x^4-6*x^2-1
V[4]=2*(x^2+1)*(x^4-6*x^2+1)
{
for(n=5,12,
  k=n\2;
  V[n]=if(n%2,
    w^(2*((k+1)%2))*V[k+2]*V[k]^3-w^(2*(k%2))*V[k-1]*V[k+1]^3,
    V[k]*(V[k-1]^2*V[k+2]-V[k-2]*V[k+1]^2)))
}
{
for(n=3,12,
  fordiv(n,d,if(d<n,V[n]=V[n]/V[d]));
  if(eulerphi(n)<=4,
    P=sum(j=0,poldegree(V[n])\2,polcoef(V[n],2*j)*z^j);
    F=factor(P);
    print(n," ",vector(matsize(F)[1],i,
      if(poldegree(F[i,1])<=2,F[i,1],poldegree(F[i,1]))))))
}
~~~

In particular the only abscissas $X$ of degree at most two
at orders greater than two are
$\pm\mathrm i$ and $\pm1\pm\sqrt2$ at order four.
For the quadratic factors at orders $3,5,6,10$ the respective
norms of $z$ are $-1/3,1/5,-3,5$, all rational nonsquares,
so $X$ cannot lie in $\mathbf Q(z)$.
This also shows that no rational $X$ occurs except at order two.

## 2. The two tests

**First test.** For any such torsion abscissa $X$ with
$X\ne0,\pm1$, the three values
$\sqrt{X-1},\sqrt X,\sqrt{X+1}$ are linearly independent
over $\mathbf Q$. Divide a putative relation by $\sqrt X$.
We would have a rational line meeting the conic
$u^2+v^2=2$ at
$$
 u^2=1-1/X,\qquad v^2=1+1/X .
$$
Hence $u,v$ lie together in a field of degree at most two
containing $X$. By §1 this must be $\mathbf Q(X)$ with $X$
one of the six order-four values. At $X=\pm\mathrm i$ the
norm of $1-1/X$ is two, and at $X=\pm1\pm\sqrt2$ the norm
is either two or minus two. In all cases it is a nonsquare.

**Second test.** Suppose $X$ is a torsion abscissa other than
$0,\pm1$ and
$$
 r^2=\frac{X^2}{X^2-1},\qquad 2r^2+2r=c^2,\qquad
 c\in\mathbf Q^\times .
$$
Then $c^2=1$. Indeed $r$ is real of degree at most two
and $z=X^2=r^2/(r^2-1)$ is in the same field.
Use the real entries from the table.

* At order four, $z=-1$ gives $r^2=1/2$, inconsistent with
  rational $c^2$. For $z=3\pm2\sqrt2$ we have
  $r^2=(1\pm\sqrt2)/2$, with negative norm in $\mathbf Q(z)$,
  so no such $r$ belongs to that field.
* At order six the two real possibilities give
  $r^2=\pm\sqrt3/2$, again of negative norm.
* At order three, $z=1\pm2/\sqrt3$ yields
  $r^2=1\pm\sqrt3/2$. The roots are $(\pm1\pm\sqrt3)/2$.
  Among them only the ones with trace $-1$ give rational
  $2r^2+2r$, and then its value is one.

This proves both tests.
