# The square axis at a balanced edge with opposite corner signs

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

## 1. Statement

Use a primitive proper grid of positive squares, with center root
$e$ and entries $e^2(1+ma+nb)$ for $m,n=-1,0,1$. Put $c=a+b$,
$d=a-b$. For $j=a,b,c,d$ write $e x_j,e y_j$ for the integer
roots at $1+j,1-j$, signed to be $1\bmod4$, and use
$$
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2,\qquad
 Z_j^2=R_j+\mathrm i j,\qquad R_j=x_jy_j .
$$
A sign $+$ or $-$ means a Gaussian pole or zero of $Z_j$ of
order $l$ at a chosen place over $q^l\parallel e$. The entry
zero means a unit at both places. Orient the chosen places
positively at $a$.

Suppose that the prime powers in $e$ have these rows, with
$\epsilon=\pm1$.

| Block | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|
| $P=p^k$ | $+$ | $-$ | $\epsilon$ | $0$ |
| $X$ | $+$ | $-$ | $-\epsilon$ | $-\epsilon$ |
| $Y_1$ | $+$ | $+$ | $\epsilon$ | $-\epsilon$ |
| $Y_2$ | $+$ | $+$ | $-\epsilon$ | $\epsilon$ |

Thus $e=PXY_1Y_2$. In the one-balanced notation this is $m=3$,
with missing direction $(+,-,\epsilon,\epsilon)$, $X=Q_c$ and
$Y=Y_1Y_2=Q_aQ_b$.

**Theorem.** If the two $Y_i$ are each a single prime power,
the product $L_b$ of the two outer root gcds at $1\pm a$ is
nonsquare. The exponents and the number of primes in $X$ are
unrestricted. For several primes in either $Y_i$ it suffices to
assume the common sign condition in §2 for that block.

The proof uses a disk for one sign at $p$ and a degree-13
polynomial for the other. The polynomial gives $P\le4183$.
A separate finite calculation in the same disk finishes the proof.

## 2. Circle factors and local signs

The center root is odd, since an even $e$ forces both roots
of every opposite pair to be even. All integer roots are odd
by the pair sum $2e^2\bmod4$. All primes of $e$ split by the
pole at $a$. Hence $e\equiv1\bmod4$. Each $Z_j$ has norm one
and is $1\bmod4$ at two. Indeed its real part is odd, so its
imaginary part is divisible by four by the norm equation modulo
eight. The two parts sum to $x_j\equiv1\bmod4$.

Choose primitive Gaussian integers $\rho,\theta,\xi,\upsilon$
with respective norms $P,X,Y_1,Y_2$ and odd real parts, using
the conjugates of the chosen poles. Write
$$
 \lambda=\rho/\bar\rho,\qquad w=\theta/\bar\theta,\qquad
 u=\xi/\bar\xi,\qquad v=\upsilon/\bar\upsilon .
$$
The orders in the table give
$$
 Z_a=\lambda wuv,\qquad Z_b=uv/(\lambda w),\qquad
 Z_c^\epsilon=\lambda u/(wv),\qquad Z_d^\epsilon=v/(wu).
 \tag{1}
$$
There can be no other poles since $eZ_j$ is integral. Reduction
modulo four fixes the units since all four ratios are one there.

Assume $L_b$ square. We give the square root argument to include
the deficient slot. Put $M=e(x_c+x_d+\mathrm i(x_c-x_d))/2$ and
define $N$ by replacing both $x$'s by $y$'s. Their norms are
$(ex_a)^2,(ey_a)^2$. The gcd of the coordinates of $M$ is odd
and is the gcd of the three integer roots on the first progression.
Indeed it is the gcd of its two endpoint roots, and its square
divides the square of the middle root by the progression equation.
The corresponding statement holds for $N$. After dividing by these
gcds the two primitive Gaussian integers have square norm and odd
real part. They are squares by unique factorization, since their
conjugates are coprime to them and the possible units are $\pm1$.
Thus $MN$ is a Gaussian square. Its square root has odd norm
$|e^2R_a|$, which is $1\bmod4$ as a Gaussian norm. Since
$e^2 R_a\equiv1\bmod4$, this gives $R_a>0$.
Now
$$
 MN/e^2=\Re(Z_c Z_d)+\mathrm i(R_c-R_d)/2 .
$$
Adding and subtracting the coordinates of its Gaussian rational
square root gives rational numbers $h_+,h_-$ with
$$
 h_\pm^2=R_a\pm(R_c-R_d)/2,\qquad
 h_\epsilon h_{-\epsilon}=\eta\Re(Z_c Z_d),\qquad \eta=\pm1 .
$$
Both $eh_\pm$ are odd integers and both signs may be chosen
independently, allowing $\eta$ to vary.

At a chosen pole over a full prime, $R_j\sim n_j\mathrm i j$
where $n_j$ is its row sign and $\sim$ means a ratio reducing to one.
Indeed one term of $2R_j=Z_j^2+Z_j^{-2}$ dominates. At $p$ the
same holds for the three ordinary slots, with $d,R_d$ integral
and $a\sim b\sim c/2$. Consequently
$$
 h_\epsilon/Z_a\equiv\pm1 \quad(Y_1,\ P),\qquad
 h_{-\epsilon}/Z_a\equiv\pm1 \quad(Y_2)
$$
at the respective chosen places, by comparing their squares.
Choose the two roots to give **negative** signs on $Y_1,Y_2$
respectively. This is the common sign condition when a block
has more than one prime. Only the sign of $h_\epsilon/Z_a$ at
$p$ remains to be determined.

## 3. A disk and the coherent sign at the balanced prime

First, $d=a-b$ is integral at the chosen pole of $\lambda$.
Using $2\mathrm i d=Z_a^2-Z_a^{-2}-Z_b^2+Z_b^{-2}$ gives
$(uv)^4=Z_a^2 Z_b^2\equiv-1\bmod\bar\rho^2$.
Write $\xi\upsilon=r+\mathrm i s$. Then
$$
 P^2\mid(r^2-s^2-2rs)(r^2-s^2+2rs).
$$
Indeed the rational integer on the right is $\Re((\xi\upsilon)^4)$.
It is divisible by both $\bar\rho^2$ and its conjugate. The factors
cannot both vanish modulo $p$ since $p\nmid Y$, and neither is zero
over the integers. Bounding the factor divisible by $P^2$ gives
$$
                   P^2<\sqrt2\,Y .                              \tag{2}
$$

Take $\mu=1$ for $\epsilon=1$ and $\mu=\mathrm i$ otherwise.
Put
$$
 \alpha=-\lambda^2u^2/\mu,\qquad
 \beta=-\epsilon\eta\lambda v^2/\mu,\qquad
 S=-(\alpha h_\epsilon+\beta h_{-\epsilon})/Z_a,\qquad
 z_0=(S-\alpha-\beta)/2 .
$$
Then $S^2=\alpha^2+\beta^2+2$. In detail, by $2a=c+d$,
$$
 h_\epsilon^2-Z_a^2=\epsilon(Z_c^{-2\epsilon}-Z_d^{2\epsilon})/2 .
$$
Exchanging $c,d$ gives the other difference. By (1) the two
diagonal terms in $S^2$ exceed $\alpha^2,\beta^2$ respectively
by $(1-\lambda^2/w^4)/2$, and the cross term is $1+\lambda^2/w^4$.
Since $\alpha^2,\beta^2$ have distinct supports we have
$|S|<2$ and $|z_0|<2$.

At a pole of $\alpha$ in $Y_1$, $S/\alpha$ reduces to one by
the chosen sign. The other summand is integral since $eh_{-\epsilon}$
is integral and $Z_a$ has the full pole. Thus $S-\alpha$ is
integral by $(S-\alpha)(S+\alpha)=\beta^2+2$. The same holds for
$S-\beta$ on $Y_2$. At two $z_0$ is integral since the $h$'s
are odd and $Z_a\equiv1\bmod2$. The square equation for $S$
rules out every other pole outside $p$. At the pole of $\lambda$
the orders of the poles of $\alpha,\beta$ are $2k,k$. Hence
$\bar\rho^2 z_0$ is integral. If the sign at $p$ is negative then
$S/\alpha$ again reduces to one. The pole of $S+\alpha$ has order
$2k$, so $S-\alpha$ is integral even here and $\bar\rho z_0$ is
integral.

Let $j=1$ for the negative sign and $j=2$ for the positive sign.
Set $D_0=P^j$, $t_0=z_0\bar z_0$ and
$$
 g=\Re z_0-t_0 z_0,\qquad N_0=D_0^2 g .
$$
The numbers $D_0 z_0,D_0t_0$ are integral, so $N_0$ is a Gaussian
integer. The squared sum and its conjugate give
$$
 \alpha\beta+2z_0(\alpha+\beta)=1-2z_0^2,\qquad
                  \bar g\alpha\beta=g.                          \tag{3}
$$
If $g=0$ then $z_0=0,\pm1$. Zero forces $\alpha\beta=1$.
For either other value the product has a unique largest pole in
(3) above $p$. Thus $N_0\ne0$. Its quotient by its conjugate is
$\eta\lambda^3u^2v^2$. The reduced numerator of this quotient
has absolute value $P^{3/2}Y$. In particular, with
$h=\gcd(\Re N_0,\Im N_0)$,
$$
 \frac{P^7}{2}<P^3Y^2\le |N_0|^2/h^2,\qquad
                |N_0|^2/P\text{ is an integer square}.         \tag{4}
$$
The first inequality uses (2) and the reduced numerator divides
$N_0/h$. For the square, $N_0/(\rho^3\xi^2\upsilon^2)$ is real
or purely imaginary, and $P^3$ divides $|N_0|^2$.

Since $|g|\le\sqrt{t_0}\max(|1-t_0|,t_0)<8$, the negative sign
would give $P^3<128$ by (4). In fact $2$ is square modulo $p$
by (3) at the zero of $\lambda$, where $\alpha,\beta$ vanish.
Together with splitting this gives $p\equiv1\bmod8$, so $p\ge17$.
We have proved the **positive** sign at $p$.

## 4. A single polynomial

For the rest of the proof put
$$
\begin{gathered}
 x=\mathrm i a,\quad y=\mathrm i b,\quad
 A=R_a,\quad B=-R_b,\quad C=\epsilon R_c,\quad D=\epsilon R_d,\\
 K=2(\Re Z_a)h_\epsilon,\qquad L=2(\Re Z_a)h_{-\epsilon},
 \qquad H=h_\epsilon h_{-\epsilon}.
\end{gathered}
$$
These satisfy
$$
\begin{aligned}
 (A^2,B^2,C^2,D^2)
  &=(1+x^2,1+y^2,1+(x+y)^2,1+(x-y)^2),\\
 K^2&=(1+A)(2A+C-D),\qquad L^2=(1+A)(2A-C+D),\\
 KL&=2(1+A)H,\qquad H^2=A^2-(C-D)^2/4 .
\end{aligned}                                                    \tag{5}
$$
Use the [coefficient file](equal_edge.txt) in the order given by
[the verifier](equal_edge.py). The polynomial is
$$
 F=\sum c_{grsuvij} A^rB^sC^uD^v x^i y^j (1,K,L,H)_g .
$$
In ascending lexicographic order take $(g,r,s,u,v,i+j,j)$
with $0\le g<4$, $r,s,u,v\in\{0,1\}$, $i,j\ge0$, $i+j$ even,
and $r+s+u+v+i+j+[g\ne0]\le13$. The subscript $g$ starts at
zero. Thus $F$ is rational and integral away from $e$.

We verify that $F$ is integral at all full primes and divisible by
$P^4$. At each chosen place write $z=1/x$, $t=y/x$. Put a prime
on each of $A,B,C,D,K,L,H$ to denote multiplication by $z$.
In $z^{13}F$ the term with indices as above therefore contributes
$$
  c_{grsuvij} z^{13-r-s-u-v-i-j-[g\ne0]}
          (A')^r(B')^s(C')^u(D')^v t^j (1,K',L',H')_g .
$$
Write this sum as $f_0+f_1K'+f_2L'+f_3H'$.

At full primes use an indeterminate $T=t$ and expand in
$q=z/[32T(1-T^2)]$. The scale is a unit since all four offsets
have poles of the same order. By (5) the first four scaled variables
are square roots with radicands $z^2$ plus the squares of the
following constant terms.

| Place | $A'$ | $B'$ | $C'$ | $D'$ |
|---|---|---|---|---|
| $X$ | $1$ | $T$ | $-1-T$ | $T-1$ |
| $Y_1$ | $1$ | $-T$ | $1+T$ | $T-1$ |
| $Y_2$ | $1$ | $-T$ | $-1-T$ | $1-T$ |

At $p$ use the unit $T=D+x-y$, since $D^2-(x-y)^2=1$.
Expand in $q=z/(32T)$. Here
$$
 t=1+16(1-T^2)q,\qquad D'=16(1+T^2)q .
$$
The radicands for $A',B',C'$ are $z^2$ plus the respective
squares of $1,t,1+t$, with constant roots $1,1,2$.

The following checks are identities of polynomials in $T$ at
every indicated order. All orders refer to $q$.

* At $X$ every $f_i$ has order at least 13. The three scaled
  factors $K',L',H'$ are integral by (5).
* At $Y_1$ and $p$ put
  $$
    (K')^2=(z+A')(2A'+C'-D'),\qquad J=2(z+A')/K'.
  $$
  The constant root for $K'$ is $-2$ at $Y_1$ and $+2$ at $p$,
  since $2\Re Z_a\sim Z_a$ and the signs of $h_\epsilon/Z_a$
  were determined above. Thus $L'=JH'$. The verifier gives orders
  at least $13,12$ at $Y_1$ for $f_0+K'f_1,f_3+Jf_2$ respectively.
  Here $H'$ is divisible by $z$ since $Z_c Z_d$ is a unit
  and $H=\pm\Re(Z_c Z_d)$. At $p$ both orders are at least 15
  and $H'$ is integral by (5).
* At $Y_2$ exchange $C',D'$, $K',L'$ and $f_1,f_2$ in the
  $Y_1$ check. The same orders $13,12$ hold.

The verifier uses the labels X, Y, Z and p in the order
$X,Y_1,Y_2,P$. Every square root used in a recursion has unit
constant term at the place in question, as does each series
used as a divisor. Thus the finite expansions apply at the actual
point by successive comparison of squares and products modulo
powers of $z$. This proves integrality, and at $p$ gives
$v_p(F)\ge4k$ since $z$ has order $2k$ and $F$ is rational.

## 5. Nonvanishing and size

At three the denominators are units. Every norm-one phase reduces
into a group of order four. By (1) the reductions of $R_a,R_b,R_c$
are the same sign $r$, and $R_d$ is a sign $s$. Also $a,b$ vanish
modulo three. The two values $r\pm(r-s)/2$ must be squares,
forcing $s=1$. If $r=1$ then $K,L$ reduce to $2i,2j$ with
$i,j=\pm1$ and $H$ to $ij$. Indeed $(\Re Z_a)^2=(1+A)/2$.
If $r=-1$ then $K,L,H$ all vanish. The verifier evaluates $F$
at all ten possibilities including both $\epsilon$. Every value
is nonzero modulo three.

All four real parts have magnitude at most one, as do $x,y$.
Also $|K|,|L|\le2\sqrt2<3$ and $|H|\le1$. Since $|a|+|b|<1$,
use $|xy|\le1/4$ whenever $ij>0$. The coefficient sum gives
$$
 4P^4\le4|F|\le1225543005521303,\qquad P\le4183 .
$$

## 6. The small disks

Write $W=\bar\rho^2 z_0$. By §3 and (3),
$$
 W\in\mathbf Z[\mathrm i],\qquad |W|<2P,\qquad
 2W^2\equiv\bar\rho^4\bmod\rho .
$$
With $F_0+\mathrm iG_0=W\rho^2$ and $U=W\bar W$, the integer
in (4) is
$$
              N_0=(P^2-U)F_0-\mathrm i G_0 U .
$$
Up to sign and conjugation take $\rho=r+\mathrm i s$ with $r,s>0$,
$r$ odd and $s$ even. The verifier checks every such primitive
pair whose norm is a prime power in the remaining range.
Modulo $\rho$ the substitution $\mathrm i\mapsto-r/s\bmod P$
is an isomorphism onto $\mathbf Z/P$ by surjectivity and cardinality.
The code enumerates the two possible residues of $W$ when they
exist, keeping one since negation preserves (4). For each imaginary
coordinate it enumerates the corresponding arithmetic progression
of real coordinates in the open disk. Six nonzero norms satisfy
the square test in (4), and none satisfies the other inequality.

With Python 3.14 and python-flint 0.9.0 run the certificate from
this directory with assertions enabled.

~~~sh
python3 -B equal_edge.py
~~~

The first row gives the degree, the two extra orders at $p$, the
coefficient count, the bound for $4|F|$ and the resulting limit
on $P$. The second gives the numbers of disks with roots, points
up to negation, positive square tests and survivors.

~~~
13 2 2232 1225543005521303 4183
138 3424023 6 0
~~~

This excludes the square assumption for the stated signs at
every height. No conclusion for nonsquare $L_b$ is used or proved.
