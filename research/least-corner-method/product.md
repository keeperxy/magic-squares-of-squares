# Rigidity at a fixed product of the primitive lines

**2026-12-31. Proposed AI-generated proof, unrefereed.** There is no
height cutoff. The result concerns the least prime-power corner of
a primitive proper grid. It is a uniqueness theorem, not a proof of
nonexistence.

Use the notation of the [parallel progression argument](README.md).
The ordered corner roots are $a<b<c<d$, with $a=p^k$, and the unique
imprimitive line from $a$ has endpoint $t$ and gcd $G=p^g$, $0<g<k$.
Letters $i,j,t$ stand for positions among $b,c,d$. Put
$$
 \lambda=1+\sqrt2,\quad q=\lambda^2,\quad q^r=U_r+V_r\sqrt2,\quad
 w_z=(z+\sqrt2 y_z)/a,\qquad s_b=s_c=1,\quad s_d=-1 .
$$

Suppose the two primitive lines have opposite signs at $p$. Then
$w_i w_j=q^m$ for some positive integer $m$, since their product
is a positive unit of norm one. Label them so that $j$ has the same
sign as $t$. Denote by $P$ the place above $p$ where $w_j$ has order
$-k$. Thus $w_t$ has order $g-k$ there.

**Theorem.** For fixed $p,m$ there are **at most two** ordered grids
in the product case, over all exponents and choices of the lines.
If there are two, they have the same $g$, the smaller exponent is
exactly $2g$ and the larger one exceeds $2g$.

If in addition the positions $i,j,t$ and the place $P$ are fixed,
there is **at most one** grid. When $j,t$ are the two largest
corners the place can be omitted. Sections 1–4 prove the result for
fixed positions and place. Section 5 compares different choices
and only needs the estimates and order formulas from §§1–2.

The key parameters are
$$
 R=w_t/w_j,\qquad B=s_j+s_i q^{-2m},\qquad A=B+s_t R^2 .
$$
The elementary tests
$$
 \boxed{\quad 2g=\operatorname{ord}_P B,\qquad
             2k=\operatorname{ord}_P A \quad}                  \tag{1}
$$
recover both exponents in turn. The proof shows why the possible
unit shifts in $R$ cannot give two different answers for $k$.

## 1. Exact recovery and real bounds

Use a bar for conjugation in $\mathbb Q(\sqrt2)$. Each $w_z$ has
norm $-1$, and $w_z^2+w_z^{-2}=2+4z^2/a^2$. The corner equation gives
$$
           A w_j^2+\bar A w_j^{-2}=6.                          \tag{2}
$$
Indeed $w_i=q^m/w_j$ and $w_t=R w_j$.
The two orders of $R$ at $P,\bar P$ are $g,-g$ and it is a unit
elsewhere. Thus $\bar A$ has order $-2g$ at $P$, while the second
term in (2) has positive order $2(k-g)$. Since $p\ge7$, (1) follows.
In particular $2g=v_p(V_m)$ for $t$ on a side, and $2g=v_p(U_m)$
for $t=d$, by factoring $q^{2m}\mp1$.

For fixed data and $R$, (2) determines $w_j$ uniquely. Indeed
$A\bar A$ is an integer divisible by $p^{2(k-g)}$. The two real
summands of (2) have product $A\bar A\le9$, so this product must
be negative. Hence the quadratic in $w_j^2$ has only one positive
root. Equation (1) then recovers $a$, and $2z=a(w_z-w_z^{-1})$
recovers every corner. All remaining roots are positive midpoints.

The bounds of [§2 of the companion note](README.md#2-keeping-the-constant-in-the-least-entry-bound)
give
$$
 b^2<3a^6/49,\qquad d^2<a b^2/(2\sqrt Q),\qquad
 Q=\begin{cases}1&t=b,\\G&t=c,d.\end{cases}                 \tag{3}
$$
Since $\lambda<w_z<\lambda z/a$, we have
$$
   q^m<a^5,\qquad \max(R,R^{-1})<d/b<\sqrt a .                \tag{4}
$$
For the ratio use that $w_z/z$ decreases with $z$.
Also $w_t<\sqrt2\max(w_i,w_j)$ since $d/c<\sqrt2$. Thus every
$w_z<q^m$, giving $q^{-m}<R<q^m$. The positions fix which side
of 1 contains $R$.

If $j,t$ are the largest two, $1/\sqrt2<R<\sqrt2$. For the same
$P$ any two possible $R$ differ by a power of $q$, and for opposite
places their product is a power of $q$, by their finite orders and
norm one. The former forces equality, and the latter is impossible
since both lie on the same strict side of 1. This proves the last
claim of the theorem.

## 2. How far apart must two answers be?

Suppose there are two grids with the same data and write their
exponents as $k_1\le k_2$. They have the same $g$ by (1).
Their distinct ratios satisfy $R_2/R_1=q^l$ with $0<|l|<m$.
Subtracting the two values of $A$ in (1) gives
$$
                 v_p(V_{|l|})\ge2(k_1-g).                      \tag{5}
$$
Here $q^{2l}-1=2\sqrt2 q^l V_l$.

Let $h$ be the order of $q^2$ modulo $P$ and $\nu=v_p(V_h)$.
Then $h\mid p-1$ and
$$
 p\mid V_r\iff h\mid r,\qquad
 v_p(V_r)=\nu+v_p(r/h)\quad(h\mid r,\ r>0).
$$
This follows by expanding powers of $q^{2h}$ at $P$. An exponent
prime to $p$ preserves the order of the difference from 1, and
raising to $p$ increases it by one. Since $V_{2m}=2U_mV_m$,
$$
             h\mid 2m,\quad h\mid l,\quad
             2g=\nu+v_p(2m/h).                               \tag{6}
$$
Writing $\lambda^h=C+D\sqrt2$ gives
$V_h=2CD$, $C^2-2D^2=(-1)^h$. Therefore $p^\nu$ divides one of
$C,D$ and
$$
                  L:=q^h>3p^{2\nu}.                          \tag{7}
$$
Indeed $U_h=C^2+2D^2\ge2p^{2\nu}-1$ and $L=2U_h-L^{-1}$.

If $k_1>2g$, put $r=k_1-2g\ge1$. By (5) and (6),
$|l|\ge h p^{2(k_1-g)-\nu}$. Thus
$$
 \log_p(q^{|l|})>2\nu p^{2(k_1-g)-\nu}
 \ge4g p^{2r}>5k_1 ,
$$
since $u/p^u$ decreases for positive integers $u$ and $\nu\le2g$.
This contradicts $|l|<m$ and (4).

So $k_1\le2g$ and $q^m<p^{10g}$. We claim $\nu=2g$.
Otherwise $\nu p^{2g-\nu}\ge(2g-1)p\ge gp$. For a side,
$h\mid m$ and $m/h\ge p^{2g-\nu}$, which by (7) would give
$\log_p(q^m)>2gp$. For a diagonal we still have
$\log_p(q^m)>gp$, and $p\ge17$ because $p\mid U_m$ makes $-2$
a square as well as 2. Both are impossible.

Now $L>3G^4$ and $m/h<5/2$. As $h\mid l$ and $|l|<m$, the only
possibilities are
$$
 n:=2m/h=3\quad(t=d),\qquad n=4\quad(t=b\text{ or }c).
$$
Indeed $h\mid m$ exactly in the side case. Also $|l|=h$ since
$m\le2h$. If $t=b$, the two primitive $w$'s have ratio below
$\sqrt2$, whence $w_j<2^{1/4}q^{m/2}$ and $q^{-m/2}<R<1$.
This is too short an interval. By §1 we are left with $j=b$ and
$t=c$ or $d$. Thus $R>1$ and $R_1<\sqrt{a_1}\le G$ by (4), so
$R_2=L R_1$ and $k_2>8g$ by (4) and (7). The difference of the
two values of $A$ has order exactly $2g+\nu=4g$ at $P$. By (1)
this forces $k_1=2g$.

## 3. A second congruence from the smaller grid

In the rest of the proof write $R=R_1$ and $W=w_b$ in the first
grid. Then $W R^2$ has order zero at both places above $p$ and
everywhere else. It is a positive unit of norm $-1$, so
$W R^2=\lambda^u$ for an odd integer $u$. By (3),
$$
 1<R<G^{3/4},\qquad W<\lambda\sqrt3\,G^4/7<2^{-1/4}G^4 .
                                                                    \tag{8}
$$
The second grid gives $B+s_t L^2 R^2\equiv0\pmod{P^{2k_2}}$.
In the first grid $A W^2\equiv6\pmod{P^{2g}}$ by (2). Subtract
the second grid's coefficient from $A$ and use $W^2=q^u/R^4$ to get
$$
 6\equiv s_t(1-L^2)q^u/R^2
    \equiv (L^2-1)L^2 q^u/B \pmod{P^{2g}} .
$$
For the first replacement the error has order $2k_2-4g$. For the
second, replacing $R^2$ by $-B/(s_t L^2)$ has relative error of
order at least $2k_2-2g$.

Choose $\epsilon=\pm1$ so that $Z=\epsilon L\equiv1\pmod{P^{2g}}$,
possible since $v_P(L^2-1)=2g$. Then $B=1-Z^{-n}$, because
$B=1+s_iL^{-n}$ vanishes modulo $P$. Cancelling $Z-1$ gives
$(L^2-1)L^2/B\equiv2/n\pmod{P^{2g}}$. We obtain
$$
                  q^u\equiv3n\pmod{P^{2g}},\qquad
                  q^u=q^m R^4 W/w_i .                         \tag{9}
$$
The real equality follows from $Ww_i=q^m$.

## 4. Excluding the two remaining shifts

### Diagonal, $n=3$

Here $w_i=w_c$ and $w_t=w_d$, so $R/\sqrt2<w_i/W<R$.
By (8), $L^{3/2}=W w_i<G^8 R<G^{35/4}$.
Consequently
$$
         1/\sqrt L<q^{u-2h}<\sqrt2 G^{9/4}/\sqrt L,
               \qquad \lambda^{|u-2h|}<G^{35/24}.
$$
For the last inequality use $3G^4<L<G^{35/6}$.
By (9), $\lambda^{u-2h}\equiv\pm3\pmod{P^{2g}}$.
The norm of the difference from the indicated signed 3 is a
nonzero integer divisible by $G^2$. Yet its magnitude is below
$10+3G^{35/24}<G^2$ for $G\ge17$, using the odd exponent. This
is impossible.

### Side, $n=4$

Here $w_i=w_d$ and $w_t=w_c$, so $R<w_i/W<\sqrt2 R$.
Write $x=u-2h$. By (8) and (9),
$$
        3G^4<L=W\sqrt{w_i/W}<G^4\sqrt R<G^{35/8},\qquad
        R^3/\sqrt2<q^x<R^3,\qquad q^x\equiv12\pmod{P^{2g}}.    \tag{10}
$$
In particular $x$ is positive since $q^{-1}<1/\sqrt2$.

First suppose $G>1000$. Taking the norm of $q^x-12$ shows
$G^2\mid145-12(q^x+q^{-x})$, which is nonzero since $q^x$ is
an irrational unit. Hence $q^x>G^2/12$. From (10),
$$
 q^{2x-h}<G^{1/2},\qquad
 q^{h-2x}<2G^4/R^{11/2}<200G^{1/3}.
$$
But $q^{2x-h}\equiv144\epsilon\pmod{P^{2g}}$. The nonzero norm of
the difference has magnitude at most
$$
                 20737+144(G^{1/2}+200G^{1/3})<G^2 ,
$$
again impossible.

For $G\le1000$, (10) gives $h\le17$ and
$C,D<(G^{35/16}+1)/2<2G^2$ in (7). Thus $C$ or $D$ equals $G^2$.
For clarity the entire small arithmetic check is given here.
Starting with $(C,D)=(1,0)$ and replacing the pair by
$(C+2D,C+D)$, the values congruent to 1 modulo 8 and between
49 and $10^6$ inclusive for indices 1 through 17 are
$$
\begin{array}{c|rrrrrrrr}
 \text{value}&169&577&985&1393&19601&47321&195025&665857\\
 \lfloor\sqrt{\text{value}}\rfloor&13&24&31&37&140&217&441&816
\end{array}
$$
Only $169=13^2$ is a square and 2 is a nonresidue modulo 13.
This finishes the proof.

## 5. Comparing all choices of the lines and the place

Keep only $p,m$ fixed. The prime divides exactly one of $U_m,V_m$,
so $g$ and $\sigma=s_i s_j$ are fixed by (1), even if the choice of
the lines changes. Divide $A$ by $s_j$ to put it in the form
$$
     B_0+\rho R^2,\qquad B_0=1+\sigma q^{-2m},\qquad \rho=s_t/s_j .
$$
Knowing $\sigma,\rho$ determines $s_j$ since $s_b s_c s_d=-1$.
Thus equality of $\rho,R$ and $P$ determines the same grid by §1,
with the labels recovered by sorting.

Compare two distinct grids, $k_1\le k_2$, at the first grid's place.
If the second grid uses the other place, conjugate its normalized
coefficient and divide by $\sigma q^{2m}$, since
$\bar B_0=\sigma q^{2m}B_0$. The two coefficients then read
$$
 B_0+\rho_1 R_1^2,\qquad B_0+\rho_1\chi q^{2r}R_1^2 ,
$$
with orders $2k_1,2k_2$, respectively, and
$$
\begin{array}{c|ccc}
 &q^l&r&\chi\\ \hline
 P_2=P_1&R_2/R_1&l&\rho_2/\rho_1\\
 P_2\ne P_1&1/(R_2R_1)&l-m&\sigma\rho_2/\rho_1
\end{array}
$$
The entries in the $q^l$ column are positive units of norm one by
the orders of the ratios. In both rows $|l|<2m$ by (4) and the
bound $q^{-m}<R<q^m$ of §1.

We have $r\ne0$. Otherwise subtraction forces $\chi=1$, since
$k_1>g$. In the first row this would give identical grids. In
the second row it would give $R_1R_2=q^{-m}$, whereas every
$R>q^{-m/2}$. Indeed for $t=b$ this was proved in §2, and for
$t=c,d$ we have $R>1/\sqrt2$.

Subtracting gives
$$
        v_P(1-\chi q^{2r})\ge2(k_1-g),\qquad
        v_p(V_{2|r|})=v_P(1-\chi q^{2r}) .
$$
The equality follows by factoring $1-q^{4r}$, since the other
factor is a unit at $P$. Hence $h\mid 2|r|$ and $0<2|r|<6m$.
If $k_1>2g$, the calculation after (7) with $2|r|$ in place of
$|l|$ gives
$$
     \log_p(q^{2|r|})>4g p^{2(k_1-2g)}>30k_1 ,
$$
contradicting (4).

Thus $k_1\le2g$. As in §2, $\nu=2g$ and $m/h<5/2$.
Here $p\ne7$, since for 7 the first index is 3 and $V_3=70$
has order one. Consequently $p\ge17$ and $2|r|/h<15<p$.
The order formula now gives $v_p(V_{2|r|})=2g$ exactly. The
difference of the coefficients has order $4g$. If $k_1<k_2$,
the smaller order $2k_1$ equals $4g$, proving the claim for
unequal exponents.

Suppose $k_1=k_2=k\le2g$. Then $q^{|l|}<G^2$ by (4). But
$h\mid2l$ since $h\mid2r,2m$, and $q^{h/2}>G^2$ by (7).
Thus $l=0$. Only the second row could remain, with $R_1R_2=1$
and $\rho_2=-\rho_1$, since $q^{-2m}\equiv-\sigma\pmod P$.
This forces $\sigma=-1$. One grid has $j=d$, so its ratio is
below one. In the other grid we must have $j=b,t=c,i=d$ for
the ratio to exceed one. Call this latter grid the first grid,
and write $R=R_1>1$, $W=w_{b,1}$ and $C_f=w_{d,f}/w_{c,f}$ for
$f=1,2$. Thus $1<C_f<\sqrt2$. Put
$$
 V=Ww_{d,2}/q^m=w_{d,2}/w_{d,1}.
$$
This is a power $q^v$ because $W,w_{d,2}$ have opposite orders
over $p$.

First exclude $k<2g$. Put $Q_0=q^m$ and
$$
 D_1=1-Q_0^{-2}+R^2,\qquad D_2=1-Q_0^{-2}+Q_0^{-2}R^2.
$$
Use (2) at $P$ for the two grids. The first uses $j=b$ and
$R_1=R$. In the second, $j=d$, $w_{d,2}=VQ_0/W$ and $R_2=1/R$,
so its conjugate summand is $(-1+Q_0^2+R^2)(W/(VQ_0))^2$.
In each equation the other summand has order $2(k-g)>0$.
Consequently
$$
       D_1W^2\equiv6,\qquad D_2(W/V)^2\equiv6\pmod P .
$$
But $v_P((D_1-D_2)W^2)=4g-2k>0$ by (1) and $\sigma=-1$.
It follows that $V^2\equiv1\bmod P$, so $h\mid v$.
In each grid $w_{d,f}^2/Q_0$ is the ratio of the larger primitive
element to the smaller. Thus by (4) it lies strictly between 1
and $\sqrt a\le G$. Hence $1/G<V^2<G$, forcing $v=0$ by (7)
since $\nu=2g$. The grids now share $w_d$ and its primitive
partner $Q_0/w_d$. Whether that partner occurs at $b$ or $c$,
the corner equation fixes the other value. Sorting gives the
same grid, a contradiction.

We are left with $k=2g$. Now $WR^2$ is a unit of norm $-1$,
as in §3. Hence
$$
             W^2 R^4/q^m=R^3/C_1
$$
is a power of $q$. We use the exact relation on either grid
$$
 w_d^2-w_c^2=w_b^2-E,\qquad
 E=6-w_b^{-2}-w_c^{-2}+w_d^{-2},\qquad 0<E<6,                 \tag{11}
$$
which follows from the corner equation. In particular
$C_1^2-1=(1-E_1/W^2)/R^2$.

If $t=c$ in the second grid, $C_2=R<\sqrt2$, so the power
$R^3/C_1$ lies between $1/\sqrt2$ and $2\sqrt2$. Thus $C_1=R^3$.
We have $w_{b,2}=W/V$ and $w_{c,2}=V C_1 W$, so $V^2 C_1>1$.
This forces $V\ge1$. Equality repeats $w_b,w_d$ and gives the
same grid. Otherwise $V\ge q$, $W>q\lambda$, and (11) gives
$$
 R^6-1>(1-6/(q\lambda)^2)/2>0.4,\qquad
 R^2-1<1/(V^4C_1^2)<1/1000 ,
$$
which are incompatible.

If $t=b$ in the second grid, $w_{d,2}/w_{b,2}=R$ and
$V^2=C_2/(R C_1)$ by the two primitive products.
Since $C_2<R$, this gives $V\le q^{-1}$ and $R>q^2/\sqrt2>20$.
Also $w_{b,2}=V C_1 W$ gives $W>q\lambda/\sqrt2>9$.
The power of $q$ given by
$$
                 (R^3/C_1)V^6=C_2^3/C_1^4
$$
lies between $1/4$ and $2\sqrt2$, hence equals one. Thus
$C_2^2=(C_1^2)^{4/3}$ and $(C_2^2-1)/(C_1^2-1)>4/3$.
Yet (11) gives $C_2^2-1<C_2^2/R^2$, so this ratio is below
$$
           \frac{1}{(1-1/400)(1-6/81)}<4/3 .
$$
This excludes equal exponents. For any two distinct grids the
smaller exponent must therefore equal $2g$ and the larger must
exceed $2g$, proving the bound of two.

## 6. Scope

The theorem leaves $m$ unbounded. It does not rule out a single
grid at the recovered exponent, or address the case of a ratio
between the primitive positive elements. Its use of the
[square quotient lemma](../progression-descent/quotients.md) is
through the constant in (3).
