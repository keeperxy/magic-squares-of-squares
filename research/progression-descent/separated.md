# An explicit exponent bound for simultaneous side matches

**2026-12-29. Proposed AI-generated proof, unrefereed.**

**Theorem.** In [pattern 1](simultaneous.md), order the two
exponents so that $m\ge n\ge2$. Then
$$
                           m<53n.
$$
Only the two matches, the corner sum and the center square are
needed. The proof uses a polynomial approximation at infinity.
It gives no absolute bound on $n$.

## 1. Two branches of a quadratic

Put $q=3+2\sqrt2$, $q^i=U_i+V_i\sqrt2$ and $t=q^m$. Write
$X=\delta x/y$, $A=\epsilon a/y$, $E=e/y>0$, so that
$$
 X^2+A^2=2,\qquad
 X^2+(U_n X+2V_n)^2=A^2+(U_m A+2V_m)^2=2E^2.
$$
We use $X\ne0$ and rational $X,A,E$. In $\mathbb Q(\sqrt2)$ put
$$
 z=\frac{\sqrt2-A}{X},\quad v=\sqrt2 V_n,\quad
 k=U_n/v,\quad h=1/v^2=k^2-1,\quad \ell=1-h .
$$
Thus $16<v<q^n/2$, $0<h\le1/288$ and $1<k<1.01$.
The formulas $X=2\sqrt2 z/(1+z^2)$ and
$A=\sqrt2(1-z^2)/(1+z^2)$ give
$$
 J=\frac{E(1+z^2)}v,\qquad S=h t^2,\qquad
 J^2=(z^2+2kz+1)^2+4hz^2,
$$
$$
 S+\frac{h^2z^4}{S}=H(z)=J^2-h(z^4-4z^2+1)
       =\ell(z^4+1)+4k(z^3+z)+(6+12h)z^2.                \tag{1}
$$
Indeed $(1+z^2)(U_m A+2V_m)/\sqrt2=t-z^2/t$.
Conjugation $\sigma$ sends $(k,z,J,S)$ to
$(-k,-1/z,-J/z^2,h^2/S)$.

Suppose $m\ge53n$. Since $|t-z^2/t|\le vJ\le 4v(1+z^2)$,
$t\le5v(1+z^2)$, giving
$$
             |z|>\sqrt{t/(6v)}>10^7 v^{26}.              \tag{2}
$$
Here $t\ge q^{53n}>(2v)^{53}$. Put $w=1/z$. At infinity use
the series
$$
 W=z^2 j(w),\quad j(0)=1,\quad
 j(w)^2=(1+2kw+w^2)^2+4hw^2,\qquad
 f=\frac{1}{H(w)-h^2w^4 f},\quad f(0)=1/\ell.
$$
Then $J=W$ and $S=H(z)-h^2 f$ at our real point. Indeed $J>0$,
and the other root $h^2 f$ is at most $2h^2$, less than $ht^2$.

For clarity, these series converge absolutely with coefficient
norms $\|j\|,\|f\|\le2$, where
$\|\sum a_i w^i\|=\sum |a_i|16^{-i}$, also used for Laurent series.
In fact $\|j^2-1\|,\|H(w)-1\|<1/3$ by the formulas. The binomial
series gives the bound on $j$. For $f$, iterate the displayed
reciprocal starting at zero. Each iterate has norm at most two
by the geometric series, and each coefficient stabilizes because
of the factor $w^4$. This proves the claimed bounds.

## 2. A polynomial approximation

Write $[\,]_+$ for the polynomial part in $z$ (including the
constant), and $[\,]_i$ for the coefficient of $w^i=z^{-i}$.
Use $P(z)=\sum_{a=0}^4 P_a z^a$ with the following rows giving
$P_a/k^{a\bmod 2}$ in **ascending** powers of $h$.

~~~
99  -484 -3895 -6756 23989 101194 126593 55214 3054
306 -1198 -7958 -6238 50614 108102 53998 -1018
339 -1363 -7300 -2003 39431 55799 13962 -4657
156 -948 -1792 2796 10392 232 -2644
24  -209 -174 828 1058 -955 -572
~~~

Define
$$
 Q=-[PW]_+,\qquad L=\ell^4[fQ]_+,\qquad M=\ell^4[fP]_+ .
$$
The four linear conditions used to choose $P$ are
$$
       [PW]_1=[PW]_2=[PW]_3=[fP]_1=0.                     \tag{3}
$$
The first three make the following expression bounded on the
chosen real branch. The fourth controls its denominators on
the branch with bounded $S$.
$$
       G=\ell^4 S(Q+PJ)-h^2(L+MJ).                         \tag{4}
$$
Here and below the polynomials in (4) are evaluated at $z$.
All their coefficients are in $\mathbb Z[k]$. The degrees in
$k$ of the coefficients of $z^a$ in $P,Q,L,M$ are at most
$16-a,18-a,24-a,22-a$, respectively, with parity $a$.
The degrees in $z$ are $4,6,6,4$.

## 3. Integrality

We claim $v^{32}G\in\mathbb Z[\sqrt2]$. It suffices to check
each prime of this Euclidean ring. Write $Y=vJ$ and
$d=v^2-1=\ell v^2$. If $z$ is integral at the prime, so is
$Y$ by its monic square equation
$$
             Y^2=(v(z^2+1)+2U_n z)^2+4z^2.
$$
The degree bounds in §2 now suffice in (4), since
$k=U_n/v$, $\ell^4 S=d^4 t^2/v^{10}$ and $h^2=1/v^4$.

Otherwise $w$ has positive order and $w^2Y$ is integral by
the same square equation. By (1),
$$
 (t^2)^{-1}=v^2H(w)-w^4t^2.
$$
As $t$ is a unit and $v^2H(w)$ has integral coefficients and
constant term $d$, the latter is a unit at this prime. Thus
$t^2$ agrees to arbitrary order in $w$ with the series $h f$,
which has locally integral coefficients. Indeed both satisfy
$T=1/(v^2H(w)-w^4T)$, and each iteration starting at zero
improves agreement by at least four powers of $w$.

Put $Q_*=v^{22}Q$ and $P_*=v^{21}P$, both integral polynomials.
Then exactly
$$
 v^{32}G=d^4\big\{t^2Q_*-[hf Q_*]_+
                     +Y(t^2P_*-[hf P_*]_+)\big\}.
$$
The first difference is locally integral. The second is divisible
by $w^2$ locally by (3), which absorbs the possible pole of $Y$.
This proves the claim without any restriction on the prime,
including primes over two.

## 4. The trace and its first nonconstant term

Let $R_i=[PW]_i$, $B_i=[fQ]_i$, $D_i=[fP]_i$. On the real
branch we have the exact identity
$$
 G/\ell^4=(H(z)-2h^2 f)(Q+PW)
            +h^2\big(fQ-[fQ]_++W(fP-[fP]_+)\big).
$$
By parity of the coefficients, conjugation gives
$$
 \sigma G=\ell^4 (h^2/S)\big(Q(w)-P(w)j(w)\big)
                   -h^2\big(L(w)-M(w)j(w)\big).
$$
Here $h^2/S=h^2 w^4 f$. Consequently $G+\sigma G$ has no
negative powers of $w$ by (3). Its constant and linear
coefficients are
$$
 \begin{aligned}
 c_0&=\ell^4\big(\ell R_4+h^2(D_2-B_0+D_0)\big),\\
 c_1&=\ell^4\big(\ell R_5+4kR_4+
       h^2(B_1+D_3+2kD_2-B_{-1}+D_{-1}+2kD_0)\big).
 \end{aligned}                                             \tag{5}
$$
In ascending powers of $h$, the two rows below give
$c_0/h^2$ and $c_1/(kh^3)$ respectively.

~~~
-30 1796 23348 20502 -125014 -136748 307964 244620 -358798 51602 196038 -161686 82638 -6966 -8194
-1632 -12192 6496 119036 20800 -549336 402220 492656 -945628 453408 432212 -562972 85532 59400
~~~

In particular $v^{32}c_0$ is an integer and
$1500h^3<|c_1|<1800h^3$. For the latter bound, after the
first two terms in the second row the tail is bounded by
$10^6h^2/(1-h)<13$.

Here are finite verification details for the coefficient
calculations in §§2 and 4. Work with $h=k^2-1$ and $\ell=1-h$.
Use $j_0=1$, $F_0=1$, and $H_a$ the coefficient of $w^a$ in
$H(w)$. For $1\le i\le11$ compute
$$
 2j_i=[j^2]_i-\sum_{a=1}^{i-1} j_a j_{i-a},
$$
where the coefficients of $j^2$ from index zero are
$(1,4k,6+8h,4k,1)$, followed by zeros. For $1\le i\le7$
compute $F_i=\ell^{i+1}[f]_i$ by
$$
 F_i=-\sum_{a=1}^{\min(4,i)} H_a\ell^{a-1} F_{i-a}
        +h^2\ell^2\sum_{a=0}^{i-4}F_a F_{i-4-a}.
$$
With negative subscripts on $j,F$ read as zero, the following
sums suffice, writing $Q_a$ for the coefficient of $z^a$.
$$
 \begin{aligned}
 R_i&=\sum_{a=0}^4 P_a j_{a+2+i} &&(-6\le i\le5),\\
 Q_a&=-R_{-a} &&(0\le a\le6),\\
 \ell^8 B_i&=\sum_{a=0}^6 Q_a F_{a+i}\ell^{7-a-i}
                                        &&(-6\le i\le1),\\
 \ell^8 D_i&=\sum_{a=0}^4 P_a F_{a+i}\ell^{7-a-i}
                                        &&(-4\le i\le3).
 \end{aligned}
$$
These give (3). For $i\le0$, divide the last two sums by
$\ell^4$ to obtain $L_{-i},M_{-i}$ with zero remainder and
the degree bounds in §2. For the two rows in (5), combine
the sums before dividing by $\ell^4$ and replace $k^2$ by
$1+h$ after removing the factor $k$ in the second row.

## 5. The gap

The rows defining $P$ give $|P_a|<500$, so the norm in §1
satisfies
$$
 \|P\|\le600\cdot16^4,\quad \|Q\|\le1200\cdot16^6,\quad
 \|L\|\le2400\cdot16^6,\quad \|M\|\le1200\cdot16^4.
$$
Indeed taking polynomial parts only decreases the norm, and
$\|W\|\le2\cdot16^2$. The same bounds hold for the polynomials
evaluated at $w$ instead of $z$. Also $\|S\|\le2\cdot16^4$
by (1) and the real branch expansion. Thus (4) and the formula
for $\sigma G$ give $\|G+\sigma G\|<10^4\cdot16^{10}$. Hence
$$
 |G+\sigma G-c_0-c_1 w|
    \le 10^4\cdot16^{12}|w|^2< h^3|w|
$$
by (2), since $10^4\cdot16^{12}<10^7 v^{20}$.
It follows that
$$
       0<|v^{32}(G+\sigma G-c_0)|
          <1801v^{26}/|z|<1 .
$$
But $v^{32}$ is rational and the expression inside the absolute
value is an integer by §3 and (5). This contradiction excludes
all $m\ge53n$, including equality.
