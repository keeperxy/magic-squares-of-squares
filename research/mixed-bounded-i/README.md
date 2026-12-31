# A partial side and a partial diagonal with one bounded ratio, Case I

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [side and diagonal hypotheses](../side-diagonal/README.md#1-the-three-patterns)
with agreement of lines 1 and 3. In addition to the three progressions
through $x$, use the midpoint $2s_1^2=z_1^2+z_3^2$.
Write
$$
 \begin{gathered}
 x=PQ,\qquad P=p^k,\quad Q=q^\ell,\qquad A=p^g,\quad B=q^h,
 \qquad 0<g<k,\quad 0<h<\ell,\\
 \tau=(2k-g)/g,\qquad \nu=(2\ell-h)/h .
 \end{gathered}
$$
All logarithms are natural.

**Theorem.** For any integer $R\ge2$,
$$
 \min(\tau,\nu)\le R
   \quad\Longrightarrow\quad
 \boxed{\log x<2\cdot10^{40}R^5} .                              \tag{1}
$$
In particular $\min(\tau,\nu)\le10^{13}$ gives
$\log x<2\cdot10^{105}$ and $\log\log x<243$.
There is no other restriction on the larger ratio, the reduced
denominators, or the relative sizes of $A,B$. This is an effective
upper bound and leaves the existence of smaller grids open.

The [first auxiliary polynomial](reduction.md) uses the midpoint to
double the dimension available for the two imaginary signs at $q$.
It gives two plane equations. We use their least terms to write $X$
as a monomial in roots of two units times a coefficient of controlled
height. The [curves obtained this way](branches.md) have a place
where two functions have poles together, although their values at the
given point are never simultaneously nonintegral. The midpoint sign
is needed again when $A$ is bounded. The [height lemma](height.md)
uses an auxiliary form nonzero at the specified point, so the last
step requires no further elimination.

## 1. The two supports

Use $w_i=(Z_i+\sqrt2\,y_i)/x$, $Z_i=\pm z_i$, in
$K=\mathbf Q(\sqrt2)$, with order rows
$(k-g,k,k)$ and $(\ell,-\ell,\ell-h)$. Take the **opposite** place
over $p$ and keep the indicated one over $q$. As in the
[common expansion](../side-diagonal/common-branch.md#1-cancelling-the-difference-between-the-two-branches),
put
$$
 X=w_1/w_3,\qquad a=w_3/w_2,\qquad b=1/(w_1w_2),\qquad
 T=2\sqrt2\,s_1/(xw_2).
$$
Then
$$
 \begin{aligned}
 E&=(1-X^2)(a^2-b^2)-1+6Xab-X^2a^2b^2=0,\\
 T^2&=G=(1+X^2)(a^2+b^2)-4Xab .
 \end{aligned}                                                   \tag{2}
$$
The three positive norm-one elements $X,b,a$ are units off $p,q$,
and $\bar T=T/(Xab)$. Their orders are
$$
 \begin{array}{c|rrr}
       & X& b & a\\ \hline
 \mathfrak p& g&\tau g&0\\
 \mathfrak q& h&0&\nu h .
 \end{array}                                                     \tag{3}
$$
The conjugate places reverse these orders. In particular $a$
reduces to a sign at $\mathfrak p$, and $b^2$ reduces to $-1$ at
$\mathfrak q$. The value $T$ is a unit at both chosen places and
integral off $p,q$. At either real embedding $X,b,a$ and their
inverses are bounded by 16, as is $|T|$. Indeed $|w_i^{\pm1}|$
at either embedding is at most $\sqrt2+\sqrt3$ and $s_1<\sqrt2\,x$.

Let $\alpha=\min(\tau,\nu)$, $\beta=\max(\tau,\nu)$, and denote the
corresponding supports by $Y,Z$ in that order, taking $Y=A$ at a tie.
Since the right side of (1) increases with $R$, take
$R=\lceil\alpha\rceil$ throughout. In particular $R<2\alpha$.
We use the first estimate below for all $Y$, and the second when
$\log Y\ge100$.
$$
      \log x<6R\log Y,\qquad
      \beta\log Z<\tfrac{18}{5} R\log Y\quad(\log Y\ge100).       \tag{4}
$$
Here are direct comparisons from (2). Since $\tau,\nu>1$, the
terms $X^2a^2$ and $X^2b^2$ are the unique lowest terms on
solving for $a^2-1$ at $\mathfrak p$ and $b^2+1$ at $\mathfrak q$,
respectively. The orders are $2g,2h$. Let $\sigma$ be the reduction
of $a$ at $\mathfrak p$. The norm of $a-\sigma$ is
$2-\sigma(a+a^{-1})$, with order $4g$ at $p$ since $a^{-1}-\sigma$
also has order $2g$ at $\mathfrak p$. The rational number
$b+b^{-1}$ has order $2h$ at $q$. Both numbers are nonzero by (3).
Their denominators divide $B^\nu$ and $A^\tau$ respectively.
As $a+a^{-1},b+b^{-1}\le17$ by positivity and the real bounds,
$$
               A^4\le19 B^\nu,\qquad B^2\le17 A^\tau .
$$
Thus $\log Z\le(R\log Y+\log19)/2$ in either ordering.

For the other prime power use the two elements
$w_1^2+w_2^{\pm2}-w_3^2$. Each has trace six by
$w_i^2+w_i^{-2}=2+4z_i^2/x^2$ and the corner identity. Its norm
is nonzero and has absolute value below $30^2$ by the real bounds.
With the positive exponent, the two orders over $p$ are $2(k-g),0$,
and those over $q$ are $-2\ell,-2\ell$. With the negative exponent
the pairs are $-2k,-2k$ and $2(\ell-h),0$. These follow from the
unique minima and the trace. Hence
$$
                      P/A<30Q^2,\qquad Q/B<30P^2 .
$$
For $Y=A$ this gives $\log x<3\log P+\log B+\log30$, with
$\log P\le R\log A$. For $Y=B$ use the transposed inequality.
This gives the first bound of (4) since $\log(30\sqrt{19})<3\log7$,
$Y\ge7$ and $R\ge2$. More precisely the larger ratio satisfies
$$
 \begin{aligned}
 \beta\log Z
 &<2(\alpha+1)\log Y+\log Z+2\log30\\
 &\le (5R/2+2)\log Y+\tfrac12\log19+2\log30 .
 \end{aligned}
$$
Indeed for $Y=A$ use $\nu\log B=2\log(Q/B)+\log B$ and
$Q/B<30P^2$, and similarly for $Y=B$. The second bound of (4)
follows since $5R/2+2\le7R/2$ and the constant is below nine.

## 2. The listed slopes and the multiplier

Set
$$
         D=125R,\qquad N=20D,\qquad N_0=5000,\qquad C=1000D .
$$
We can assume $\log Y>C$, since otherwise (4) already gives (1).
The [Laurent construction](reduction.md) supplies two nonzero
integer polynomials
$$
                       R_p(X,b),\qquad R_q(X,a)                  \tag{5}
$$
vanishing at the point, of degree at most $N$ in $X$ and at most
$N_0$ in the other variable, with logarithms of their absolute
coefficient sums below $C$. The second degree bound is independent
of $R$ because the series weights $\tau,\nu$ are both at least
$\alpha>R/2$.

When $\log A>C$, two terms of $R_p$ attain the least order over $p$,
after collecting like terms. Their exponent differences $i,j$
satisfy $|i+j\tau|\log A<C$, since each nonzero integer coefficient
has order times $\log p$ below $C$. Both differences are nonzero
and of opposite signs. Write $r/c=-i/j$ in lowest terms, so
$$
       1\le c\le r\le N,\qquad c\le N_0,\qquad |r-c\tau|\log A<C . \tag{6}
$$
Indeed $r<c$ would give $c\tau-r>1$. If $\log A\le C$ use
$(c,r)=(0,1)$. In the same way, for $\log B>C$ use $R_q$ to get
$$
       1\le e\le d\le N,\qquad e\le N_0,\qquad |d-e\nu|\log B<C . \tag{7}
$$
Here $d/e$ is in lowest terms. If $\log B\le C$ use $(e,d)=(0,1)$.
At most one of $c,e$ is zero. Equations (6), (7) are approximations
to the orders. In particular a *listed* ratio $r/c$ or $d/e$ can
equal one even though $\tau,\nu>1$.

Take positive real roots at the original embedding and write
$$
            b=U^r,\qquad a=V^d,\qquad X=\mu U^c V^e .             \tag{8}
$$
Use the absolute logarithmic Weil height $H$, with absolute values
extending those of $\mathbf Q$ and local weights divided by the
field degree. Write $H^+$ for the coefficient height with one adjoined.
The field of the roots may vary. The finite orders of $U$ occur only
above $p$, those of $V$ only above $q$. At every infinite place
$|U^{\pm c}|,|V^{\pm e}|\le16$ by (3) and the real bounds.
For the multiplier,
$$
        \mu^{rd}=X^{rd}b^{-cd}a^{-er}\in K,\qquad
        H(\mu)\le C+3\log16<2C .                               \tag{9}
$$
In fact at any extension of $\mathfrak p$ the absolute order of
$\mu$ times $\log p$ is $|r-c\tau|\log A/r$, and at an extension
of $\mathfrak q$ it is $|d-e\nu|\log B/d$. These are at most $C$
even for a zero exponent. The opposite places give the negative
orders, so the total finite contribution is at most $C$.
In particular $c=0$ gives $\operatorname{ord}_{\mathfrak p}\mu=g$
and $e=0$ gives $\operatorname{ord}_{\mathfrak q}\mu=h$,
normalizing the orders of $p,q$ to one. The coordinate absorbed
into $\mu$ is the corresponding part of $X$. Neither $U$ nor $V$
is assumed to have small height when its exponent in $X$ is zero.

## 3. The height estimate

Set
$$
        L=8N_0 N=10^8 R,\qquad C_0=50N_0,\qquad LC_0=8N_0^2 C .
$$
The [branch argument](branches.md) constructs two nonconstant
functions $z,w$ on a curve through our point with these properties.

* They have a common pole of equal positive orders on the normalization.
  Their plane image lies on a nonzero polynomial $P_0$ with
  $\deg P_0\le L$ and $H^+(P_0)\le LC_0$.
* The values at the point are finite and
  $\min(|z|,|w|)\le1$ at every finite place,
  $\min(|z|,|w|)\le16$ at every infinite place.
* With $H_*=\max(H(z),H(w))$ at the point,
  $\log Y\le2H_*+C$.

The irreducible plane image is a component of $P_0=0$.
The common pole gives a point at infinity with both leading
coordinates nonzero. The [plane height lemma](height.md) with
$B_*=C_0$ therefore gives
$$
              H_*\le H([1:z:w])\le64 L^4 C_0 .                  \tag{10}
$$
This argument does not require smoothness of the arithmetic point.

Combining (4) and (10) yields
$$
 \log x < 6R(128L^4 C_0+C)<800R L^4 C_0
       =2\cdot10^{40}R^5 ,
$$
since $C=50N<LC_0$ and $C_0=250000$. At $R=10^{13}$ this gives
$\log\log x<\log2+105\log10<243$, proving the stated consequence.
