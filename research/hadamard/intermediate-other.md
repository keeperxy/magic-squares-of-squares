# The other axis at an intermediate edge

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use a primitive grid of nine distinct positive squares with center
$e^2$, the [signed offsets](common-parts.md#1-statement) $a,b$,
$c=a+b$, $d=a-b$ and the usual phases $Z_j^2=R_j+\mathrm i j$.
Suppose one edge index is intermediate and the full rows occupy
three directions of common parity. The missing direction has equal
edge signs and completes the exceptional row.
In the table a row gives
the pole orders of $Z_j$ at one Gaussian place for each center prime.
For the full blocks it gives the signs of those orders, of magnitude
the exponent in $e$. Let $B=k-m$ and $C=k+m$.

| Block | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|
| $p^k$ | $k$ | $\epsilon k$ | $\eta k$ | $\eta m$ |
| $X$ | $+$ | $\epsilon$ | $-\eta$ | $-\eta$ |
| $Y_1$ | $+$ | $-\epsilon$ | $\eta$ | $-\eta$ |
| $Y_2$ | $+$ | $-\epsilon$ | $-\eta$ | $\eta$ |

Here $\epsilon,\eta$ are independently $\pm1$, and $0<|m|<k$.
Assume $Y_1,Y_2$ are prime powers. The block $X$ is unrestricted.

**Theorem.** The product $L_b$ of the outer root gcds at $1\pm a$
is nonsquare for
$$
      -k<m<7k/13,\qquad m\ne0,\qquad (k,m)\notin\{(2,1),(4,2)\}.
$$
The [finite calculation](intermediate-half.md) rules out the two
remaining pairs, so the entire interval is covered.
More generally the proof here covers all $m<k/2$ under the stated
assumptions, and also $k/2\le m\le5k/9$ with $5k-9m\ge3$.

For exactly four distinct center primes in this configuration the
prime-power hypotheses are automatic. Interchanging $a,b$ and
negating $d$ preserves $m$, exchanges the axes and switches the
comparison of the missing edge signs. Thus, with the
[opposite-sign result](steep-edge.md), both products are nonsquares
in the indicated ranges for four center primes.
The [middle interval](intermediate-middle.md) and
[large indices](intermediate-high.md) extend this conclusion
to all $-k<m<3k/5$ with $m\ne0$ and to $11k/12\le m<k$.

## 1. The sign at the exceptional prime

Suppose $L_b$ square. As for the balanced edge, use the rational
roots
$$
      h_\pm^2=R_a\pm(R_c-R_d)/2,\qquad
      h_\eta h_{-\eta}=\delta\Re(Z_c Z_d),\qquad \delta=\pm1.
$$
Here $R_j=\Re Z_j^2$, and the identities hold without fullness by
[the axial product identity](../free-support/full-labels.md#2-a-product-identity).
At a full place a pole of $Z_j$ gives $R_j\sim\mathrm i j$,
and a zero gives $R_j\sim-\mathrm i j$, using $\sim$ for a ratio
of residue one. Thus on $Y_1$, $h_\eta^2\sim2\mathrm i a\sim Z_a^2$,
and the same holds for $h_{-\eta}^2$ on $Y_2$.
Choose the two signs to give
$h_\eta/Z_a\equiv-1$ on $Y_1$ and
$h_{-\eta}/Z_a\equiv-1$ on $Y_2$ at the indicated poles.
As in the [axial proof](../axial-integers/#2-coordinates-and-certificate),
more than one prime per block is allowed if the choices are coherent.

Let $\lambda=\pi/\bar\pi$ be the Gaussian ratio of norm parameter
$p$ with the indicated pole, and $w,u,v$ the ratios of the blocks
$X,Y_1,Y_2$ respectively. Choose the Gaussian parameters with
odd real parts. The pole orders give the following equalities, with
units fixed by reduction modulo four.
$$
 Z_a=\lambda^k wuv,\qquad Z_b^\epsilon=\lambda^k w/(uv),\qquad
 Z_c^\eta=\lambda^k u/(wv),\qquad Z_d^\eta=\lambda^m v/(wu).
$$
At $p$, the order of $d$ is $-2|m|$, while $a,b$ have order
$-2k$. Thus $(uv)^4\equiv\epsilon\bmod\bar\pi^{2s}$, with
$s=k-|m|$. Put $Y=Y_1Y_2$ and $uv=(r+\mathrm i l)/(r-\mathrm i l)$
with $r^2+l^2=Y$. For $\epsilon=-1$ this gives
$p^{2s}\mid(r^2-l^2-2rl)(r^2-l^2+2rl)$. Both factors are nonzero,
and at most one is divisible by $p$. Both have absolute value
less than $\sqrt2\,Y$ by Cauchy–Schwarz and irrationality of
$\sqrt2$. For $\epsilon=1$ the four
distinct fourth roots of one show that one of $r,l,r+l,r-l$
is divisible by $p^{2s}$, with all four nonzero by the disjoint
supports. Their absolute values are at most $\sqrt{2Y}$. In
either case
$$
                         p^{2s}<\sqrt2\,Y.                          \tag{1}
$$

The identity
$$
    h_{-\eta}^2=Z_a^{-2}-
       \eta(Z_c^{-2\eta}-Z_d^{2\eta})/2
$$
gives $v(h_{-\eta})=-m$ at $p$. Thus $h_\eta^2\sim Z_a^2$.
Suppose first
$h_\eta\sim-Z_a$. Choose $\mu=1$ if $\eta=1$ and $\mu=\mathrm i$
otherwise, and put
$$
 \alpha=-\lambda^{2k}u^2/\mu,\qquad
 \beta=-\eta\delta\lambda^C v^2/\mu,\qquad
 S=-(\alpha h_\eta+\beta h_{-\eta})/Z_a,\qquad
 z_0=(S-\alpha-\beta)/2.
$$
By substitution $S^2=\alpha^2+\beta^2+2$. Indeed the two
diagonal terms differ from $\alpha^2,\beta^2$ by
$(1-\lambda^{2C}/w^4)/2$ each, and the cross term is
$1+\lambda^{2C}/w^4$. At the pole of $\alpha$ on $Y_1$,
$S/\alpha\equiv1$, so $S-\alpha$ is integral by the squared
equation. The same applies to $\beta$ on $Y_2$. At two,
$z_0$ is integral since the axial roots are odd and
$Z_a\equiv1\bmod2$. At the pole of $\lambda$,
$S/\alpha\equiv1$ by the assumed sign since $C<2k$ and
$v(h_{-\eta})=-m$. Hence $S-\alpha$ has order at least
$2k-2C\ge-C$. The squared equation excludes all other poles.
It follows that $\bar\pi^C z_0$ is integral.

Set $t_0=z_0\bar z_0$ and $g=\Re z_0-t_0 z_0$.
The squared equation and its conjugate give
$$
     \alpha\beta+2z_0(\alpha+\beta)=1-2z_0^2,
     \qquad \bar g\alpha\beta=g.
$$
If $g=0$ then $z_0=0,\pm1$. Zero forces $\alpha\beta=1$.
At either other value the product term has a unique largest pole
above $p$. Thus $g\ne0$. Since $|\alpha|=|\beta|=1$ and $\alpha^2\ne1$,
we have $|S|<2$. Thus $|z_0|<2$ and
$|g|\le\sqrt{t_0}\max(|1-t_0|,t_0)<8$.
Since $p^{2C}g$ is a Gaussian integer and the reduced numerator
of $\alpha\beta=\delta\lambda^{2k+C}u^2v^2$ has absolute value
$p^{(2k+C)/2}Y$, this gives
$$
 p^{2k+C}Y^2<64p^{4C},\qquad p^{2k-3C+4s}<128
$$
by (1). For negative $m$ the final exponent is $2k+C$. For
$0<m<3k/7$ it is $3k-7m>0$. By
[the deficient edge tests](intermediate-edge.md#4-two-bounds-on-the-base-prime)
we have $p\ge73$, so no exponent at least two is possible.
An exponent of one requires $k-m$ odd, which gives $p\ge2857$
by the same tests. Thus
$$
                   m<3k/7\implies h_\eta\sim Z_a .
$$

## 2. A basis of signed roots

To distinguish local coordinates from the exponents $B,C$, write
$$
\begin{aligned}
 x&=\mathrm i a,& y&=\mathrm i b,&
 (A_1,A_2,A_3,A_4)&=(R_a,\epsilon R_b,\eta R_c,\eta R_d),\\
 K&=2(\Re Z_a)h_\eta,& L&=2(\Re Z_a)h_{-\eta},&
 H&=h_\eta h_{-\eta}.
\end{aligned}
$$
The following identities will be used at every center prime.
$$
\begin{aligned}
 A_j^2&=1+u_j^2,\qquad (u_1,u_2,u_3,u_4)=(x,y,x+y,x-y),\\
 K^2&=(1+A_1)(2A_1+A_3-A_4),\qquad
 L^2=(1+A_1)(2A_1-A_3+A_4),\\
 KL&=2(1+A_1)H,\qquad
 H^2=A_1^2-(A_3-A_4)^2/4.
\end{aligned}
$$

The polynomials $F$ use monomials
$$
          (1,K,L,H)_j A_1^{d_1}A_2^{d_2}A_3^{d_3}A_4^{d_4} x^u y^v
$$
with $0\le j\le3$, $d_i\in\{0,1\}$, $u,v\ge0$, $u+v$
even, and total degree
$[j\ne0]+d_1+d_2+d_3+d_4+u+v\le n$. They are rational since
$u+v$ is even. Each is integral outside the center by the formulas
and integrality of the axial roots at two.

Write $z=1/x$, $t=y/x$, and use a prime to denote multiplication
by $z$. Express $z^nF=f_0+K'f_1+L'f_2+H'f_3$, so each $f_j$
uses monomials
$$
        z^r t^v (A'_1)^{d_1}(A'_2)^{d_2}(A'_3)^{d_3}(A'_4)^{d_4},
        \qquad r=n-[j\ne0]-d_1-d_2-d_3-d_4-u-v .
$$

## 3. Full rows

Expand in $z$ with $t$ an indeterminate. The roots $A'_j$ satisfy
$(A'_j)^2=z^2+(zu_j)^2$. Choose their leading terms by the signs
in the following table.

| Block | $A'_1$ | $A'_2$ | $A'_3$ | $A'_4$ |
|---|---|---|---|---|
| $X$ | $1$ | $t$ | $-1-t$ | $t-1$ |
| $Y_1$ | $1$ | $-t$ | $1+t$ | $t-1$ |
| $Y_2$ | $1$ | $-t$ | $-1-t$ | $1-t$ |

Each leading term is a unit at the actual place by fullness.
At $X$ the verifier checks that each $f_j$ has order at least
$n$, which suffices by integrality of $K',L',H'$.

At $Y_1$ use
$$
        (K')^2=(z+A'_1)(2A'_1+A'_3-A'_4),\qquad
        J=2(z+A'_1)/K',\qquad L'=JH' .
$$
The constant term of $K'$ is $-2$ by the choice of §1.
At $Y_2$ first interchange $A'_3,A'_4$, $K',L'$ and $f_1,f_2$.
In both cases $H'$ has order at least that of $z$ since
$Z_c Z_d$ is a unit. Thus the checked orders $n,n-1$ or greater
for $f_0+K'f_1$ and $f_3+Jf_2$ give integrality.
The verifier replaces $z$ by $32t(1-t^2)$ times a formal
variable to avoid denominators in these calculations.

## 4. The intermediate place

Put
$$
        T=A_4+x-y=\eta Z_d^{2\eta},\qquad q=z/(32T).
$$
Since $A_4^2-(x-y)^2=1$ we have
$$
        z=32Tq,\qquad t=1+16(1-T^2)q,\qquad
        A'_4=16(1+T^2)q.
$$
The orders of $q,T,H'$ are $2C,B-C,B$ respectively by §1.
The initial terms of $A'_1,A'_2,A'_3$ are $1,1,2$ since
$a\sim b$ at this prime. Expand $K'$ with leading term $2\sigma$,
where $h_\eta\sim\sigma Z_a$ at $p$ and $\sigma\in\{1,-1\}$.
Define $J$ as in §3, and write
$$
        z^n F=F_0+H'F_1,\qquad
        F_0=f_0+K'f_1,\qquad F_1=f_3+Jf_2.
$$
As series in $q$, the coefficients of degree $r$ in $F_0,F_1$
are polynomials in $T$ of degree at most $2r$. Indeed this is
preserved by products and by the recursions for the square roots
and the inverse of $K'$. Only powers of two occur in denominators.
All terms of positive $q$-degree in the radical inputs converge
to zero with increasing degree since both $q,qT^2$ have positive
order. Specialization gives the correct square roots by the
selected leading terms. The reasoning also applies at the full
rows with their indicated unit coefficients.

A nonzero term $q^r T^j$ in $F_l$ contributes at least
$$
           C(2r-j-n)+B(j+l-n)                                    \tag{2}
$$
to the order of $F$. For positive $m$ the verifier checks the
required lower bounds on (2) at up to three pairs $(C,B)$.
This suffices for all their nonnegative linear combinations by
linearity. The checks are finite since (2) is at least
$2r\min(B,C)-n(B+C)$.

For negative $m$ we require $r\ge n$ and
$j+l\ge n+g$ simultaneously. These conditions give
$$
          2C(r-n)+(B-C)(j+l-n)\ge (B-C)g .                      \tag{3}
$$
The first check is a truncation in $q$ below $n$. To check the
second for all $r$, expand instead in a new variable $w_0$ with
$t$ an indeterminate, using
$$
     T=16w_0t(1+t),\qquad z=2(t-1)T/(1-T^2),\qquad
     A'_4=(t-1)(1+T^2)/(1-T^2).
$$
The leading terms of $A'_1,A'_2,A'_3$ are now $1,t,1+t$.
The radicand of $K'$ at $w_0=0$ is identically four. Taking
leading root $2$ gives polynomial coefficients in $t$, since
$z/t$ and $z/(1+t)$ both have polynomial coefficients.
The verifier checks vanishing in $F_l$ below $w_0$-degree
$n+g-l$. Substituting $t=1+16(1-T^2)q$ and
$w_0=T/(16t(1+t))$ in these series gives the expansions above
in $q,T$ by uniqueness of the chosen square roots. The second
condition follows as $t(1+t)$ is a unit at the origin.

## 5. Nonvanishing and size

At three the offsets vanish and $R_j\equiv1$ for every slot.
Indeed $3\nmid e$ by the pole condition at $a$, and $1\pm a$,
$1\pm b$ are squares, forcing $a,b\equiv0\bmod3$. In the residue
field of nine elements $Z_j=\gamma_j/\bar\gamma_j$ for a Gaussian
parameter of norm $e$ or $e/p^s$, hence
$R_j\equiv Z_j^2=1/\gamma_j^4$. The two norms agree modulo three
by the [central gcd congruence](common-parts.md#1-statement),
so all $R_j$ agree. The equation for $h_\eta^2$ forces this
common residue to be one. Consequently $\Re Z_a\equiv\pm1$,
and the residue of $F$ is given by one of the 16 choices
$$
      (A_1,A_2,A_3,A_4,K,L,H)
           =(1,\epsilon,\eta,\eta,2i,2j,ij),\qquad
            \epsilon,\eta,i,j\in\{1,-1\},
      \qquad x=y=0 .
$$
For each sign choice let $M_0$ denote the constant obtained by this
substitution in $F$. The roots $R_j=\sqrt{1-j^2}$ and
$\sqrt{(1+R_a)/2}$ can be expanded with leading term one at
three, as can the square roots of $A_1\pm(A_3-A_4)/2$. Their
series have integral coefficients at three and have only even
total degrees in $a,b$. The signs of $\Re Z_a$ and the axial
roots enter just through $i,j$, since simultaneous negation
of all three leaves the basis unchanged. Thus
$F\equiv M_0\bmod9$. For most sign choices $9\nmid M_0$,
which suffices.

For the other choices set
$$
      D=1+t^2,\qquad U=1-t^2,\qquad
      b=2t/D,\qquad a=8U^2 q .
$$
Here $q,t$ are new local coordinates. These parameters range over
$3\mathbf Z_3$, since $t=b/(1+R_b)$ and $8U^2$ is a unit.
In particular $q\ne0$ as $a\ne0$. Expand $D^nF$ to order
four in $q$, keeping $t$ indeterminate. The roots
$D R_c,D R_d$ have leading term $U$ since $R_b=U/D$.
For their squares use $D^2-(Da\pm2t)^2$. The verifier
checks all divisions are exact in the ring of integer polynomials
in $t$. As bivariate series at $q=t=0$ these are precisely
the same choices of roots as above.

The two remaining tests are as follows.

* If $9\mid M_0$ but $27\nmid M_0$, the three quadratic
  coefficients of $D^nF$ are multiples of three. Hence
  $D^n F\equiv M_0\bmod27$, since odd total degrees vanish.
* Otherwise the first four coefficients in $q$, starting at
  degree zero, vanish identically as polynomials in $t$, and
  the coefficient at degree four is a unit at $t=0$ modulo three.
  Thus $D^nF$ is $q^4$ times a unit.

Thus the order bounds at all center primes make $F$ a nonzero
integer whenever the indicated order at $p$ is nonnegative.

For the real place use $|A_i|\le1$, $|K|,|L|\le2\sqrt2<3$ and
$|H|\le1$ by the formulas in §1. Since $|a|+|b|<1$, the absolute
value of each monomial in §2 is bounded by
$$
       (1,3,3,1)_j\, u^u v^v/(u+v)^{u+v}
$$
by maximizing $|a|^u|b|^v$ on the closed triangle. Use $0^0=1$.
Let $W$ denote the sum of absolute coefficients times these bounds.

## 6. The order comparisons

A triple $(C_0,B_0,g)$ below requires (2) to be at least $g$
at that pair, for each term. The signs in the table prescribe
$h_\eta/Z_a$ modulo the chosen place over $p$. For N use also
the all-degree condition of (3) with $g=4$.

| Name | Degree | Sign | Checks |
|---|---:|---|---|
| N | 15 | $+$ | $(1,1,0)$ and (3) |
| D | 13 | $-$ | $(1,1,2),(3,1,4),(7,2,0)$ |
| L | 17 | $+$ | $(1,1,0),(2,1,6)$ |
| U | 17 | $+$ | $(2,1,2),(3,1,5),(7,2,0)$ |
| R | 15 | $+$ | $(7,3,7)$ |
| S | 16 | $+$ | $(5,2,7)$ |

We compare the resulting divisibility with $|F|\le W$.
Use $p\ge73$ throughout, strengthened to $p\ge2857$ whenever
$B$ is odd, since $B\equiv C\equiv k-|m|\bmod2$.

* For negative $m$ only the positive sign is possible by §1.
  N gives order at least $4(B-C)=8|m|$, and $W<73^8$.
* For the negative sign with $C<3B$, §1 requires $m\ge3k/7$, so
  $5B/2\le C<3B$. Since $3B-C$ is a positive even integer,
  $B\ge4$. D gives order at least $C+B\ge14$, and $W<73^{14}$.
* For the positive sign and $B<C\le2B$, L gives order at
  least $6(C-B)=12m$, and $W<73^{12}$.
* For the positive sign with $2B<C<3B$, put $r=C-2B$.
  We have $0<r<B$ and $r\equiv B\bmod2$. U gives order at
  least $3C-4B=2B+3r$. For odd $B\ge5$ this is at least 13,
  and for even $B\ge8$ it is at least 22. The bound
  $W<\min(2857^{13},73^{22})$ suffices for both cases.
  The same applies to $B=6,r=4$.
  It remains to consider $(B,r)=(3,1),(6,2),(4,2)$.
  For the first two use R, with respective orders at least 7
  and 14 and $W<\min(2857^7,73^{14})$.
  For the last use S with order at least 14 and $W<73^{14}$.
* Finally, suppose $k/2\le m\le5k/9$ and $5k-9m\ge3$.
  Put $j=7B-2C=5k-9m$ and $r=C-3B=4m-2k$. Both are nonnegative,
  and $(C,B)=j(3,1)+r(7,2)$. For the negative sign D gives
  order at least $4j$. For the positive sign U gives order
  at least $5j$. If $j$ is odd, $B$ is odd, so $p\ge2857$.
  The respective bounds are below $2857^{12},2857^{15}$.
  If $j$ is even then $j\ge4$. The respective bounds are
  below $73^{16},73^{20}$.

This gives a contradiction in each case. For $k/2<m<7k/13$
we have $j>r$ and the positive integer $r$ is even, giving
$j\ge3$. At $m=k/2$ we have $j=k/2$, so the only pairs
left below $7k/13$ are $(2,1),(4,2)$.

## 7. Reproduction

Run from the repository root with Python 3.10 or later, python-flint 0.9.0 and
assertions enabled.

~~~sh
python3 -B research/hadamard/intermediate_other.py
~~~

Each list in [the coefficient file](intermediate_other.json)
gives the integer coefficients in the order of §2. The indices
$j,d_1,d_2,d_3,d_4,u+v,v$ vary in lexicographic order, with
the leftmost varying slowest. Each line in the verifier output
gives the name, degree, number of coefficients, counts at three
in the four tests of §5, and $\lfloor W\rfloor+1$.

~~~
N 15 3048 [12, 0, 2, 2] 261660022314900
D 13 2232 [14, 2, 0, 0] 325144602758868391
L 17 3992 [16, 0, 0, 0] 1003865981879629329246
U 17 3992 [16, 0, 0, 0] 13679966443749728321673730460669729864
R 15 3048 [16, 0, 0, 0] 2173871789550885068
S 16 3504 [16, 0, 0, 0] 733060524277502276805
~~~

The search solved rational linear systems for cancellation at
the full and intermediate places. It then reduced the lattice of integral
solutions and tested short combinations for nonvanishing at three.
The proof uses only the supplied coefficients and the exact checks.
