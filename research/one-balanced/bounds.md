# Sizes and counts with a single balanced prime

**AI-generated proposed proof, 2026-12-27. Unrefereed.** Suppose
the balanced block consists of one prime power $P=p^k$ and there
are exactly three full directions, all of the same parity. Their
prime powers and numbers of primes are unrestricted. For the
primitive proper grids of [the edge](edge.md) or
[the corner](corner.md) we obtain
$$
 \begin{array}{c|c|c}
 \text{omission}&\text{center root}&\text{number with }e\le H\\ \hline
 \text{corner}&e>P^5/2&H^{1/5+o(1)}\text{ at most}\\
 \text{edge}&e>P^{13/4}/4&H^{4/13+o(1)}\text{ at most}.
 \end{array}
$$
In the edge case with positive relative corner sign at $p$ one
can replace $13/4$ by $21/4$ and $4/13$ by $4/21$.

## 1. Indexing the comparisons

Use the positive ordinary offset multipliers in
[the local table](../global-gaussian/midpoint.md#a-linear-factor-with-an-integer-quotient).
Thus after choosing the axes the omission is $b$ with multipliers
$1,1,1$ on $a,c,d$, or $d$ with multipliers $1,1,2$ on $a,b,c$.
Write $o$ for the omitted slot. Let $s_*$ be the missing full
direction of the common parity. For this note orient all four
full directions positively at $o$. Index the occupied directions
by the three ordinary slots $i$. Direction $i$ agrees with $s_*$
at $o,i$ and disagrees at the other two slots. Let $Q_i$ be its
rational block product.

For the balanced row $r$, put $m=|r\cdot s_*|$. When $m=3$ orient
$r$ so it agrees with $s_*$ on the ordinary slots. When $m=1$
orient it so it agrees at a single slot $z$ and disagrees at the
other two. This latter choice makes $r$ the restriction of the
full direction $z$.

For a pair $i,j$ of ordinary slots put $\lambda=r_i r_j$. Write
$D_{ij}$ for the product of those $Q_f$ whose row has sign
product different from $\lambda$ at $i,j$. Thus
$$
 \begin{array}{ll}
 m=3: &D_{ij}=Q_iQ_j,\\
 m=1,\ \{z,i,j\}\text{ all distinct}:&
 D_{zi}=Q_j,\quad D_{zj}=Q_i,\quad D_{ij}=Q_i Q_j.
 \end{array}                                                       \tag{1}
$$

For equal multipliers the [linear factor comparison](../global-gaussian/midpoint.md#a-linear-factor-with-an-integer-quotient)
gives
$$
 \lambda=1\ \Longrightarrow\ P^4<2D_{ij},\qquad
 \lambda=-1\ \Longrightarrow\ P^2<\sqrt2 D_{ij}.                  \tag{2}
$$
Indeed the Gaussian integer in that comparison is $\gamma^2$
with $\mathrm N\gamma=D_{ij}$, since all other rows are full.
For $\lambda=1$ the prime power $P^2$ divides the real or imaginary
part of $\gamma^2$. Writing $\gamma=x+\mathrm i y$, the factors are
$x\pm y$ or $2,x,y$ and coprimality at $p$ gives the whole
power in one factor. For $\lambda=-1$ use the sum or difference
of the coordinates of $\gamma^2$.

For different multipliers we have
$$
                          P<3D_{ij}^2.                             \tag{3}
$$
Indeed, the same comparison of leading terms gives
$\rho(\gamma)^4\equiv\pm 2$ or its inverse modulo $\pi_p^{2k}$.
Conjugate $\gamma$ if needed. The nonzero Gaussian integer
$\gamma^4\pm2\bar\gamma^4$ has absolute value less than
$3D_{ij}^2$ by coprimality of $\gamma,\bar\gamma$ and $D_{ij}>1$,
while $|\pi_p^{2k}|=P$.

## 2. A stronger estimate at the remaining block

Use the pair products from the missing direction and direction
$f$, with $f=z$ when $m=1$. Put $Q=Q_f$. In the notation of
[the unequal pole calculation](../four-prime-endpoints/effective.md#5-three-full-directions-and-one-midpoint),
write $Z=\beta_P^2$ with $\beta_P$ oriented according to $r$.
Up to signs and inversion the products are $CZ,DZ^2$ with
$$
   C=\pm\beta_Q^4,\qquad
   D=\begin{cases}\pm\beta_Q^4&m=1,\\
                   \pm\beta_Q^{-4}&m=3 .
     \end{cases}
$$
Indeed the powers of $\beta_P$ in the two vertices are $-1,3$
for $m=1$ and $3,-1$ for $m=3$. Take the product and quotient,
inverting the quotient in the first case. Thus $L=C^2/D$
has exponent 4 on $\beta_Q$ for $m=1$ and 12 for $m=3$.
In particular for $m=1$ the cited bound (6) gives
$$
                              P\le33 Q_z^4.                         \tag{4}
$$

If the pairing is aligned, meaning the pairs are the two corners
and the two edges, there is a further gain. The two real parts
are $x=\Re(CZ)$ and $y=\Re(DZ^2)$, with the larger pole in $y$.
The determinant square is
$$
         w^2=a_0^2 y^2+b_0 x^2-1,\qquad
         (a_0,b_0)=(1,4)\text{ or }(2,1).
$$
Choose $Z$ with a pole of order $2k$ and $w/y$ reducing to $a_0$.
Then $w-a_0 y$ is integral there since $w+a_0 y$ has pole order
$4k$. In fact
$$
 \frac{x^2}{y}\equiv\frac L2,\qquad
 \frac{w+a_0y}{y}\equiv 2a_0,\qquad
 4a_0(w-a_0 y)\equiv b_0 L\pmod{\pi_p^{4k}}.
$$
For the first congruence expand
$(C^2 Z^2+2+C^{-2}Z^{-2})/(2DZ^2+2D^{-1}Z^{-2})$.
For the third divide $b_0 x^2-1$ by $w+a_0 y$.
There is no term of relative order $2k$ in this calculation.
The [denominator clearing and absolute bound](../four-prime-endpoints/effective.md#5-three-full-directions-and-one-midpoint)
therefore give
$$
          P^2\le33 Q^4\quad(m=1),\qquad
          P^2\le33 Q^8\quad(m=3).                                 \tag{5}
$$
Explicitly, $Q^4$ clears $w-a_0y$ by integrality at $p$ and the
determinant equation elsewhere. To clear $L$ too, multiply by
the appropriate Gaussian factor of norm $Q$ to power 8 in the
second case only. The difference in the last congruence is
nonzero because $L$ is nonreal, and its absolute value is at
most $4a_0(2+a_0)+b_0\le33$.

## 3. Multiplication and counting

For a corner and $m=3$, multiply (2) over the three pairs. At
least one pair has positive sign product. By (1),
$(Q_1 Q_2 Q_3)^2>P^8/4$, with the three slots numbered arbitrarily.
Here if all three signs agree the stronger bound is $P^{12}/8$.
For $m=1$ the two comparisons involving $z$ give
$Q_i Q_j>P^4/2$. Multiply by $P Q_z$.

For an edge put $d_0=2$ if $r_a r_b=-1$ and $d_0=4$ otherwise.
The comparison of the two corners gives $D_{ab}>P^{d_0}/2$.
When $m=3$, this is $Q_aQ_b$ and the pairing for $Q_c$ is
aligned. By (5), $Q_c\ge P^{1/4}/33^{1/8}$. For $m=1$ and $z=c$
the same comparison and (5) give
$Q_c\ge P^{1/2}/33^{1/4}>P^{1/4}/2$ since $P\ge17$.
Finally if $m=1$ and $z$ is a corner, the corner comparison
bounds $Q_c$ alone. The comparison of $z,c$ gives the other
corner block greater than $\sqrt{P/3}$ by (3), and (4) gives
$Q_z\ge(P/33)^{1/4}$. In all cases $e>P^{1+d_0+1/4}/4$.

The [completion bound for a fixed midpoint](../four-prime-endpoints/count.md#1-candidates-and-result)
is $H^{o(1)}$ for center roots at most $H$. The four rows are
independent since $r\cdot s_*\ne0$. Sum the completion bound over
the permitted $P$ to obtain the counts in the statement. These
are upper bounds for grids satisfying the magic equations. The
argument uses their local leading terms as well as determinant
squares.
