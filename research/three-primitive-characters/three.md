# The character of 3 at a primitive corner

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
This argument uses seven roots. There is no assumption on the number
of primes, the number of local sign patterns or the sizes of the roots.

**Theorem.** Let $x,z_1,z_2,z_3,y_1,y_2,y_3$ be odd positive
integers satisfying
$$
 x^2+z_i^2=2y_i^2,\qquad (x,z_i)=1\quad(1\le i\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2 .
$$
Suppose the four corner roots $x,z_1,z_2,z_3$ are pairwise distinct.
Put $D=(z_1,z_2)$. Then
$$
 \boxed{(3/D)=(3/x),\qquad xD\equiv\pm1\pmod{24},\qquad
                       z_1z_2z_3\equiv\pm1\pmod{24}.}          \tag{1}
$$
In particular if all six pairs of corner roots in a grid are
coprime, **every corner root is $\pm1\bmod24$**.

## 1. Choose the signs at 2

Every prime of $x,z_i$ is $\pm1\bmod8$ since it sees 2 as a
square, and every prime of $y_i$ is $1\bmod4$ since it sees
$-1$ as a square. This uses primitivity on each line. Thus
$y_i\equiv1\bmod4$ and all seven roots are units at 3.
Choose $Z_i=\pm z_i$ so that
$$
             Z_1\equiv Z_2\equiv1,\qquad Z_3\equiv-1\pmod8 .
$$
Put $w_i=(Z_i+\sqrt2 y_i)/x$, $\lambda=1+\sqrt2$.
The $w_i$ are positive of norm $-1$. For each $\ell^k\parallel x$
their two orders above $\ell$ are $k,-k$, since the numerator
has norm $-x^2$ and cannot vanish at both places. Choose the
place where at least two orders are positive. Let $W$ be the
product of the full prime powers at which all three are positive.
Let $S_i$ be $W$ times the product of the full powers at which
column $i$ is the only negative one. Empty products are allowed.
In particular
$$
                         S_1S_2S_3=xW^2.
$$
For $\{i,j,k\}=\{1,2,3\}$ put $A_i=w_jw_k$. The orders of
$A_i$ are $2v_\ell(S_i)$ at the chosen places and their negatives
at the other places, with no other finite support. Hence
$$
 S_i\sqrt{A_i}=U_i+\sqrt2 V_i=\lambda^{j_i}\alpha_i^2,
 \qquad N\alpha_i=S_i,\quad 0\le j_i<4,                       \tag{2}
$$
where $U_i,V_i$ are coprime integers. Indeed choose a generator
$\pi$ of the product of the chosen prime ideals to their exponents
in $S_i$ in the norm Euclidean ring $\mathbb Z[\sqrt2]$.
Multiplication by $\lambda$ allows $N\pi=S_i$. Dividing $A_i$
by $\pi^4/S_i^2$ leaves a positive norm-one unit $\lambda^{2J}$.
Take the positive square root and absorb powers $\lambda^{4m}$
into $\alpha_i^2$ using $\alpha_i=\lambda^{2m}\pi$.
Only one prime of each conjugate pair occurs, proving coprimality.

Define
$$
 F_i=U_i^2+2V_i^2,\qquad G_i=U_iV_i,\qquad
 S_i^2 A_i=F_i+2\sqrt2 G_i.
$$
Then $(F_i,G_i)=1$ and $F_i^2-8G_i^2=S_i^4$, so both entries
are prime to $S_i$. No $G_i$ vanishes, since $A_i=1$ would
give $z_j=z_k$. We have
$$
 \frac{x^2F_i}{S_i^2}=Z_jZ_k+2y_jy_k,\qquad
 \frac{2x^2G_i}{S_i^2}=Z_jy_k+Z_ky_j.                           \tag{3}
$$
Our choice of signs gives $F_1,F_2\equiv1$ and $F_3\equiv3\bmod8$.
By $U_i^2-2V_i^2=(-1)^{j_i} S_i^2$ this means $j_1,j_2$ are
even and $j_3$ is odd. In particular $F_1,F_2,G_3$ are all odd
and prime to 3. For the latter assertion reduce the norm equation
modulo 3. Exactly one of $U_i,V_i$ is zero there for $i=1,2$,
and both are units for $i=3$.

## 2. Product identities

Direct expansion gives
$$
 \begin{aligned}
 2S_1^4F_2G_3-12W^4G_1y_3^2
   &=W^4F_1(Z_1y_1-Z_2y_2-2Z_3y_3),\\
 2S_2^4F_1G_3-12W^4G_2y_3^2
   &=W^4F_2(Z_2y_2-Z_1y_1-2Z_3y_3),\\
 S_3^4F_1F_2-3W^4F_3y_3^2
   &=2W^4G_3(2Z_3y_3-Z_1y_1-Z_2y_2).
 \end{aligned}                                                    \tag{4}
$$
For instance in the first row of (4), substitute (3). After removing
$W^4 S_1^2/x^2$, the product on the left is
$(Z_1Z_3+2y_1y_3)(Z_1y_2+Z_2y_1)$. Subtracting
$6(Z_2y_3+Z_3y_2)y_3^2$ leaves the asserted factorization by
$Z_1^2+Z_2^2=2y_3^2$ and $2y_i^2=x^2+Z_i^2$.

Every prime of $D$ is $1\bmod8$ since $z_3^2=-x^2$ and
$2y_1^2=x^2$ there. Put
$$
 b_i=Z_i/D\quad(i=1,2),\qquad t=y_3/D,\qquad
 f=F_1/D,\quad g=F_2/D,\quad h=G_3/D .
$$
These are integers by $2y_3^2=z_1^2+z_2^2$, $(x,D)=1$ and (3).
We have $f,g\equiv1\bmod8$ and $h$ may be negative.

The three integers $f,g,h$ are pairwise coprime. Indeed (3) gives
$$
 \begin{aligned}
 f(b_2Z_3-2y_2t)&=-S_1^2(b_2^2+2t^2),\\
 g(b_1Z_3-2y_1t)&=-S_2^2(b_1^2+2t^2),\\
 4h(b_1y_2-b_2y_1)&=S_3^2(b_1^2-b_2^2).
 \end{aligned}
$$
The factors $S_i$ are prime to the corresponding $f,g,h$.
A prime dividing two of the latter must therefore give
$b_1^2=b_2^2=-2t^2$ in its residue field. Since
$b_1^2+b_2^2=2t^2$ and the prime is neither 2 nor 3, this
contradicts $(b_1,b_2)=1$.

Divide (4) by $D^2$ and reduce the three rows respectively modulo
$f,g,|h|$. The terms on the right vanish as $D\mid Z_1,Z_2,y_3$.
The terms containing $S_i^4$ are units by the coprimalities just
proved, so all remaining factors on the left are units as well.
Taking Jacobi symbols gives
$$
 (gh/f)=(6G_1/f),\qquad (fh/g)=(6G_2/g),\qquad
 (fg/|h|)=(3F_3/|h|).
$$
The product of the left sides is one by reciprocity since
$f,g\equiv1\bmod4$, also for negative $h$.
At every prime of $D$ the norm equations give
$G_1/G_2=\pm(S_1/S_2)^2$ and $F_3=\pm S_3^2$ in the residue field.
Thus $(G_1G_2/D)=(F_3/D)=1$. Restoring the factors $D$ in the
three denominators gives
$$
             (3/D)=(6G_1/F_1)(6G_2/F_2)(3F_3/|G_3|).          \tag{5}
$$

## 3. Evaluate the three symbols

For $i=1,2$, reciprocity and $F_i\equiv1\bmod8$ give
$$
 (6G_i/F_i)=(F_i/3)(2/|U_i|).
$$
Indeed at the odd part of $|G_i|$ the numerator $F_i$ reduces
to $2V_i^2$ at $U_i$ and to $U_i^2$ at $V_i$.
Likewise $(F_3/|G_3|)=(2/|U_3|)=1$, since $V_3$ is odd and
$U_3^2=2V_3^2-S_3^2\equiv1\bmod16$.

To finish, write $\omega(m)=(m-1)/2\bmod2$ for signed odd $m$.
For $T_1=F_1,T_2=F_2,T_3=G_3$ we have
$$
 T_i\equiv(-1)^{\lfloor j_i/2\rfloor} S_i\pmod3,
$$
because modulo 3 Frobenius is conjugation, so
$F_i+2\sqrt2 G_i=\lambda^{2j_i}\alpha_i^4\equiv(-\sqrt2)^{j_i}S_i$.
Also
$$
 U_i+\sqrt2 V_i\equiv\lambda^{j_i+2\omega(S_i)}\pmod4.
$$
In fact writing $\alpha_i=m+n\sqrt2$, $m$ is odd and $n$ is
even or odd according as $S_i$ is $1$ or $7\bmod8$. Its square
modulo 4 is respectively $1$ or $3+2\sqrt2=\lambda^2$.

For $i=1,2$ the norm gives $(2/|U_i|)=(-1)^{V_i/2}$ since
$S_i^2\equiv1\bmod16$. Reading the four powers of $\lambda$
modulo 4 therefore gives
$$
 \begin{aligned}
 (2/|U_i|)&=(-1)^{\lfloor j_i/2\rfloor+\omega(S_i)}
      &&(i=1,2),\\
 (-1)^{\omega(G_3)}&=(-1)^{\lfloor j_3/2\rfloor+\omega(S_3)} .
 \end{aligned}
$$
Since $(3/|m|)=(-1)^{\omega(m)}(m/3)$ for signed odd 3-units,
the three factors in (5) are respectively $(3/S_1),(3/S_2),(3/S_3)$.
Their product is $(3/x)$ by $S_1S_2S_3=xW^2$. Since $x,D$ are
$\pm1\bmod8$, this gives $xD\equiv\pm1\bmod24$.

Finally, in an odd progression with endpoints $a,b$, midpoint $m$
and gcd $d$, all prime to 3, one has
$$
                       (3/d)=(3/abm).
$$
Indeed sign the roots and gcd to be $1\bmod4$. By the
[progression square classes](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression),
$(2m\pm(a+b))/4$ are the signed gcd times squares. Modulo 3
a nonzero choice gives $m$ if $a=b$ in the field and $-m$
otherwise, hence the signed product $abm$. Returning to positive
roots gives the claimed symbols. Apply this first to $z_1,z_2,y_3$
with gcd $D$, then to $x,z_3,y_3$ with gcd one. The equality just
proved gives $(3/z_1z_2z_3)=1$, which is equivalent to the last
congruence in (1) because every $z_i$ is $\pm1\bmod8$.
