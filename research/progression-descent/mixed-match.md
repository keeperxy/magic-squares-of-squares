# Effective bounds for the mixed match

**2026-12-29. Proposed AI-generated proof, unrefereed.**

**Theorem.** In [pattern 2](simultaneous.md) the two indices satisfy
$$
                 m<18n+25,\qquad 2n<15m+12 .
$$
The proof uses the center and the small corner $a$. It does not need
the midpoint of $b,c$.

We construct two integer expressions. Each has a Laurent expansion
in which the first few terms cancel, leaving a constant separated
from the integers after taking traces. The two expansions use
different small variables.

## 1. Integral expressions

Use the notation of [the simultaneous matches](simultaneous.md).
In particular $m,n\ge2$, $\gcd(x,c)=1$ and
$$
 b=2V_m e-U_m c,\qquad c=\delta U_n x+2V_n y .
$$
Write $d=\sqrt2$, $\lambda=1+d$, $q=\lambda^2$ and set
$$
 \begin{aligned}
 u&=U_m,& r&=d V_m,& z&=U_n,& C&=z^2-1=2V_n^2,\\
 h&=\delta x/c,& w&=d e/c,& B&=b/c,& \alpha&=d V_n a/c .
 \end{aligned}
$$
Thus $u^2=r^2+1$ and $u,z\ge17$. The corner and midpoint equations give
$$
 \begin{aligned}
 w^2&=1+h^2,& B&=rw-u,\\
 \alpha^2&=(1-zh)^2-Ch^2=1-2zh+h^2,&
 B^2-w^2&=-\alpha^2/C=(2zh-w^2)/C .
 \end{aligned}                                                    \tag{1}
$$
Indeed $1-zh=2V_n y/c$. Also $1<w<d$ and $w/d<B<w$ since
$b,c>e$. In particular
$$
        |h|<4\lambda^{-m}
$$
by $w-1=(B+q^{-m})/r$ and $r=(q^m-q^{-m})/2$.

Put
$$
 D=(r^2-1)C+1,\qquad K=urC,\qquad L=2r^2C+1 .
$$
Expanding (1) gives
$$
 D h^2=2zh+2Kw-L,\qquad K^2=(D+2C-1)(D+C-1).                   \tag{2}
$$
Multiplying the first equation by $c^2$ gives $c\mid D$. Thus
$$
 X=Dh\in\mathbb Z,\qquad W=Dw\in d\mathbb Z,\qquad E=D\alpha\in d\mathbb Z .
$$
Two further expressions are
$$
 J=(X-2z)w-2Kh,\qquad H=zX-KW-2z^2+2K^2 .
$$
Then $J,H\alpha\in d\mathbb Z$. Indeed $cJ\in d\mathbb Z$ and
$Jh=2K-Lw$ by (2), so $xJ\in d\mathbb Z$ as well. Likewise
$H\in\mathbb Z$ and $Hh=-zL-KJ\in\mathbb Z$, giving $c\mid H$.

## 2. When $m$ is large

Consider
$$
 \begin{aligned}
 F={}&[2z^6-11z^4+22z^2-11+2D(1-zh)-2K\alpha] (W-K)\\
     &+(-9z^4+14z^2-5)K-z(5z^4-6z^2-1)J\\
     &+(7z^4-8z^2+1)E+2[zX-2z^2+(2C-1)(C-1)]\alpha .
 \end{aligned}                                                     \tag{3}
$$
We have $F/(dC)\in\mathbb Z$. First, the terms involving $\alpha$
apart from the displayed $E$ term combine into
$2[H-D(D+3C-2)]\alpha$ by (2), proving $F\in d\mathbb Z$.
For the extra factor $C$ we may reduce with denominators dividing
powers of $c$ since $c\mid D$ and $D\equiv1\bmod C$.
Modulo $C$, $K\equiv0$ and $z^2\equiv1$. The terms independent of
$\alpha$ reduce to
$$
                  (4-2zh)w+2z(h-2z)w\equiv0 .
$$
The rest reduces to $2(zh-1)\alpha$, divisible by $C$ from
$zh-1=-2V_n y/c$ and the definition of $\alpha$. This reduction
takes place in $\mathbb Z[d,1/c]$, so the coefficient of $d$ in
$F$ is divisible by $C$.

### Expansion in $h$

Suppose $m\ge18n+25$. Then $|h|<1/(8z)$. On the complex disk
$|h|\le\rho=1/(4z)$ take $w,\alpha$ in (1) with value one at zero.
Put $P=CB^2=C(1+h^2)-\alpha^2$. The following formulas continue
the actual values meromorphically to this disk:
$$
 \begin{aligned}
 D&=\frac{(2+h^2)P+2\sqrt{(1+h^2)P(P+Ch^2)}+Ch^2}{h^4}-C+1,\\
 K&=\frac{D(2+h^2)-2zh+2C-1}{2w}.
 \end{aligned}                                                     \tag{4}
$$
The first follows from $rh^2=Bw+\sqrt{B^2+h^2}$, obtained by
squaring $rw-B=u$. The other root is negative since $B<1$ for
$|h|<1/(8z)$ by (1). The second follows from (2).
The square roots use positive values at zero. None of their
radicands vanish on the disk, as $|2zh|\le1/2$ and
$P=(C-1)(1+h^2)+2zh$.

Substitution in (3) yields
$$
 F=\frac{Cz^2}{2}(7z^6-11z^4+7z^2-15)+O(h).                  \tag{5}
$$
Here are details for checking the cancellation. Write $T=z^2-2$.
From (4) and (2),
$$
 \begin{aligned}
 D&=4T h^{-4}+8zh^{-3}+(8z^2-14)h^{-2}+4zh^{-1}
       +\frac{(2z^2-5)(2z^2-3)}{4T}+O(h),\\
 K&=D+(3C-2)/2+O(h^4).
 \end{aligned}
$$
Use $W-K=D(w-1)-(3C-2)/2+O(h^4)$ and
$2D(1-zh)-2K\alpha=2D(1-zh-\alpha)-(3C-2)\alpha+O(h^4)$.
Each has pole order at most two. Multiplying these expressions
and using $J=Dh(w-2)-2zw-(3C-2)h+O(h^5)$ gives coefficients
zero in degrees $-4,-3,-2,-1$ and the constant in (5).
Only the binomial series of $w,\alpha$ through degree six are needed.

### Error and trace

On $|h|=\rho$ we have $0.99<|w|\le1+\rho^2$, $|w-1|\le\rho^2$,
$|\alpha|<2$ and $|P|,|P+Ch^2|\le z^2$. Hence by (4)
$$
 |D|\le 5z^2\rho^{-4}=1280z^6,\qquad
 |K-D|=\left|\frac{D(w-1)^2-2zh+2C-1}{2w}\right|\le 4z^2 .
$$
In particular $|W-K|\le81z^4$, $|K|\le1300z^6$,
$|J|\le1200z^5$. Applying these bounds in (3) gives
$|F|<2\cdot10^6 z^{10}$. By (5) there is no pole at zero.
Cauchy's coefficient bound and $|h|<\rho/2$ therefore give
$$
 |F-F(0)|/C \le 32\cdot10^6 z^9|h| .
$$
Since $z<0.51 q^n$ and $m\ge18n+25$, this implies
$$
           \left|\frac{256(F-F(0))}{d C}\right|<0.02 .          \tag{6}
$$

Put $N=q^n$ and $p(t)=7t^8+12t^6+44t^4-780t^2$. Substitution
of $z=(N+N^{-1})/2$ in (5) gives
$$
 \frac{256 F(0)}{d C}
 =\operatorname{Tr}_{\mathbb Q(d)/\mathbb Q}\left(\frac{p(N)}{2d}\right)
   +\frac{-819+p(N^{-1})}{d}.
$$
The trace is an integer since $(N^j-N^{-j})/(2d)=V_{nj}$.
Since $N>33$, we have $-780/N^2<p(N^{-1})<0$. Thus the
last fraction lies strictly between $-579.64$ and $-579.08$
using $1.4142<d<1.4143$. This contradicts (6) and
$F/(dC)\in\mathbb Z$.

## 3. When $n$ is large

Suppose $n\ge15m/2+6$. Write $S=q^{-n}$, so $z=(S^{-1}+S)/2$,
$C=(S^{-1}-S)^2/4$. Set
$$
 f(r)=r(r+1)(r^3+r^2+3r-1),\qquad
 Q_+=J+\frac{uX}{r+1},\qquad Q_-=-J+\frac{uX}{1-r}.
$$
This time use the integer
$$
 G=u^2[S^{-1}f(r)Q_+ +S f(-r)Q_-]-2r(r^2-1)^2 W .             \tag{7}
$$
Indeed the two terms in brackets are conjugate algebraic integers,
as $f(\pm r)$ clears the corresponding denominator. The last term
is also an integer.

### Expansion in $S$

Put $w_0=u/(r-1)$ and $h_0=\delta\sqrt{2r}/(r-1)$. Write
$w=w_0(1+\gamma)$ and
$$
 h=h_0\sqrt{1+\frac{u^2}{2r}(2\gamma+\gamma^2)} .
$$
The square root equals one at $\gamma=0$. Equation (1) becomes
$$
 u w_0\gamma(2+(r+1)\gamma)
   =\frac{4S}{(1-S^2)^2}\big[(1+S^2)h-Sw^2\big].             \tag{8}
$$

There is a unique analytic solution with $|\gamma|<1/(2u)$ for
$|S|\le1/8$. Indeed on the closed $\gamma$ disk the perturbation
of one inside the square root has modulus less than $0.52$
since $r>0.99u$. Thus $|h|<2/\sqrt u$ and $|w|<1.2$.
On its boundary the left side of (8) has modulus greater than
$0.7$ and the right side less than $0.4$. Rouché's theorem
gives exactly one root counted with multiplicity, so the root
is simple and varies analytically. It includes the actual grid
value since $u\gamma=B-w$ and
$0<w-B<w(1-1/d)<1/2$.

Now (7) has the expansion
$$
 \begin{aligned}
 G&=T(r)S^{-2}+P_0+O(S),\\
 T(r)&=-ur(r+1)(r^4-2r^3-4r^2-6r+3)/2,\\
 P_0&=u^7-11u^5+30u^3-28u+8/u\\
    &\hspace{12mm}+(4u^4+12u^2-32+16/u^2)\sqrt{1-u^{-2}} .
 \end{aligned}                                                    \tag{9}
$$
For a direct check, rearrange the definitions to give
$$
 \begin{aligned}
 Q_+&=[D(w-w_0)+2ur/(r^2-1)]h-2zw,\\
 Q_-&=[-D(w-w_0)-2uC-2w_0]h+2zw .
 \end{aligned}                                                    \tag{10}
$$
In particular there is no degree $-3$ in (7).
Write $w_i,h_i$ for Taylor coefficients at zero. From (8) and
$w^2-h^2=1$ the required coefficients are
$$
 \begin{aligned}
 w_1&=2h_0/u,& h_1&=w_0w_1/h_0,\\
 2u w_2&=4(h_1-w_0^2)-(r^2-1)w_1^2,&
 2h_0 h_2&=2w_0w_2+w_1^2-h_1^2,\\
 2u w_3&=4(h_2+3h_0-2w_0w_1)-2(r^2-1)w_1w_2 .
 \end{aligned}
$$
Substituting in (10) and (7), with $u^2=r^2+1$ and
$h_0^2=2r/(r-1)^2$, gives $T(r)$ in degree $-2$, zero in
degree $-1$ and
$$
 \frac{r^2}{u^3}
 (r^8-6r^6+4r^5-4r^4+24r^3+6r^2+4r+3)
$$
in degree zero. This last expression is $P_0$.

### Error and trace

On $|S|=1/8$ we have $|C|<17$, $|z|<5$, $|D|\le18u^2$,
$|W|<40u^2$ and $|w-w_0|<1/u$. From (10) we get
$|Q_+|<50\sqrt u$, $|Q_-|<120\sqrt u$. Since
$|f(\pm r)|<2u^5$, equation (7) gives $|G|<1000u^{15/2}$.
Cauchy's bound for the positive Laurent coefficients and $S<1/16$
give
$$
      |G-T(r)S^{-2}-P_0|\le16000 u^{15/2} S<0.003 ,
$$
using $u<0.51q^m$ and $n\ge15m/2+6$. Also $T(r)\in\mathbb Z[d]$
since $V_m$ is even. The integer trace of $T(r)S^{-2}$ adds
$T(-r)S^2$ of absolute value below $2u^7 S^2<0.001$.
Thus $P_0$ is within $0.004$ of an integer.

On the other hand, for $t=u^{-2}\le1/289$ we have
$$
 \left|\sqrt{1-t}-(1-t/2-t^2/8)\right|\le t^3/8
$$
by Taylor's theorem. Consequently for
$I=u^7-11u^5+4u^4+30u^3+10u^2-28u-38$,
$$
 \left|P_0-I+\frac12-\frac8u-\frac{121}{4u^2}\right|<\frac1{u^2}.
$$
For $m=2$, $u=17$ and $0.07<P_0-I<0.08$. For $m\ge3$,
$u\ge99$ and $-0.5<P_0-I<-0.4$. Both cases contradict
the trace estimate, proving the second bound.
