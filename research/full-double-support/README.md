# A common factor containing both primes cannot contain a whole power

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

**Theorem.** In a primitive magic square of nine distinct positive
squares, take either of the two largest corner roots $x\in\{c,d\}$ in
[coefficient order](../progression-extension/). Suppose
$x=p^k q^\ell$ with $p,q$ distinct primes. If a single progression
gcd at $x$ contains both primes, then **both exponents are strictly
partial**. In the notation of the [double-support note](../partial-double-support/),
$$
             G_t=p^e q^f,\quad ef>0
             \quad\Longrightarrow\quad e<k,\quad f<\ell .
$$

The side proof uses seven roots. A signed trace gives a small
algebraic integer whose unequal orders above $q$ force both
coordinates to be nonzero. The diagonal proof uses the two other side
midpoints as well. A sign choice on their product supplies one
factor of a small integer. A trace identity supplies the other.
There is no search or height cutoff. The case with both exponents
strictly partial remains open here.

## 1. The two primitive lines

Write $z_1,z_2$ for the neighbors of $x$, $z_3$ for its opposite
and $y_m$ for the three midpoints from $x$. The opposite pairs
in increasing corner order $a<b<c<d$ are $(a,d)$ and $(b,c)$.
Thus
$$
 x^2+z_m^2=2y_m^2,\qquad z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
In particular every $z_m<\sqrt2\,x$. The seven roots have gcd one.
Indeed a common prime would divide both remaining midpoint roots
by their midpoint equations, including at 2 by reducing modulo four.
The
[corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
give pairwise coprime $G_m=\gcd(x,z_m)=\gcd(x,z_m,y_m)$.
Thus the two lines $i,j$ other than $t$ are primitive at both
primes. We cannot have $G_t=x$ by the size and distinctness of
$z_t$. Exchanging primes if necessary, assume for a contradiction
$$
  P=p^k,\qquad Q=q^\ell,\qquad F=q^f,\qquad
  x=PQ,\qquad G_t=PF,\qquad 0<f<\ell .
$$
In particular $v_q(z_t)=f$. Both primes are odd and split in
$\mathbf Q(\sqrt2)$ by the primitive midpoint equations, so both
are $\pm1\bmod 8$ and at least seven.

With independently signed $Z_m=\pm z_m$ put
$$
    w_m=(Z_m+\sqrt2\,y_m)/x,\qquad
    S=w_iw_j,\qquad V=w_i/w_j,\qquad T=w_t^2 .
$$
Each $w_m$ is positive of norm $-1$, and changing $Z_m$ to $-Z_m$
inverts $w_m$. Its value and reciprocal are less than
$w_*=\sqrt2+\sqrt3$. The three elements $S,V,T$ have norm one.

At a chosen place above $q$ take the signs so that the orders of
$w_i,w_j,w_t$ are $\ell,\ell,\ell-f$. Indeed, after dividing out
the common prime power, the two conjugate numerators have product
minus the square of the reduced denominator and at least one is a
unit. The orders at the conjugate place are negated. Likewise at
a place above $p$ the orders are $\pm k,\pm k,0$. All other finite
orders vanish.

When $t$ is a side let $i$ be the other side and $j$ the diagonal.
Since $w_m^2+w_m^{-2}=2+4z_m^2/x^2$, the corner identity gives
$$
 \begin{array}{ll}
 t\text{ a side} &(S-S^{-1})(V-V^{-1})=6-T-T^{-1},\\
 t\text{ the diagonal} &(S+S^{-1})(V+V^{-1})=6+T+T^{-1}.
 \end{array}                                                     \tag{1}
$$
The right side has order $-2(\ell-f)$ above $q$ and the first
factor has order $-2\ell$. Thus the second factor has order $2f$
at **both** places above $q$. If $w_i,w_j$ had equal orders over
$p$, this factor would be an algebraic integer of nonzero norm
divisible by $F^4$. Yet at either real embedding its absolute value
is below $2w_*^2<20$, and $F^4\ge7^4>400$. Hence the two orders
over $p$ are opposite. In particular
$$
  S,T\text{ are units in }\mathbf Z[\sqrt2,1/q],\qquad
  V\text{ has orders }\pm2k\text{ above }p
  \text{ and zero elsewhere at finite places}.
$$

## 2. A side

First recall the square roots used in the
[factorization lemma](../partial-double-support/README.md#1-proof-of-lemma-1).
Write
$$
   S=\left(\frac{R+H\sqrt2}{Q}\right)^2,\qquad
   V=\left(\frac{A+B\sqrt2}{P}\right)^2
$$
with coprime integer coordinates in each numerator, all nonzero,
and
$$
    \max(|R|,|H|)<\sqrt3\,Q,\qquad
    \max(|A|,|B|)<\sqrt3\,P .
$$
Indeed, for $(\beta,D)=(S,Q)$ or $(V,P)$, write
$D^2\beta=u+v\sqrt2$. This element is integral and has order zero
at one of the two places above the prime dividing $D$. As its
norm is $D^4$, the coordinates $u,v$ are coprime integers,
$u^2-2v^2=D^4$ and $v\ne0$. Also $D^2<u<5D^2$ by
$\beta+\beta^{-1}<w_*^2+w_*^{-2}=10$. Here $u$ is odd and
$v$ even. The coprime positive integers $(u\pm D^2)/2$ have
product $v^2/2$, so one is a square and one twice a square.
These give the two coordinates with signs chosen to recover $v$.
Both integers are below $3D^2$, giving the bounds.

At $p$ the right side of (1) is integral and $V-V^{-1}$ has
order $-2k$. Thus $P^2\mid RH$ by
$S-S^{-1}=4\sqrt2 RH/Q^2$. Similarly $F^2\mid AB$ by the order
at $q$ in §1. Each power divides a single coordinate. Hence
$$
       P^2<\sqrt3\,Q,\qquad F^2<\sqrt3\,P,\qquad
       F^4<3\sqrt3\, Q .
$$
Since $F\ge7$, we get $Q>F^3$, so $\ell\ge3f+1$ and
$$
                          Q/F^2\ge qF\ge49 .                     \tag{2}
$$

We adapt the [signed trace division](../progression-extension/partial-side.md#1-the-two-factors).
Set
$$
       E=w_i^2-w_j^2+T,\qquad
       C=C_0+C_1\sqrt2=\frac{P^2F^2 E}{R+H\sqrt2}.
$$
The trace of $E$ is six. At the chosen place above $q$ the
unique term of lowest order is $T$, of order $2(\ell-f)$.
At the other place $E$ has order zero by the trace. Since
$R+H\sqrt2$ has orders $2\ell,0$, the orders of $C$ are exactly
zero and $2f$. The factor $P^2$ clears the possible poles of
$E$ at $p$, and the denominator has norm $\pm Q^2$. Thus
$C_0,C_1$ are integers. Both are nonzero since a rational number
or a rational multiple of $\sqrt2$ has equal orders above $q$.

Taking rational coordinates gives
$$
                     RC_0+2HC_1=3P^2F^2 .
$$
As $P^2$ divides $R$ or $H$ and the two are coprime, $P^2$
divides $C_1$ or $C_0$, respectively. But at either real embedding
the two positive terms of $E$ sum to less than
$4+4(z_i^2+z_t^2)/x^2<12$, and the subtracted term is below six.
Also $|R+H\sqrt2|>Q/w_*$ at both embeddings. Consequently
$$
          \max(|C_0|,|C_1|)<12w_* P^2 F^2/Q<P^2
$$
by (2). This contradicts the nonvanishing just proved.

## 3. A diagonal and two choices of sign

Now $i,j$ are the two sides. As $z_i^2+z_j^2=x^2+z_t^2$ and
$z_i,z_j$ are units at $p,q$, both primes admit a square root of
$-1$. Thus $p,q\equiv1\bmod8$ and in particular $q\ge17$.

Use the two further midpoint roots $r_i,r_j$ with
$2r_m^2=z_m^2+z_t^2$ for $m=i,j$. Put
$$
 U=2y_i y_j,\qquad I=Z_i Z_j,\qquad W=\pm2r_i r_j,\qquad
 X=U+I,\qquad Y=U-I .
$$
The sign of $I$ comes from §1. Multiplication gives
$$
 \begin{aligned}
   X&=\frac{x^2}{2}(S+S^{-1}),&
   XY&=x^2(2x^2+z_t^2),\\
   W^2-U^2&=2(z_t^4-x^4),&
   W^2-I^2&=z_t^2(x^2+2z_t^2).
 \end{aligned}                                                    \tag{3}
$$
Indeed $U^2=(x^2+z_i^2)(x^2+z_j^2)$ and
$W^2=(z_t^2+z_i^2)(z_t^2+z_j^2)$.

Since $S$ is a unit at $p$, $P^2\mid X$. Then $p\nmid Y$
because $X+Y=2U$ is a unit at $p$. From $P^4\mid XY$ we get
$P^4\mid X$. At $q$, the order $2\ell$ of $S$ gives $q\nmid X$.
Thus
$$
            D=X/P^4\in\mathbf Z_{>0},\qquad q\nmid D,\qquad
            v_q(Y)=2\ell+2f .                                   \tag{4}
$$

Choose the sign of $W$ so that $W\equiv U\bmod P^4$.
At $q$ write $W\equiv\epsilon U\bmod F^4$ with
$\epsilon=\pm1$. Both assertions follow from (3) since $U$ is
a unit at both odd primes. Define
$$
              L=\begin{cases}
                 W-U & \epsilon=1,\\
                 W+I & \epsilon=-1 .
              \end{cases}
$$
Then $P^4 F^4\mid L$. In the second case $W+I=(W-U)+X$ gives
the $P^4$ and $W+I=(W+U)-Y$ gives the $F^4$ by (4).
In either case $L\ne0$ by (3) and $0<z_t<x$.

We have $X\ge x^2$ by positivity of $S$. Also
$U\le y_i^2+y_j^2<2x^2$, $|W|\le r_i^2+r_j^2<2x^2$ and
$|I|\le(z_i^2+z_j^2)/2<x^2$. In particular
$$
            P^4 F^4\le |L|<4x^2,\qquad
            Q>PF^2/2>F^2,\qquad \ell>2f .                       \tag{5}
$$

## 4. A small integer with a prescribed residue

The ratio $K=S/T$ has orders $2f,-2f$ above $q$ and no other
finite support. Set
$$
          B=K^2+34+K^{-2},\qquad h=\frac{B L}{X}.
$$
We first prove that $h$ is an integer. The rational number
$F^4B$ is integral by the orders of $K$. In
$\mathbf Z[\sqrt2,1/q]$ we have
$$
       S+S^{-1}=\frac{2P^2D}{Q^2},\qquad
       T+T^{-1}+6=\frac{4XY}{x^4}=\frac{4DY}{Q^4}.
$$
Reducing modulo $D$ gives $S^2\equiv S^{-2}\equiv-1$ and
$T^2+T^{-2}\equiv(-6)^2-2=34$. Thus
$K^2+K^{-2}\equiv-34$, so $D\mid F^4B$ in $\mathbf Z$ because
$q\nmid D$. Now
$$
                    h=\frac{F^4B}{D}\,\frac{L}{P^4F^4}
                        \in\mathbf Z .
$$
Moreover $S+S^{-1}=2X/x^2<6$ and
$T+T^{-1}=2+4z_t^2/x^2<6$. Thus
$K+K^{-1}<(S+S^{-1})(T+T^{-1})<36$, giving
$$
             B=(K+K^{-1})^2+32<1328,\qquad |h|<5312 .            \tag{6}
$$

Finally work at the chosen place above $q$, with $v(q)=1$.
By (4)–(5), $v(Y)=2\ell+2f\ge4f+4$ since $\ell-f\ge2$.
Thus $L\equiv W-\epsilon U\bmod q^{4f+4}$ in either case.
Also $W+\epsilon U\equiv\epsilon X\bmod q^4$ since $2U=X+Y$.
Using (3), $q\nmid X$, $v(z_t^4)=4f$ and $v(x^4)\ge4f+4$,
we obtain
$$
     \frac L X\equiv
     \frac{2(z_t^4-x^4)}{X(W+\epsilon U)}
     \equiv 2\epsilon\left(\frac{z_t^2}{X}\right)^2
                                     \pmod{q^{4f+4}} .
$$
As $v(B)=-4f$, multiplication by $2B$ gives
$$
                2h\equiv\epsilon B(2z_t^2/X)^2\pmod{q^4}.
$$
But
$$
      \frac{2z_t^2}{X}
       =\frac{T+T^{-1}-2}{S+S^{-1}}
       =K\,\frac{(1-T)^2}{1+S^2}.
$$
The last fraction is one modulo $q^4$ since
$v(T)=2(\ell-f)\ge4$ and $v(S)=2\ell$. Also
$BK^2=1+34K^2+K^4\equiv1\bmod q^4$ since $v(K)=2f$.
We conclude that
$$
                          2h\equiv\epsilon\pmod{q^4}.
$$
The integer $2h-\epsilon$ is odd, hence nonzero. By (6) its
absolute value is below $10625$, whereas $q^4\ge17^4=83521$.
This final contradiction proves the theorem. $\square$
