# A large corner cannot share all its powers at three primes

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

Take a primitive magic square of nine distinct positive integer
squares. In [coefficient order](README.md) let $x=c$ or $d$
be one of the two largest corner roots. Label its neighbors
$z_1,z_2$ and its opposite $z_3$. Put $G_i=\gcd(x,z_i)$ and
$G=G_1G_2G_3$.

**Theorem.** If $G=x$ then $x$ has **at least four distinct
prime divisors**. In particular a squarefree $x=pqr$ has a prime
that divides none of the other three corner roots. There is no
restriction on the exponents in the theorem.

An intermediate conclusion needs no bound on the number of primes.
If $G=x$, at least one line must carry two primes at which
the two remaining lines give **different relative signs**.
We define the signs in §1. The argument uses only the seven
incident roots through §3. The two other midpoints enter once,
for a diagonal carrying two prime powers in §4.

## 1. Orienting the three lines

Write
$$
    x^2+z_i^2=2y_i^2,\qquad
    z_1^2+z_2^2=x^2+z_3^2<2x^2,\qquad
    w_i=(Z_i+\sqrt2 y_i)/x,\quad Z_i=\pm z_i .
$$
All $w_i$ are positive of norm $-1$. Changing $Z_i$ to $-Z_i$
inverts $w_i$. Each $w_i$ and its inverse are below
$w_*=\sqrt2+\sqrt3$. Both values for $i=3$ are below
$\lambda=1+\sqrt2$. The [basic facts](README.md#2-a-signed-norm-at-a-corner)
give odd roots, pairwise coprime $G_i$ and split primes at $x$.

Assume $G=x$. At any prime power $P=p^a\parallel x$ there is a
unique $t$ with $P\mid G_t$. At a place above $p$ the order of
$w_t$ is zero and those of $w_i,w_j$ on the two remaining lines
are $a$ or $-a$. At the conjugate place the orders are negated.
All other finite places away from $x$ have order zero. Thus the
relative sign of the two orders, equal or opposite, does not
depend on the place above $p$.

Suppose each nontrivial $G_t$ has a constant relative sign.
We may invert individual $w_i$ so that either all pairs at
their respective primes have equal orders or all have opposite
orders. Indeed draw one edge $ij$ for each nonempty condition.
On a forest the signs can be chosen successively for either
prescription. On a triangle the product of the three signs
is invariant. Choose the all-equal prescription for product
$+1$ and the all-opposite prescription for product $-1$,
first fitting two edges, which forces the third.

The all-equal case is impossible by the
[alignment obstruction](README.md#4-how-much-alignment-is-possible).
In the all-opposite case $w_1w_2w_3$ is a positive unit of norm
$-1$ in $\mathbf Z[\sqrt2]$. The next argument rules this out.

## 2. The product of the three elements is never a unit

This assertion needs no gcd assumption. Put $u_i=z_i/x$.
Cauchy–Schwarz and the arithmetic-geometric mean give
$$
 \prod_{i=1}^2 \max(w_i,w_i^{-1})
   =\prod_{i=1}^2(\sqrt{1+u_i^2}+u_i)
   \le\left(\sqrt{1+(u_1^2+u_2^2)/2}+
                     \sqrt{(u_1^2+u_2^2)/2}\right)^2<\lambda^2 .
$$
Thus $h=w_1w_2w_3$ and $h^{-1}$ are below $\lambda^3$.
If it were a unit we would have $h=\lambda^{\pm1}$ and hence
$h^2+h^{-2}=6$.

Set $S=w_1w_2$ and $V=w_1/w_2$. The identity
$w_i^2+w_i^{-2}=2+4z_i^2/x^2$ and the corner equation yield
$$
 \begin{aligned}
 (S+S^{-1})(V+V^{-1})
   &=6+w_3^2+w_3^{-2}\\
   &=h^2+h^{-2}+h^2/S^2+S^2/h^2\\
   &=(S+S^{-1})(h^2/S+S/h^2).
 \end{aligned}
$$
Since $S>0$, cancellation gives $V=h^2/S$ or $V=S/h^2$.
Thus $w_1=h$ or $w_2=h$, which forces $z_1=x$ or $z_2=x$,
a contradiction. This proves the intermediate conclusion.

## 3. A bound for one prime power on a line

Continue to suppose $G=x$. Let $P=p^a\parallel x$ divide
$G_t$ and orient the other two elements $w_i,w_j$ to have
equal orders above $p$. Write $V=w_i/w_j$, $S=w_iw_j$.
Let $B$ be the product of the prime powers of $G_t$ where
the orders of $w_i,w_j$ are opposite, possibly $B=1$. Then
$$
                          D=G_iG_j B^2
$$
is the denominator of $V$. In fact its two orders at each
prime are $\pm v_r(D)$, and $p\nmid D$.

The two corner identities from [the two primitive lines](../full-double-support/README.md#1-the-two-primitive-lines)
apply here. If $t$ is a side choose $i$ the other side and
$j=3$. We have
$$
 \begin{aligned}
 (S-S^{-1})(V-V^{-1})&=6-w_t^2-w_t^{-2} &&(t\text{ a side}),\\
 (S+S^{-1})(V+V^{-1})&=6+w_t^2+w_t^{-2} &&(t=3).
 \end{aligned}
$$
The right side is integral at $p$ and the first factor has
order $-2a$. Thus the second factor has order at least $2a$.

Write $DV=C+E\sqrt2$ with coprime integer coordinates, as at
each prime of $D$ one of the two orders is zero. We have
$C^2-2E^2=D^2$, $D<C<5D$, since $V\ne1$ by distinctness
and $V+V^{-1}<w_*^2+w_*^{-2}=10$. Also $C$ is odd and $E$
is even. If $t=3$ we have $P^2\mid C$. For a side we have
$P^2\mid E$ and can take advantage of the square in the norm.
The positive coprime integers $(C+D)/2,(C-D)/2$ have product
$E^2/2$. One is $U^2$ and the other $2W^2$ for coprime positive
integers $U,W$. Hence $E=\pm2UW$ and $U,W<\sqrt{3D}$.
The whole prime power $P^2$ divides one of them. We have proved
$$
       P^4<3D\quad(t\text{ a side}),\qquad
       P^2<5D\quad(t=3).                                       \tag{1}
$$

## 4. Counting the prime powers

Suppose $x$ has at most three distinct prime divisors.
By §§1–2 some $G_t$ carries two powers $P,Q$ with opposite
relative signs. It cannot carry all of $x$, since $z_t$ is a
distinct positive integer below $\sqrt2 x$. So $x=PQR$ where
$P,Q,R$ are powers of three distinct primes, $G_t=PQ$ and
$G_u=R$ on one other line. The last gcd is one.

If $t$ is a side, applying (1) at its two powers gives
$$
                  P^4<3RQ^2,\qquad Q^4<3RP^2 .
$$
Multiplication gives $PQ<3R$. If $u$ is a side this gives
$R^4<3PQ<9R$, impossible since $R\ge7$. If $u$ is the
diagonal, $R^2<5PQ<15R$. Yet each prime of the diagonal
gcd sees $-1$ as a square by $z_1^2+z_2^2=x^2+z_3^2$, and
also sees 2 as a square. Thus $R\ge17$, again impossible.

It remains that $t=3$ and $u$ is a side. Then $R^4<3PQ$.
Let $r_i$ be the two remaining midpoint roots,
$2r_i^2=z_i^2+z_3^2$ for $i=1,2$. Put
$$
    U=2y_1y_2,\qquad I=Z_1 Z_2,\qquad W=\pm2r_1r_2 .
$$
Choose $Z_1,Z_2$ so $w_1,w_2$ have opposite orders over the
prime of $P$, hence equal over that of $Q$. We have
$$
 \begin{gathered}
    (U+I)(U-I)=x^2(2x^2+z_3^2),\\
    W^2-U^2=2(z_3^4-x^4),\qquad W^2-I^2=z_3^2(x^2+2z_3^2).
 \end{gathered}
$$
Since $2(U+I)=x^2(S+S^{-1})$ for $S=w_1w_2$, $U+I$ vanishes
modulo the prime of $P$ but is a unit at the prime of $Q$.
Also $U$ is prime to $PQ$. The first identity now gives
$P^4\mid U+I$ and $Q^4\mid U-I$.

Choose the sign of $W$ so $P^4\mid W-U$. At the other
prime we have $Q^4\mid W-U$ or $Q^4\mid W+U$. In the first
case $(PQ)^4\mid W-U$. In the second case $(PQ)^4\mid W+I$
by adding $U+I$ to $W-U$ and subtracting $U-I$ from $W+U$.
Neither multiple is zero by the displayed identities and
$0<z_3<x$. Since $|W|,U<2x^2$ and $|I|<x^2$, this gives
$(PQ)^4<4x^2$ and $PQ<2R$. Now $R^4<6R$ is impossible,
which completes the proof.
