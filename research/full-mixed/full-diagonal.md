# Effective finiteness for a partial side and a full diagonal

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

**Theorem.** Under the [seven-root hypotheses](README.md) with
$(G_1,G_2,G_3)=(A,1,B)$, put $r=k/g$. Then $r\ge9/2$ and
$$
 \begin{array}{ll}
    9/2\le r<1024 &\Longrightarrow\quad \log_2 x<96r^2<2^{27},\\
    r\ge1024     &\Longrightarrow\quad A<2^{225}.
 \end{array}
$$
In all cases $\log\log x<10^7$ with natural logarithms.
This leaves open the existence of isolated solutions.

The key is to remove $q$ from a square root. Two elementary
truncations give $\log_2 A<48r$ for every $r$. For large $r$
we use two gaps in related Laurent series and differentiate
while keeping the same gaps. If all the approximations vanish,
a single Wronskian has a zero of high multiplicity at an element
of denominator $A^2$.
Only the last height estimate uses a theorem on integral points.

## 1. A square root supported over one prime

Keep $t,u,s,R$ from [§1](README.md#1-two-kinds-of-coordinate-divisibility)
and set $z=t^2$. At the chosen place above $p$, divide orders by
$2g$ and denote the result by $\nu$. Thus $\nu(z)=1$, $\nu(R)=r$.
The orders at the other place are opposite. By §3 of that note,
$$
      A^4<5B/2,\qquad B^2<p^{2k-g}.
$$
Hence $p^{9g-2k}<25/4<7\le p$, so $r\ge9/2$ and $x<p^{2k}$.

For an indeterminate $Z$ put $f(Z)=1-4Z$, $f^*(Z)=1-4/Z$ and
$$
 \mathcal D(Z,T)=f(Z)T^{-2}+12T^{-1}+30+12T+f^*(Z)T^2.
$$
The identity $2C(s)C(u)=C(R)+3$ gives
$$
 \begin{aligned}
 Y&=\pm(u+u^{-1})(s-s^{-1}),\\
 Y^2&=(R+R^{-1}+6)^2-4(u+u^{-1})^2=\mathcal D(z,R).
 \end{aligned}                                                   \tag{1}
$$
Here $u=R/t$. Thus $Y$ is integral away from $p$, as its square
is, and $\bar Y=-Y$ under conjugation in $K=\mathbf Q(\sqrt2)$.
Also $Y\ne0$ since $s$ has nonzero order. At either real embedding
$$
    |Y|<12,\qquad R,R^{-1}<6,\qquad z,z^{-1}<2^{11}
                                                                    \tag{2}
$$
by $C(R)<3$ and $C(t)<17$.
Choose the sign so that $RY$ reduces to one at the chosen place.
There, with the square root reducing to one,
$$
                Y=R^{-1}\sqrt{f(z)}+6/\sqrt{f(z)}+O(R).          \tag{3}
$$
Indeed $R^2Y^2=f(z)+12R+O(R^2)$, as $4r-1>2r$.
Here $O(R)$ denotes an element of order at least $r$.
The primitive minimal polynomial of $z$ is
$$
            A^2 Z^2-2(a^2+2b^2)Z+A^2,                            \tag{4}
$$
where $At=a+b\sqrt2$. Both $a,b$ are units at $p$ and
$a^2+2b^2=2a^2-A^2$. In particular $z$ is irrational and
$f(z)f^*(z)\ne0$.

## 2. Two elementary truncations

Write $\sqrt{1-4Z}=\sum_{i\ge0} a_i Z^i$. The coefficients
are integers, $a_0=1$, and for $i\ge1$
$$
           a_i=-\frac2i\binom{2i-2}{i-1},\qquad |a_i|\le4^i .
$$
Indeed the quotient of the binomial coefficient by $i$ is
the difference of the adjacent coefficients of indices $i-1$
and $i-2$ in the same row. In particular $a_i\le-10$ for
$i\ge4$ by the ratio of successive terms.
By (3), $Y-R^{-1}\sqrt{f(z)}-6$ has order at least one.
Set
$$
        H_j=Y-\sum_{i=0}^{j-1}a_i(R^{-1}z^i-Rz^{-i}).
$$
Then $\bar H_j=-H_j$. Choose $m$ a nearest integer to $r$,
put $\delta=|m-r|\le1/2$ and $U=z^m/R$. Consider
$$
         I=H_{\lceil r\rceil}-6,\qquad
         J_0=H_m-6-a_m U .
$$
Neither is zero. Their traces are $-12$ and
$-12-a_m(U+U^{-1})>0$, respectively, since $m\ge4$ and $U>0$.

For $I$ the first omitted term and the last reversed term give
orders at least $\lceil r\rceil-r$ and $r-\lceil r\rceil+1$.
For $J_0$ they give $m+1-r$ and $r-m+1$. Thus
$$
 \nu(I)\ge\delta,\qquad \nu(J_0)\ge1-\delta .
$$
By their traces $\nu(\bar I)\ge0$ and $\nu(\bar J_0)\ge-\delta$.
Both elements are integral away from $p$, so the larger of their
absolute norms is at least
$$
               A^{2\max(\delta,1-2\delta)}\ge A^{2/3}.
$$
At either real embedding, (2) bounds each absolute value by
$$
        18+6\sum_{0\le i\le r+1/2} 2^{13i}
                    <2^{13r+10}<2^{16r}.
$$
Here $|R^{-1}z^i-Rz^{-i}|$ is bounded by the larger term.
This proves $\log_2 A<48r$, hence $\log_2 x<96r^2$.
For $r<1024$ this suffices.

## 3. Two gaps

Assume $r\ge1024$ for the rest of the proof.

Write $L=(r-4)/8>0$, $d=\lfloor r-L\rfloor$. For Laurent polynomials
let $U^*(Z)=U(1/Z)$ and let $\|U\|_1$ be the sum of the absolute
values of the coefficients. We choose a nonzero integral
Laurent polynomial $P=P^*$ supported on $[-d,d]$. Write
$$
    P/\sqrt f=\sum b_i Z^i,\qquad P\sqrt f=\sum h_i Z^i .
$$
Impose
$$
       b_i=0\quad(|i|<L),\qquad h_i=0\quad(|i-r|<L).             \tag{5}
$$
Since $(1-4Z)^{-1/2}=\sum_{j\ge0}\binom{2j}j Z^j$, both
$1/\sqrt f$ and $\sqrt f$ have integer coefficients bounded
in absolute value by $4^j$ at index $j$, using §2 for $\sqrt f$.

There are $n=d+1>7r/8+1/2$ unknowns. Each block in (5) has
at most $2L+1=r/4$ equations. The sum of absolute coefficients
in a row is at most $(4/3)4^r$ in the first block and
$(4/3)4^{2r}$ in the second, by summing a geometric progression
and using $d+L\le r$. With $M=2^{\lceil4r\rceil}$ consider the
vectors in $\{0,\ldots,M\}^n$. There are at most
$$
     (4M\,4^r)^{r/4}(4M\,4^{2r})^{r/4}
           =M^{r/2}2^{3r^2/2+r}<M^n
$$
images under the rows of (5). Subtracting two vectors with
the same image gives the required nonzero $P$ with each
coefficient at most $M$ in absolute value.

Put
$$
              Q=\sum_{i\le r-L} h_i Z^i,\qquad
              S=\sum_{i\le-L} b_i Z^i .
$$
The exponents of $P,Q,S$ have absolute value at most $d$.
Summing the geometric bounds first within each coefficient
and then over the truncation gives
$$
 \|P\|_1\le(2d+1)M,\qquad
 \|Q\|_1\le 2M4^{2(r-L)},\qquad \|S\|_1\le 2M4^{r-2L}.
$$
Here the two geometric sums cost at most $(4/3)^2<2$.
The bounds are at most $2^{4.1r},2^{7.6r},2^{5.6r}$, respectively.
The gaps say that the series
$$
           P\sqrt f-Q,\qquad P/\sqrt f-S                         \tag{6}
$$
start in degrees at least $r+L,L$, respectively. In particular
$$
 E_0=YP(z)-R^{-1}Q(z)+R Q^*(z)-6S(z)+6S^*(z)
$$
has $\nu(E_0)\ge L$. Indeed (6) handles the first two terms
of (3), and $r-d\ge L$ handles the error. The two reversed
terms have order at least $L$ by the truncation indices.
Also $\bar E_0=-E_0$.

## 4. Differentiating without losing the gaps

We use indices through $J=\lfloor3r/40\rfloor$.
For a function $W$ use
$$
           \Delta_j W(Z)=[H^j]W(Z(1+H))=Z^j W^{(j)}(Z)/j! .
$$
Use the following five pairs $(U_i,\phi_i)$.
$$
 \begin{array}{c|ccccc}
  i&0&1&2&3&4\\ \hline
  U_i&P&Q&Q^*&S&S^*\\
  \phi_i&1&f^{-1/2}&(f^*)^{-1/2}&f^{1/2}&(f^*)^{1/2}
 \end{array}
$$
Set $W_i=U_i\phi_i$, $D=ff^*$ and define
$$
      M_{ij}=D^j\frac{\Delta_j W_i}{\phi_i},\qquad
      E_j=\sum_{i=0}^4 c_i M_{ij}(z),\qquad
      (c_0,c_1,c_2,c_3,c_4)=(Y,-R^{-1},R,-6,6).
                                                                    \tag{7}
$$
In particular this agrees with $E_0$ above. The quotient in (7)
eliminates the square root. The two ratios used to expand it are
$$
 \frac{f(Z(1+H))}{f(Z)}=1-\frac{4ZH}{f(Z)},\qquad
 \frac{f^*(Z(1+H))}{f^*(Z)}=1+\frac{4Z^{-1}H}{f^*(Z)(1+H)}.    \tag{8}
$$
Thus $M_{ij}$ is an integral Laurent polynomial. In a binomial
term of index $l\le j$, $D^j$ clears the denominator and
$4^l\binom{\pm1/2}{l}$ is integral.

We claim that at **both** places over $p$ the order of $E_j$
divided by $2g$ is at least $L-j$. First omit $D^j$ in (7).
For the first place, $\Delta_j$ preserves the initial orders
in (6) since it multiplies the coefficient of $Z^i$ by
$\binom ij\in\mathbf Z$, also for negative $i$. In detail the
differences needed in (3) are
$$
 \begin{aligned}
 \sqrt f\,\Delta_j P-\sqrt f\,\Delta_j(Q/\sqrt f)
      &=\sqrt f\,\Delta_j\big((P\sqrt f-Q)/\sqrt f\big),\\
 (\Delta_j P)/\sqrt f-\Delta_j(S\sqrt f)/\sqrt f
      &=\Delta_j\big(\sqrt f(P/\sqrt f-S)\big)/\sqrt f .
 \end{aligned}
$$
All series used here have integral coefficients.
The reversed terms retain their lower bounds from §3 because
$z^{-1}/f^*(z)$ is a unit. The error in (3) again costs at
most $d$ in order after multiplication by $\Delta_j P$.
Thus the sum before clearing has order at least $L$.

For the opposite place, form the generating series
$\mathcal E(H)=\sum_{j\ge0} E_j D(z)^{-j} H^j$.
Conjugation gives
$$
              \overline{\mathcal E}(H)
                  =-\mathcal E\big((1+H)^{-1}-1\big).
$$
Indeed $z,R$ invert, $Y$ changes sign, $P=P^*$, and each
pair of starred and unstarred terms interchanges by (8).
The substitution has integral coefficients and zero constant
term, so the same lower bound holds there. Finally $D(z)$
has order $-1$ in our scale at both places. This proves the claim.

For $0\le j\le J$, $M_{ij}$ has exponents of absolute value
at most $d+j\le r$ and
$$
 \|M_{ij}\|_1\le (j+1)2^{r+j}25^j\|U_i\|_1
               \le 2^{r+7j}\|U_i\|_1 .                         \tag{9}
$$
Indeed for a monomial $Z^m$ of $U_i$ the $l$th term of (8)
after taking the indicated half power and clearing denominators
adds exponents between $-j$ and $j$. The factor from
$(1+H)^{m-\delta l}$, $\delta=0$ or 1, is at most
$2^{|m|+j}$ in absolute value at degree $j-l$. The remaining
coefficient sum is at most $4^l5^{2j-l}\le25^j$.
This gives $\|M_{ij}\|_1\le2^{10r}$. By (2) both
real absolute values of $E_j$ are therefore below $2^{22r}$.
It is integral away from $p$. Consequently
$$
 E_j\ne0\quad\Longrightarrow\quad
       A^{2(L-j)}\le |\operatorname{Nm}_{K/\mathbf Q} E_j|^{1/2}
                <2^{22r}.                                      \tag{10}
$$
We have $L-J\ge r/20-1/2>0.049r$, giving
$\log_2 A<225$ whenever one $E_j$ is nonzero.

## 5. The Wronskian when every approximation vanishes

Suppose $E_j=0$ for all $0\le j\le J$.
Take a basis of the complex linear span of the five functions
$W_i$ from among them, including $W_0=P$. The latter is
independent of the other four, since those lie in the two
spaces $\sqrt f\,\mathbf C(Z)$ and
$\sqrt{f^*}\,\mathbf C(Z)$. The square classes of $f,f^*$
are independent by their simple zeros at $1/4,4$, respectively,
so their square roots and 1 are linearly independent over
$\mathbf C(Z)$.

Let $s_0\le5$ be the basis size and let $V$ be the determinant
of $M_{ij}$ on these rows and $0\le j<s_0$. This is a nonzero
integral Laurent polynomial. Up to nonzero row and column
factors it is the ordinary Wronskian. To see nonvanishing,
take a basis with distinct vanishing orders at an ordinary
point. Its leading Wronskian coefficient is a nonzero
Vandermonde product times the leading coefficients.

Choose local analytic branches near $z$. By (7) the function
$$
                      \sum_{i=0}^4 \frac{c_i}{\phi_i(z)} W_i(Z)
$$
vanishes there to order at least $J+1$. Its coefficient on
$P$ in our basis is $Y\ne0$. Replace the $P$ row in the
ordinary Wronskian by this function. Derivatives of orders
through $s_0-1$ in the new row still vanish to order at least
$J-s_0+2$. Since $zD(z)\ne0$, the row and column factors
relating the two determinants are units there. Thus
$$
       \operatorname{ord}_z V\ge J-s_0+2\ge 3r/40-4>7r/100.
$$
On clearing negative powers of $Z$, the primitive polynomial
(4) therefore divides the result to this multiplicity over
$\mathbf Z$ by Gauss's lemma. Only $j\le4$ occurs in $V$.
In (9) the binomial bound $2^{r+j}$ can then be replaced by
$(2r)^4$, since $j-l\le4$. Thus each row costs at most
$5(2r)^4 25^4<2^{r/10}$ times $\|U_i\|_1$. Comparing
leading coefficients and using §3 gives
$$
         A^{14r/100}<\|V\|_1
             \le5!\,2^{(4.1+2\cdot7.6+2\cdot5.6+0.5)r}
             <2^{31.5r}.
$$
This gives $\log_2 A<225$. Together with (10) it proves
the asserted bound for large $r$.

## 6. Bounding the height for large ratios

For $r\ge1024$ the quartic $T^2\mathcal D(z,T)$ splits into
the two quadratics
$$
            (1\pm2/t)T^2+6T+(1\pm2t).
$$
Their discriminants are $16\mp8(t+t^{-1})$, nonzero since
$t>0$ and $t\ne1$. A common root would satisfy both
$T^2=-t^2$ and $T^2+6T+1=0$, which is impossible.
Thus the quartic is squarefree, with nonzero leading coefficient.

Use the [same quartic height bound](../asymmetric-sides/height.md#1-the-division-into-ranges)
from [Bérczes, Evertse and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4)
on $(RY)^2=R^2\mathcal D(z,R)$. Take $K=\mathbf Q(\sqrt2)$
of discriminant eight, both real places and both places above
$p$. The coordinates and coefficients are integral elsewhere.
We have $Q_S=p^2$, and the joint absolute logarithmic height
of the coefficients together with 1 is at most
$2\log A+\log(1+4\cdot2^{11})<325$, by (2) and the orders
of $z$ over $p$. Also $\log Q_S<325$.
The absolute logarithmic height $h(R)$ is at least $k\log p$
by (1) of the [coordinate calculation](README.md).
Consequently the theorem gives, with natural logarithms,
$$
 \begin{aligned}
 \log\log x&<\log2+\log h(R)\\
 &\le\log2+212\cdot4^4\cdot4\log64+8\cdot4^3\log8\\
 &\quad+20\cdot4^3\cdot325+50\cdot4^4\cdot2\cdot325
 <10^7 .
 \end{aligned}
$$
The bound from §2 for $r<1024$ is smaller. Since the remaining
roots are all below $\sqrt2 x$, this proves effective finiteness.
