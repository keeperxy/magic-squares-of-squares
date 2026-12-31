# A uniform obstruction for two partial sides

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** The approximation argument is elementary. Its
[finite local input](../pair-local/) concerns residue classes for
arbitrary exponents. There is no upper bound on the height of a
grid, the primes or the exponents in the theorem.

The [separation theorem](separation.md) uses the estimates here
to exclude **all equal shares** and every pair differing by a
factor at most $6/5$. It includes shares larger than $1/8$.

Let $x$ be one of the two largest roots among the four coefficient
corners of a primitive magic square of nine distinct positive
squares. Use the two neighbors $z_1,z_2$, the opposite root $z_3$
and the three midpoint roots $y_i$ as in the
[corner argument](../progression-extension/README.md#2-a-signed-norm-at-a-corner).
Suppose
$$
 \begin{gathered}
  x^2+z_i^2=2y_i^2,\qquad z_1^2+z_2^2=x^2+z_3^2,\\
  x=p^k q^\ell,\qquad
  \gcd(x,z_1)=A=p^g,\quad \gcd(x,z_2)=B=q^h,\\
  p\ne q\text{ primes},\qquad 0<g<k,\quad 0<h<\ell .
 \end{gathered}
$$
Set $M=AB$, $r=k/g$ and $s=\ell/h$. The two ratios need not
be integers.

**Theorem.** Neither of the following is possible.

* Both $r,s$ are in $[8,17/2]$, or both in $[17/2,11]$.
* For some integer $d\ge4$, both $r,s$ are in $[3d-1,3d+2]$.

In particular this rules out **every equal share** $g/k=h/\ell$
at most $1/8$, however small. The [sign argument](../side-agreement/)
and the [local calculation](../pair-local/) use just the three
lines from $x$, as does the proof below. The result makes no
claim about an arbitrary pair of very different shares.

[Christian (keeperxy)](https://github.com/keeperxy) introduced the
side quotient and the local order pattern in the
[one-third reduction](../third-pair/), and suggested Runge's method
for the paired curve. His [finite Laurent certificates](https://github.com/keeperxy/magic-squares-of-squares/blob/50a726bc27e3e7f30f9ace367cc5b50cefa93b58/research/progression-extension/side-run.md)
handle particular exponents. Here a pair of reciprocal Padé
approximants works for arbitrarily large $r,s$. The real errors of
the two approximants have opposite signs. This is how we prevent
both auxiliary numbers from being zero.

## 1. The two places

The chosen intervals give
$2/3\le(r-1)/(s-1)\le3/2$. By the
[sign argument](../side-agreement/) we can take
$w_i=(\pm z_i+\sqrt2 y_i)/x$ with orders
$$
             (k-g,k,k)\quad\text{and}\quad
             (\ell,\ell-h,-\ell)                              \tag{1}
$$
at places over $p$ and $q$ respectively. Each $w_i$ is positive,
has norm $-1$ and has no other finite support. At the conjugate
places the orders are negated. Write
$$
 t=w_2/w_1,\qquad w=w_3,\qquad \lambda=1+\sqrt2 .
$$
Invert all three elements if necessary and switch the two chosen
places to retain (1). Then $0<t<1$ by distinctness and
$\lambda^{-1}<w<\lambda$ since $z_3<x$.
Also
$$
 2<t+t^{-1}\le (4y_1 y_2+2z_1 z_2)/x^2
     \le 2+2(z_1^2+z_2^2)/x^2<6 .
$$
Here $t>\lambda^{-2}$ follows as well. The
[local obstruction](../pair-local/) thus gives
$$
                              M>200000.                         \tag{2}
$$

At each of the two poles of $t$ use the valuation normalized to take
value one on the underlying rational prime. Write $v(t)=-b$ and
$v(w)=-j$. The pairs $(b,j)$ are $(g,k)$ and $(h,\ell)$.
In what follows only $j>b>0$ is required at either pole.

## 2. A shared choice of sign

For $\delta=\pm1$ let $H=w_1+\delta/w_2$. With the bar denoting
conjugation in $\mathbf Q(\sqrt2)$ we have
$$
 \bar H=-\delta tH,\qquad
 (1+t^2)H^2=w^2+w^{-2}+6+2\delta(t+t^{-1}).                     \tag{3}
$$
Indeed $(t+t^{-1})(w_1w_2+1/(w_1w_2))=w^2+w^{-2}+6$ by
the corner identity. At the pole over $p$ the leading term of $H$
comes from $w_1$, and at the pole over $q$ it comes from $\delta/w_2$.
Thus we can choose $\delta$ so that $tH/w$ reduces to the **same**
$\epsilon\in\{1,-1\}$ at both places. By (3),
$$
          v\left(H-\epsilon\,\frac wt(1+t^{-2})^{-1/2}\right)
                              \ge j .                           \tag{4}
$$
For clarity, the square of $(tH/w)\sqrt{1+t^{-2}}$ differs from
one by an element of order at least $2j-b$. Both primes are odd.
Use the branch of the square root reducing to one, and multiply
the resulting error by $w/t$.

## 3. The auxiliary numbers

Use $P,q,R_i$ of [the polynomial lemma](polynomials.md) with
parameters $(d,a)$. The letter $q$ with an argument denotes the
polynomial. Put
$$
 \begin{aligned}
 P_*&=t^{2d}P(t^{-2})=t^{-2d}P(t^2)
                  =\sum_i R_i(t+t^{-1})^{2i},\\
 T_{d,a}&=\frac wt\,\frac{q(t^{-2})}{P(t^{-2})}
              +\frac{\delta}{w}\,\frac{q(t^2)}{P(t^2)},\\
 F_{d,a}&=D P_*(H-\epsilon T_{d,a}).
 \end{aligned}                                                   \tag{5}
$$
Here $D$ clears the denominators of the $R_i$ and the coefficients
of $q$. After cancellation $F_{d,a}$ is an integral Laurent
polynomial in $w_1,w_2,w$. It has no finite poles away from $p,q$,
and $\bar F_{d,a}=-\delta t F_{d,a}$.

At each pole of $t$, (4) costs at most $2db$ in the order on
multiplication by $P_*$. The missing block (2) of the polynomial
lemma makes the other error in the first summand of $T_{d,a}$
have order at least $(4d+2a+1)b-j$ after multiplication by $P_*$.
The last summand becomes $\delta w^{-1}t^{-2d}q(t^2)$, of order
at least $j-(2d+2a-2)b$. These estimates hold after clearing
denominators since the binomial series has only dyadic
denominators. Consequently, writing
$$
 L_{d,a}(u)=\min\{u-2d-\tfrac12-\max(0,2a-2),
                          \quad 4d+2a+\tfrac12-u\},
$$
we have
$$
              v(F_{d,a}\bar F_{d,a})\ge2b L_{d,a}(j/b).          \tag{6}
$$
In particular the estimate is valid for either ordering of the
ratios and even for negative right sides.

At the real place, $\sqrt t |H|\le\sqrt8$ by (3).
Also $w/\sqrt t+\sqrt t/w\le\lambda^2+\lambda^{-2}=6$.
By (6) of the polynomial lemma, $\sqrt t |T_{d,a}|\le12$.
Comparing the absolute value of the rational norm with its two
valuations gives, **if $F_{d,a}\ne0$**,
$$
       A^{L_{d,a}(r)} B^{L_{d,a}(s)}
          \le\sqrt t\,|F_{d,a}| < 15D\sum_{i=0}^d R_i 36^i.      \tag{7}
$$
The left inequality follows by removing the full $p,q$-parts of
the norm, leaving a nonzero rational integer.

## 4. Why two auxiliary numbers suffice

We use $(d,0)$ and $(d,1)$ for $d\ge4$. The smaller intervals
use $(2,2)$ together with either $(2,1)$ or $(3,1)$. In each pair
write $b_1$ for the degree parameter of the member with $a=1$.
We show that the two $F$ cannot both vanish.

Compare $T_{d,a}$ with the real number
$$
                     T_*=\frac{w+\delta/w}{\sqrt{1+t^2}}.
$$
Write $E(s)=(1+s)^{-1/2}-q(s)/P(s)$. By (3) and (5) of the
[polynomial lemma](polynomials.md), $E$ has strict sign $(-1)^a$
on the positive axis, and
$$
 \frac{(w/t)|E(t^{-2})|}{w^{-1}|E(t^2)|}
      \ge w^2 t^{-(6d+4a-1)} .                                  \tag{8}
$$
Indeed reciprocity gives the ratio of the two $P$ factors, and
$I(t^{-2})/I(t^2)\ge t^{-2d+2}$. If
$t\le\lambda^{-2/(6b_1-1)}$, the right side of (8) is greater
than one for both members, since $6d+4a-1\ge6b_1-1$.
Then $T_*-T_{d,a}$ has sign $(-1)^a$ even when $\delta=-1$.
The two approximations are strictly different. They cannot both
equal $\epsilon H$.

Otherwise $t>\lambda^{-2/(6b_1-1)}>5/6$. For the member with
$d=b_1$, $a=1$ alone, (3) and (7) of the polynomial lemma give
$$
 \sqrt t\,|T_*-T_{d,1}|
 \le \frac{\lambda}{40}
          (t^{-2d-5/2}+t^{2d+5/2})<1/4 .
$$
Here $P_*\ge P(1)$, and $t^{-2d-5/2}<\lambda^{13/11}<3$.
By (3), however,
$$
 t(H^2-T_*^2)=\frac{6+2\delta(t+t^{-1}-1)}{t+t^{-1}}> 19/10 .
$$
Indeed $2<t+t^{-1}<61/30$. Since $\sqrt t|T_*|\le2$ and
$\sqrt t |H|\le\sqrt8$, it follows that
$\sqrt t\,\big||H|-|T_*|\big|>19/50$. This excludes
$H=\epsilon T_{d,1}$ in the second case.

## 5. Covering the whole range

For either member of a pair, let $L$ be a lower bound for both
$L_{d,a}(r)$ and $L_{d,a}(s)$. It suffices that
$$
                       15D\sum_i R_i36^i\le200000^L,              \tag{9}
$$
by (2), (7) and §4. The following are the parameters and bounds.

| Interval containing both ratios | First $(d,a)$ | Its $L$ | Second $(d,a)$ | Its $L$ |
|---|---|---|---|---|
| $[8,17/2]$ | $(2,2)$ | $3/2$ | $(2,1)$ | $2$ |
| $[17/2,11]$ | $(2,2)$ | $3/2$ | $(3,1)$ | $2$ |
| $[3d-1,3d+2]$, $d\ge4$ | $(d,0)$ | $d-3/2$ | $(d,1)$ | $d-3/2$ |

For $d\ge9$ take $D$ from (8) of the polynomial lemma.
By (9) there and $\binom{4d+2a}{2d+a}\le 2^{4d+2a}$, the left
side of (9) here is less than
$$
                  3600(d+1)\,5632^d < 200000^{d-3/2}.
$$
The second inequality holds at $d=9$ by squaring. The ratio of
the left sides for consecutive $d$ is less than $6200$ for
$d\ge9$.

For the other cases these common denominators suffice. All entries
can be checked by substitution in (1) of the polynomial lemma.
The [short exact calculation](bounds.py) verifies the denominators,
the missing blocks and (9) with rational arithmetic.

| $d$ | $D$ for $a=0$ | $D$ for $a=1$ | $D$ for $a=2$ |
|---:|---:|---:|---:|
| 2 | | 336 | 32 |
| 3 | | 704 | |
| 4 | 6864 | 3328 | |
| 5 | 82688 | 6945792 | |
| 6 | 26625536 | 1789952 | |
| 7 | 80547840 | 1130496 | |
| 8 | 635197440 | 670768496640 | |

This finishes the proof. In particular the large-degree part
requires no computation depending on the input square.
