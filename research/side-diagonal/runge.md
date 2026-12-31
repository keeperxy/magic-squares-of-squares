# An effective bound for every equal exponent

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use the [side and diagonal notation](README.md#1-the-three-patterns).

**Theorem.** If $n=m>1$, write $2n-1=R/D$ in lowest terms. Then
$$
                AB<2^{3400 RD}.                                 \tag{1}
$$
In particular for integral $n\ge2$ this gives $AB<2^{3400(2n-1)}$.
The constants are deliberately coarse. For each fixed exponent
the result is a finite bound independent of any height conjecture.
It does not exclude the finite range below that bound.

The argument uses Runge's idea of an auxiliary function regular
on the branches approached by the point. The sign at $p$ selects
one of two real branches. At $q$ we keep both imaginary branches.
This leaves more coefficients than conditions, with an explicit
linear bound for the logarithmic height of a solution.

First, [the sign theorem](README.md) excludes agreement of 2
and 3. If 1 and 2 agree then §4 of that proof gives $A<2B^2$.
In its notation $d=n-1=(R-D)/(2D)$, so the sum of the
reduced numerator and denominator of $d$ is at most $R+D$.
Consequently the integer $j$ of §5 there satisfies
$0<j<2R$ and $B^2$ divides $(-\lambda^4)^j-1$ in
$\mathbf Z[\sqrt2]$, where $\lambda=1+\sqrt2$. Its nonzero
rational coefficient has absolute value below $2\lambda^{8R}$,
so $AB<2B^3<2^{30R}$.

It remains to treat agreement of 1 and 3. The order rows can
then be taken as
$$
                    (k-g,k,k),\qquad(\ell,-\ell,\ell-h).
$$

## 1. A quartic with two distinguished places

Put $K=\mathbf Q(\sqrt2)$, $\lambda=1+\sqrt2$, and
$$
     z=w_1/w_3,\qquad v=1/(zw_2^2),\qquad G=w_1w_2 .
$$
All three have norm one. The corner relation gives
$$
             (1-z^2)(v^2G^2-G^{-2})=1-6zv+z^2v^2 .             \tag{2}
$$
Indeed $vG=w_3/w_2$. The orders of $z,v,G$ are, respectively,
$$
 \begin{array}{c|rrr}
           &z&v&G\\ \hline
  \text{over }p& g&2k-g&-(2k-g)\\
  \text{over }q& h&2\ell-h&0 .
 \end{array}
$$
Use the place opposite the initial order row at $p$ and the
original one at $q$. Since $D$ divides $g,h$, choose a positive
norm-one element $\gamma\in K$ with orders $g/D,h/D$ at these
places, the opposite orders at their conjugates, and zero
elsewhere. This is possible by taking products of powers of the
ratios of prime generators to their conjugates in the norm
Euclidean ring $\mathbf Z[\sqrt2]$, and adjusting the sign.
Multiplication by an even power of $\lambda$ ensures
$\lambda^{-1}\le\gamma<\lambda$. Thus
$$
            z=e_1\gamma^D,\qquad v=e_2\gamma^R
$$
for norm-one units $e_1,e_2$. At both real embeddings
$$
   |e_1|\le2^{3D},\quad |e_2|\le2^{4R},\qquad |G|<10 .           \tag{3}
$$
In fact $|z|<8$, $|v|<80$ by the bounds on $w_i$, and $R>D$,
so $R\ge2$. Use $|e_1|<8\lambda^D$ and $|e_2|<80\lambda^R$.
These suffice for $D\ge2$ and $R\ge3$, respectively. For
$D=1$ or $R=2$ use that positive norm-one units are even
powers of $\lambda$, giving $|e_1|\le\lambda^2$ or
$|e_2|\le\lambda^6$, respectively. The bounds apply to the
inverses as well.

Use an indeterminate $X$ for $\gamma$ and write $z=e_1X^D$,
$v=e_2X^R$. The polynomial
$$
 \mathcal P(X,Y)=(1-z^2)v^2Y^4-(1-6zv+z^2v^2)Y^2-(1-z^2)
$$
is irreducible in $K(X)[Y]$. After replacing $Y$ by $Y/v$
and multiplying by $v^2/(1-z^2)$ it becomes
$$
 Y^4-CY^2-v^2,\qquad C=(1-6zv+z^2v^2)/(1-z^2).
$$
A factorization requires either $-v^2$ or $C^2+4v^2$ to be a
square. Indeed a linear factor gives a root of the quadratic
in $Y^2$. In two monic quadratics the linear coefficients are
opposite, and if nonzero the constant terms must agree.
The first square is impossible over the real field $K(X)$.

For the second put $B_0=1-6zv+z^2v^2$. A square would give a
polynomial $S$ with $S(0)=1$ and
$$
              (S-B_0)(S+B_0)=4v^2(1-z^2)^2 .
$$
Here $S-B_0$ has order $2R$ at zero. Thus $S+B_0$ divides
$(1-e_1^2X^{2D})^2$ up to a scalar, and
$S+B_0\equiv2B_0\bmod X^{2R}$. Since $2D<R+D<2R$, all
coefficients of positive degree through $2D$ vanish, but the
one at $R+D$ does not. This is impossible. Indeed if
$(S+B_0)/2=\prod_{j=1}^s(1-a_jX)$ then $a_j^{2D}=e_1^2$,
so the coefficient at $2D$ of its formal logarithm is
$-s e_1^2/(2D)$, forcing $s=0$.

## 2. The branches used by the point

Let $U\in\mathbf Z[\sqrt2][[X]]$ be the unique solution of
$$
             U=C+v^2/U,\qquad U(0)=1 .
$$
The recursion gives integral coefficients and $U-1$ has order
at least $2D$. Near zero the four values of $Y$ are
$$
           \pm v^{-1}\sqrt U,\qquad \pm i/\sqrt U ,              \tag{4}
$$
where the square root has constant term one. These identities
follow by solving the quadratic for $v^2Y^2$. At the chosen place
over $p$ use the first pair with the sign $\epsilon$ determined
by the reduction of $vG$ modulo $p$. At the chosen place over
$q$ either sign of the second pair is possible. All the series
converge at the indicated places because $\gamma$ has positive
order there and all denominators are dyadic.

At infinity use $X^{-1}$, $Y^{-1}$, $e_1^{-1},e_2^{-1}$ in place
of $X,Y,e_1,e_2$. This preserves (2) and again yields (4).
At the conjugate place over $p$ the sign is still $\epsilon$,
since conjugating in $K$ inverts each of $\gamma,v,G$.

## 3. An integral Laurent polynomial of controlled height

Set $N=4R+1$. Seek
$$
          F(X,Y)=\sum_{b=-N}^N\sum_{r=-1}^{2} f_{br}X^bY^r,
          \qquad f_{br}\in\mathbf Z[\sqrt2],
$$
having **positive** order at the three indicated branches at
zero and the corresponding three branches at infinity.
At zero on the chosen real branch we must kill the coefficients
from $-N-2R$ through zero. At infinity we start at $-N-R$.
Each imaginary branch at either end starts at $-N$. At each
power we impose the conditions for both imaginary signs by
separating the coefficients of $1$ and $i$. Thus the numbers of
unknowns and equations over $K$ are
$$
        4(2N+1)=32R+12,\qquad 6(N+1)+3R=27R+12 .
$$
The former is greater and the latter is at most $33/5$ times
the difference, since $R\ge2$.

Here are explicit height estimates. For each $U^{j/2}$ with
$|j|\le2$ the coefficient of $X^l$ has denominator dividing
$2^l$. Indeed the binomial coefficients of order $k$ have
denominator dividing $4^k$ and $U-1$ starts in degree at least
two. At either real embedding the absolute value of that
coefficient is at most $2\cdot64^l$ by Cauchy's estimate.
On $|X|\le1/64$, (3) gives $|z|\le1/8$, $|v|\le1/16$ and
$|C-1|<1/10$. On $|U-1|=1/2$ we have
$|U(U-1)|>|(C-1)U+v^2|$, so the root near one stays simple
in this disk and all four powers are bounded by two.

No coefficient past $l=N+2R=6R+1$ is used. Multiply all rows
by $2^{6R+1}$ and write each unknown as $a+b\sqrt2$, separating
the two rational coordinates. The resulting integer matrix has
entries bounded by $2^{55R}$. Indeed at either embedding the
bound before splitting is
$$
       2^{6R+1}\cdot 2\cdot64^{6R+1}\cdot2^{8R}
       =2^{50R+8},
$$
and splitting costs at most a factor two. With $u$ unknowns and
$r_0$ rows after splitting we have $u=64R+24<2^{4R}$ and
$r_0/(u-r_0)\le33/5$. Take $H_0=2^{400R}$. The $(H_0+1)^u$
vectors with entries between zero and $H_0$ have at most
$(3u\,2^{55R}H_0)^{r_0}$ images, fewer than the number of
vectors. A difference gives a nonzero $F$ with
$$
                |a|,|b|\le2^{400R}
$$
for each coefficient.

## 4. Specialization and the possible extra equation

If $F(\gamma,G)\ne0$, both of its orders at $p$ are at least
$g/D$ and both of its orders at $q$ at least $h/D$. It is
integral elsewhere. By (3) the absolute value at either real
embedding is less than $2^{420R}$. Taking norms gives
$(AB)^{1/D}<2^{420R}$.

If $F(\gamma,G)=0$, take
$$
            \mathcal R(X)=
            \operatorname{Res}_Y(\mathcal P(X,Y),X^NY F(X,Y)).
$$
This is a **nonzero** polynomial over $\mathbf Z[\sqrt2]$
by irreducibility and the degree at most three of the second
argument in $Y$. It vanishes at $\gamma$. At both embeddings
the sum of the absolute values of the coefficients of
$\mathcal P$ is at most $12\cdot2^{6D+8R}<2^{16R}$ by (3).
For $X^NYF$ this sum is at most $2^{405R}$. Hence the leading
coefficient $c$ of $\mathcal R$ satisfies
$$
                |c|\le7!\,2^{(3\cdot16+4\cdot405)R}<2^{1675R}
$$
at each embedding by the determinant expansion.
At either pole of $\gamma$, divide $\mathcal R(\gamma)=0$
by the highest power of $\gamma$. All terms except $c$ then
have order at least $g/D$ over $p$ or $h/D$ over $q$.
Consequently $(AB)^{1/D}$ divides the absolute norm of $c$,
so $(AB)^{1/D}<2^{3350R}$. This proves (1) in both cases.
