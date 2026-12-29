# Rational entries of exact root degree eight

**2026-12-29. AI-generated proposed proof, unrefereed.**
Both square-class multiplicity patterns in [the main note](README.md)
occur on Zariski dense sets of proper points with positive rational
entries and totally real multiquadratic root field of degree eight.
This existence statement is unconditional. We give one arrangement
per pattern. The elliptic construction with six square entries
follows [Long][L]. We include an argument for the exact degree.

Use infinitely many rational $0<r<1/4$ with $1\pm r$ rational
squares and $v_2(r)>0$. For instance take
$r=4s(1-s^2)/(1+s^2)^2$ for reciprocals $s$ of sufficiently
large odd integers. The squares are
$((1-s^2\pm2s)/(1+s^2))^2$.

We use the following observations in both constructions.

* On a split elliptic cubic with three linear factors, a nontorsion
  rational point $P$ where the factors are squares supplies infinitely
  many rational points with the same property arbitrarily close to
  $P$ in the real topology. Use odd multiples as in
  [the quadratic-entry construction](families.md#3-dense-families-of-both-types).
* Suppose three further linear functions of the base coordinate
  have pairwise distinct zeros outside the branch set of the
  elliptic double cover of the line. Their square classes at
  rational points are independent except at finitely many points.
  Indeed, any nonempty product of the functions has a simple zero
  on the elliptic curve over the algebraic closure. Adjoining its
  square root gives a geometrically integral ramified double
  cover, of genus at least two by Riemann–Hurwitz. Apply Faltings'
  theorem to its smooth projective model and discard zeros and
  poles. There are just seven products.

We describe the entries in coefficient order. Each row has the
specified middle entry and the same common difference $B$.

## 1. Three singleton classes and six squares

Take row centers $2-x,1,x$ and $B=r$. The middle row consists
of squares. Use
$$
                 z^2=x(x-r)(x+r),\qquad x(P)=1 .
$$
Here $P$ has infinite order. The doubling formula
$x(2Q)=(x^2+r^2)^2/(4x(x^2-r^2))$ gives valuation $-2$ at
$2P$ and decreases the valuation by two thereafter.
Odd multiples near $P$ supply three squares on the last row.
The three remaining entries $2-x+jr$, $j=-1,0,1$, have distinct
zeros off $0,r,-r,\infty$. Their classes are therefore independent
after deleting finitely many points.

## 2. Two singletons, a triple and four squares

Use row centers
$$
                  C=B/r,\qquad E=(1+C)/2,\qquad 1 .
$$
The first row has entries $C(1+jr)$ in the same class. Use
$$
                z^2=(1-B)(1+B)(1+B/r)/2,\qquad B(P)=r .
$$
In the coordinate $x=1-B$ the roots are $0,2,1+r$ and
$$
            x(2Q)=\frac{(x^2-2(1+r))^2}{4x(x-2)(x-1-r)} .
$$
At $2P$ the valuation is $-3-v_2(r)$, then it decreases by
two at each doubling. Thus $P$ has infinite order. Odd multiples
near $P$ give $E,1-B,1+B$ all squares. The three functions
$C,E-B,E+B$ have distinct zeros $0,-r/(1-2r),-r/(1+2r)$
off $1,-1,-r,\infty$. Hence their classes are independent
after finitely many exceptions. Normalizing the center to one
preserves the classes since $E$ is a square.

## 3. Properness and density

In either construction positivity persists near $P$, and only
finitely many values give collisions. Indeed $A/B$ equals
$(x-1)/r$ in §1 and $(1-B/r)/(2B)$ in §2, both nonconstant.
The independent classes give exactly three independent square
roots after normalizing the center, all totally real. For each
fixed $r$ the resulting entry vectors are dense on a line in
the projective coefficient plane. The line is $B=rE$ in §1
and $B=r(E-A)$ in §2. Varying $r$ gives infinitely many lines,
hence density in the plane and, by finiteness of the projection
and irreducibility, density on $V$.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/orbifold-and-bounded-degree.md
