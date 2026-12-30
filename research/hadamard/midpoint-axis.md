# A square axis through a deficient corner

**Proposed proof, AI-generated and unrefereed.**

Use the seven squares of [axial recovery](axial-recovery.md#1-statement),
with offsets $a,c,d$ satisfying $c+d=2a$. Allow the center root
$e$ to share a prime with the roots at the **midpoint**.

**Theorem.** Suppose all primes of $e$ are split, with the following
Gaussian rows on $a,c,d$.

* At one prime $p$, with $M=p^k\parallel e$, both endpoints
  have full index of magnitude $k$ and the midpoint has index zero.
* All other rows are full. Group these rows as in
  [the block table](axial-recovery.md#1-statement), orienting them
  positively at $a$. The nonmatching blocks $X_1,X_2$ have signs
  $+++,+--$ and the matching blocks $Y_1,Y_2$ have signs $++-,+-+$.
  Each matching block contains at most one prime.

If the product of the root gcds on the two outer progressions
with midpoints $1\pm a$ is square, **both nonmatching blocks
must be nonempty**. There is no restriction on the exponents
or on the number of primes in a nonmatching block. In particular
this conclusion applies to three full primes and a single
balanced prime omitting the corner $a$. See the
[four-prime consequences](#4-consequences-for-four-primes)
for the restriction on the missing direction.

The proof treats both possible relative signs at the exceptional
prime. When they agree, a prime power squared divides a small
factor in the disk argument. When they differ, the two poles at
that prime need not have coherent signs with the matching blocks.
We retain both poles and use the square class of a different phase.

## 1. Splitting the contribution of the exceptional prime

Write $Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2$ with the usual signed
normalized roots of $1\pm j$. For the four blocks of full primes
take $\beta_i=\alpha_i/\bar\alpha_i$ in the order $X_1,X_2,Y_1,Y_2$
as in [the seven-root factorization](axial-recovery.md#2-two-square-roots-on-the-unit-circle).
Each $\alpha_i$ has odd real part and norm the block product.
Pick $\lambda=\rho/\bar\rho$ with $\rho$ a power of a Gaussian
prime of norm $p$ up to a unit, with odd real part and norm $M$,
oriented to contribute to $Z_c$. Thus
$$
 Z_a=\beta_1\beta_2\beta_3\beta_4,\quad
 Z_c=\lambda\frac{\beta_1\beta_3}{\beta_2\beta_4},\quad
 Z_d=\lambda^\epsilon\frac{\beta_1\beta_4}{\beta_2\beta_3}
$$
where $\epsilon=1$ for equal endpoint signs at $p$ and $-1$ otherwise.
This follows directly from the indices, with units fixed modulo four.

Introduce $b_i$ by multiplying $(\beta_1^2,\beta_2^2,\beta_3^2,\beta_4^2)$
componentwise by
$$
   (\lambda,\lambda^{-1},1,1) \quad (\epsilon=1),
   \qquad (1,1,\lambda,\lambda^{-1}) \quad (\epsilon=-1).
$$
Set $A=b_1^{-2},B=b_2^{-2},P=b_3^2,Q=b_4^2$.
The [outer product argument](../free-support/full-labels.md#2-a-product-identity)
still gives rational roots
$$
 h_\pm^2=\Re Z_a^2\pm(\Re Z_c^2-\Re Z_d^2)/2,\qquad
 h_+h_-=\Re(Z_c Z_d).
$$
The argument for these squares only uses the two signed progressions
and their gcds. Fullness at the midpoint is unnecessary. With $R=h_+b_3/Z_a$, $T=h_-b_4/Z_a$ and
$S_\pm=R\pm T$, substitution gives
$$
 S_+^2=P+Q+2A,\qquad S_-^2=P+Q-2B,\qquad S_+S_-=P-Q.
$$
Indeed $R^2=P+(A-B)/2$, $T^2=Q+(A-B)/2$ and $2RT=A+B$.
Here $P=Q$ would give $Z_c^2=Z_d^2$ and hence equal offsets.
Multiplying the first two equations gives
$$
           (A-B)(P+Q)=2(AB-PQ).                                  \tag{1}
$$

Assume one $X_i$ is empty, and denote the other by $X$.
Use $S_+,m=1$ for $i=1$ and $S_-,m=\mathrm i$ for $i=2$.
Put $\gamma=m/b_i$ and normalize
$$
       S=S_\pm/\gamma,\quad x=\pm b_3/\gamma,\quad
       y=\pm b_4/\gamma,\quad v=(S-x-y)/2 .
$$
Choose the two signs to cancel the poles at the primes of
$Y_1,Y_2$, respectively. This is possible by the
[one-prime cancellation](axial-recovery.md#3-an-integer-in-a-disk).
Indeed $R^2-P$ and $T^2-Q$ are integral at these places.
The displayed square of the selected sum shows that there are
no other odd poles of this sum away from $p$.
At two the $b_j$ and $Z_a$ are one modulo four and both
$h_\pm$ are odd. Thus $v$ is integral there.

We have $|x|=|y|=1$, $S^2=x^2+y^2+2$, $|S|<2$ and $|v|<2$.
The product $xy$ is a square in $\mathbf Q(\mathrm i)$
since $b_3 b_4=(\beta_3\beta_4)^2$. It cannot be one.
For $\epsilon=1$ this follows from the factor at $p$, and
for $\epsilon=-1$ at least one matching block must be nonempty.
Indeed if both were empty then $PQ=1$ and one of $A,B$ is one.
By (1) the other is one too, since $P+Q\ne\pm2$. This gives
$Z_a=1$, contrary to distinctness. Conversely, if $X=1$ in
this case, (1) forces $PQ=1$, which by the disjoint supports
of $\beta_3,\beta_4$ again makes both matching blocks empty.

Put $t=v\bar v$, $g=v+\bar v-2tv$. We first check $g\ne0$.
Indeed $v=0$ would imply $xy=1$. The other cases
of $g=0$ are $v=\pm1$, by taking imaginary and real parts.
They too are impossible. In
$$
               xy+2v(x+y)=1-2v^2
$$
for $\epsilon=1$ the term $xy$ has a pole of order $2k$ where
$\gamma$ vanishes, and $x,y$ have poles of order $k$. For
$\epsilon=-1$ the term $xy$ is a unit at either place over $p$
but exactly one of $x,y$ has a pole. In each case a unique
term has a pole of largest order.

The [recovery identities](axial-recovery.md#4-recovering-the-phases)
give
$$
   \bar g xy=g,\qquad
   \bar g(x+y)=2(t^2-\Re(v^2)),\qquad
   |t-t^2+2(\Re v)^2|<2|\Re v| .                              \tag{2}
$$
For the inequality use the positivity of $H^2$ in (6) there
after dividing by $D^2$. No integrality is needed in this step.

## 2. Equal endpoint signs

Here $b_i$ at the empty block is $\lambda$ or $\lambda^{-1}$.
Take $\Delta=\rho$ or $\bar\rho$ accordingly, so that
$\gamma=m\bar\Delta/\Delta$. Its two terms in the quotient
are coprime and $|\Delta|=\sqrt M$. The
[disk calculation](axial-recovery.md#3-an-integer-in-a-disk)
gives $w=m\bar\Delta v\in\mathbf Z[\mathrm i]$ and
$$
           2w^2\equiv m^2\bar\Delta^2\bmod\Delta .
$$
Indeed $w=\Delta(S_\pm-\gamma x-\gamma y)/2$ and the only
possible pole remaining after the matching cancellations is
cleared by $\Delta$. Squaring gives the congruence since
$\gamma x,\gamma y$ are integral above $p$. Hence two is square
modulo $p$, so $p\equiv1\bmod8$ and $p\ge17$.

In (2) the Gaussian integer $M^2g/2$ is divisible by
$\Delta^2\alpha_3^2\alpha_4^2$, the reduced numerator of $xy$
up to a unit. To see the integrality, $Mv$ is integral and
$Mt=w\bar w$ is an integer. Indeed $M^2g/2=M^2\Re v-M^2tv$.
Consequently
$$
    M Y_1 Y_2 \le M^2 |g|/2 < 8M^2 .
$$
Here $|g|/2\le\sqrt t\max(|1-t|,t)<8$.

At a place above $p$, $A,B$ have opposite orders $\pm2k$ and
$P,Q$ are units. Thus (1) gives $P+Q=0$ modulo that place to
order at least $2k$. Write $u+\mathrm i w=\alpha_3\bar\alpha_4$
with $u,w$ now integers. Since $P/Q$ is the fourth power of
$(u+\mathrm i w)/(u-\mathrm i w)$, we get
$$
     M^2\mid \Re((u+\mathrm i w)^4)
         =(u^2-w^2-2uw)(u^2-w^2+2uw).
$$
Neither factor is zero, and $p$ cannot divide both since
$p\nmid u^2+w^2$. Hence
$$
 M^2\le\sqrt2(u^2+w^2)=\sqrt2 Y_1Y_2<8\sqrt2 M ,
$$
contradicting $M\ge17$.

In fact for either block $X_i$, now allowing both to be nonempty,
the same proof gives
$$
                M^2\le\sqrt2 Y_1 Y_2 < 8\sqrt2 M X_i^2 .
$$
For the upper bound replace $\Delta$ by $\alpha_i^2\rho$ or
$\alpha_i^2\bar\rho$ as appropriate, of norm $M X_i^2$, and
replace $M$ by this norm in the disk argument. The pole orders
at $p$ are unchanged and $xy$ still has a nonzero order there.
For the lower bound (1) gives the same divisibility at $p$.

## 3. Opposite endpoint signs

Here $\gamma=m$. The uncancelled poles of $v$ at the two
places above $p$ have order at most $k$, so write
$$
      v=f+\mathrm i l=(r+\mathrm i s)/M,\qquad
      r,s\in\mathbf Z,\quad U=r^2+s^2.
$$
No cancellation at $p$ is assumed. The other nonmatching block
has parameter $\alpha=u+\mathrm i w$ of norm $X>1$. Now $A,B$
are $1,\beta^{-4}$ in some order, where $\beta=\alpha/\bar\alpha$.
At either place above $p$ the orders of $P,Q$ are opposite,
of magnitude $2k$, so (1) gives $\beta^4\equiv1$ to order
at least $2k$. Factoring $\alpha^4-\bar\alpha^4$ gives
$$
                     M^2\mid u w (u-w)(u+w).
$$
As $p\nmid X$, exactly one of the four factors is divisible by
$p$. All four are nonzero by primitivity and odd norm $X>1$.
Thus $X\ge M^4/2$.

Consider the Gaussian integer
$$
   J=M^4\big(t(1-t)+2\mathrm i f l\big)
        =U(M^2-U)+2\mathrm i rs M^2 .
$$
By (2) and $S=2v+x+y$ we have $2J=M^4 S\bar g$, so $J\ne0$.
Moreover
$$
           (\bar J/J)^2=(xy\,\bar S/S)^2=\beta^{-4}.           \tag{3}
$$
To check the last equality, $S^2=x^2+y^2+2$ gives the quotient
$(x^2+y^2+2x^2y^2)/(x^2+y^2+2)$. It equals $B/A$ if $i=1$
and $A/B$ if $i=2$, by (1).

It follows that $J$ is $\alpha^2$ times a rational number or
a purely imaginary rational number. The coordinates of
$\alpha^2$ are coprime since $u,w$ are coprime of opposite parity.
Both coordinates of $J$ are even. Thus
$$
         J=\zeta d\alpha^2,\qquad
         \zeta\in\{1,-1,\mathrm i,-\mathrm i\},\quad
         d\in2\mathbf Z_{>0}.
$$
Since $t<4$, $|t(1-t)|<12$ and $2|fl|\le t<4$, we obtain
$d=|J|/X<2\sqrt{160}<26$. In particular $M^2\nmid d$ even
at $p=5$.

As $M^2\mid\Im J$, the factor carrying $p$ among $u,w,u-w,u+w$
must be $u$ or $w$ when $\zeta=\pm1$, and $u-w$ or $u+w$
otherwise. In the first case $|J|\pm\Re J$ are $2du^2,2dw^2$
in some order. In the second case they are $d(u+w)^2,d(u-w)^2$
in some order. Hence one of
$$
                      \frac{|J|\pm\Re J}{2M^4}
$$
is a positive integer $C$. Their product is $f^2l^2$, so
$$
                t(1-t)=\pm(C-f^2l^2/C).
$$
The positive sign is impossible since
$t(1-t)+f^2l^2/C\le t-3t^2/4\le1/3$. Thus
$$
        C=t^2-t+f^2l^2/C < 12+4/C,\qquad 1\le C\le12 .       \tag{4}
$$

The denominator $M$ is prime to six. Reducing
$C^2+Ct-Ct^2-f^2l^2=0$ at three and sixteen gives the following
short check. Take $t=f^2+l^2$ and try the listed squares in
each coordinate.

| Modulus | Possible squares | Surviving $C$ in $[1,12]$ |
|---:|---|---|
| 3 | $0,1$ | $3,6,9,12$ |
| 16 | $0,1,4,9$ | $4,8,12$ |

Thus $C=12$. But then
$$
 t^2-t-2f^2=12-(2+l^2/12)f^2
   >12-(2+l^2/12)(4-l^2)\ge4,
$$
contradicting (2) since $2|f|<4$. This proves the theorem.

## 4. Consequences for four primes

Suppose a primitive proper grid has exactly four distinct center
primes, all of width one. The
[endpoint restrictions](../split-edge/) leave, apart from the
all-full case, three distinct full rows of the same parity and
one balanced row. Suppose this last row omits $a$, after
interchanging the corners and reversing $d$ if necessary.

Let $s$ be the missing full direction of the common parity.
Deleting the $b$ slot is a bijection from the four directions
of that parity to the four projected blocks. The theorem gives
$$
     \text{square product on the axis at }\pm a
            \quad\Longrightarrow\quad s_c\ne s_d.              \tag{5}
$$
This restriction alone uses no bounded search.
The [subsequent certificates](split-y-last.md) exclude the square
product altogether in this four-prime configuration. In particular
the denominator bound below for odd $k$ now holds for every $s$.
A [separate finite certificate](split-x.md) further forces
**opposite endpoint signs at the balanced prime itself**, with
the same square-axis hypothesis and no restriction on $k$.

For a concrete consequence, suppose $k$ at the balanced prime
is odd, in particular if $e$ is squarefree. The denominator of
$U_s$ is $M$ or $M^3$. Indeed the full rows are orthogonal to
$s$, and its dot product with the primitive balanced row has
absolute value one or three. If this denominator is at most
$10^8$, the [signature theorem](variable-denominators.md)
forces the outer gcds at $1\pm a$ to be squares. This is
because the central pair gcd at $a$ is $M$, the only nonsquare
one, so $a$ must be the inactive corner. The rule is invariant
under the normalization there, with the two axes interchanged
if the corners are exchanged.

Thus for $s_c=s_d$ the denominator exceeds $10^8$.
In particular $M>10^8$ if the endpoint signs at $p$ are
opposite, since then their contributions to the dot product
cancel. In all cases with $s_c=s_d$ one has $M>464$.
If instead the omitted slot is an edge, an odd exponent
already forces the same denominator bound by the nonsquare
central edge gcd, without (5).
