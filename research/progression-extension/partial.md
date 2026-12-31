# Partial side contributions at the two largest coefficient corners

**Proposed elementary proof, AI-generated and unrefereed.**

Take the four distinct
coefficient roots in a primitive proper grid. Let $x$ be either
of the two largest roots, so $x$ exceeds the center root. Assume
$x=PQ$ with $P=p^k,Q=q^j$ powers of two distinct primes. Only
the seven roots on the three progressions incident to $x$ are used.

Suppose one side has gcd $A=p^g>1$, and that any $q$-part
$B=q^h$ of a progression gcd occurs on a **different** line.
Allow $B=1$. Put $R=P/A$. Then

* If $B=1$ and $0<g<k$, then $A^2<10R^2$, hence $2g\le k$.
* If $B>1$, then $3g\le2k$. More precisely either
  $A^4<5B/2$ and $4g\le k$, or $A^2<10 R^2B$.
* If the two different lines are sides, the result applies
  in both directions. In the first alternative one even has
  $8g\le k$.

In particular the argument with two different nonprimitive lines
allows either contribution to be a whole prime power at the outset.
It rules this out on the side. It does not impose a restriction on
the size of a contribution to the diagonal independent of $P$.

## 1. Signs and traces

Label the side with gcd $A$ by $\ell$, the other side by $i$ and
the diagonal by $n$. Thus the endpoint and midpoint roots satisfy
$$
 x^2+z_t^2=2y_t^2,\quad
 z_i^2+z_\ell^2=x^2+z_n^2,\qquad z_n<x,\quad z_i,z_\ell<\sqrt2 x .
$$
All roots are odd. No prime divides two progression gcds, as it
would divide all seven roots. Each prime of $x$ is $\pm1\bmod8$
by the two remaining lines, in particular at least seven.

For $r^v\parallel x$ and $d_t=v_r(\gcd(x,z_t,y_t))$, choose $s$
with $s^2\equiv2\bmod r^{4v}$. Orient $Z_t=\pm z_t$ so
$Z_t\equiv s y_t\bmod r^{2v-d_t}$. Indeed when $d_t<v$,
divide the midpoint equation by $r^{2d_t}$ and factor the difference
of two unit squares. When $d_t=v$, either sign works.

At $p$ use the signs on $i,n$. For now form
$$
 U_0=2y_i y_n-Z_i Z_n,\qquad V_0=Z_i y_n-Z_n y_i .
$$
Both are divisible by $P^2$. Direct multiplication gives
$$
\begin{aligned}
 U_0^2-2V_0^2&=x^4,\\
 2(Z_i y_n+Z_n y_i)V_0&=x^2(z_i^2-z_n^2)=x^2(x^2-z_\ell^2).
\end{aligned}
$$
The factor of $V_0$ on the left is a $p$-unit. Hence $A^2$
divides $V_0/P^2$, with exact $p$-order $2g$ when $g<k$.
In particular $V_0\ne0$, and $x^2<U_0<4x^2$ since
$z_i<\sqrt2x$ and $z_n<x$.

For later use the same argument gives
$$
 B^2<3P^2/A,\qquad
 B^4<\tfrac52 P^2/A\quad\text{if the second gcd is on a side}.   \tag{1}
$$
Indeed if $B>1$ take the two lines avoiding that gcd, oriented
at $q$. Their traces are both divisible by $Q^2 A$, since one
line has gcd $A$. After division by $Q^2 A$ the traces $U',V'$
satisfy $U'^2-2V'^2=(P^2/A)^2$. If the $q$-line is a side,
$B^2\mid V'$ as just proved. Then $B^4$ divides one of
$(U'\pm P^2/A)/2$, proving (1) by $U'<4P^2/A$.
If it is the diagonal, $B^2\mid U'$ by the identity
$$
(2y_i y_\ell+Z_i Z_\ell)(2y_i y_\ell-Z_i Z_\ell)
     =x^2(x^2+z_i^2+z_\ell^2)
$$
and $x^2+z_i^2+z_\ell^2=2x^2+z_n^2$. The upper bound
$U'<3P^2/A$ follows by $z_i^2+z_\ell^2<2x^2$ and
$2y_i y_\ell+z_i z_\ell\le x^2+z_i^2+z_\ell^2$.
For $B=1$ both inequalities in (1) hold directly.

## 2. Two relative sign patterns

Suppose the relative sign on $i,n$ at $q$ agrees with the one at
$p$. Then $q^{2j-h}$ divides $U_0,V_0$. Divide by
$P^2 Q^2/B$, obtaining integer $U',V'$ with
$U'^2-2V'^2=B^2$, $B<U'<4B$, and $A^2\mid V'$. Therefore
$$
                         A^4<5B/2 .
$$
This is impossible for $B=1$. Otherwise (1) gives
$A^4<(5/2)\sqrt3 P/\sqrt A$, hence $4g\le k$ since $p\ge7$.
If the second gcd is also on a side, squaring instead gives
$A^8<(25/4)\sqrt{5/2}P/\sqrt A<7P$, proving $8g\le k$.

We can now take opposite relative signs. Here $h<j$, since for
$h=j$ the free sign on the line carrying $B$ permits agreement.
Put
$$
 T=Q^2/B,\quad U=U_0/(P^2B),\quad V=V_0/(P^2B).
$$
The last two quantities are $q$-units, since after dividing out
$B$ on the affected line the endpoint-to-midpoint ratios on
$i,n$ are opposite square roots of two modulo $q$.
Moreover $T<U<4T$, $U^2-2V^2=T^2$ and $A^2\mid V$.
The coprime positive integers $(U\pm T)/2$ have product $V^2/2$.
For a sign $\epsilon$ and positive integers $L,M$ we have
$$
 U+\epsilon T=2 L A^4,\qquad U-\epsilon T=2M,
 \qquad LA^4=M+\epsilon T.                                  \tag{2}
$$
One of $L,M$ is a square and the other twice a square.
Both are $q$-units, and $p\nmid L$ when $g<k$.

## 3. A difference of squares with a large divisor

Use the signs at $q$ on all three lines and write
$S=Z_i y_i+Z_\ell y_\ell-Z_n y_n$. The signed sum of the three
squares $(Z_t-s y_t)^2$ gives
$$
                3x^2-2sS\equiv0\bmod q^{4j-2h}.
$$
The congruence has exact order $4j-2h$ if $h>0$, since just one
term has lowest order. On that line the conjugate factor
$Z_t+s y_t$ has order $h$ and the product has order $2j$.
Consequently
$$
        J=S/Q^2,\qquad C=(9P^4-8J^2)/(Q/B)^2
$$
are integers, and $q\nmid C$ if $h>0$ (the other factor
$3P^2+2sJ$ is a unit at $q$). Also $p\nmid J$ and hence
$p\nmid C$, because the relative sign on $i,n$ is reversed
from the $p$-orientation, and $p\mid z_\ell,y_\ell$.
More explicitly the three terms of $S$ reduce modulo $p$ to
two equal nonzero terms and a zero.

By (2),
$$
          (9\epsilon B R^4-L C)(Q/B)^2=8L J^2-9R^4 M.        \tag{3}
$$
This is nonzero. For $g<k$ the coefficient on the left is a
$p$-unit, and for $h>0$ it is a $q$-unit. At least one of these
hypotheses holds in the assertions above.

If $L=u^2,M=2v^2$, the right side is
$2((2uJ)^2-(3R^2v)^2)$. Otherwise $L=2u^2,M=v^2$ and it is
$(4uJ)^2-(3R^2v)^2$. As $q\nmid6v$, in either case one nonzero
factor is divisible by $(Q/B)^2$. In particular
$$
         (Q/B)^2\le(\sqrt{8L}|J|+3R^2\sqrt M)/b_0,\qquad
         b_0=\begin{cases}\sqrt2 &L=u^2,\\1 &L=2u^2.\end{cases}
$$
Write $u_0=U/T$, $v_0=V/T$, $f_0=|J|/P^2$. Using (2), dividing
by $T=Q^2/B$ and multiplying by $A^2/R^2$ gives
$$
 \frac{A^2}{R^2B}
 \le\frac{2(u_0+\epsilon) f_0+3|v_0|}{b_0\sqrt{2L}}
 \le (u_0+1) f_0+\tfrac32|v_0|.                             \tag{4}
$$
Here $b_0\sqrt{2L}\ge2$ in either case.

## 4. A uniform real bound

Set $a=z_i^2/x^2$, $b=z_n^2/x^2$ and $c=z_\ell^2/x^2=1+b-a$.
Thus $0<a<2$, $0<b<1$ and $0<c<2$. Put
$f(t)=\sqrt{t(1+t)/2}$. With $\eta$ the product of the two signs
at $p$ for $i,n$, opposite relative signs give
$$
 u_0=\sqrt{(1+a)(1+b)}-\eta\sqrt{ab},\qquad
 f_0\le |f(a)+\eta f(b)|+f(c).
$$
We show that the last expression of (4) is below ten.

* For $\eta=1$, $u_0\le\sqrt3$ by
  $u_0=\cosh(\operatorname{arsinh}\sqrt a-\operatorname{arsinh}\sqrt b)$.
  Hence $|v_0|\le1$. By concavity,
  $f(a)+f(c)\le 2f((1+b)/2)<2$, so the bound is
  $3(1+\sqrt3)+3/2<10$.
* For $\eta=-1$ and $a>b$,
  $f_0\le 2f((1+b)/2)-f(b)\le\sqrt{3/2}$ by concavity
  (the function of $b$ decreases). Also $u_0<\sqrt6+\sqrt2$ and
  $|v_0|<\sqrt2+\sqrt{3/2}$. Substitution gives a bound below ten.
* For $\eta=-1$ and $a<b$, $|v_0|<2$. Set $v=\sqrt a+a$.
  Then $u_0+1\le 1+\sqrt2+v$ and
  $f_0\le1+\sqrt3-v/\sqrt2$ since $f(a)\ge\sqrt{a/2}$ and
  $f(2)-f(2-a)\ge a/\sqrt2$. The product of these bounds is
  below seven. Indeed $(2.415+v)(2.733-0.707v)$ has maximum
  below seven. This proves the bound.

Thus $A^2<10R^2 B$. For $B=1$ it follows that $A<\sqrt{10}R$,
giving $2g\le k$. For $B>1$ use $B^2<3P^2/A=3A R^2$ from (1).
Hence $A^3<300R^6$ and $A<7R^2$, proving $3g\le2k$.
