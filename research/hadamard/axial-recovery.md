# Recovering seven roots from one Gaussian block

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This is a three-slot argument. The two missing squares can fail
to exist. In a full grid the fourth slot can have arbitrary
Gaussian indices, including intermediate indices. There is no
common parity hypothesis.

## 1. Statement

Consider seven distinct positive integer squares
$$
      e^2,\qquad e^2(1\pm j)\quad(j=a,c,d),\qquad c+d=2a.
$$
Assume that $e$ is relatively prime to each of the other six
roots. Choose the integer roots $e x_j,e y_j$ of $e^2(1+j)$ and
$e^2(1-j)$ to be $1\bmod4$, and write
$$
        Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2,\qquad
        Z_j^2=R_j+\mathrm i j,\qquad R_j=x_j y_j.
$$
At each prime power exactly dividing $e$, orient the Gaussian
place to be a pole of $Z_a$. Use $+$ for a pole and $-$ for a
zero. Group the prime powers by the three signs as follows.

| Block | $a$ | $c$ | $d$ |
|---|---|---|---|
| $X_1$ | + | + | + |
| $X_2$ | + | − | − |
| $Y_1$ | + | + | − |
| $Y_2$ | + | − | + |

A block denotes the product, with empty product 1. A prime of
$Y_1$ or $Y_2$ is called matching. In the nine-square problem
use these **projected** blocks, combining rows that differ
only at the missing slot $b$.

Make two assumptions.

1. The root gcds on the two progressions with midpoints
   $e^2(1\pm a)$ and endpoints $e^2(1\pm c),e^2(1\pm d)$ have
   square product.
2. Take $h_\delta^2=R_a+\delta(R_c-R_d)/2$ for $\delta=\pm1$.
   The signs of $h_+/Z_a$ at the poles of $Y_1$ agree, and
   the signs of $h_-/Z_a$ at the poles of $Y_2$ agree.
   Here signs mean reductions $+1,-1$ at the indicated Gaussian
   primes. Section 2 proves the roots and signs exist. Each
   condition is automatic if its block contains at most one prime.

**Theorem.** Both nonmatching blocks $X_i$ are nonempty. Every
prime dividing either is $1\bmod8$. For $M=X_i$ one has
$$
            Y_1 Y_2 < 8M^2,\qquad e<64M^6.                    \tag{1}
$$
Fix the oriented Gaussian parameter of this one block. There
are at most $4\cdot 2^{\omega(M)-1}$ trials, with $\omega(M)$ the
number of distinct prime divisors. Each surviving trial determines
the other
three block phases up to the interchange of $Y_1,Y_2$ and taking
fourth roots. The latter ambiguity disappears in the signed
normalization. Thus **four trials suffice for a prime power**
regardless of the remaining blocks.

**Computer-assisted consequence.** The [disk enumeration](#6-bounded-enumeration)
gives $X_1,X_2>10^9$ and hence $e>10^{18}$ under the same
hypotheses. This calculation allows arbitrary exponents and any
number of primes per block.

## 2. Two square roots on the unit circle

The middle and two endpoints of any opposite pair obey
$(e x_j)^2+(e y_j)^2=2e^2$. Coprimality makes $e$ odd and all
roots odd, by reduction modulo four. Any prime of $e$ splits
in $\mathbf Z[\mathrm i]$ by the same equality modulo that
prime. Write $\alpha_i$ for the product of the Gaussian
prime powers **conjugate to** the chosen poles in block $i$,
in the table order $1,2,3,4$. Give it odd real part by a unit.
Put $\beta_i=\alpha_i/\bar\alpha_i$. Then
$$
     Z_a=\beta_1\beta_2\beta_3\beta_4,\qquad
     Z_c=\frac{\beta_1\beta_3}{\beta_2\beta_4},\qquad
     Z_d=\frac{\beta_1\beta_4}{\beta_2\beta_3}.                 \tag{2}
$$
Indeed $e Z_j$ has norm $e^2$ and is prime to its conjugate,
as a common odd prime would divide both integer roots at $j$.
Thus every sign has the full exponent. The unit in (2) is fixed
by reduction modulo four. Each $\beta_i\equiv1\bmod4$ as its
imaginary numerator before forming the quotient is even.
Also $\Re Z_j$ is odd, $\Im Z_j$ is a multiple of four by the
norm equation modulo eight, and $x_j\equiv1\bmod4$ since $e$
is a product of split primes.

The [product identity](../free-support/full-labels.md#2-a-product-identity)
uses just these seven roots. In detail the two Gaussian linear
forms from the endpoints have product
$u+\mathrm i(R_c-R_d)/2$ with $u=\Re(Z_c Z_d)$.
Each integral form has the square class of its own root gcd
over $\mathbf Q(\mathrm i)$, by the minimum-order argument there.
Clearing both forms contributes the square $e^2$. Hence
$R_a+(R_c-R_d)/2$ is a Gaussian square by that identity.
It is rational and $1\bmod4$ at two, so is a rational square.
Indeed $R_j\equiv1\bmod8$ by $R_j\equiv1\bmod4$ and
$R_j^2=1-j^2$ with $8\mid j$ at two. Since $u=0$ would force
$c=d$, choose the two nonzero rational square roots with
$h_+ h_-=u$.

Set
$$
 A=\beta_1^{-4},\quad B=\beta_2^{-4},\quad P=\beta_3^4,\quad Q=\beta_4^4,
 \qquad R=h_+\beta_3^2/Z_a,\qquad T=h_-\beta_4^2/Z_a .
$$
A short calculation gives
$$
        R^2=P+(A-B)/2,\quad T^2=Q+(A-B)/2,\quad 2RT=A+B.
$$
For example $h_+^2=Z_a^2+(Z_c^{-2}-Z_d^2)/2$ because $c+d=2a$.
Interchange $c,d$ for $h_-$. The product follows from (2).
Consequently
$$
 S_+=R+T,\qquad S_-=R-T,\qquad
 S_+^2=P+Q+2A,\qquad S_-^2=P+Q-2B,\qquad S_+S_-=P-Q.          \tag{3}
$$
Here $P\ne Q$ since their prime supports are disjoint, and
empty matching blocks on both sides would give $Z_c=Z_d$.
Neither $S$ vanishes and both have absolute value strictly below
two by the strict triangle inequality.

## 3. An integer in a disk

Fix $i=1$ or $2$. Use $S=S_+$ and $m=1$ in the first case,
$S=S_-$ and $m=\mathrm i$ in the second. Set
$$
      \Delta=\alpha_i^2,\qquad M=|\Delta|=X_i,\qquad
      \gamma=m\bar\Delta/\Delta.
$$
Thus $S^2=P+Q+2\gamma^2$. Choose signs
$p=\pm\beta_3^2,\ q=\pm\beta_4^2$ so that
$$
              w=\Delta(S-p-q)/2\in\mathbf Z[\mathrm i].
$$
Here is the integrality argument.

* At a pole of $\beta_3$ of order $k$, $R/\beta_3^2=h_+/Z_a$
  reduces to $+1$ or $-1$ by its square. The same holds for
  $T/\beta_4^2$ at a pole of $\beta_4$. By coherence, choose
  $p,q$ once per block so that $S/p$ and $S/q$ reduce to one at
  the respective poles. The other summand in $S$ is integral
  at those places by §2. Use either sign in an empty block.
  Since $(S-p)(S+p)=Q+2\gamma^2$ is integral at a pole of
  $p$, the difference $S-p$ even vanishes to order at least
  $2k$ there. The same argument applies to $q$.
* At a prime of $\Delta$, $S$ has pole order exactly the order
  of $\Delta$, by (3). There are no other odd poles of $S-p-q$.
* At two $h_\pm$ are odd and $\beta_j,Z_j$ reduce to 1 modulo
  four. Thus $R,T$ are 1 modulo 2 in $\mathbf Z_{(2)}[\mathrm i]$,
  as are $p,q$. This accounts for the factor two.

Squaring $S=2w/\Delta+p+q$ now gives
$$
 |w|<2M,\qquad
 2w^2\equiv m^2\bar\Delta^2\pmod{\Delta}.                       \tag{4}
$$
Indeed the cleared equation reads
$$
      2w^2+2\Delta w(p+q)+\Delta^2 pq=m^2\bar\Delta^2 .
$$
Here $p,q$ are integral at the primes of $\Delta$. The bound uses
$|S|<2$. Since $-1$ is a square at each split prime of
$\Delta$, (4) makes 2 a square there as well. Hence each
underlying prime is $1\bmod8$. Each prime power in $\Delta$
gives just two possible residues by simple lifting. In any
one of the resulting $2^{\omega(M)}$ classes, $w/\Delta$
ranges over a translate of the Gaussian integers inside the
disk of radius two. This gives at most four choices per coordinate.

In fact the imaginary coordinate is unique in each class. Work
at two. Since $\beta_j^2\equiv1\bmod8$,
$$
 S_\pm\equiv(h_+\pm h_-)/Z_a\bmod8 .
$$
The numerator is even and $\Im(1/Z_a)$ is divisible by four.
Thus $\Im S_\pm$ is divisible by eight, as are $\Im p,\Im q$.
It follows that $\Im(w/\Delta)$ is divisible by four at two.
Any two possible values in the same class differ by an integer
of absolute value less than four, so they coincide.

At three the norm-one group has order four. Hence $A,B,P,Q$
reduce to 1, giving $R^2=T^2=1$ over $\mathbf F_9$. The same
holds for $p^2,q^2$. Thus $\Im(w/\Delta)$ vanishes at three
as well. Also $5\nmid e$. It cannot divide either $X_i$ by (4).
If it divided a matching block, reduce $S_+^2$ at the place
where that block phase has a zero. The fourth powers of the
other phases reduce to 1 in $\mathbf F_5$, giving $S_+^2=3$
there, impossible.

Finally $(S,p,q)\mapsto(-S,-p,-q)$ negates $w$ without changing
$P,Q$ or either squared sum (3). For $M>1$ the residue classes
occur in distinct opposite pairs by (4). Keeping just one class
per pair proves the trial count. Section 5 excludes $M=1$.

## 4. Recovering the phases

Normalize by $\gamma$. Write
$$
 x=p/\gamma,\qquad y=q/\gamma,\qquad
 v=w/(m\bar\Delta),\qquad t=v\bar v,\qquad
 g=v+\bar v-2tv .
$$
Here $|x|=|y|=1$ and $xy$ is a square in $\mathbf Q(\mathrm i)$
since $p,q$ are signed squares. The identity
$(2v+x+y)^2=x^2+y^2+2$ and its conjugate give
$$
        xy+2v(x+y)=1-2v^2,\qquad
        \bar g xy=g,\qquad
        \bar g (x+y)=2(t^2-\Re(v^2)).                          \tag{5}
$$
In the last identity use $v\ne0$, since $v=0$ would imply
$pq=\gamma^2$, which by the disjoint supports would force
$Y_1=Y_2=1$. Section 5 excludes the other cases of $g=0$.

Thus (5) determines $x,y$ as an unordered pair. Recover $p,q$
and $S$ and set $P=p^2,Q=q^2$. Recover the other $S$ by the
product in (3), and hence both $A,B$. A fourth root of a given
phase in $\mathbf Q(\mathrm i)$ is unique if required to be
$1\bmod4$, since none of $-1,\mathrm i,-\mathrm i$ is 1 there.
This determines (2). The reduced denominators recover the
individual block norms by Gaussian factorization. The trials
are only candidates. One must still impose all the original
equations and coprimalities.

There is an integer-only rejection test. Put
$$
 D=M^2,\quad F+\mathrm i G=w\Delta/m,\quad U=w\bar w,\quad
 V=(U^2-2F^2)/D.
$$
Here $F^2+G^2=DU$ and $V$ is integral. Indeed, modulo $\Delta$,
$$
 2U^2\equiv(m\bar\Delta\bar w)^2
    =(F-\mathrm i G)^2\equiv4F^2.
$$
The integer $U^2-2F^2$ is thus divisible by $\Delta$ and
$\bar\Delta$, which are coprime. A valid trial requires
$$
           L^2=F^2+U V,\qquad H^2=4F^2-(U-V)^2                \tag{6}
$$
to be **positive integer squares**. To see this, write
$$
     N=D^2 g/2=F(D-U)-\mathrm i G U,\qquad
     |N|^2=D^2(F^2+U V).
$$
Since $N/\bar N=xy$ is a square, $|N|$ is rational. Indeed
divide $N$ by a Gaussian rational square root of $xy$ to obtain
a real rational of that absolute value. Thus $L=|N|/D$ is a
positive integer. The last equation of (5) gives
$(x+y)^2/(xy)=(U+V)^2/L^2$. So
$$
 4L^2-(U+V)^2 = -L^2(x-y)^2/(xy)
$$
is likewise a rational square and an integer, positive since
$P\ne Q$. This is $H^2$ in (6). We also require $U+V\ne0$, again since $P\ne Q$.

In fact $Y_1Y_2\mid L$. The reduced Gaussian numerator of
$xy=pq/\gamma^2$ is, up to a unit,
$\Delta^2\alpha_3^2\alpha_4^2$. It divides $N$ by (5), so
$D Y_1 Y_2$ divides $|N|$ by norms. On the other hand
$$
       L/D=|g|/2\le\sqrt t\,\max(|1-t|,t)<8
$$
since $g/2=(1-t)\Re v-\mathrm i t\Im v$ and $0\le t<4$.
For the other nonmatching block, the nonzero Gaussian integer
$$
                 \Delta\bar\alpha_3^2\bar\alpha_4^2 S/2
$$
is divisible by $\alpha_{3-i}^2$. Indeed at every prime of
$\alpha_{3-i}$ the other $S$ has a pole of exactly that order
in $\alpha_{3-i}^2$, whereas $P-Q$ is integral. Taking absolute
values gives $X_{3-i}<M Y_1Y_2$. This proves (1).

## 5. Exceptional values

First suppose $g=0$. Since $v\ne0$, the imaginary part and
then the real part give $v=\pm1$. Replacing $x,y,v$ by their
negatives if needed, take $v=1$. Then
$$
    y=-\frac{1+2x}{2+x},\qquad
    xy=-x^2\frac{\overline{2+x}}{2+x}.
$$
Thus $|2+x|$ is rational by the square condition on $xy$.
Neither $x=1$ nor $x=-1$ is possible since then $y=-x$ and
$P=Q$. Parametrize $x=(1+\mathrm i z)/(1-\mathrm i z)$ with
$z\in\mathbf Q^\times$. The number
$|2+x|^2=(9+z^2)/(1+z^2)$ being square gives a point of
$$
      E:\quad Y^2=X(X+1)(X+9),\qquad X=z^2.
$$

Here is a short rank and torsion check. In
[descent by a 2-isogeny](https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf#page=3)
with kernel generated by $(0,0)$ the two curves have coefficients
$(10,9)$ and $(-20,64)$ of $X^2,X$. The two square-class
image sizes multiply to $4\cdot 2^{\operatorname{rank} E}$.
The first image is contained in $\{1,-1,3,-3\}$. The second
lies in $\{1,2\}$ since its cubic is $X(X-4)(X-16)$ and has
no negative abscissa on the real curve. Class 2 would require
coprime integers $r,s$ with
$$
             2r^4-20r^2s^2+32s^4
$$
a square. Odd $r$ gives 2 or 6 modulo eight. Otherwise put
$r=2k$ and divide by 16, giving $2k^4-5k^2s^2+2s^4$, again
a nonsquare modulo eight for odd $s$. This proves rank zero.
Reduction at 5 and 7 gives eight points each, bounding the
torsion by eight using prime-to-characteristic injectivity.
The point at infinity, the three roots of the cubic and
$(3,\pm12),(-3,\pm6)$ exhaust the list. There is no nonzero
square abscissa.

Finally, if $M=1$ then $v$ is a Gaussian integer of absolute
value below two. Apart from $0,\pm1$ the choices are $\pm\mathrm i$
and $\pm1\pm\mathrm i$. In the first case $H^2=0$ in (6),
and in the second $L^2=5$. This proves nonemptiness.

## 6. Bounded enumeration

For $1<M\le10^9$ the [C++ calculation](axial_recovery.cpp)
uses (4) and (6) alone. It even keeps all four shifts of the
imaginary coordinate in §3 before imposing the disk condition.

Write $\alpha_i=a+\mathrm i b$ with $a$ odd, reusing $a,b$
locally. By primitivity $\gcd(a,b)=1$. Changing the sign of
$\alpha_i$ preserves $\Delta$. After dividing $w$ by $m$ the
congruence, disk and integer tests are invariant under conjugation
of both $w/m$ and $\Delta$. Thus take $a,b>0$. Neither can vanish
since $M>1$. We have $4\mid b$ by $M\equiv1\bmod8$.

**Residues.** The natural map $\mathbf Z/D\to\mathbf Z[\mathrm i]/(\Delta)$
is an isomorphism. Its kernel is zero since an integer divisible
by $\Delta$ is also divisible by $\bar\Delta$, and the two rings
have size $D$. Thus (4) says
$$
             w/m\equiv r\bar\Delta\bmod\Delta,
             \qquad 2r^2\equiv1\bmod D .
$$
For each $p^j\parallel M$ the program uses a quadratic nonresidue
to obtain an eighth root of unity $t$ of exact order eight modulo
$p$. Then $(t+t^{-1})/2$ is a root. Lift using the derivative
$4r$ to $p^{2j}$ and combine the two signs at each prime by
Chinese remaindering. Keep just one sign at the first prime.
The factor table stores the first proper divisor of each composite
$1\bmod8$. For any odd factor $p$ the complementary factor must
be $p\bmod8$, so the loop starts at $p^2$ with step $8p$.
After a prime $1\bmod8$ is removed, the next quotient is again
$1\bmod8$. Reject any other prime.

**Disk.** Write $R+\mathrm i J=\Delta^2$ in this calculation.
The congruence gives
$$
        k+\mathrm i l=D(w/m)/\Delta\equiv r(R-\mathrm iJ)\bmod D,
        \qquad k^2+l^2<4D^2 .
$$
Starting with both residues in $[0,D)$, only shifts by
$-2,-1,0,1$ times $D$ are needed. Compute
$$
       U=(k^2+l^2)/D,\qquad F=(kR-lJ)/D
$$
and apply (6). Keep only $U+V\ne0$ and $|U-V|<2|F|$.
A modular square filter is followed by exact integer binary search.

**Ranges.** Here $D\le10^{18}$. The lifted residues are below
$D$, and all modular products that can exceed signed 64 bits
use signed 128 bits. The shifted coordinates have absolute value
at most $2D$. Inside the disk $U<4D$ and $|F|<2D$.
Compute $V$ in signed 128 bits. Before squaring $U-V$ require
$|U-V|<2|F|$, so $|V|<8D$. Both square tests are then below
$36D^2<2^{127}$. The strict upper bound $8D$ for the square
roots fits signed 64 bits.

**Reproduction.** From the repository root, using Clang or GCC
with 128-bit integer support, run

~~~sh
clang++ -O3 -std=c++20 -Wall -Wextra research/hadamard/axial_recovery.cpp -o axial_recovery
./axial_recovery 1000000000
~~~

| Count | Through $10^6$ | Through $10^9$ |
|---|---:|---:|
| Primitive parameters | 79,561 | 79,577,508 |
| Parameters with roots | 31,021 | 25,656,546 |
| Residues up to sign | 43,895 | 43,867,910 |
| Disk points | 551,530 | 551,255,613 |
| Positive $H^2$, nonzero $U+V$ | 363,033 | 363,360,513 |
| $L^2$ a square among those | 0 | 0 |
| $H^2$ a square among those | 3 | 4 |
| Both | 0 | 0 |

An independent enumeration using SymPy's `sqrt_mod` reproduced
all eight counts through $10^6$. A separate count by prime
factorizations reproduced the first three counts through $10^9$.
In particular, each eligible norm contributes $2^{\omega(M)-1}$
primitive parameters and $4^{\omega(M)-1}$ residues across those
parameters, since one chooses one Gaussian prime above each
prime divisor up to simultaneous conjugation.
