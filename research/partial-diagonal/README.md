# A partial prime power on the diagonal: the factorization over $\sqrt{-2}$

**2026-12-31. Proposed AI-generated proofs, unrefereed.** There is no
search or height cutoff. The polynomial identities (3), (5) and the
coordinates in (6) were checked by symbolic expansion. This note does
**not** exclude the case it studies. It bounds the exponent of the
common prime power for one of the two signs $\nu$ and leaves the other
sign open.

The later [two-midpoint construction](../diagonal-series/) proves
$15g<k$ for **both** signs using two more squares of the grid.

## Setting

Use the notation of the [partial double-support note](../partial-double-support/README.md)
with $t$ the diagonal and $q\nmid G_t$. So $x=PQ$, $P=p^k$, $Q=q^l$ is
one of the two largest coefficient corner roots, the two sides $i,j$
are primitive and
$$
      G=\gcd(x,z_t)=p^g,\qquad 0<g<k,\qquad P_1=P/G=p^{k-g},\quad x_1=x/G .
$$
Lemma 1 there gives $w_i=\sigma\tau$, $w_j=\sigma/\tau$ with
$Q\sigma=R+H\sqrt2$, $P\tau=A+B\sqrt2$,
$R^2-2H^2=\nu Q^2$, $A^2-2B^2=-\nu P^2$, and
$$
   G^2\parallel R^2+2H^2,\qquad c:=\frac{R^2+2H^2}{G^2},\qquad
   x^2+2y_t^2=(R^2+2H^2)(A^2+2B^2).                              \tag{1}
$$

## Results

* **Lemma 1 (three elements).** After exchanging $i,j$ if necessary,
  $w_t=\sigma\omega$ and $\tau=\omega\kappa$, where
  $P_1\omega=a+b\sqrt2$ and $G\kappa=m+n\sqrt2$ with coprime integer
  coordinates, $p\nmid abmn$ and
  $$
     a^2-2b^2=-\nu P_1^2,\qquad m^2-2n^2=G^2 .
  $$
  With $r+h\sqrt2=(R+H\sqrt2)(a+b\sqrt2)$ we have $y_t=Gh$,
  $z_t=\pm Gr$, and the corner identity is the single equation
  $$
     c\,D_0=3x_1^2+8abRH,\qquad
     D_0=2(A^2+2B^2)-G^2(a^2+2b^2)=(a^2+2b^2)(m^2+6n^2)+16abmn .   \tag{2}
  $$
* **Theorem 2 (factorization in $\mathbb Z[\sqrt{-2}]$).** Put
  $\Xi=3P_1^2-2\nu ab\sqrt{-2}$. Write $R+H\sqrt{-2}=W\Gamma$ with
  $N(W)=G^2$ and $N(\Gamma)=c$. Then $\bar\Gamma\mid\Xi$. Hence
  $$
       R^2+2H^2\ \Big|\ G^2\,(9P_1^4+8a^2b^2),\qquad
       Q<29\,P^2/G .
  $$
  The element $C=(3P^2+2\sqrt2\,Y/Q^2)/(R+H\sqrt2)=c_0+c_1\sqrt2$ of the
  aligned signed-square sum is given by
  $$
     c_0=\frac{3P_1^2R+4\nu abH}{c},\qquad
     c_1=\frac{3P_1^2H-2\nu abR}{c},\qquad
     c_0+c_1\sqrt{-2}=\frac{\Xi\,W}{\bar\Gamma},
  $$
  so $c_0^2+2c_1^2=G^2(9P_1^4+8a^2b^2)/c$. The integrality of $C$ and
  $G^2\mid c_0^2+2c_1^2$ are thus equivalent to $\bar\Gamma\mid\Xi$,
  which is a consequence of (1) alone.
* **Theorem 3 (the sign $\nu=-1$).** If $\nu=-1$, then
  $R^2+2H^2=(2|H|-Q)(2|H|+Q)$ with coprime positive factors, and $G^2$
  divides exactly one of them. Hence
  $$
     G^2<(1+\sqrt6)\,Q,\qquad G<58\,P_1^2,\qquad p^{3g}<58\,p^{2k}.
  $$
  So $3g\le 2k+1$, and $3g\le2k$ for $p\ge73$.

For $\nu=1$ the exponent $g$ is not bounded here; see §4.

## 1. Proof of Lemma 1

The sign of $z_t$ is chosen so that $w_t$ has the orders of
$\sigma$ at the two places over $q$. At the places
$\mathfrak p_1,\mathfrak p_2$ over $p$ the orders of $w_t$ are
$\pm(k-g)$, as $x/G$, $z_t/G$, $y_t/G$ are coprime in pairs. So
$\omega:=w_t/\sigma>0$ is supported at $p$ with orders $\pm(k-g)$ and
norm $N(w_t)/N(\sigma)=-\nu$. Exchanging $i,j$ inverts $\tau$; do so
if necessary, so that $\tau$ and $\omega$ have orders of the same sign.
Then $\kappa=\tau/\omega>0$ has orders $(g,-g)$ and norm $1$. The
elements $P_1\omega$ and $G\kappa$ are integral with orders
$(2(k-g),0)$ and $(2g,0)$, so no rational prime divides them. This
gives the coordinates and the norms, and $p\nmid abmn$.

Now $xw_t=G\,(Q\sigma)(P_1\omega)=G(r+h\sqrt2)$, so $y_t=Gh$ and
$z_t=\pm Gr$. By (1) and $x^2+2y_t^2=4y_t^2-z_t^2$,
$$
        c\,(A^2+2B^2)=4h^2-r^2 .                               \tag{3a}
$$
For indeterminates $R,H,a,b$ and $r=Ra+2Hb$, $h=Rb+Ha$ there is the
identity
$$
 2(4h^2-r^2)=(R^2+2H^2)(a^2+2b^2)-3(R^2-2H^2)(a^2-2b^2)+8abRH . \tag{3}
$$
Here $-(R^2-2H^2)(a^2-2b^2)=Q^2P_1^2=x_1^2$ and $R^2+2H^2=cG^2$. With
(3a) this reads $2c(A^2+2B^2)=cG^2(a^2+2b^2)+3x_1^2+8abRH$, which is (2). The second form of
$D_0$ follows from $A=am+2bn$, $B=an+bm$ and $G^2=m^2-2n^2$. $\square$

## 2. Proof of Theorem 2

The ring $\mathbb Z[\sqrt{-2}]$ is a principal ideal domain. Put
$X=R+H\sqrt{-2}$. As $\gcd(R,H)=1$ and $R$ is odd, $X$ and $\bar X$
are coprime. Since $p\equiv1\bmod8$ splits and $p^{2g}\parallel
X\bar X$ with $p\nmid X$, we get $X=W\Gamma$, where $W$ is the
$2g$-th power of one prime over $p$ and $N(\Gamma)=c$.

We have $X^2=\nu Q^2+2RH\sqrt{-2}$, so the rational part of $X^2\Xi$ is
$\nu(3x_1^2+8abRH)$. By (2),
$$
        X^2\,\Xi+\bar X^2\,\bar\Xi=2\nu\,\Gamma\bar\Gamma\,D_0 .   \tag{4}
$$
Now $\bar\Gamma$ divides $\bar X$ and the right side, so
$\bar\Gamma\mid X^2\Xi$. It is coprime to $X$. Thus $\bar\Gamma\mid\Xi$
and $c\mid N(\Xi)=9P_1^4+8a^2b^2$.

For the height, $R^2+2H^2=Q^2\operatorname{Tr}(\sigma^2)/2\ge Q^2$ and
$8a^2b^2=P_1^4(\omega^2-\omega^{-2})^2/4$. The diagonal has $z_t<x$,
so $\lambda^{-1}<w_t<\lambda$, and $w^{*-1}<\sigma<w^*$. Thus
$\omega^2<(\lambda w^*)^2<57.7$ and
$$
   Q^2\le G^2P_1^4\Big(8+\tfrac14\operatorname{Tr}(\omega^2)^2\Big)
      <840.7\,G^2P_1^4 ,
$$
which is $Q<29\,GP_1^2=29P^2/G$.

For $C$, recall $H_0=3x^2+2\sqrt2Y=x^2\sigma^2(\tau^2+\tau^{-2}-\omega^2)$
and $C=H_0/(Q^2(R+H\sqrt2))$. With
$D_1=-2G^2ab$ this is
$$
   C=\frac{(D_0+D_1\sqrt2)(R+H\sqrt2)}{Q^2},\qquad                 \tag{5}
   c_1R-c_0H=-2\nu G^2ab,\qquad c_0R+2c_1H=3G^2P_1^2 .
$$
The first relation is an identity. The second is
$(D_0(R^2+2H^2)+4D_1RH)/Q^2$, which equals $3G^2x_1^2/Q^2$ by (2).
Together they read
$$
        (c_0+c_1\sqrt{-2})(R-H\sqrt{-2})=G^2\,\Xi .               \tag{6}
$$
Solving gives the stated $c_0,c_1$, and
$G^2/\bar X=W/\bar\Gamma$ gives the last form. So $c_0,c_1$ are
integers exactly because $\bar\Gamma\mid\Xi$. $\square$

In particular the integrality of $C$ carries no information at $q$
beyond (1). The quotient $\Delta=\bar\Xi/\Gamma$ has norm
$G^2(9P_1^4+8a^2b^2)/(R^2+2H^2)$ and $C$ corresponds to
$W\bar\Delta$.

## 3. Proof of Theorem 3

Let $\nu=-1$, so $R^2+Q^2=2H^2$ and $R,H,Q$ are odd. Then
$$
        R^2+2H^2=4H^2-Q^2=(2|H|-Q)(2|H|+Q).
$$
The factors are odd and their gcd divides $\gcd(4H,2Q)$, so they are
coprime, as $q\nmid H$. They are positive since $2H^2>Q^2$. As $G^2=p^{2g}$ divides
the product, it divides one factor. Lemma 1 of the partial
double-support note gives $\sqrt2|H|<\sqrt3\,Q$. Hence
$G^2\le 2|H|+Q<(1+\sqrt6)Q$.

Improve Theorem 2 for this sign. Here $a^2-2b^2=P_1^2$ forces $b$
even, so $N(\Xi)\equiv9\bmod16$, while $c\equiv3\bmod8$ because $R,H$
are odd and $G^2\equiv1\bmod8$. Thus $N(\Xi)/c\equiv3\bmod8$ is at
least 3, and $Q^2<(840.7/3)\,G^2P_1^4$. Then
$$
     G^2<(1+\sqrt6)\,Q<(1+\sqrt6)\sqrt{840.7/3}\;GP_1^2<58\,GP_1^2 .
$$
So $p^{3g-2k}<58$. As $p\equiv1\bmod8$ we have $p\ge17$, which gives
$3g-2k\le1$, and $p\ge73$ gives $3g-2k\le0$. $\square$

For $\nu=-1$ the element $\Xi$ also splits,
$\Xi=(a+(b-P_1)\sqrt{-2})(a+(b+P_1)\sqrt{-2})$, with factors of norm
$(2b\mp P_1)^2+2P_1^2$.

## 4. What remains

* **$\nu=1$.** Now $R^2+2H^2=Q^2+4H^2=2R^2-Q^2$ has no rational
  factorization. The splitting moves to the other side,
  $a^2+2b^2=(2b-P_1)(2b+P_1)$ and $A^2+2B^2=(2B-P)(2B+P)$, where $p$
  does not occur. Only $17G^2\le R^2+2H^2$, that is $G\ll Q$, is
  available. Together with Theorem 2 it gives no restriction on $g$.
* **$\nu=-1$ and $k/2\le g\le(2k+1)/3$.** The bound $G^2\ll Q$ is of
  the same kind as at a side, where $p^{2g}$ divides $R$ or $H$.
  A proof of $2g<k$ at a side that uses only a rational divisor of
  size $\asymp Q$ divisible by $p^{2g}$ should be tried on $2|H|\mp Q$.
  Theorem 2 alone cannot give more: $Q\ll GP_1^2$ and $G^2\ll Q$ are
  compatible exactly for $G\ll P_1^2$.
* Modulo $p^{2\min(g,k-g)}$ equation (2) reduces to
  $4cn^2\equiv-\epsilon\iota H^2$, where $\iota^2=-1$ and
  $R\equiv\epsilon\iota\rho H$, $\rho^2=2$, in $\mathbb Z_p$. This is
  consistent with Corollary 3 and Proposition 6 of the partial
  double-support note and gave no bound on $g$.
