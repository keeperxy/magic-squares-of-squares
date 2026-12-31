# A common expansion at a partial side and a partial diagonal

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use the [side and diagonal notation](README.md#1-the-three-patterns).
In addition to the three progressions through $x$, this proof
uses the midpoint $s_1$ between $z_1$ and $z_3$.
It gives a bound for $AB$ **independent of the size of the
exponents** in a range of comparable shares.

Suppose lines 1 and 3 agree. Choose the rows of orders as
$$
                 (k-g,k,k),\qquad(\ell,-\ell,\ell-h).
$$
Put
$$
 M=AB,\qquad \rho=\min(2n-1,2m-1),\qquad \Delta=2|n-m|.
$$
No integrality of $n,m$ is required.

**Theorem.** Let $\rho\ge128$. For any real $L>0$ such that
$$
       7L+3\Delta+4\lceil\log_2(4\rho)\rceil+62\le\rho,          \tag{1}
$$
one has $M^L<2^{22\rho}$. In particular the following bounds
are absolute.

| Hypotheses | Choice of $L$ | Conclusion |
|---|---:|---:|
| $\rho\ge1024$, $\Delta=0$ | $\rho/8$ | $M<2^{176}$ |
| $\rho\ge1024$, $\Delta\le\rho/5$ | $\rho/25$ | $M<2^{550}$ |
| $\rho\ge4096$, $\Delta\le\rho/4$ | $\rho/32$ | $M<2^{704}$ |

For each fixed $c<1/3$, condition $\Delta\le c\rho$ allows
$L=(1-3c)\rho/14$ for all sufficiently large $\rho$. When
$n=m$ is integral, the [sign theorem](README.md) forces the
order pattern above, so the first row then needs no sign
hypothesis. These upper bounds leave smaller $M$ open.

## 1. Cancelling the difference between the two branches

Write $w=w_2$ and put
$$
 \begin{aligned}
 X&=w_1/w_3,\qquad V=1/(Xw^2),\qquad
 a=w_3/w,\qquad b=1/(w_1w),\\
 T&=\frac{2\sqrt2\,s_1}{xw},\qquad 2s_1^2=z_1^2+z_3^2,\\
 C&=1+X^2,\qquad D=1-X^2,\qquad J=1-6XV+X^2V^2,\qquad U=a^2+b^2.
 \end{aligned}
$$
At the two zeros of $X$, the orders of $X,V$ are
$(g,2k-g)$ and $(h,2\ell-h)$. Write $e$ for the order of
$X$ and $\omega$ for the ratio of the order of $V$ to $e$,
so $\rho\le\omega\le\rho+\Delta$. The following identities hold:
$$
 ab=V,\qquad a^2-b^2=J/D=:E,\qquad U^2=E^2+4V^2,
 \qquad T^2=C U-4XV .                                           \tag{2}
$$
For the second use the corner identity in the form
$(1-X^2)(w_3^2-w_1^{-2})=w^2+w^{-2}-6$.
For the last, $T^2=(Xa-b)^2+(a-Xb)^2$ by the new midpoint.

At the chosen place over $p$, $a$ is a unit and $b$ has
positive order. Over $q$ it is the other way around. Thus
$U$ has opposite reductions $\sigma=1,-1$ in the two places.
Choose $\delta\in\{1,-1\}$ so that
$$
                 Y_+=T(a+\delta b)
$$
has the **same** reduction $\epsilon\in\{1,-1\}$ at both.
Indeed its square reduces to one, and changing $\delta$
changes the reduction only over $q$. Put $Y_-=T(a-\delta b)$,
whose reduction is $\sigma\epsilon$. For
$h_-=1-\delta X$ and $h_+=1+\delta X$ we have
$$
            Y_\pm^2=C E^2+4h_\mp^2 V^2\ \pm\ 2\delta h_\mp^2 VU .
$$
All the local series below are in
$\mathbf Z[1/2][[X,V]]$ with the indicated signs.
They converge since both orders are positive and the primes
are odd. Set $r=V/E$. As $U=\sigma E\sqrt{1+4r^2}$,
$$
 \begin{aligned}
 \frac{Y_+}{\epsilon\sqrt C E}
   &=1+\sigma\delta\frac{h_-^2}{C}r+
      \left(\frac{2h_-^2}C-\frac{h_-^4}{2C^2}\right)r^2+O(r^3),\\
 \frac{Y_-}{\sigma\epsilon\sqrt C E}
   &=1-\sigma\delta\frac{h_+^2}{C}r+O(r^2).
 \end{aligned}
$$

The first branch-dependent correction cancels in
$$
                     H=C J Y_+-\delta V D h_-^2 Y_- .
$$
Indeed the two places now have the same expansion
$$
  D H=\frac{\epsilon}{\sqrt C}
     \left(B_0(X)+B_1(X)V+B_2(X)V^2\right)+O(V^3),                \tag{3}
$$
where
$$
 B_0=C^2,\qquad B_1=-12XC^2,\qquad
 B_2=38X^2 C^2+\frac12 D^2 h_-^2(h_-^2+4h_+^2).
$$
Here $O(V^3)$ denotes a multiple of $V^3$ in the series ring.
The contribution independent of $J^2$ at the second order
uses $2C=h_-^2+h_+^2$.

Conjugation in $\mathbf Q(\sqrt2)$ inverts $X,V,a,b$ and
sends $T$ to $T/(XV)$. Hence $\bar Y_\pm=\pm\delta Y_\pm/(XV^2)$
and
$$
                      \bar H=\delta H/(X^5 V^4).                 \tag{4}
$$
The margin between order $3\omega$ in (3) and half the
exponent $4\omega$ in (4) will pay for the polynomial degree.

## 2. Positions of the zero coefficients

Set
$$
 \begin{aligned}
 h&=2\lceil\log_2(4\rho)\rceil+2,\qquad
 r_i=\lceil L+(2-i)\Delta/2\rceil+8 \quad(0\le i\le2),\\
 d&=h+r_0+r_1+r_2,\qquad N=4d+7 .
 \end{aligned}
$$
These letters $h,d$ are local to this construction and no
longer denote a prime exponent or a corner. Condition (1)
gives
$$
                     2d+7/2+L\le\rho .                           \tag{5}
$$
Make two choices, indexed by $\eta=0,1$. For each set
$$
  a_i=d+\left\lfloor (2-i)\rho/2-L/2\right\rfloor-2
            +\eta[i=0],\qquad k_i=a_i-1 .
$$
Let $\mathcal B$ consist of the three integer intervals
$[a_i,a_i+r_i-1]$ and the extra interval $[k_0-h,k_0-1]$.
The latter leaves the single index $k_0$ just before the
highest block. All four are disjoint and positive by (5):
successive $a_i$ are separated by at least $\lfloor\rho/2\rfloor$.
All indices are below $2\rho$ by (1) and (5).
In particular $|\mathcal B|=d$.

Use the [Newton construction](newton.md) with this set.
It gives reciprocal $P$ of degree $2d$ with
$$
          \frac{P(s)}{\sqrt{1+s}}=\sum_{k\ge0} b_k s^k,
                    \qquad b_k=0\quad(k\in\mathcal B).
$$
Define $Q_i(s)=\sum_{k=0}^{k_i} b_k s^k$. The block positions
give, for $\rho\le\omega\le\rho+\Delta$,
$$
 \begin{aligned}
      2(a_i+r_i) &\ge N/2+(2-i)\omega+L,\\
      2k_i+\deg B_i &\le N/2+(2-i)\omega-L .                     \tag{6}
 \end{aligned}
$$
Indeed $\deg B_i=4,5,8$, respectively. In the first inequality
the floor costs less than two after doubling, while the added
eight in $r_i$ contributes sixteen.

## 3. The auxiliary elements

Let $D_0=2^{2k_0}\mathcal D_d$ with $\mathcal D_d$ as in
[the denominator lemma](newton.md). Put
$$
 \begin{aligned}
 Z&=D P(X^2)H,\qquad
 Q=\sum_{i=0}^2 B_i(X)Q_i(X^2)V^i,\qquad \tau=-\delta,\\
 F&=2D_0\big(Z-\epsilon(Q+\tau X^N V^4\bar Q)\big).
 \end{aligned}                                                   \tag{7}
$$
All quantities in (7) except the cleared polynomial coefficients
are integral away from $p,q$ by their definitions, so $F$ is
integral there. By (4) and reciprocity,
$$
                    \bar F=\tau F/(X^N V^4).
$$
At a zero of $X$ divide orders by $e$. The expansion (3) and
the first inequality of (6) give order at least
$N/2+2\omega+L$ for $2D_0(Z-\epsilon Q)$, since
$3\omega\ge N/2+2\omega+L$ by (5). In particular the
coefficients of the entire tail used here are integral at
both primes. Indeed $D_0P$ has integral coefficients and
the square-root series has only dyadic denominators.
The second inequality of (6) gives this same lower bound
for $2D_0X^NV^4\bar Q$.
It follows that the norm of $F$ has orders at least
$2L v_p(A),2L v_q(B)$ at $p,q$, respectively. If $F\ne0$, then
$$
                  M^L\le\sqrt{|\operatorname{Nm} F|}
                       =\frac{|F|}{X^{N/2}V^2}.                 \tag{8}
$$

## 4. The two choices cannot both vanish

Normalize the 2-adic valuation by $v_2(2)=1$.
For $k\notin\mathcal B$ the [coefficient formula](newton.md)
gives
$$
 v_2(b_k)=d-k-v_2(k!)+\sum_{a\in\mathcal B}v_2(a-k).             \tag{9}
$$
A block of length $l$ contributes at least $v_2(l!)$
to the sum. At $k=k_0$ both adjoining blocks attain their
minima. Each of the other two exceeds its minimum by at most
$\lceil\log_2(4\rho)\rceil$, since each power of two contributes
at most one extra multiple and every distance is below $2\rho$.
The total excess is at most $h-2$. Thus
$$
 \begin{aligned}
 v_2(b_k/b_{k_0})&\ge k_0-k-h+2\quad (k<k_0),\\
 v_2(1/b_{k_0})&\ge k_0-d-h+2.
 \end{aligned}
$$
The second bound uses $\sum v_2(l!)\le v_2(d!)\le v_2(k_0!)$.
In particular the polynomial $q_\eta=Q_0/b_{k_0}$ has
2-integral coefficients and reduces to $s^{k_0}$ modulo 2,
by the extra block. The coefficients of $Q_1/b_{k_0}$ and
$Q_2/b_{k_0}$ and the number $1/b_{k_0}$ all have order at
least 11. Indeed $k_0-k_1\ge\lfloor\rho/2\rfloor$,
$k_0-d\ge\rho-L/2-4$, and $h\le2\log_2\rho+8$.

The coefficients of $P$ are 2-integral. Also $X,V,w$ are
2-adic units, and $v_2(C)=1$. To see the last fact, write
$X=u_0+u_1\sqrt2$ with odd denominators. Norm one implies
$u_0$ odd and $u_1$ even by reduction modulo eight, so
$X^2\equiv1\bmod4$. If $F=0$, divide (7) by $2D_0 b_{k_0}C^2$.
All terms other than those from $Q_0$ vanish modulo $2^8$,
even allowing the denominator 2 of $B_2$. Thus with $s=X^2$,
$$
            q_\eta(s)+\tau X^{N-4}V^4 q_\eta(1/s)
                         \equiv0\bmod 2^8 .                      \tag{10}
$$

If both choices vanished, the determinant of the two rows
$[q_\eta(s),q_\eta(1/s)]$ would vanish modulo $2^8$.
This Laurent polynomial is divisible by $s-s^{-1}$ and
the quotient is a unit at $s$. Indeed the two leading indices
$k_0$ differ by one, so modulo two the determinant is
$s^{-1}-s$ and the quotient is one. Therefore
$X^4\equiv1\bmod 2^8$. Since $v_2(X^2+1)=1$, this implies
$X^2\equiv1\bmod 2^7$, hence $X\equiv\pm1\bmod 2^6$ by
factoring $X^2-1$. The two values of $q_\eta$ in (10) are
units and agree modulo $2^8$. As $V=1/(Xw^2)$, we get
$w^8\equiv\pm1\bmod 2^6$.

This is impossible. Write $w=u+v\sqrt2$ with $u,v$ odd
rational numbers of odd denominator. Norm $-1$ gives
$w^2=1+2u^2+2uv\sqrt2$. Consequently
$v_2(w^2-1)=1$, $v_2(w^2+1)=3/2$ and
$v_2(w^4+1)=1$. Thus $v_2(w^8-1)=7/2$ and
$v_2(w^8+1)=1$. This proves the required nonvanishing.

## 5. The real bound

Use $\|\cdot\|_1$ for the sum of absolute coefficients.
The [Newton estimates](newton.md), with all indices below
$2\rho$, give
$$
        D_0\le2^{17d+2k_0},\qquad
        \|P\|_1\le(4d+1)2^{5d}e^\rho,\qquad
        \|Q_i\|_1\le(k_0+1)\|P\|_1 .
$$
Here $e^\rho$ is the real exponential.
Both $X$ and $X^{-1}$ are below 8, both $V$ and $V^{-1}$
below 80 and $XV=w^{-2}<10$. We have $|T|<13$ and
$|Y_\pm|<256$ by the corner bounds, whence $|H|<2^{27}$
by its definition. Therefore
$$
 \frac{|Z|}{X^{N/2}V^2}\le 2^{3\rho+41}\|P\|_1 .
$$
Indeed the powers of $X$ in $DP(X^2)$ differ from $N/2$ by
at most $2d+7/2\le\rho$. For the other terms,
$\sum_i\|B_i\|_1<512$. The powers of $X$ in each
$B_i(X)Q_i(X^2)$ differ from $N/2$ by at most $2\rho+5$
since $k_0\le d+\rho$. Thus
$$
  \frac{|Q|+|X^N V^4\bar Q|}{X^{N/2}V^2}
             \le2^{6\rho+38}(k_0+1)\|P\|_1 .
$$
Taking the nonzero choice in (8) gives
$$
  M^L\le 2^{6\rho+41}D_0(k_0+1)\|P\|_1
      < 2^{24d+10\rho}<2^{22\rho}.
$$
For the middle inequality use $e^\rho<2^{3\rho/2}$ and
$41+\log_2((k_0+1)(4d+1))<\rho/2$ for $\rho\ge128$.
This completes the proof.
