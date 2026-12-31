# All eight progression gcds for one partial side

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Assume the [single partial side hypotheses](README.md).
Keep the indices of [the diagonal character calculation](diagonal.md)
for positions, so here $i$ labels the partial side, $j$ the
primitive side and $b$ the diagonal. Thus the coefficient array
of roots and the eight gcds of
[eight-gcd reciprocity](../progression-descent/reciprocity.md) are
$$
 \begin{pmatrix}
 x&y_j&z_j\\ y_i&e&r_j\\ z_i&r_i&z_b
 \end{pmatrix},
 \qquad
 \begin{aligned}
 x&=p^k q^\ell,& S_+&=G=p^g>1,&R_+&=U=1,\\
 X&=(e,y_j),&Y&=(e,y_i),&V&=H=(z_i,z_j),\\
 R_-&=L=(z_i,z_b),&S_-&=M=(z_j,z_b).
 \end{aligned}
$$
Both $p,q$ are $\pm1\bmod8$. Every one of the five remaining
gcds $X,Y,H,L,M$ divides an explicit integer of size below
$14G^2$, independently of $k,q,\ell$. The two matching cases
give different lists of divisors. Both give the same reciprocity
test at $q$.

## 1. The five divisors

Let $w_m=(Z_m+\sqrt2 y_m)/x$, $Z_m=\pm z_m$, $y_b=e$,
with signs as in [the short ratio calculation](README.md#1-a-trace-zero-square-root-supported-at-one-prime).
Take $t=w_i/w_b$ if $i$ matches the diagonal over $p$,
and $t=w_i/w_j$ if it matches the other side. This reverses
the order of the two factors used in the main note.
Invert all three if necessary to have
$$
 t=(u+v\sqrt2)/G>1,\qquad
 u^2-2v^2=G^2,\quad (u,v)=1,\quad u<4G,\quad 0<v<3G.
$$
Put $C=u^2-v^2=(u^2+G^2)/2$ and $D=u^2-2G^2=2v^2-G^2$.
The norm equation gives $(G,uvCD)=1$.

**Match with the diagonal.** We have
$$
 H=(e,u),\quad Y=(e,v),\quad L=(z_b,v),\quad
 X\mid(e,C)\mid X^2,\quad M\mid(z_b,D)\mid M^2 .
$$
Indeed the identities in [§1 for the diagonal](diagonal.md#1-divisors-of-the-short-ratio)
hold unchanged. In taking gcds outside $G$ one now has
$(x,z_b)=(e,z_b)=1$. All displayed gcds are prime to $G$ by
pairwise coprimality of the line gcds and the norm equation.
Thus $GHXYLM\le GuvC|D|<1428G^7$.

**Match with the other side.** Now $u<3G$ and $v<2G$. We get
$$
 \begin{aligned}
 H&=(z_i,v)=(z_j,v),\\
 X&\mid(y_j,C)\mid X^2,&Y&\mid(y_i,C)\mid Y^2,\\
 L&\mid(z_i,D)\mid L^2,&M&\mid(z_j,D)\mid M^2 .
 \end{aligned}
$$
In fact
$$
 GZ_i=uZ_j+2v y_j,\qquad G Z_j=u Z_i-2v y_i .
$$
Take gcds with $z_j,z_i$ respectively outside $G$ for the first
assertion. For either $m=i,j$, square the appropriate identity
and use $2e^2=z_i^2+z_j^2=x^2+z_b^2$ to obtain
$$
 G^2e^2\equiv C z_m^2\pmod{y_m},\qquad
 G^2 z_b^2\equiv D x^2\pmod{z_m}.
$$
The asserted gcds follow since outside $G$ each $z_m$ is coprime
to $x$ and $y_m$. Thus $XY\mid C$, $LM\mid D$ and
$GHXYLM\le GvC|D|<70G^6$.

In either case these are absolute bounds by $G<10^6$ from the
[single side theorem](README.md).

## 2. Reciprocity

Use $\chi_r,\eta$ as in [the diagonal note](diagonal.md#4-reciprocity-at-the-other-prime).
The [reciprocity identities (1)–(5)](../progression-descent/reciprocity.md)
give at $p\mid S_+$
$$
 \chi_p(H)=\chi_p(Y)=1,\qquad \chi_p(X)=\eta(p).
$$
Since $U=1$, they also give
$$
 (H/X)=(H/Y)=[2/H]_4=1,\qquad
 \eta(L)=(2/Y),\qquad \eta(GM)=(2/X).
$$
At every prime $r\mid X$ one has
$\chi_r(R_+H)=\chi_r(S_+)[B/r]_4$ with $B\equiv x^2\bmod r$,
so $\chi_r(x)=\chi_r(GH)$. Transposition gives the same identity
at $r\mid Y$. At $r\mid H$ the primitive side $x,y_j,z_j$ has
one zero endpoint, giving $\chi_r(x)=\eta(r)[2/r]_4$.
Therefore
$$
 (x/X)=\eta(p)^g,\qquad (x/Y)=1,\qquad (x/H)=\eta(H).
$$
Each of $X,Y,H$ has only prime divisors $1\bmod4$. Quadratic
reciprocity and $x=p^k q^\ell$ now yield
$$
 \boxed{
 \chi_q(X)^\ell=\eta(p)^{g+k},\quad
 \chi_q(Y)^\ell=1,\quad
 \chi_q(H)^\ell=\eta(H). }                                    \tag{1}
$$
In particular if $\ell$ is even then $\eta(H)=1$, and for
$p\equiv\pm7\bmod16$ we need $k\equiv g\bmod2$.

## 3. Local consequences

At $q$ put $z=(z_i/z_b)^2$ and require $z,1-z,1+z,2-z$
to be squares with $z\notin\{0,1\}$. The three lines at $x$
give $\chi_q(e)=\chi_q(y_j)=\eta(q)$ and
$\chi_q(y_i)=\eta(q)\chi_q(G)$ by the one-zero-endpoint rule.
When $q\equiv1\bmod8$ this gives
$$
          [z/q]_4=\chi_q(G),\qquad [(1-z)/q]_4=1 .
$$
For odd $\ell$, (1) and the [midpoint function](diagonal.md#2-two-ways-to-read-a-line)
also give, with $s=\eta(p)^{g+k}$,
$$
         d_q(z)=\eta(q),\qquad d_q(1-z)=s\eta(q).
$$
Here $d_q(0)=\eta(q)$. For example, the following table
lists all restrictions on $\chi_q(G)$ given by these tests
for $q\equiv\pm1\bmod8$ up to 400.

| Condition | Impossible $q$ | Sign $+1$ required | Sign $-1$ required |
|---|---|---|---|
| Any $\ell$ | 7, 17, 31, 41, 89 | 113 | 97, 233, 281 |
| Odd $\ell$, $s=1$ | 7, 17, 31, 41, 79, 89, 97, 103, 113, 233 | 73, 337 | 137, 193, 241, 257, 281, 313, 353 |
| Odd $\ell$, $s=-1$ | 7, 17, 23, 31, 41, 47, 89, 241 | 73, 113, 137 | 97, 233, 281 |

Finally suppose $\chi_{17}(G)=-1$. Then $17\nmid x$ by the
table. At the [corner test](diagonal.md#3-characters-at-fixed-primes)
the only possible triples $(z_b^2,z_i^2,z_j^2)/x^2$ are
$(0,1,0),(8,1,8),(16,1,16)$. All have $\chi_{17}(x)=-1$.
In particular if $\ell$ is even in this case, $k$ must be odd.

The [shared field calculation](diagonal.py) reproduces these
tables from the repository root with Python 3.8 or later.

~~~sh
python3 -B research/single-side/diagonal.py
~~~
