# A height bound on the curve with both extra midpoints

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

[Christian (keeperxy)](https://github.com/keeperxy) suggested
applying Runge's method after adjoining both extra midpoints and
constructed an auxiliary function for exponent seven. We treat the
entire family here. A sign change on the **imaginary** axis proves
the required geometric independence for all odd exponents at once.

The [original reduction](../third-pair/) has $t=w_2/w_1$,
$W=w_1w_2$ and $w=w_3$. There
$E=2\sqrt2\,r_1/x$, $F=2\sqrt2\,r_2/x$ use the two remaining
midpoint roots, $2r_i^2=z_i^2+z_3^2$. At a two-prime large corner
with two partial powers on different sides, [separation](../paired-pade/separation.md)
already excludes equal shares. The result below applies to the
curve itself, with no assumption that its points come from a grid.

## 1. Statement and the unit exponent

Let $K=\mathbf Q(\sqrt2)$, $\lambda=1+\sqrt2$, $n\ge2$ integral
and $m$ an odd integer. Take $t\in K$ of norm one, with
$$
              \lambda^{-2}<t<\lambda^2,\qquad
              \lambda^{-1}<w=\lambda^m t^n<\lambda .
$$
Let $M=\min\{d\in\mathbf Z_{>0}:dt\in\mathcal O_K\}$, with
$\mathcal O_K=\mathbf Z[\sqrt2]$.
Suppose $W\ne0,E,F$ belong to $K$ and satisfy, with $X=w^2$,
$$
 \begin{aligned}
   W+W^{-1}&=2B=(X+6+X^{-1})/(t+t^{-1}),\\
   E^2&=W/t+t/W+X+X^{-1}-4,\\
   F^2&=Wt+1/(Wt)+X+X^{-1}-4 .
 \end{aligned}                                                    \tag{1}
$$
Require $W+W^{-1}$ to be integral at all places outside $M$.
This is automatic in the only case that needs Runge's method.

**Theorem.** If $M$ has at most seven distinct prime divisors, then
$$
                              \boxed{M\le 2^{212000n}.}          \tag{2}
$$
For odd $n$ and $|m|=1$ the same estimate holds with arbitrarily
many primes if at most fourteen of the sixteen branches in §3
are approached. In this case $M\le2^{13100}$ except for $O(n)$
possible values of $t$, effectively specified by polynomials.
The constant in (2) is deliberately loose.

Replacing $t,W,w$ by their inverses preserves the equations, so
assume $m>0$. Then $m<2n+1$, $t<1$. Write
$t=(u+v\sqrt2)/M$ with $u^2-2v^2=M^2$ and $u>M$. A prime of
$M$ has to split, since the orders of a norm-one element over
any nonsplit prime are zero. Thus $M$ is odd, $(u,M)=1$, and
the orders above $p^a\parallel M$ are $a,-a$.

Modulo $u$ we have $t+t^{-1}=0$ and $t^2=-1$. The integrality
assumption on (1) yields
$$
                    u\mid 6+(-1)^n(\lambda^{2m}+\lambda^{-2m}).
$$
The right hand side is an integer of absolute value below
$2^{10n}$. Unless $m=1$ and $n$ is odd it is nonzero, giving
(2) without any bound on the number of primes. From now on
$m=1$, $n\ge3$ odd and $\lambda^{-2/n}<t<1$.

## 2. Geometric degree eight

With $t$ indeterminate and $D=W-W^{-1}$, let
$$
        S=(t^{2n}+1)/(t^2+1),\qquad
        R_\pm=S(\lambda^4 t^{2n}+1)\pm2\lambda^2 t^{2n-1}.
$$
The function $2B=S(\lambda^4t^{2n}+1)/(\lambda^2t^{2n-1})$ is
integral Laurent. We have $D^2=4B^2-4=R_+R_-/(\lambda^4t^{4n-2})$.
The two polynomials are coprime, by subtraction and their constant
terms. If $D^2$ were a square over $\mathbf C(t)$ then $R_-=g^2$
for a polynomial $g$. Its even and odd parts would have product
$-\lambda^2t^{2n-1}$, so both would be monomials. As $g(0)=\pm1$,
the coefficient at $t^2$ in $g^2$ would be zero, whereas that
in $R_-$ is $-1$.

The nontrivial involution in the resulting quadratic extension
takes $W$ to $W^{-1}$ and exchanges $E^2,F^2$. Put $c=X+X^{-1}-4$.
Multiplication in (1) gives
$$
          \mathcal E=E^2F^2=4B^2+(t-t^{-1})^2+2c(c+5).
$$
On $t=i u$, $u>0$ real, $2B$ is purely imaginary by its Laurent
formula, so $D^2<0$ everywhere there. At $t=i$ the removable
quotient in (1) has $2B=4\sqrt2\,ni$ and $c=-10$, giving
$$
                       \mathcal E(i)=96-32n^2<0 .
$$
For $u$ large, $\mathcal E(iu)>0$ by the leading term
$2\lambda^4u^{4n}$. Both $\mathcal E$ and $\mathcal E D^2$
therefore have a zero of odd multiplicity on this ray. Neither
is a square even over $\mathbf C(t)$.

The norm of $E^2$ from $\mathbf C(t,D)$ is $\mathcal E$, so
neither $E^2$ nor $F^2$ is a square there. Their product is also
a nonsquare in this quadratic extension, by the two tests just
proved. Consequently the eight monomials $D^i E^j F^k$ for
$i,j,k\in\{0,1\}$ form a basis over $\mathbf C(t)$. In particular
every nonzero linear combination over $K(t)$ has nonzero norm.

## 3. All sixteen branches

For $t$ near infinity set $s=1/t$ and
$$
 H=s^{2n-1}\,2B=(\lambda^2+\lambda^{-2}s^{2n})
                         \sum_{j=0}^{n-1}(-s^2)^j .
$$
On the branch with large $W$, let $U=s^{2n-1}W$, so
$U(0)=\lambda^2$ and $U+s^{4n-2}/U=H$. We get
$$
 \begin{aligned}
 s^{2n-1} D &=2U-H,\\
 s^{2n} E^2 &=\lambda^2+s^2U+s^{4n-2}/U+\lambda^{-2}s^{4n}-4s^{2n},\\
 s^{2n} F^2 &=\lambda^2+U+s^{4n}/U+\lambda^{-2}s^{4n}-4s^{2n}.
 \end{aligned}
$$
The square roots have leading coefficients $\pm\lambda$ and
$\pm\sqrt2\lambda$ respectively. Replacing $W$ by its inverse
negates $D$ and interchanges the two radicands. This gives eight
branches over infinity. Inverting $t,W$ and conjugating the
coefficients gives eight more over zero, all defined over $K$.

The three normalized series $s^{2n-1}D,s^nE,s^nF$ on every branch
have the following properties, using $s=t$ over zero.

* They become integral over $\mathcal O_K$ after $s\mapsto8s$,
  coefficient by coefficient. Indeed $U$ and $1/U$ are integral
  series by recursion, since $U(0)$ is a unit. After dividing
  each radicand by its constant term, the remaining nonconstant
  coefficients lie in $\frac12\mathcal O_K$. In the binomial
  series $4^j\binom{1/2}{j}$ is integral by the Catalan formula.
* At both real embeddings they are analytic of absolute value
  below 32 throughout $|s|\le1/100$. Indeed $|H-H(0)|<1/1000$
  by the geometric sum and $0.17<|H(0)|<5.83$. The formula
  $U=H(1+\sqrt{1-4s^{4n-2}/H^2})/2$ with square root near one
  gives $|U-H|<1/1000$ and $|U|,|1/U|<7$. Both normalized
  radicands differ from their nonzero constant terms by less
  than $1/100$, so their square roots are analytic and bounded
  as claimed.

At each of the two places above $p\mid M$ one local parameter
$s$ has order $v_p(M)>0$. Since $p$ is odd, all series converge
there. The two choices for $W$ and four pairs of signs exhaust
all solutions by (1). This defines the branch approached by the
given point at that place. For seven primes at most fourteen
distinct branches can occur.

## 4. A small function for any fourteen branches

Choose a set of fourteen branches containing those approached,
and take
$$
 \varphi=\sum c_{hijk}\,t^hD^iE^jF^k,\qquad
        -64n\le h\le64n,\qquad i,j,k=0,1 .
$$
There are $N=1024n+8$ coefficients over $K$. Every pole has
order at most $68n$. Vanishing to order at least $n$ at the
fourteen selected branches costs at most $r=14\cdot69n=966n$
linear equations, taking the Laurent coefficients of orders
$-68n,\ldots,n-1$.

Multiply by $8^{69n}$ to clear the denominators. Writing every
unknown in the basis $1,\sqrt2$ gives $2N$ integer variables and
at most $2r$ integer equations. Each matrix entry is at most
$2^{700n}$ in modulus. Indeed only coefficients of index at
most $69n$ in the products of the normalized series enter.
Cauchy's bound at both embeddings, including the factor from
multiplication by $\sqrt2$, gives at most
$2\cdot32^3\cdot800^{69n}<2^{700n}$.

Put $L=2^{13000n}$. On the box $\{0,\ldots,L\}^{2N}$ there
are at most $(1+4N2^{700n}L)^{2r}$ different images. This is
less than $(L+1)^{2N}$ since
$1+4N2^{700n}L<2^{710n}L$ and $710r<13000(N-r)$.
Subtract two vectors with the same image. This gives coefficients
in $\mathcal O_K$ with both coordinates bounded by $L$, not all
zero. By §2 the function itself is nonzero.

Outside $M$ all terms are integral by (1) and the Laurent
formula for $2B$. At each place over $p\mid M$, vanishing of
the specified coefficients gives order at least $nv_p(M)$.
For the actual point $P$, therefore,
$$
                    \varphi(P)\in M^n\mathcal O_K .
$$
At either real embedding $|t^h|\le\lambda^{128}$, and (1)
gives $|D|,|E|,|F|<32$ since $X+X^{-1}<6$ and
$|t|^{\pm1}\le\lambda^{2/n}$. Hence
$|\varphi(P)|\le3NL\lambda^{128}32^3<2^{13100n}$ at both
embeddings. If the value is nonzero, taking its norm yields
$M\le 2^{13100}$.

## 5. The exceptional zeros

Take the field norm $\mathcal N(t)$ of $\varphi$ to $K(t)$.
It is a nonzero Laurent polynomial over $\mathcal O_K$, either
by integrality or by multiplying the eight images using (1).
Its exponents lie between $-544n$ and $544n$ by the pole bounds.
If $\varphi(P)=0$ then $\mathcal N(t(P))=0$, including at
ramification points by the same product formula. For each of
$\binom{16}{14}$ possible branch sets we can fix one vector
by §4. There are thus at most $\binom{16}{14}\,1088n$
exceptional values for the chosen orientation.

On $|t|=1$ we have $|2B|\le6n$ at either embedding by §3.
Both roots $W^{\pm1}$ have modulus at most $6n+1$, and each
of $|D|,|E|,|F|$ is below $32n$. Hence every Laurent coefficient
of $\mathcal N$ is bounded at both embeddings by
$$
                   (3NL(32n)^3)^8 < 2^{106000n},
$$
using Cauchy's integral on the circle. At a pole of $t(P)$ over
$p^a\parallel M$ the leading coefficient must have order at
least $a$ if the Laurent polynomial vanishes. Otherwise its
term has strictly smaller order than every lower term. Thus
$M$ divides the absolute norm of the nonzero leading coefficient,
which proves (2) also for exceptional zeros.
