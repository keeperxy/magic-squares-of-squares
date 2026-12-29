# A sign obstruction at mixed vertices of denominator five

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**

The later [dyadic proof](five-dyadic.md) excludes both cases.
This separate argument records what follows from the axial signs
and a finite disk calculation.

Use the [signed phases](common-parts.md) of a primitive magic square
of nine distinct positive squares. Suppose a vertex
$U_s=\prod Z_j^{s_j}$ has least denominator five. We allow
$5^k\parallel e$ with arbitrary $k\ge1$. Exchange axes so that $b$
is the deficient slot at five, as justified below.

**Theorem.** Suppose $s_c=-s_d$. Among the full rows with equal
signs in $c,d$, at least one of the two directions contains
primes of **both** axial signs on the $b$ axis. In particular
one such direction must contain at least two distinct primes.
There are at least five distinct prime divisors of $e$, using
the [one wide row theorem](../one-wide-row/) and
[endpoint rank theorem](../endpoints/). Indeed all primes outside
five occupy at most three full directions, as each is orthogonal
to the fixed vertex. For $k=1$ the endpoint
theorem forces all three directions. For $k>1$ there must be a
full direction with opposite signs in $c,d$, since the row at
five has equal signs there by §1, and otherwise $Z_c=Z_d$.
Together with the repeated direction this gives two full directions.
Exactly two would give the excluded widths $(k,1,1)$. Thus all
three occur, and the repeated one takes the count to at least
five including the deficient prime.

The sign condition and integer disk calculation adapt
[Schwarz's seven-root recovery](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/c40c06a354ec523fa3d9d211f06b649e4ac48635/research/hadamard/axial-recovery.md)
to a nonfull prime in the middle slot. No sign at five is
prescribed. The case $s_c=s_d$ is outside this theorem.
The [real quadratic descent](five-classes.md) for the later
proof covers both cases.

## 1. The row at five

At each $p^j\parallel e$ write a row of orders of poles of the
four phases at a chosen Gaussian prime, using negative numbers
for zeros. At least three entries have magnitude $j$.
By the [denominator calculation](common-parts.md#2-denominators-and-a-norm-identity)
every row outside five is full and orthogonal to $s$. At five
the absolute dot product with $s$ is 1, so precisely one magnitude
is $k-1$. The corresponding integer offset vanishes modulo five.
It cannot be an edge. Otherwise the three other integer offsets
include a unit and twice that unit up to sign, both nonzero squares
modulo five. Thus we may arrange that $b$ is deficient by exchanging
the axes and reversing $d$. The hypothesis on $s_c,s_d$ is taken
**after** this exchange.

At five the orders in $c,d$ have the same sign. Indeed consider
the three slots $a,c,d$, all full at all center primes. In the
notation of §2 of the seven-root calculation, opposite orders
at five would give $P=0,Q=A=B=1$ modulo a prime above five, up
to interchanging $P,Q$. This contradicts
$$
      4(P+(A-B)/2)(Q+(A-B)/2)=(A+B)^2.
$$
This identity follows by squaring and needs no gcd assumption.
Also the product of the opposite gcds at $1\pm a$ cannot be a
square. Otherwise (3) there gives a Gaussian square with leading
unit $2$ or $-2$ times a fourth power at a pole of $A$ or $B$
above five. The other three terms are integral. Neither unit
is square modulo five. These arguments do not require coherent
signs.

Here $|K_s|=7$, so the [common divisor theorem](common-parts.md)
forces $L=7$. Thus both gcds at $1\pm b$ are one. In particular,
with $R_j=\Re Z_j^2$, we have nonzero rational roots
$$
      h_\pm^2=R_b\pm(R_c-R_d)/2,\qquad
      h_+h_-=\Re(Z_c/Z_d)
$$
by the [axial identity](axial-bound.md), applied to $b,c,-d$.
Choose their signs to give this product.

## 2. A disk integral outside five

Take $s_a=1$. If necessary replace $b$ by $-b$ and interchange
$c,d$, so $s_b=-1$ and $s$ has positive parity. Reverse both
offsets if necessary so that $Z_a$ has a pole at $\pi=1-2\mathrm i$.
These operations preserve the question of whether signs agree
within each full block, permuting or negating the roots together.
Put
$$
     u=\bar\pi/\pi=(-3+4\mathrm i)/5,\qquad h=2k-1 .
$$
Since $s_c=-s_d$, the row at $\pi$ is
$(k,k-1,\epsilon k,\epsilon k)$ for some sign $\epsilon$.

Let $\beta_1,\ldots,\beta_4$ be the phases of the full blocks in
the [Hadamard order](README.md#1-orientation), omitting five.
The phases and vertices are
$$
\begin{aligned}
 Z_a&=u^k\beta_1\beta_2\beta_3\beta_4,&
 Z_b&=u^{k-1}\beta_1\beta_2/(\beta_3\beta_4),\\
 Z_c&=u^{\epsilon k}\beta_1\beta_3/(\beta_2\beta_4),&
 Z_d&=u^{\epsilon k}\beta_1\beta_4/(\beta_2\beta_3),\\
 V&=u^{2k-1+2\epsilon k}\beta_1^4,&
 W&=u^{2k-1-2\epsilon k}\beta_2^4,\\
 U&=u\beta_3^4,& X&=u\beta_4^4.
\end{aligned}
$$
One of $U,X$ is $u$, since the corresponding full block is empty.
Define $P=V/u$, $Q=W/u$, $A=X/u$, $B=U/u$. Choose roots $p_0,q_0$
of $P,Q$ by the formulas above, with either sign. Set
$$
      R=h_+p_0/Z_b,\qquad T=h_-q_0/Z_b .
$$
The identities of §2 of the seven-root calculation still give
$$
 R^2=P+(A-B)/2,\qquad T^2=Q+(A-B)/2,\qquad (2RT)^2=(A+B)^2.
$$
For instance, multiply
$h_+^2=Z_b^2+(Z_c^{-2}-Z_d^{-2})/2$ by $P/Z_b^2$.
Fix the signs to give $2RT=A+B$.

At the poles of $\beta_1$ the quantity $h_+/Z_b$ reduces to a
sign by the first equation. Likewise $h_-/Z_b$ gives a sign at
the poles of $\beta_2$. These are the axial signs of the theorem.
Assume they are constant within each block. This includes empty
blocks. Choose $S,p,q,v,w,x$ as follows.
$$
\begin{array}{c|c|c|c|c}
 & S & (v,w,x) & p^2 & q^2\\ \hline
 U=u & (R-T)/\mathrm i & (V,W,X) & -P & -Q\\
 X=u & R+T & (-W,-V,U) & Q & P
\end{array}
$$
Then $p^2=-v/u$, $q^2=-w/u$, $S^2=p^2+q^2+2$, and $pq$ is a
Gaussian square since the exponents of $u$ in the two roots
are $h,-1$ and the remaining factors are squares up to a common
fourth root of unity.

Choose the signs of $p,q$ so that $S/p$ and $S/q$ reduce to one
at their respective full poles. This is possible by coherence,
since the other summand is integral. Put
$$
                    z=(S-p-q)/2,\qquad t=\bar z.
$$
At a full pole of $p$, the product $(S-p)(S+p)=q^2+2$ is integral
and $S+p$ has a pole, so $z$ is integral there. The same holds
for $q$. There are no other odd poles outside five. At two the
$\beta_j$, $u$ and $Z_b$ are $1\bmod4$, and both $h_\pm$ are
odd. Thus $R,T$ agree modulo two, and so do $p,q$. We obtain
$$
                 z\in\mathbf Z[\mathrm i,1/5],\qquad |z|<2.
$$
Strictness follows from $|S|<2$ since $p^2\ne q^2$ by the
orders at five.

For the next valuation argument only, call the root with a pole
of order $h$ at $\pi$ the high root. The other has a zero of
order one there. At $\bar\pi$ the roles of poles and zeros reverse.
Thus $v_{\bar\pi}(z)\ge-1$. At $\pi$ either $S$ has the same
leading term as the high root and $z$ is integral, or
$v_\pi(z)=-h$. Consequently either $5z$ is integral or
$$
          h\ge3,\qquad v_\pi(z)=-h,\qquad v_\pi(t)=\pm1.        \tag{1}
$$
Indeed in the second case the two choices of sum or difference
of $\bar S$ with the conjugate of the other root have product a
unit, by $\bar S^2=\bar p^2+\bar q^2+2$. One has order $-1$ and
the other order one. Subtracting the conjugate of the high root
does not affect these orders.

## 3. Recovering two phases and testing squares

Write
$$
  G=z+t-2z^2t,\quad H=z+t-2zt^2,\quad J=2z^2t^2-z^2-t^2 .
$$
Here $G\ne0$. Indeed $G=0$ forces $z=0,\pm1$. The case $z=0$
gives $pq=1$, hence $h=1$ and both $\beta_1,\beta_2$ trivial
by disjoint support. Then $PQ=1$, giving $A=B$ by
$2(PQ-AB)=(B-A)(P+Q)$ with one of $A,B$ equal to one, or
directly by the second fixed-vertex equation below. The cases
$z=\pm1$ are impossible by
[the exceptional-value descent, §5](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/c40c06a354ec523fa3d9d211f06b649e4ac48635/research/hadamard/axial-recovery.md#5-exceptional-values),
since $pq$ is a square and $p^2\ne q^2$.

Squaring $S=2z+p+q$ and conjugating gives
$$
                pq=G/H,\qquad p+q=J/H.                          \tag{2}
$$
For $t=(r+\mathrm i s)/M$ with integers $r,s,M$ and $M>0$, put
$$
     D=M^2,\qquad J_0=r^2+s^2,\qquad V_0=J_0^2-2Dr^2.
$$
Then $D J_0+V_0\ne0$ and both integers
$$
       D^2r^2+J_0 V_0,\qquad 4D^3r^2-(D J_0-V_0)^2             \tag{3}
$$
are positive squares. Indeed $G/H$ square makes $|G|$ rational
and the first number is $D^3 |G|^2/4$. The second is
$D^4 |G|^2(4-(p+q)^2/(pq))/4$, also a square since the bracket
is $-(p-q)^2/(pq)$. Nonvanishing follows from $p^2\ne q^2$, since also
$J=2(D J_0+V_0)/D^2$ and $p+q\ne0$.

For $5z$ integral the [disk certificate](mixed_five.py) checks (3)
with $M=5$. The only pairs $(|r|,|s|)$ are
$(3,4),(4,3),(6,0),(8,0)$. The certificate checks $G^2=H^2\ne0$ for every sign choice.
Thus $(pq)^2=PQ=1$. By the orders at five $h=1$, and by
disjointness of the full supports both full blocks are empty. In all cases with $PQ=1$, putting
$m=x/u$, $P'=-p^2$, $Q'=-q^2$ gives $P'Q'=1$ and
$2(1-m)=(1-m)(P'+Q')$. Since $P'\ne Q'$, this forces $m=1$.
Thus $A=B=1$ and $Z_b=1$, impossible.

## 4. A polynomial for the disk variable

The two [fixed-vertex equations](axial-bound.md#1-a-quartic-equation)
hold with both row choices in §2, because interchanging $u,x$
and replacing $v,w$ by $-w,-v$ preserves them. Explicitly
$$
      2(uxvw-1)=(u+x)(v-w),\qquad
      2(vw-ux)=(u-x)(v+w).                                     \tag{4}
$$
In the second equation put $m=x/u$, $P'=v/u=-p^2$, $Q'=w/u=-q^2$.
Then $2(P'Q'-m)=(1-m)(P'+Q')$. Using (2), we get
$$
  m=\frac{P'+Q'-2P'Q'}{P'+Q'-2}=\frac{a_1^2}{b_1^2},
  \qquad a_1=J+2tG,\qquad b_1=J+2zH .
$$
Here $P'+Q'\ne2$ by $P'\ne Q'$ and the unit circle condition.
Moreover $b_1=SH\ne0$, since $S=0$ would force
$p^2=q^2=-1$. Also
$(P'-Q')^2=J^2(J^2-4GH)/H^4$. Squaring the first equation of
(4) and using $25u^2=v_0=-7-24\mathrm i$ gives $F(z,t)=0$ for
$$
  F=(v_0a_1^2G^2-\bar v_0 b_1^2H^2)^2
    -625\left(\frac{a_1^2+b_1^2}{2}\right)^2 J^2(J^2-4GH).
$$
Write $F_*(X,T)=X^{16} F(1/X,T)$. Its constant coefficient
in $X$ is $-f(T)g(T)$, where
$$
\begin{aligned}
 f(T)&=400T^8-(512+384\mathrm i)T^6+(88-384\mathrm i)T^4
                         -(128+96\mathrm i)T^2+25,\\
 g(T)&=400T^8-(288-384\mathrm i)T^6+(312+384\mathrm i)T^4
                         -(72-96\mathrm i)T^2+25.
\end{aligned}
$$

Now assume (1). Set $X=1/z$, $\eta=v_\pi(t)\in\{-1,1\}$,
$Y=X/5^\eta$, $W=t/5^\eta$. Thus $v_\pi(Y)=h-\eta>0$ and
$W$ is a unit. The [interpolation certificate](mixed_five.gp)
checks that
$$
     5^{4-8\eta} F_*(5^\eta Y,5^\eta W)
$$
is integral and reduces at $Y=0$ modulo $\pi$ to $W^4-1$ for
$\eta=1$, and $W^{12}(1-W^4)$ for $\eta=-1$.
Thus every unit root at zero is simple. By Hensel lifting the
actual $W$ lies on the unique power series in $Y$ with integral
coefficients through its residue at zero. In detail the constant
term lifts uniquely first. The coefficient of each higher degree
is then found by division by the same unit derivative. The series
converges since $Y$ has positive valuation, and agrees with $W$
by uniqueness of the lift at this $Y$.

In the original variables write $t=T(X)$ with constant term
$t_0$, a root of $f$ or $g$. We have
$$
            v_\pi(t_0)=\eta,\qquad v_\pi(t-t_0)\ge h.            \tag{5}
$$
The second assertion follows by multiplying $W-W(0)$ by
$5^\eta$.

## 5. Bounding the high pole

For each of $f,g$ the certificate constructs a polynomial
$D(z,t)$ of degree at most 16 in each variable over the Gaussian
integers with
$$
 \overline{D(z,t)}=D(\bar t,\bar z).
$$
In particular $D(z,\bar z)$ is rational. The real and imaginary
parts of every coefficient are smaller than $10^{324}$ in
absolute value. For the branch through any root $t_0$ of the
specified factor it satisfies
$$
      X^{16}D(1/X,T(X))=c t_0 X^{17}+O(X^{18}),
                     \qquad c\in\mathbb Q,\qquad v_5(c)=3 .      \tag{6}
$$

Here is the finite calculation, using PARI/GP.
Run `gp -q -f -s 256M research/hadamard/mixed_five.gp`.
For a factor $f_0=f$ or $g$ check irreducibility of
$(\Re f_0)^2+(\Im f_0)^2$ of degree 16 over $\mathbb Q$.
In the field of a root $t_0$ use
$\mathrm i=-\Re f_0(t_0)/\Im f_0(t_0)$, where real and
imaginary parts act on coefficients only. Lift $t_0$ through
degree 17 by the equation $F_*=0$. Use the 145 polynomials
$$
 z^a t^a,\qquad z^a t^b+z^b t^a,\qquad
            \mathrm i(z^a t^b-z^b t^a)
$$
for $0\le a\le16$, with $a<b\le16$ of the same parity for the
pairs. The columns record all 18 coefficients in (6) on the
16-element power basis of the field. Omit the row for $X^{17}t_0$
and take a rational kernel. Clearing denominators, the program
checks (6) and the coefficient bound directly. This proves the
identities at every embedding.

For the series in (6) the coefficient of degree $j$ has valuation
at least $-16-j$, since $T(X)=5^\eta W(X/5^\eta)$ and $W$ has
integral coefficients. For $h\ge501$ the displayed leading term
in (6) strictly dominates all higher terms. Thus
$$
       v_\pi(D(z,t))=h+3+\eta\ge h+2.
$$
This nonzero rational value is integral outside five by §2 and
therefore an integer divisible by $5^{h+2}$. Yet by $|z|<2$,
$$
        |D(z,t)|<17^2\cdot2\cdot10^{324}\cdot 2^{32}
                       <10^{337}<5^{501}.
$$
Hence $k\le250$.

## 6. The remaining lattice points

Run `python3 research/hadamard/mixed_five.py` from the repository root.
For $2\le k\le250$ put $M=5^{h+1}$, $d=\pi^{h+1}$,
$b=\bar\pi^h\pi$. By (1), (5) and integrality outside five,
$$
    w=bt\in\mathbb Z[\mathrm i],\qquad
    w\equiv bt_0\pmod d,\qquad |w|<2\sqrt M,\qquad
    \bar\pi\nmid w .
$$
Represent Gaussian residues modulo $d$ by integers modulo $M$
with $\mathrm i=-\Re(d)/\Im(d)\bmod M$. This is an isomorphism
since $d,\bar d$ are coprime. For either factor $f_0=f,g$ the
unit $w_0=t_0/5^\eta$ is a root of $f_0(5w_0)/25$ for
$\eta=1$, or $5^6 f_0(w_0/5)$ for $\eta=-1$. The certificate
lifts both unit roots of each polynomial modulo $M$. This
determines $bt_0$ modulo $d$ since $b5^\eta$ is integral.

Multiply the prescribed residue of $w$ by $\bar d$ and reduce
the two coordinates modulo $M$ into $[0,M)$. Since
$|w\bar d|<2M$, it suffices to add multiples $-2,-1,0,1$ of $M$
to each coordinate. Recover $w$ by division by $\bar d$, discard
points outside the disk or divisible by $\bar\pi$, and set
$r+\mathrm i s=w\bar b$ in (3). There are 9990 such points
from $f$ and 10000 from $g$, counting trials. None passes (3).
This completes the proof.
