# A square axis through a deficient endpoint

**Proposed computer-assisted proof, 2026-12-30. AI-generated and unrefereed.**

Use the [one-balanced indices](../one-balanced/bounds.md#1-indexing-the-comparisons)
for a primitive grid of nine distinct positive squares with center
$e^2$. The balanced power $P=p^k$ omits the edge $d$. There are
three full directions of one parity. Exchange $a,b$ and negate $d$
if needed so the missing full direction has **equal** edge signs.
Assume $Q_a,Q_b$ are each a single prime power. There is no
restriction on the number of primes in $Q_c$.

**Theorem.** For $m=1$ the product $L_b$ of the outer root gcds
at $1\pm a$ is nonsquare, for every choice $z=a,b,c$ in these
coordinates and every exponent. This includes the three possible
exceptions in [the edge-index result](../one-balanced/advance-edge-axis.md).
The same conclusion holds for $m=3$ if the two ordinary corner
signs at $p$ agree.

## 1. A disk with a pole on only one side

Write $Y=Q_a Q_b$, so $e=PYQ_c$. Use $X_1,X_2,Y_1,Y_2$
in the [axial table](axial-recovery.md#1-statement) on $a,c,d$.
One $X_i$ is empty, the other is $Q_c$, and the matching blocks
$Y_1,Y_2$ are $Q_a,Q_b$ in some order. Indeed, relative to the
missing row, the full row indexed by $c$ changes both corner
signs, and either other row changes just one edge sign.
Write $\beta_j=\alpha_j/\bar\alpha_j$ for the four phases in
table order, with norms of the $\alpha_j$ equal to the block
products and odd real parts. At the balanced prime orient
positively at $a$ and write $\delta$ for the sign at $c$.
With $\lambda=\rho/\bar\rho$ of norm parameter $P$ (so $\rho$
is a Gaussian prime power up to a unit, with odd real part),
the circle roots are
$$
 Z_a=\lambda\beta_1\beta_2\beta_3\beta_4,\quad
 Z_c=\lambda^\delta\frac{\beta_1\beta_3}{\beta_2\beta_4},\quad
 Z_d=\frac{\beta_1\beta_4}{\beta_2\beta_3}.
$$
These follow by orders and the normalization modulo four.
Split the contribution at $p$ by taking
$$
 b_j=\beta_j^2\lambda^{[s_{j,c}=\delta]},
 \qquad (s_{1,c},s_{2,c},s_{3,c},s_{4,c})=(+,-,+,-).
$$
Thus $Z_a^2=\prod b_j$, $Z_c^2=b_1 b_3/(b_2 b_4)$,
$Z_d^2=b_1 b_4/(b_2 b_3)$ and $Z_cZ_d=b_1/b_2$.

Assume $L_b$ square. The [edge factorization](../one-balanced/edge.md#2-two-axes-and-their-outer-gcds)
at the two opposite-sign pairs gives rational
$h_\pm^2=\Re Z_a^2\pm(\Re Z_c^2-\Re Z_d^2)/2$ with $e h_\pm$
odd integers, since the extra powers at $p$ are even and the
normalized right sides are $1\bmod4$. Choose $h_+h_-=\Re(Z_cZ_d)$.
As in [axial recovery](axial-recovery.md#2-two-square-roots-on-the-unit-circle)
put $A=b_1^{-2},B=b_2^{-2},C=b_3^2,D=b_4^2$. Substitution gives
$$
 S_\pm=(h_+ b_3\pm h_- b_4)/Z_a,\quad
 S_+^2=C+D+2A,\quad S_-^2=C+D-2B,\quad S_+S_-=C-D.
$$
In particular $(A-B)(C+D)=2(AB-CD)$.

At the empty $X_i$ use $(S,\gamma)=(S_+,1/b_1)$ if $i=1$
and $(S_-,\mathrm i/b_2)$ if $i=2$. Write $j=[s_{i,c}=\delta]$,
so $\gamma$ is a unit times $\lambda^{-j}$. Set
$$
 x=\pm b_3/\gamma,\quad y=\pm b_4/\gamma,\qquad
 v=(S/\gamma-x-y)/2,\quad t=v\bar v,\quad g=v+\bar v-2tv .
$$
Name the variable with larger exponent of $\lambda$ first,
interchanging $x,y$ if necessary. The exponents are $1+j,j$.
Choose each sign to cancel the pole in its matching block, as
in [the disk argument](axial-recovery.md#3-an-integer-in-a-disk).
Indeed at that pole $(S/\gamma)^2=x^2+y^2+2$ differs from
the corresponding square by an integral quantity. There is only
one sign to impose per variable. At two all $b_l,Z_a$ reduce
to one modulo two, and $h_\pm$ are odd. Thus $v$ is integral
there too. The squared sum now gives
$$
       \bar\rho^{1+j}v\in\mathbf Z[\mathrm i],\qquad |v|<2.
$$
Indeed the only possible pole is where $\lambda$ has a pole.
Strictness follows since $C\ne D$ by their distinct supports.

## 2. A bound for the matching product

The squared sum and its conjugate give
$$
          xy+2v(x+y)=1-2v^2,\qquad \bar g xy=g.
$$
Here $g\ne0$. Otherwise imaginary and real parts give $v=0,\pm1$.
Zero would imply $xy=1$, impossible at $p$. For $v=\pm1$ and
$j=1$, $xy$ has the unique largest pole where $\lambda$ has
a pole. For $j=0$ at the same place, division by $x$ gives
$y\equiv-2v$. But $A-B$ reduces to $\gamma^2$ since the other
nonmatching $b_l$ has a pole. Dividing
$(A-B)(C+D)=2(AB-CD)$ by $\gamma^4 x^2$ gives $1\equiv-2y^2$.
This would imply $p\mid9$.

Put $d_0=P^{1+j}$. Both $d_0v$ and $d_0t$ are integral, so
$N=d_0^2 g/2=d_0^2(\Re v-tv)$ is a nonzero Gaussian integer.
By $N/\bar N=xy$, its divisor includes the reduced numerator
$\alpha_3^2\alpha_4^2\rho^{1+2j}$ up to a unit. Hence
$$
    YP^{(1+2j)/2}\le |N|
       \le d_0^2\sqrt t\max(|1-t|,t)<8d_0^2,
    \qquad \boxed{Y<8P^{3/2+j}}.
$$

For $m=3$ with equal corner signs the
[equal-multiplier comparison](../one-balanced/bounds.md#1-indexing-the-comparisons)
gives $P^4<2Y$, impossible since $p\equiv1\bmod8$ by the
[edge theorem](../one-balanced/edge.md#1-statement).

## 3. All three indices at m = 1

Use the [Vieta recurrence](../one-balanced/advance-individual.md#2-the-case-m1)
with two replacements, bounding $Q_c$ once by each $Q_f$,
$f=a,b$. In multiplicative form it gives
$$
 Q_c\le 5^{3/4}Q_f^{3/2}P^{3/4+3[f=z]/4-[c=z]/2}.
$$
The geometric mean gives $Q_c\le 5^{3/4}Y^{3/4}P^{9/8}$
since at most one of $a,b$ is $z$. Therefore
$$
      2^{-16}P^8<e=PYQ_c
       <5^{3/4}8^{7/4}P^{19/4+7j/4}<2^7 P^{13/2}.
$$
The lower bound is the [edge certificate](../one-balanced/advance-edge.md#6-reproduction-and-conclusion).
Thus $P<2^{46/3}<205^2$. The [existing sieve](../one-balanced/sieve.md#5-completed-calculation)
excludes odd $k$ already in this small range. By the edge theorem
$p\equiv1\bmod8$ and $2$ is a fourth power at $p$. Below 205
this leaves $73,89,113$. Thus $k=2$. We must have $j=1$ since
otherwise $P^{13/4}<2^{23}$.

## 4. Checking the three disks

Write $w=\bar\rho^2 v$. At the zero of $\lambda$ both $x,y$
vanish modulo $\rho$. The first equation of §2 gives
$$
   |w|<2P,\qquad 2w^2\equiv\bar\rho^4\bmod\rho .
$$
Here $xy$ is a square in $\mathbf Q(\mathrm i)$ since $k$ is even.
So $|N|$ is rational by dividing $N$ by a norm-one square
root of $xy$. In particular with $F+\mathrm i G=w\rho^2$ and
$U=w\bar w$ the positive integer
$$
           |N|^2=((P^2-U)F)^2+(GU)^2
$$
must be a square.

The [enumeration](endpoint_axis.py) takes $\rho$ to be the square
of a Gaussian prime with odd real part. Changing its sign or
conjugating all variables preserves the test. For $\rho=r+\mathrm i s$
the quotient modulo $\rho$ is $\mathbf Z/P$ via $\mathrm i\mapsto-r/s$,
since the map is onto with kernel of index $P$. The two residues
of $w$ differ by negation, so only one is needed. For each
imaginary coordinate the program runs through the corresponding
arithmetic progression of real coordinates in the open disk.

With assertions enabled, from this directory run

~~~sh
(cd ../one-balanced && python3 -B sieve.py 42025)
python3 -B endpoint_axis.py
~~~

The sieve uses python-flint 0.9.0. The disk test uses only Python
integers. Its columns are $p,P$, number of representatives and
number with positive square norm.

~~~
norm limit 42025 after preliminary filters 13 survivors [0, 0]
73 5329 66973 0
89 7921 99537 0
113 12769 160475 0
~~~

This excludes the square assumption. It gives no obstruction
when $L_b$ is nonsquare, and the exchanged axis with the missing
direction in a matching block requires a separate argument.
