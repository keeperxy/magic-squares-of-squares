# Two independent points on the central elliptic quotient

**2026-12-27. Proposed theorem with a small exact finite calculation,
unrefereed.** This result concerns all coprime integers $a>b>0$ with
$a\ne2b$. It does not assume the existence of a magic square.

Consider the smooth projective curve

$$
 \mathcal E:\quad y^2=(z-a^2)(z-b^2)(z-(a+b)^2)(z-(a-b)^2).
$$

**Theorem.** If $(a,b)\ne(3,1)$, then
$\operatorname{rank}\mathcal E(\mathbb Q)\ge2$. The proof gives
two explicit independent points. The exception is genuine for the
independence argument. We do not need a rank upper bound there.

See [the combined theorem](README.md) for the stronger all-height
bound using additional families of elliptic factors.

## Consequence for the slope Jacobian

For the genus-321 Jacobian $J$ in the [slope calculation](slope-rank.md),
a proper primitive square forces

$$
 \boxed{\quad\operatorname{rank}J(\mathbb Q)\ge319.\quad}
$$

The rank is **at least 321** if any of the following holds.

* $3\nmid uv$, or $9\mid uv$ and $9\mid h$.
* The exceptional congruence [(1) at 2](dyadic-rank.md) fails for
  every choice of signs and order.
* Every diagonal pair allowed by that congruence has nonzero
  determinant at 3, for instance by the individual
  [tests in §4](slope-rank.md#4-independence-and-the-exceptional-pair).

To see this take $(a,b)$ to be the absolute steps in decreasing
order after division by their gcd. The case $(3,1)$ would give nine
distinct squares in arithmetic progression, impossible already for
four by [Fermat's theorem][F]. On the central octic $y^2=\prod_c
(x^2-c^2)$ with $c=a,b,a+b,a-b$, the map $(x,y)\mapsto(x^2,y)$
has target $\mathcal E$. This is the elliptic factor of
[Long's symmetric splitting][S]. The second factor is the Jacobian
of $w^2=z\prod_c(z-c^2)$, from $(z,w)=(x^2,xy)$.
Their pulled-back differentials are proportional respectively to

$$
 x\,dx/y,\qquad dx/y,\ x^2\,dx/y .
$$

Thus they have complementary tangent spaces and the Jacobian splits
up to rational isogeny. The rank calculation at 3 spans at least two
dimensions on the central octic, so the genus-two factor contributes
at least one to rational rank. The theorem supplies two on the
elliptic factor, increasing the bound by one in this sign character.
This is a statement about **rational rank**. Two rational points on
an elliptic curve never give two independent logarithms over one
local field.

## 1. Three points and their relation

Set
$$
 A=(2a-b)(a+2b),\qquad B=-(2a+b)(a-2b).
$$
A model of $\mathcal E$ is
$$
 y^2=x(x+abA)(x+abB).
$$
Indeed, for $r_1,\ldots,r_4=a^2,b^2,(a+b)^2,(a-b)^2$
let $D=\prod_{j>1}(r_1-r_j)$. Use
$x=D/(z-r_1)+D/(r_1-r_2)$ and ordinate $Dy/(z-r_1)^2$.
For the height computation rescale both coordinates by the usual
factors $ab,(ab)^{3/2}$ over $\mathbb Q(\sqrt{ab})$ to obtain

$$
 W:\quad y^2=x(x+A)(x+B).
$$

On this curve take
$$
 R=(-b(a+2b),\ 2\sqrt{ab}\,(a-b)(a+2b)),\qquad
 S=(-b(a-2b),\ -2\sqrt{ab}\,(a+b)(a-2b)).
$$
Both correspond to rational points of $\mathcal E$. The chord and
tangent formulas give the following three projective abscissas
$[X:Y]$, before any cancellation.

| Point | $X$ | $Y$ |
| --- | --- | --- |
| $2R$ | $(a^2-ab-b^2)^2$ | $ab$ |
| $2S$ | $(a^2+ab-b^2)^2$ | $ab$ |
| $2R-2S$ | $(a^2+b^2)^2$ | $4ab$ |

For example $x(R-S)=a(a-2b)(a+2b)/b$.
At $(3,1)$ the first and third rows coincide.
We show that otherwise the largest of the three canonical heights
is strictly less than four times the smallest. This implies
independence. The three points in a real height line would represent
three distances between $0,2R,2S$ whose largest is the sum of the
other two. Squaring these distances would give the reverse inequality.

## 2. Elementary height bounds

Use primitive $[X:Y]$ with $Y\ge0$, representing the identity by
$[1:0]$. Put
$$
 X_0=X,\quad X_1=X+AY,\quad X_2=X+BY,\qquad M=\max_i X_i.
$$
For the points above and all their doubles the three $X_i$ are
nonnegative, as is also seen directly from the duplication formulas
below. Write $M'$ for the corresponding maximum after duplication
and cancellation. We bound the height
$$
 H(P)=\lim_{n\to\infty}4^{-n}\log M([2^n]P).
$$
It is twice the Néron–Tate height since $\log M$ differs from the
usual logarithmic abscissa height by a bounded amount on this fixed
curve. The abscissas here are rational. We use only the standard
quadraticity and positivity modulo torsion of the
[canonical height][NT].

Before cancellation the next denominator is $4YX_0X_1X_2$,
and the three numerators are $F_i=L_i^2$, where
$$
 L_i=X_i X_j+X_i X_k-X_j X_k,\qquad \{i,j,k\}=\{0,1,2\}.
$$
Indeed $F_0=(X^2-ABY^2)^2$ and $F_i$ are its translates by
the new denominator times $0,A,B$. Let $M_2$ be the second largest
of $X_0,X_1,X_2$. From $L_i+L_j=2X_i X_j$ we have

$$
 M^2 M_2^2\le\max F_i\le4 M^4 .
$$

As $A>B$ and $A>0$, $M=X_1$. Also
$M_2\ge |B|Y$ and $M\le M_2+AY$.
Since $|B|\ge2a$, $A\le25a^2/8$ and $a\ge3$, we get
$M_2\ge M/(2a)$.

The canceled gcd divides $4\gcd_{i<j}(X_iX_j)^2$, again by
the pair sums of $L_i$. In primitive coordinates the inner gcd
divides $|\Delta|=|AB(A-B)|$. Indeed, at a prime not dividing $Y$,
if the three ordered valuations are $h_1\le h_2\le h_3$, their
pair-product minimum is $h_1+h_2$. The product of the three
differences has order at least $2h_1+h_2$ and equals
$\pm Y^3\Delta$. Primes dividing $Y$ contribute nothing.
Consequently
$$
 M^4/D_0\le M'\le4M^4,\qquad D_0=16a^2\Delta^2 .
$$
Telescoping, for any $n\ge0$ and $M_n=M([2^n]P)$,
$$
 4^{-n}(\log M_n-\tfrac13\log D_0)
 \le H(P)\le 4^{-n}(\log M_n+\tfrac13\log4).
 \tag{2}
$$

## 3. Uniform control of the first duplication

For this step use the **uncanceled** table. The square roots of
$X_0,X_1,X_2$ in its three rows are, with arbitrary signs,

$$
 \begin{array}{ccc}
 a^2-ab-b^2 & a^2+b^2 & a^2-2ab-b^2\\
 a^2+ab-b^2 & a^2+2ab-b^2 & a^2+b^2\\
 a^2+b^2 & a^2+4ab-b^2 & a^2-4ab-b^2 .
 \end{array}
$$

Write the three forms in a row as $U_i$. Then
$\gcd_{i<j}(U_iU_j)$ divides 40. In each of the first two
rows the gcd between the forms differing by $ab$ is one.
The gcds with $a^2+b^2$ divide 5 and 2, respectively. Subtract
the two forms and use coprimality with $a,b$. In the third row
the two outer-sign forms differ by $8ab$, hence have gcd dividing
8. Their respective gcds with $a^2+b^2$ divide 10, by subtracting
to obtain $2b(\pm2a-b)$. Thus the odd part of the pair-product gcd
divides 5. At 2 all three are odd for opposite parities. For both
odd, the valuations in the third row are $1,2,2$ since
$8\mid a^2-b^2$. The pair-product minimum is then 3.
This proves the claim.

The first canceled gcd is at most $4\cdot40^4$, even with these
uncanceled inputs. In each row $a^4\le M\le16a^4$ and
$M_2\ge a^4/16$. For the first row put $r=b/a$. If
$r\le1/2$, then $1-r-r^2\ge1/4$. Otherwise
$1-r-r^2$ and $1-2r-r^2$ differ by more than $1/2$.
The remaining two rows are immediate. Thus

$$
 M_1\ge \frac{a^{16}}{16^2\cdot4\cdot40^4}
       >\frac{a^{16}}{2^{32}} .
$$

Since $|B|\le3a^2$ and $A-B=4(a^2-b^2)$, we have
$D_0\le2^{15}a^{14}$. Apply (2) at $n=1$ below and $n=0$
above. For each of the three points,

$$
 \frac{17}{6}\log a-\frac{37}{4}\log2
 < H(P)\le 4\log a+\frac{14}{3}\log2 .
$$

For $a\ge64$ the upper endpoint is less than four times the
lower endpoint, as required.

## 4. Small parameters

For $3\le a<64$ the following exact calculation applies (2)
with $n=2$. All inequalities are integral after exponentiation.
Among the 1,226 coprime pairs only $(3,1)$ fails the strict
comparison. This is a finite check of the height proof, independent
of a search for magic squares.

~~~python
from math import gcd

failures = []
for a in range(3, 64):
    for b in range(1, a):
        if gcd(a, b) != 1:
            continue
        A = (2*a-b)*(a+2*b)
        B = -(2*a+b)*(a-2*b)
        D0 = 16*a*a*(A*B*(A-B))**2
        maxima = []
        for X, Y in [((a*a-a*b-b*b)**2, a*b),
                     ((a*a+a*b-b*b)**2, a*b),
                     ((a*a+b*b)**2, 4*a*b)]:
            for _ in range(2):
                X, Y = (X*X-A*B*Y*Y)**2, 4*Y*X*(X+A*Y)*(X+B*Y)
                g = gcd(X, Y)
                X, Y = X//g, Y//g
            maxima.append(X+A*Y)
        if 4*max(maxima)**3*D0**4 >= min(maxima)**12:
            failures.append((a, b))
print(failures)  # [(3, 1)]
~~~

[S]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/nonabelian-slope-descent.md
[F]: https://arxiv.org/abs/0712.3850
[NT]: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=263
