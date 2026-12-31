# The character of 3 with arbitrary progression gcds

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
This extends the [primitive-line result](three.md) to any number of
prime divisors and any partial or full sharing at the corner. It
uses no height restriction or search.

## 1. Results

Write $\sigma(a)=(3/|a|)$ for odd integers prime to 3. Suppose seven
odd positive integer roots satisfy
$$
 x^2+z_i^2=2y_i^2\quad(1\le i\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2.
$$
Assume the four corner roots are pairwise distinct and their common
gcd is one. Put
$$
 G_i=(x,z_i),\qquad G=G_1G_2G_3,\qquad D=(z_1,z_2).
$$
The $G_i$ are pairwise coprime, since a prime common to two of them
would divide all four corners. Thus $G\mid x$. The primes of $x$
are $\pm1\bmod8$ by any incident line primitive at that prime.
The primes of $z_i/G_i$ are also $\pm1\bmod8$ by the reduced line.
In particular all the corner roots are $\pm1\bmod8$, and all seven
roots are units at 3. Every prime of $D$ or $G_3$ is $1\bmod8$
since it sees both $-1$ and 2 as squares.

**Seven roots.** We have
$$
 \boxed{\sigma(D)=\sigma(x/G),\qquad
    Dx/G\equiv\pm1\pmod{24},\qquad
    z_1z_2z_3/(G_1G_2)\equiv\pm1\pmod{24}.}                     \tag{1}
$$

**Nine roots.** Suppose in addition that $z_i^2+z_3^2=2r_i^2$
for positive integers $r_i$ with $i=1,2$. Then at every corner
$$
 \boxed{x/(G_1G_2)\equiv\pm1\pmod{24},\qquad
    D\equiv G_3\pmod{24},\qquad xz_1z_2z_3\equiv\pm1\pmod{24}.}   \tag{2}
$$
Thus if $G=x$, both diagonal gcds are $1\bmod24$. If the only
prime power left after removing the two side gcds is $p^a$
with $a$ odd, then $p\equiv\pm1\bmod24$.

We use quadratic reciprocity in the form
$$
 \sigma(m)=(-1)^{\omega(m)}\xi(m),\qquad
 \omega(m)=(m-1)/2\bmod2,\qquad \xi(m)=(m/3)
$$
for signed odd 3-units. Also, for an odd progression
$a^2+b^2=2c^2$ of 3-units with gcd $d$,
$$
                           \sigma(d)=\sigma(abc).                \tag{3}
$$
This follows by reducing the two
[progression square classes](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression)
modulo 3, as at the [end of the primitive-line proof](three.md#3-evaluate-the-three-symbols).

## 2. Separate the three products

Choose signs $Z_i=\pm z_i$ by
$$
 Z_i/G_i\equiv\epsilon_i\sigma(G_i)\pmod8,\qquad
 (\epsilon_1,\epsilon_2,\epsilon_3)=(1,1,-1).
$$
Put $w_i=(Z_i+\sqrt2 y_i)/x$. At one of the two places above
each $\ell^k\parallel x$ write $r_i'=v_\ell(w_i)$ for the local
orders. They have absolute values $k-v_\ell(G_i)$, by dividing
each progression by its gcd and using the norm $-1$ of $w_i$.
The conjugate orders are their negatives. For
$\{i,j,k\}=\{1,2,3\}$ define
$$
 A_i=w_jw_k,\qquad S_i=\prod_{\ell\mid x}\ell^{|r_j'+r_k'|}.
$$
These exponents have the same parities as those of $G_jG_k$.
In particular $S_i\equiv G_jG_k\bmod8$ and
$\sigma(S_i)=\sigma(G_jG_k)$. Moreover
$$
                        S_1S_2S_3=x^2 W^2
$$
for an integer $W>0$. Indeed the total exponent is even and
is at least twice the maximum absolute order by the triangle
inequality. That maximum is $v_\ell(x)$.

The positive norm-one element $A_i$ satisfies
$$
 S_i A_i=\beta_i^2=F_i+2\sqrt2 B_i,\quad
 \beta_i=u_i+v_i\sqrt2>0,\quad F_i=u_i^2+2v_i^2,\quad B_i=u_iv_i
                                                               \tag{4}
$$
with $u_i,v_i$ coprime integers. To see this, $S_i A_i$ is integral
with even orders at all finite places, only one prime from each
conjugate pair occurring. Its ideal is a square in the norm
Euclidean ring $\mathbb Z[\sqrt2]$. The remaining positive unit of
norm one is an even power of $1+\sqrt2$. Consequently
$$
 F_i^2-8B_i^2=S_i^2,\qquad (F_i,B_i)=1,\qquad
 \frac{x^2F_i}{S_i}=Z_jZ_k+2y_jy_k,\qquad
 \frac{2x^2 B_i}{S_i}=Z_jy_k+Z_ky_j.                            \tag{5}
$$
No $B_i$ vanishes, as that would give $A_i=1$ and $z_j=z_k$.

Write $e_i=v_i\bmod2$ and $S_i^*=(-1)^{\omega(S_i)}S_i$.
Since $u_i$ is odd we have
$F_i\equiv3^{e_i}\bmod8$ and $N\beta_i=(-1)^{e_i}S_i^*$.
The reduced midpoint $y_i/G_i$ is $1\bmod4$ since each prime
dividing it sees $-1$ as a square. Therefore (5) gives
$$
 F_i\equiv2+\epsilon_j\epsilon_k\sigma(G_jG_k)\pmod8,
 \qquad (-1)^{e_i}=\epsilon_i\sigma(S_i).
$$
In particular $e_1+e_2+e_3$ is odd and $\xi(N\beta_i)=\epsilon_i$.
Reducing $u_i^2-2v_i^2$ modulo 3 now shows that $F_1,F_2,B_3$
are 3-units, whereas $B_1,B_2,F_3$ are multiples of 3.

## 3. Multiply the three Jacobi relations

Put $b_i=Z_i/D$ for $i=1,2$, $t=y_3/D$ and
$$
 f=F_1/D,\qquad g=F_2/D,\qquad h=B_3/(2^n D),
 \qquad n=v_2(B_3).
$$
These are integers by (5), $2y_3^2=z_1^2+z_2^2$ and $(x,D)=1$.
The odd integers $f,g,h$ are pairwise coprime. Indeed
$$
 \begin{aligned}
 f(b_2 Z_3-2y_2t)&=-S_1(b_2^2+2t^2),\\
 g(b_1 Z_3-2y_1t)&=-S_2(b_1^2+2t^2),\\
 2^{n+2}h(b_1y_2-b_2y_1)&=S_3(b_1^2-b_2^2).
 \end{aligned}
$$
The $S_i$ are units at the corresponding primes of $f,g,h$ by (5).
Thus a common prime of two would give $b_1^2=b_2^2=-2t^2$. Since
$b_1^2+b_2^2=2t^2$ and the prime is neither 2 nor 3, this contradicts
$(b_1,b_2)=1$.

As in the [primitive product identities](three.md#2-product-identities),
substitute (5) and use the corner and midpoint equations to obtain
$$
 \begin{aligned}
 2S_1^2 F_2 B_3-12 W^2 B_1 y_3^2
    &=W^2 F_1(Z_1y_1-Z_2y_2-2Z_3y_3),\\
 2S_2^2 F_1 B_3-12 W^2 B_2 y_3^2
    &=W^2 F_2(Z_2y_2-Z_1y_1-2Z_3y_3),\\
 S_3^2 F_1 F_2-3 W^2 F_3 y_3^2
    &=2W^2 B_3(2Z_3y_3-Z_1y_1-Z_2y_2).
 \end{aligned}
$$
Divide by $D^2$ and reduce modulo $f,g,|h|$ respectively. The
right sides vanish and the terms with $S_i^2$ are units, so all
factors on the left are units in their respective reductions.
This gives
$$
 (gh/f)=(2/f)^n(6B_1/f),\quad
 (fh/g)=(2/g)^n(6B_2/g),\quad
 (fg/|h|)=(3F_3/|h|).                                            \tag{6}
$$
At every prime of $D$, (5) gives $B_1/B_2=\pm S_1/S_2$ and
$F_3=\pm S_3$ in the residue field. Since $S_1 S_2 S_3$ is a
square, $(B_1B_2F_3/D)=1$. Also $D\equiv1\bmod8$, so
$f\equiv3^{e_1}$ and $g\equiv3^{e_2}\bmod8$. By reciprocity
the product of the three left sides of (6) is
$(-1)^{e_1e_2+(e_1+e_2)\omega(h)}$, also for signed $h$.
Restoring $D$ in the denominators, with $B_3'=B_3/2^n$, gives
$$
 \sigma(D)=(-1)^{e_1e_2+(e_1+e_2)(\omega(h)+n)}
 (6B_1/F_1)(6B_2/F_2)(3F_3/|B_3'|).                             \tag{7}
$$

## 4. The correction at 2

Define
$$
 q_i=(2/|u_i|)\begin{cases}
 1&e_i=0,\\
 (-1)^{\omega(B_i)}&e_i=1 .
 \end{cases}
$$
At the odd part of $|B_i|$, reducing $F_i$ at $u_i,v_i$ gives
the symbol $(2/|u_i|)$. For $i=1,2$ we have
$(6/F_i)=\xi(F_i)$ since $F_i\equiv1,3\bmod8$. Reciprocity
therefore gives $(6B_i/F_i)=\xi(F_i)q_i$, with the sign in
$q_i$ accounting for odd $B_i$ when $F_i\equiv3\bmod8$.
The last symbol in (7) is
$(-1)^{\omega(h)+n}\xi(B_3)(2/|u_3|)$.
As $e_1+e_2+1\equiv e_3\bmod2$ and $e_3 n=0$, (7) becomes
$$
 \sigma(D)=(-1)^{e_1e_2}\xi(F_1 F_2 B_3) q_1 q_2 q_3.           \tag{8}
$$

For odd $u$, let $\rho(u+v\sqrt2)$ be the representative in
$\{0,1,2,3\}$ of $v/u\bmod4$. This map adds modulo 4 under multiplication
since the new ratio is $(r+s)/(1+2rs)$ for the old ratios $r,s$
and $2rs(r+s)$ is divisible by four. For $S\equiv\pm1\bmod8$ define
$\eta(S)=1$ for $S\equiv\pm1\bmod16$ and $-1$ otherwise. Then
$$
              q_i=\eta(S_i)(-1)^{\lfloor\rho(\beta_i)/2\rfloor}.
$$
Indeed $u_i^2=(-1)^{e_i}S_i^*+2v_i^2$. For even $v_i$, reduction
modulo 16 gives $(2/|u_i|)=\eta(S_i)(-1)^{v_i/2}$. For odd $v_i$
it gives $(2/|u_i|)=\eta(S_i)$ and $B_i\equiv v_i/u_i\bmod4$.

Put $m+l\sqrt2=\beta_1\beta_2\beta_3=xWw_1w_2w_3$. Here $m,l$
are odd by the norm $-(xW)^2$. The product of the $\eta(S_i)$ is
one since $xW\equiv\pm1\bmod8$. When adding the three $\rho$
values, their low bits contribute one carry precisely when
$e_1=e_2=e_3=1$, since their sum is odd. This carry equals $e_1e_2$.
Thus $(-1)^{e_1e_2}q_1q_2q_3=(-1)^{\omega(ml)}$.
By (4) modulo 3 we also have $F_1F_2 B_3\equiv ml\bmod3$.
Equation (8) now reads
$$
                             \sigma(D)=\sigma(ml).                \tag{9}
$$

## 5. Read the remaining factor

Let $M=(m,l)$. The progression $m^2+(xW)^2=2l^2$ has gcd $M$,
and (3) gives $\sigma(ml)=\sigma(xW/M)$. At each prime of $x$,
the two orders of $m+l\sqrt2$ are
$v_\ell(xW)\pm(r_1'+r_2'+r_3')$. Their minimum is the order of
$M$, since the change of coordinates to the two split places is
invertible at this odd prime. Hence
$$
 v_\ell(xW/M)=|r_1'+r_2'+r_3'|
          \equiv v_\ell(x/G)\pmod2.
$$
No other prime contributes. This proves the first equality in (1)
by (9). For odd $a\equiv\pm1\bmod8$ prime to 3, $\sigma(a)=1$
is equivalent to $a\equiv\pm1\bmod24$. This gives the second
assertion. Applying (3) to both diagonals gives
$\sigma(DG_3)=\sigma(xz_1z_2z_3)$, proving the third.

For nine roots multiply $\sigma(D)=\sigma(x/G)$ over the four
choices of corner. Every edge gcd occurs twice on the right and
every opposite diagonal gcd twice on the left. Therefore
$\sigma(xz_1z_2z_3)=1$. Now $\sigma(DG_3)=1$, so $D,G_3$ agree
modulo 24 since they are $1\bmod8$. The first equality of (1)
reduces to $\sigma(x/(G_1G_2))=1$. This proves (2).
