# A quartic in the first light phase

**Proposed proof, 2026-12-27. AI-generated and unrefereed.**

Use the [paired setting](README.md) with $0<M<N$ coprime, $N>2$,
and both nonfull directions present. Either each equal-weight pair
consists of two corners or two edges (**aligned**), or both pairs
consist of one of each (**mixed**). In the latter case put the light
pair at $a,a+b$ by square symmetries.

**Theorem.** For every fixed such ratio, the set of primitive magic
squares of nine distinct positive squares with the stated relation
is effectively finite under either of the following hypotheses.

* In the aligned case, at least one of the two kinds of nonfull
  row occurs at only one prime of the center root.
* In the mixed case the nonfull row with the exception at the
  heavy corner occurs at only one such prime.

The other nonfull row and both full rows may occur at arbitrarily
many primes. In particular this covers **every placement and sign
with exactly two nonfull primes**. The [varying-weight proof](interior.md)
gives an effective bound for the union over every closed interval
of ratios in $(0,1)$.

[Long, §§1–3][pairs] proved finiteness for fixed pairs without
these extra hypotheses and [§7][pairs] made it effective with
one exceptional column. Our starting point is his pair of binary
quadratic forms. Keeping the scale of the offsets gives four
branches at a pole. The singleton hypothesis leaves one of the
rational branches unused. This allows an elementary Runge argument,
even though **both** branches of the projective determinant occur.

## 1. Keeping the scale

Use the [Gaussian normalization](factors.md). In particular $t=\xi^{-1}=
\bar\beta/\beta$, $\beta\bar\beta=L$, and $q=\xi^2$. The light
and heavy products after orienting the columns are $q^N,q^{-M}$
respectively. Put
$$
 X=t^N,\qquad Y=t^M,\qquad u=X/Y=t^{N-M}.
$$
Write $r$ for the first oriented light phase times $X$. The two
light phases are $r/X,1/(rX)$. Hence $|r|=1$ and $r$ is a unit
at both places over every nonfull prime. For the latter assertion
use the identical valuations of the two light phases there.

Let $l$ and $h$ be the column vectors of oriented light and heavy
offsets in units of the center. Thus $l=H(a,b)^t$, $h=J(a,b)^t$,
where $a,b$ are the normalized corner offsets, and $H,J$ have
the following rows before independent sign changes.

| Light pair | $H$ | $J$ |
| --- | --- | --- |
| Corners | $(1,0),(0,1)$ | $(1,1),(1,-1)$ |
| Edges | $(1,1),(1,-1)$ | $(1,0),(0,1)$ |
| Mixed | $(1,0),(1,1)$ | $(0,1),(1,-1)$ |

Set $T=JH^{-1}$ and define
$$
 D=\begin{pmatrix}1&-X^2\\-X^2&1\end{pmatrix},\qquad
 K=\begin{pmatrix}Y^2&(1+Y^4)/2\\(1+Y^4)/2&Y^2\end{pmatrix}.
$$
Then $l=D(r,1/r)^t/(2iX)$ and $h=T l$. The heavy quadratic form
says $h^t K h=-(1-Y^4)^2/(4Y^2)$. With
$$
 B_0=4(TD)^t K(TD),\quad
 A=(B_0)_{11},\quad B=2(B_0)_{12}-4u^2(1-Y^4)^2,\quad C=(B_0)_{22}
$$
this gives
$$
       A r^4+B r^2+C=0,\qquad
       f=A r,\qquad P(f)=f^4+AB f^2+A^3 C=0 .                   \tag{1}
$$
The entries $A,B,C$ are in $\mathbf Z[u,Y]$ after $X=uY$,
of degree at most 4 in $u$ and at most 8 in $Y$. After substituting
$t$ each has degree at most $4(N+M)\le8N$. At $u=Y=0$ the two
roots in $r^2$ are
$$
                  \lambda_j=-T_{j2}/T_{j1},\qquad j=1,2.       \tag{2}
$$
Indeed the limiting quartic is four times the product of the
two entries of $T(r^2,1)^t$. In the aligned case (2) gives $1,-1$
in some order. In the mixed case it gives $\pm1,\pm1/2$ with the
same sign. The coefficients $A,C$ at the origin are units away
from 2 and likewise $\lambda_1-\lambda_2$.

At any prime of $\bar\beta$, the reduction of $r^2$ is the root
indexed by its exceptional heavy offset. In fact $2i Xr h=TD(r^2,1)^t$
and the entry at the exceptional offset vanishes in the residue
field. Here the factor $X$ compensates exactly for the denominator
of a normalized ordinary offset. Thus for the type occurring at
just one prime in the theorem, $r$ specializes to **one** of two
known possibilities $\pm1$ or $\pm i$. The same proof works if
there are many primes of this type but the same leading root of
$r$ occurs at all of them.

For each of the four choices of the leading root, (1) determines
a unique power series for $r$ in $u,Y$, by recursion using the
nonzero derivative at zero. Its coefficients are in
$\mathbf Z[i,\sqrt2,1/2]$, since the derivative is a unit there.
The branches of $f$ are then obtained by multiplication by $A$.
The series converge at the corresponding places over nonfull
primes, as $u,Y$ both have positive orders. Alternatively their
truncations give the required congruences by the simple-root
criterion. We use **three** branches, retaining both signs at the
other type and the single prescribed sign at the first. In the
mixed case the two branches with $\sqrt2$ are conjugate over
$\mathbf Q(i)$. Vanishing at all three through any fixed set of
orders costs at most three linear equations per coefficient over
$\mathbf Q(i)$.

## 2. Irreducibility

First take $X=t^N,Y=t^M$ as in §1, treating $t$ as an indeterminate.
The polynomial $P$ of (1) is irreducible over $\mathbf Q(i)(t)$.

For details write $x,y$ for $(X^2+X^{-2})/2,(Y^2+Y^{-2})/2$
multiplied by the relative signs within the pairs. The discriminant
in $r^2$ is
$$
 B^2-4AC=\left(8X^2(1-Y^4)/\det H\right)^2\Delta,              \tag{3}
$$
where $\Delta$ is respectively $4x^2+y^2-1$, $4y^2+x^2-1$ or
$(1+x-y)^2+4(1+x)(1-y)$ in the three rows of the table.
This follows by taking the determinant of the difference of the
two forms after the change of variables $H^{-1}D$, or by expansion.
The [symbolic check](quartic.py) includes all row signs.
By [Long, §§2–3][pairs], $\Delta$ has a zero of odd order away
from zero and infinity in $q$, still of odd order after $q=t^{-2}$.
Thus $r^2$ has degree two.

Its norm $C/A$ is not a square in $\mathbf Q(i)(t)$. In the mixed
case the value at zero is $1/2$. In the aligned case, up to a common
nonzero scalar, the two polynomials $A,C$ are
$$
           2Y^2(1+X^4)\ \pm\ (1+Y^4)(1-X^4)                    \tag{4}
$$
in some order. The ratio has opposite signs at $t=0$ and $t=1$
and hence has an odd zero or pole on the real interval. This proves
that $r^2$ cannot be a square in its quadratic field, proving the
irreducibility assertion for $r$ and hence $f$.

### Twists for use with varying weights

The same irreducibility holds for
$$
 X=x_0^b v^a,\qquad Y=x_0^c v^d,\qquad
 b>c>0,\quad bd-ca=1,                                        \tag{5}
$$
over $\mathbf Q(i)(x_0)$ when $v$ is a fixed rational Gaussian
of absolute value one with a nonzero order at an odd Gaussian
prime. The integers $a,d$ may have either sign.

To prove this choose such a valuation, write $w=\operatorname{ord}v$
and let $p$ be the residue characteristic. Choose a sign $\epsilon$
so $p\nmid b-\epsilon c$, possible by coprimality since $p$ is odd.
Replace $x_0$ by $\rho Z$ with $\rho$ of the rational order $l$
satisfying
$$
                  bl+aw=\epsilon(cl+dw).
$$
We may work in an algebraic closure of the local field. The
two sides are nonzero by $bd-ca=1$. The two cosines in (3)
therefore have equal negative orders and their initial terms
are nonzero multiples of $Z^{\pm 2b}$ and $Z^{\pm 2c}$, with
exponent difference $\pm2(b-\epsilon c)$. Here initial terms
are obtained by dividing by a scalar of the minimum coefficient
valuation and reducing.

It follows that the initial Laurent polynomial of $\Delta$ is,
up to monomial and scalar, a quadratic in the ratio of these
leading terms. It has two distinct nonzero roots in that ratio,
since the homogeneous part of degree two is $4x^2+y^2$,
$4y^2+x^2$ or $x^2-6xy+y^2$, and $p$ is odd. The exponent
difference is prime to $p$, giving simple nonzero roots in $Z$.
This precludes a square before reduction. In fact a Laurent
polynomial square in the rational function field is the square
of a Laurent polynomial over algebraically closed constants, and
taking initial terms respects products.

In the mixed case the norm argument at $x_0=0$ is unchanged.
In the aligned case $A,C$ have no common nonzero root by (4).
Such a root would give $X^4=Y^4=-1$, forcing $v=Y^b/X^c$ to be
torsion. Now take $l$ making $bl+aw=0$. The order of $Y$ is
nonzero. Thus the initial polynomial of $A$ from (4) is a monomial
times a nonzero scalar times $1-\gamma Z^{4b}$ for some $\gamma\ne0$.
Its nonzero roots have odd multiplicity, a power of $p$. Hence
$A$ has an odd zero away from zero and infinity before reduction
as well. Indeed if all such multiplicities were even then $A$
would be a Laurent monomial times a square over algebraically
closed constants, a property preserved in the initial polynomial.
Coprimality proves the norm obstruction and finishes the twisted
case.

## 3. A finite bound at fixed weights

Here is a short direct algorithm. Use $D_0=8N$, $T_0=6D_0$. Find
a nonzero expression
$$
              E(t,f)=\sum_{j=0}^3 Q_j(t) f^j,\qquad
              \deg Q_j\le T_0-jD_0,
$$
vanishing through order $T_0$ inclusive at the three selected
branches at $t=0$. The number of unknowns is $4(T_0+1)-6D_0$,
greater than $3(T_0+1)$. Clear coefficient denominators to get
Gaussian integers.

Evaluate at the actual $(t,f)$. At primes of $\bar\beta$ the
order is at least $(T_0+1)v_p(L)$. At primes of $\beta$ the
possible loss is at most $T_0 v_p(L)$ since $r$ is a unit and
$f=A r$. Elsewhere $f$ is integral by its monic equation (1).
If $E\ne0$ at the point, $E\beta^{T_0}/\bar\beta^{T_0+1}$ is
a nonzero Gaussian integer. Therefore
$$
              \sqrt L\le |E|\le
           \sum_j \|Q_j\|_1 \|A\|_1^j,                        \tag{6}
$$
using absolute coefficient sums and $|t|=|r|=1$.

If the value is zero, the resultant $R(t)=\operatorname{Res}_f(P,E)$
vanishes there. It is not identically zero by §2. Remove its
initial power of $t$ and denote the resulting constant coefficient
by $c_0\ne0$. Since $\beta,\bar\beta$ are coprime, $\bar\beta$
divides $c_0$, so $L\le |c_0|^2$. Together with (6) and the finite
choices of signs this bounds $L$. Enumerate the possible $\beta$ as in
[Long, §1][pairs]. For each admissible $\beta$, $A$ is a unit at
the primes of $\bar\beta$ by §1. Thus (1) gives at most four values
of $r$. Recover $l$ by the formula in §1 and apply $H^{-1}$ to
obtain the two corner offsets. Keep only the candidates with nine
distinct positive rational squares. Clearing the root denominators
and dividing by the common gcd gives the primitive arrays.

## Reproduction

The argument is independent of the checker. From the repository
root, Python with SymPy can verify (3), (4), the leading ratios,
the degree bounds and the integrality of $A,B,C$ in all 48 signed
cases.

~~~sh
python3 -B research/paired-wide/quartic.py
~~~

[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
