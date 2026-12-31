# A gap from the full exponents on a shared diagonal

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [diagonal notation and orientations](README.md#2-the-two-orientations-and-a-height-comparison),
now **without** assuming $A\ge B$ or a bound on either exponent
ratio. Both powers are partial. This argument uses both additional
midpoints $2r_s^2=z_s^2+z_t^2$ for $s=i,j$.

Put $F=P/A=p^{k-g}$ and $J=Q/B=q^{\ell-h}$. We prove
$$
 AB<2FJ,\qquad \min(J^2,B^4)<2^{14}F^6,\qquad
                     A<2^{16} F^6 B^6                           \tag{1}
$$
and deduce
$$
           \boxed{A<2^{37}F^{15},\qquad B<2^{37}J^{15}.}        \tag{2}
$$
The transpose of (1) holds as well. For example, since $F,J\ge17$,
(2) implies $26g<25k$ and $26h<25\ell$.

The first two estimates in (1) adapt the
[sign choice and integer of the full-power argument](../full-double-support/README.md#3-a-diagonal-and-two-choices-of-sign).
With a partial power its integer becomes a rational number of
denominator $F^6$. For the third estimate we compare this number
at the **other** prime with a linear expression in the trace of
$w_t^2$. Squaring removes that trace and leaves a positive rational
number with a controlled denominator.

## 1. A rational number with denominator $F^6$

Use the signs of $Z_i,Z_j$ from the reduction. Write
$$
 \begin{gathered}
 S=w_iw_j=1/u,\qquad H_t=w_t^2,\qquad
 K_1=S/H_t=v/X^2,\qquad Y_0=H_t+H_t^{-1},\\
 U_0=2y_i y_j,\quad I_0=Z_i Z_j,\quad W_0=\pm2r_i r_j,
 \qquad C_+=U_0+I_0,\quad C_-=U_0-I_0 .
 \end{gathered}
$$
The midpoint equations and $z_i^2+z_j^2=x^2+z_t^2$ give
$$
 \begin{aligned}
 C_+&=x^2(S+S^{-1})/2, & C_-&=x^2(v+v^{-1})/2,\\
 C_+C_-&=x^2(2x^2+z_t^2),&
 W_0^2-U_0^2&=2(z_t^4-x^4),\\
 Y_0&=2+4z_t^2/x^2,& Y_0+6&=4C_+C_-/x^4 .
 \end{aligned}                                                   \tag{3}
$$
The [orders in the reduction](README.md#2-the-two-orientations-and-a-height-comparison)
give
$$
 \begin{array}{c|rr|rrr}
 & C_+&C_-&S&H_t&K_1\\ \hline
 \mathfrak p &2k+2g&0&0&-2(k-g)&2(k-g)\\
 \overline{\mathfrak q}&0&2\ell+2h&2\ell&2(\ell-h)&2h .
 \end{array}                                                     \tag{4}
$$
Here the second row uses the place **conjugate** to the one
where $w_t$ has a pole. In the first row $S+S^{-1}$ has order
$2g$, and in the second $v+v^{-1}$ has order $2h$.

Since the primes are partial, $W_0^2-U_0^2$ has orders exactly
$4g,4h$. The integer $U_0$ is a unit at both odd primes.
Choose the sign of $W_0$ so that
$$
 W_0\equiv U_0\pmod{A^4},\qquad
 W_0\equiv\epsilon U_0\pmod{B^4},\qquad \epsilon=\pm1 .
$$
Put
$$
 \delta=(1-\epsilon)/2,\qquad
 L_0=W_0-U_0+\delta C_+,\qquad r=L_0/C_+ .
$$
For $\epsilon=-1$, $L_0=W_0+I_0=(W_0+U_0)-C_-$. Thus (4)
gives $v_p(L_0)=4g$ and $v_q(L_0)=4h$ in both cases, since
$2k+2g>4g$ and $2\ell+2h>4h$. In particular $L_0\ne0$.
Bounding products by sums of squares gives
$U_0,|W_0|<2x^2$ and $|I_0|<x^2$. Also $x^2\le C_+<3x^2$.
Consequently $|r|<4$ and
$$
 (AB)^4\le |L_0|<4x^2,\qquad AB<2FJ .
$$

Define
$$
             G_1=K_1^2+34+K_1^{-2},\qquad \xi=G_1 r .          \tag{5}
$$
Since $K_1$ has norm one, $G_1$ is rational. It has orders
$-4(k-g),-4h$ at $p,q$ and is integral elsewhere. By (4),
$\xi$ has orders $-6(k-g),0$. It is integral away from these
primes as well. Indeed $C_0=C_+/(P^2 A^2)$ is an integer prime to
$pq$. In $\mathbf Z[\sqrt2,1/(pq)]$ modulo $C_0$, (3) gives
$$
 S^2\equiv S^{-2}\equiv-1,\qquad
 H_t^2+H_t^{-2}\equiv(-6)^2-2=34 .
$$
Thus $G_1\equiv0\pmod{C_0}$, cancelling the remaining denominator
of $r$. This proves $F^6\xi\in\mathbf Z$.

At infinity $S+S^{-1}<6$ and $Y_0<6$, so
$K_1+K_1^{-1}<(S+S^{-1})Y_0<36$. Hence
$$
            36<G_1=(K_1+K_1^{-1})^2+32<1328,\qquad
                         |\xi|<5312 .                            \tag{6}
$$
The strict lower bound uses $K_1\ne1$ by (4).

## 2. The estimate at $q$

Work at $\overline{\mathfrak q}$ from (4). The identity
$W_0=L_0+(\epsilon C_++C_-)/2$ gives, by (3),
$$
 2r(r+\epsilon)+(2r+\epsilon-1)C_-/C_+
              =4(z_t^4-x^4)/C_+^2 .
$$
Also
$$
        \frac{2z_t^2}{C_+}=K_1\frac{(1-H_t)^2}{1+S^2}.
$$
Therefore $2r(r+\epsilon)-K_1^2$ has order at least
$4h+2(\ell-h)$. Indeed $C_-/C_+$ has that order,
$x^4/C_+^2$ has order $4\ell$, and the squared fraction multiplying
$K_1^2$ differs from one by an element of order at least $2(\ell-h)$.
Multiplying by $G_1$ yields
$$
 2\xi(r+\epsilon)\equiv 1+34K_1^2+K_1^4
                               \pmod{q^{2(\ell-h)}} .
$$
Since $r$ and $K_1^2$ have order $4h$,
$\min(J^2,B^4)$ divides the rational integer $F^6(2\epsilon\xi-1)$.
This integer is odd and hence nonzero. Its absolute value is
below $10625 F^6<2^{14} F^6$, as claimed.

## 3. Removing the trace at $p$

Write $f=k-g$ and work at $\mathfrak p$. The quantities $Y_0$ and
$Y_0+6$ both have order $-2f$. The error in replacing $Y_0^2$
by $36-G_1$ satisfies
$$
 E_1=Y_0^2+G_1-36
   =(1+S^{-2})H_t^2+(1+S^2)H_t^{-2},\qquad
                  \operatorname{ord} E_1\ge2g-4f .              \tag{7}
$$
In fact $1+S^{\pm2}$ both have order $2g$.

On the other hand, factoring $W_0^2-U_0^2$ and using (3) gives
$$
 \begin{aligned}
 2(r-\delta)
   &=\frac{4(z_t^4-x^4)}{x^2(2x^2+z_t^2)}
                              \frac{C_-}{W_0+U_0}\\
   &=\left(Y_0-10+\frac{48}{Y_0+6}\right)
                              \frac{C_-}{W_0+U_0}.
 \end{aligned}
$$
The last factor is one up to order at least $4g$, since $W_0+U_0$
is a unit and $W_0+U_0-C_-=W_0-U_0+C_+$. Thus
$$
 E_2=2(r-\delta)-\left(Y_0-10+\frac{48}{Y_0+6}\right),
                  \qquad \operatorname{ord} E_2\ge4g-2f .
$$
Put $C=2\xi+(9+\epsilon)G_1-288$. Substituting the two errors
gives a linear approximation in the trace,
$$
 C-(G_1-48)Y_0=G_1 E_2+\frac{48 E_1}{Y_0+6}.
$$
The right side has order at least
$\min(4g-6f,2g-2f)\ge2g-6f$. The sum $C+(G_1-48)Y_0$
has order at least $-6f$ by (4)–(5). Consequently the rational
number
$$
 \begin{aligned}
 Z_0&= C^2+(G_1-36)(G_1-48)^2\\
    &=\big(C-(G_1-48)Y_0\big)\big(C+(G_1-48)Y_0\big)
                              +(G_1-48)^2 E_1
 \end{aligned}                                                   \tag{8}
$$
has order at least $2g-12f$. It is positive by (6) and
$G_1\ne48$, the latter following from its negative order at $p$.
Moreover
$$
              Z_0<24192^2+1328^3<2^{32}.
$$
Here $|C|<2\cdot5312+10\cdot1328+288=24192$.
Since $F^6\xi$ and $F^4 B^4 G_1$ are integers, $F^{12} B^{12}Z_0$
is an integer, divisible by $A^2$ by (8). This proves
$A<2^{16}F^6 B^6$.

If $J^2<2^{14}F^6$ we already have $A<2FJ<2^8 F^4$.
Otherwise $B^4<2^{14}F^6$ by §2, whence $B^6<2^{21}F^9$.
Now $A<2^{37}F^{15}$. Interchanging the primes and inverting
$w_j$ gives the other assertion of (2), since this restores the
orientation (4) with the primes exchanged. The sign of $W_0$
can be chosen anew.
