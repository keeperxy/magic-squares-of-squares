# A common divisor from the aligned determinant

**Proposed theorem, 2026-12-27. AI-generated research, unrefereed.**
The common divisor result applies to arbitrary Gaussian rows. Its
[Hadamard specialization](README.md) compares integers computed
independently from the individual blocks. The arguments here have no
height cutoff.

## 1. Statement

Use the [Gaussian normalization](../four-prime-endpoints/README.md#1-isolating-one-direction)
of a primitive proper grid with center $e^2$. The normalized offsets
are $D_a=a$, $D_b=b$, $D_c=c=a+b$, $D_d=d=a-b$. Use signed roots
$x_j,y_j$ of $1+D_j,1-D_j$ that are $1\bmod4$ at 2 and put
$$
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2,\qquad
 W_j=Z_j^2=R_j+\mathrm iD_j,\qquad R_j=x_jy_j .
$$
For each of the 16 signs $s=(s_a,s_b,s_c,s_d)$ put
$$
 U_s=\prod_j Z_j^{s_j}=\frac{\gamma_s}{\bar\gamma_s},
 \qquad M_s=\mathrm N\gamma_s,\qquad
 K_s=\Re\gamma_s^4,\qquad K_s^\epsilon=\Re\gamma_s^2+\epsilon\Im\gamma_s^2
 \quad(\epsilon=\pm1).
$$
Here $\gamma_s$ has coprime coordinates and odd real part. We have
$K_s=K_s^+K_s^-$, with relatively prime factors. A direction identifies
$s,-s$. Its parity is the product of the four signs.

Write $L$ for the product of the four **outer progression gcds**.
In the array with squares $e^2(1+ma+nb)$, $m,n=-1,0,1$, take the
gcd of the three integer roots along each of $m=\pm1$ and $n=\pm1$.
Write $g_j=\gcd(ex_j,ey_j)>0$ for the four central pair gcds.
For a nonzero integer $k$ put
$$
 d_3(k)=\prod_{q\equiv5,7\bmod12} q^{v_q(k)}
$$
over primes $q$, retaining the full powers at which 3 is a nonsquare.

**Theorem.** For any three distinct directions $s,t,u$ of one parity,
$$
 \gcd(K_s,K_t,K_u)=L .
 \tag{1}
$$
In each parity, at most one direction has $v_q(K_s)>v_q(L)$ at
any prime $q\mid L$. Moreover, for **every** $s$,
$$
 d_3(K_s)=d_3(L).
 \tag{2}
$$
There is a signed refinement of (2) in §4. In particular,
$$
 \boxed{g_c\equiv g_d\equiv e\,g_a g_b\pmod3.}
 \tag{3}
$$
Thus $e\equiv1\bmod3$ whenever the center is ordinary, meaning all
its rows are full. No rank or squarefreeness assumption is needed.

## 2. Denominators and a norm identity

For $p^k\parallel e$ choose $\pi_p$ above $p$ with odd real part,
and write $\rho_p=\pi_p/\bar\pi_p$ and $m_{pj}=v_{\pi_p}(Z_j)$.
The [phase factorization](../global-gaussian/one-full.md#1-normalization)
gives $Z_j=\prod_p\rho_p^{m_{pj}}$. Indeed, both sides are $1\bmod4$
at 2. For the left side use $x_j^2+y_j^2=2$ and $x_j,y_j\equiv1\bmod4$
to obtain $8\mid x_j-y_j$. Choose $\gamma_s$ by taking powers of
$\pi_p$ or its conjugate according to the sign of $m_p\cdot s$.
Then
$$
 M_s=\prod_{p\mid e}p^{|m_p\cdot s|},\qquad
 T_s=U_s^2=\prod_jW_j^{s_j},\qquad H_s=\Re T_s=K_s/M_s^2 .
$$
Since $\gamma_s$ and its conjugate are coprime, $K_s$ is prime
to $M_s$. Both $K_s^\epsilon$ are $1\bmod4$, and no odd prime
can divide both coordinates of $\gamma_s^2$. These observations also
give nonvanishing. The center root is odd and has only split prime
divisors. At each center prime at least three indices have magnitude
$k$. Thus $m_p\cdot s=0$ is possible only at a full row, since the
sum of three signed copies of $k$ has magnitude at least $k$.

Take $t=(s_a,s_b,-s_c,-s_d)$ and set
$$
 X=\Re(U_sU_t),\qquad Y=\Re(U_s/U_t).
$$
The [aligned determinant](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions)
and the cosine addition law give
$$
 w^2=4X^2+Y^2-1=3X^2+H_sH_t,\qquad w\in\mathbb Q .
 \tag{4}
$$
For clarity, $U_sU_t=W_a^{s_a}W_b^{s_b}$ and
$U_s/U_t=W_c^{s_c}W_d^{s_d}$. In the two pairs,
$$
 a^2+2s_a s_b X ab+b^2=1-X^2,\qquad
 c^2+2s_c s_d Y cd+d^2=1-Y^2 .
 \tag{5}
$$
The right sides are nonzero since the absolute offsets are distinct.
Divide the two forms by their respective right sides, express both in
$a,b$ and subtract. The vector $(a,b)$ is isotropic for the difference,
so its negative determinant is a rational square. Multiplication by
$(1-X^2)(1-Y^2)$, itself a square, gives $4X^2+Y^2-1$. Finally
$X^2+Y^2-1=H_sH_t$. This argument works even if a vertex is a unit.

## 3. Where the common factors occur

First let $q$ be a prime with $(3/q)=-1$ dividing $K_s$.
Then $U_s$ has integral coordinates at $q$ and $q\mid H_s$.
If $q\mid M_t$ it is split, and $X$ has pole order $v_q(M_t)$
since $U_s$ is a unit in both split components. Hence
$H_sH_t/X^2$ vanishes modulo $q$, contradicting (4) after division
by $X^2$. Otherwise $X,Y$ are integral, so (4) gives $X=0$ and
$Y^2=1$ in the residue field.

If $q\mid e$, its row is full by §2. Multiplying the second identity
of (5) by $e^4$ forces $e^2(c+d)$ or $e^2(c-d)$ to vanish
modulo $q$, impossible for a full row. Thus $q\nmid e$. Now (5)
implies $a^2+b^2=1$ and $c=\pm d$ modulo $q$. One of $a,b$
is zero and the other is $\pm1$. This means exactly that $q$
divides an outer progression gcd.

For (1), neither 2 nor 3 divides any $K_s$. At 3 every norm-one
unit has fourth power one, so $U_s^2$ is real and nonzero there.
Let $q$ divide three $K_s$ in one parity. Among those three directions
there are two paired as in (4), up to inversion. For these two,
$U_s^2,U_t^2$ reduce to $\pm\mathrm i$, using the norm-one group
over the residue field, including in the split case. As
$(U_sU_t)^2=U_s^2U_t^2$ and $(U_s/U_t)^2=U_s^2/U_t^2$ have
opposite signs, one of $X,Y$ vanishes and the other is $\pm1$.
If $q\mid e$, the row is full by §2. As above, $Y=\pm1$ is
impossible. The alternative $X=\pm1$ in (5) forces $e^2(a+b)$
or $e^2(a-b)$ to vanish, again impossible.

Now $q\nmid e$. For $X=0$ we have already seen that $q\mid L$.
For $X=\pm1$ and $Y=0$, equations (5) give $a=\pm b$ with one of
$c,d$ zero and the other $\pm1$. In particular $a=\pm1/2$.
The third direction $u$ reverses one corner sign and one edge sign
from $s$. Its edge pair product is still $\pm\mathrm i$, but its
corner pair product is $\pm W_a^{\pm2}$ since the original corner
product was $\pm1$. This has nonzero imaginary coordinate because
$a^2=1/4$ and $R_a^2=3/4$. Thus $U_u^2$ has nonzero real coordinate,
a contradiction. This proves that every common prime divides $L$.

It remains to compare orders. Suppose $q\mid L$. An odd prime
cannot divide two different outer gcds, since one of $a,b$ is
zero and the other $\pm1$ modulo $q$. The prime is away from $e$
by primitivity and away from 3 since the remaining opposite line
has square entries $2e^2\bmod q$. Put $h=v_q(L)$. Let $o$ be
the zero offset modulo $q$, and let $m,l,n$ be the other three
slots, with $m$ the other corner. Write $t_j=\pm1$ for their
residues. For $j=m,l,n$ we have
$$
 D_j=t_j\bmod q^{2h},\qquad
 r_j=R_j/q^h\in\mathbf Z_q,\qquad
 2r_m^2=r_l^2+r_n^2\bmod q .
$$
In fact the three disappearing roots have minimum order $h$,
their partners are units, and $R_j^2=1-D_j^2$ agrees with
$2(1-t_jD_j)$ modulo $q^{4h}$. This proves the conic equation
since $2t_m D_m=t_l D_l+t_n D_n$. The three $r_j$ do not all
vanish modulo $q$.

We have $D_o\equiv0\bmod q^{2h}$ and $W_o\equiv w_o\bmod q^{2h}$
for a sign $w_o$. Expanding $T_s$ to first order gives
$$
 T_s \equiv \mathrm i\theta_s
 \left(1-\mathrm i q^h\sum_{j=m,l,n}s_jt_jr_j\right)\pmod{q^{2h}},
 \qquad \mathrm i\theta_s=w_o\prod_{j=m,l,n}\mathrm i s_jt_j .
 \tag{6}
$$
Thus $v_q(K_s)\ge h$. Strict inequality requires a signed sum
of $r_m,r_l,r_n$ to vanish modulo $q$. Eliminating $r_m$ gives
$r_l^2\pm4r_l r_n+r_n^2=0$, impossible when $(3/q)=-1$ by
the discriminant 12. Even for a split value of 3, two distinct
directions of the same parity cannot give vanishing signed sums.
The triples of signs are different up to negation. Two such
equations would force one coordinate zero and the other two equal
up to sign, contradicting the conic. This proves (1) and (2).

## 4. The two factors and reduction at three

For $q\mid d_3(L)$ let $w_o=R_o\bmod q$ as above. Define
$A_\delta$ to be the product of $q^h$ where $a=0$ and
$\delta=-w_a b\bmod q$, and $B_\delta$ the product where $b=0$
and $\delta=w_b a\bmod q$, for $\delta=\pm1$. The capital letters
in this section refer only to this partition of $d_3(L)$.

If $T_s\equiv\mathrm i\theta_s\bmod q$, then
$\Re U_s=\theta_s\Im U_s\bmod q$. Thus the factor $K_s^\epsilon$
vanishes exactly when $\epsilon=-\theta_s$. Inserting the signs
from (6) in (2) yields the refinement
$$
 \boxed{d_3(K_s^\epsilon)=
 A_{\epsilon s_b s_c s_d} B_{\epsilon s_a s_c s_d}.}
 \tag{7}
$$

For any signed integer $k\equiv1\bmod4$ prime to 3, quadratic
reciprocity gives
$$
 k\equiv(-1)^{\Omega(d_3(k))}\pmod3
$$
where $\Omega$ counts primes with multiplicity. Indeed
$(3/q)=(-1/q)(q/3)$ and the sign of $k$ compensates for the
product of the $(-1/q)$. This applies to every $K_s^\epsilon$.

All normalized offsets vanish modulo 3 by the two square conditions
$1\pm D_j$. Changing just $s_j$ multiplies $U_s\bmod3$ by
$W_j^{-s_j}\equiv R_j=\pm1$ and preserves $M_s\bmod3$ because
all prime exponent parities in $M_s$ are unchanged. Hence it also
multiplies $K_s^\epsilon\bmod3$ by $R_j$. By (7), with
$\alpha=(-1)^{\Omega(A_+ A_-)}$ and $\beta=(-1)^{\Omega(B_+ B_-)}$,
$$
 R_a\equiv\beta,\qquad R_b\equiv\alpha,\qquad
 R_c\equiv R_d\equiv\alpha\beta\pmod3.
$$
Finally $R_j\equiv e/g_j\bmod3$. Indeed the primitive Gaussian
parameter for $Z_j$ has norm $\prod p^{|m_{pj}|}=e/g_j$
by the [valuation formula](../prime-support/block-balance.md#3-exact-local-valuation-spectrum).
Its fourth power modulo 3 equals its norm by Frobenius, and its
norm squared is one modulo 3. The displayed relations give (3).

In particular, at an ordinary center both $A_+ A_-$ and $B_+ B_-$
have an even number of prime factors with multiplicity. The products
of the two outer gcds in each axis, with their signs chosen to be
$1\bmod4$, are therefore both $1\bmod3$.

The determinant in (4) is [Long's aligned determinant][pairs].
The use of its value 3 at special reductions also occurs in the
[separate-squares argument](../paired-wide/factors.md#2-local-consequences-and-common-signs).
Here the nontrivial common factors are kept, with their exact
orders, in all directions at once.

[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md#1-two-determinant-tests
