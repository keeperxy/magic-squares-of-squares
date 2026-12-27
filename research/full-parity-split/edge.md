# The remaining case of the outer gcd obstruction

**Proposed computer-assisted proof, 2026-12-27.** AI-generated
mathematics, unrefereed. This continues [the corner case](axial.md).
Here the distinguished slot of the [three-to-one split](README.md#1-three-simultaneous-quotients)
is an edge. Exchanging the axes negates the difference slot and
negating $b$ interchanges the edges. Arrange that the distinguished
slot is $c$ and the minority row is
$$
                  (1,\epsilon,\delta,-\delta).
$$
**Then $L_b$ cannot be a square** if the two majority blocks $Q_a,Q_b$
are each a single prime power. There is no restriction on the number
of primes in $P,Q_d$ or on the exponents.

## 1. Normalization and the five possibilities

Suppose $L_b$ square and retain the normalized notation of
[the two-class lemma](axial.md#1-a-two-class-lemma), including
$A>0$, $V,U,T$, $w,D,H$ and $g$. Here we use **new** block products
$$
                         X=P Q_d,\qquad Y=Q_a Q_b .
$$
The classes with unequal edge signs now consist of $P,Q_a,Q_b$.
Relative to the first coordinate, $Q_a,Q_b$ have opposite pairs of
edge signs. Choose the signs of $p_1,p_2$ as in that lemma so that
$Y^2\mid eT$, without imposing a condition at $P$. Hence
$T=hY/X$ for a positive integer $h$.

Write $C=1+\epsilon-\delta$ and $F=R_a+\epsilon R_b-\delta R_c$.
By [the unit quotient](quotients.md#1-statement),
$M=e^2F/X^4$ is integral and $M/C\equiv1\bmod240$. Thus
$|M|h^2=|F|T^2<12$, so $M=C$ and
$$
                        FT^2=C h^2. \tag{1}
$$
This gives $T>h\sqrt{|C|/3}>1/2$. If $h$ is odd then $V$ is
even. The dyadic calculation in [§2](axial.md#2-a-small-integer)
gives $8\mid B$ and $128\mid V$, whence $T^2\equiv1\bmod64$.
Since $F\equiv C\bmod128$, this excludes $h=3$.
The five possibilities for $k=C h^2$ are $1,4,-1,-4,3$.

Use the variables
$$
 x=(A+\delta U)/T,\quad y=(A-\delta U)/T,\quad
 S=x+y-1=H/T^2,\quad t=1/T^2=xy+S.
$$
Indeed $A^2-U^2=1-H$. Thus $0<x,y<2/T$ and $S>0$.
Put $d_0=xyS$, $K=k t^2-(x-1)^2$. We have
$$
 (1-x)T=V-\delta U,\quad (1-y)T=V+\delta U,\quad
 K=t(\epsilon R_b-\delta w),\quad
 R_b^2-w^2=a^2+D^2=4d_0/t^2 .
$$
The identity for $K$ follows from $(V-\delta U)^2=R_a-\delta D$
and (1). Thus $(K^2-4d_0)^2=4K^2t^2w^2$. Substitute
$w^2=a^2(t^2/(4d_0)-1)$ from [equation (2)](axial.md#2-a-small-integer),
$4t^2a^2=(x+y)^2(4S-(x-y)^2)$ and
$t^2-4d_0=(x-1)^2(y-1)^2$ to obtain $G_k(x,y)=0$, where
$$
 G_k=\frac{4d_0(K^2-4d_0)^2-
 K^2(x+y)^2(4S-(x-y)^2)(x-1)^2(y-1)^2}{t^2}. \tag{2}
$$
The division is exact in the polynomial ring.

## 2. Denominators

At each $p^n\parallel e$, $R_j$ has valuation $-2n$.
After multiplication by $e^2$, its residue is $I s_j$ times the
corresponding integral offset for a common $I^2=-1$ and the row
oriented with $s_a=1$. At an unequal-edge row, $w$ has leading
term $\pm I b$, so $a^2+w^2$ has valuation $-4n$ since $a^2-b^2=cd$.
Hence $a^2+D^2$ is a unit by the product identity in axial.md.
In particular $H,1-H$ are both units, since $4H(1-H)=a^2+D^2$.

At $Q_a$ the oriented row is $(1,-\epsilon,-\delta,\delta)$.
Here $R_a-\delta D$ has valuation $-2n$ and $R_a+\delta D$
has valuation $2n$ by the [axial factorization](../four-prime-endpoints/quartic.md#3-the-sign-calculation).
At $Q_b$ and $P$ these valuations are reversed.
Using the squares of $(1-x)T,(1-y)T$ we obtain
$$
\begin{array}{c|c|c|c}
 &v_p(T)&v_p(1-x)&v_p(1-y)\\ \hline
 Q_a&n&-2n&0\\
 Q_b&n&0&-2n\\
 P&-n&2n&0 .
\end{array}
$$
At $Q_a$ we have also $v_p(\epsilon R_b+\delta w)=-2n$, so
$\epsilon R_b-\delta w$ has valuation $2n$. Thus **$K$ is integral
at $Q_a$**. Also $y$ is a unit there by $xy=(1-H)/T^2$.

At $Q_d$ both $x,y$ are integral by their definitions. Away from $e$
their only possible denominator prime is 2, and only for $h=2$.
In particular $x$ has a denominator divisible by every prime of $Q_a$.

## 3. Negative levels

For $C=-1$ we have $\epsilon=-1$, $\delta=1$. Write
$v=\min(v_2(a),v_2(b))\ge4$, $a=2^v a_0$, $b=2^v b_0$.
Modulo $2^{2v+4}$ the following expansions suffice after the
multiplications indicated below:
$$
 F=-1+b^2+ab+O(2^{4v-3}),\qquad
 \frac{T^2}{h^2}=
 \begin{cases}
 1-a^2/4\pm ab+O(2^{4v-5}) & h=1,\\
 1-3a^2/8+O(2^{4v-8}) & h=2 .
 \end{cases}
$$
Here $O(2^r)$ means valuation at least $r$. For $F$ use
$R_j=1-j^2/2+O(2^{4v-3})$. Up to sign
$A=1-a^2/8+O(2^{4v-7})$. For odd $h$ use $2UV=-ab/w$
with $U$ odd and $U^2=R_a-V^2$. For even $h$, $U$ has valuation
at least $2v-1$ and $V$ is, up to sign,
$1-a^2/4+O(2^{4v-5})$, with the same dyadic sign as $A$ since
$v_2(T)=1$. All expansions follow by squaring or the binomial series.

Multiply $FT^2/h^2+1=0$ by 4 or 8 respectively and divide by $2^{2v}$.
One of
$$
 a_0^2+4b_0^2,\quad a_0^2+8a_0b_0+4b_0^2,\quad
 3a_0^2+8a_0b_0+8b_0^2
$$
must vanish modulo 16. Odd $a_0$ is impossible. With $a_0=2u$
and $b_0$ odd, division by four gives nonzero residues modulo four
for either parity of $u$. This eliminates both negative levels.

## 4. Levels one and four

Here $C=1$. At $p^n\parallel Q_a$ the integrality of $K$ gives
$$
          t=\nu(x-1)+O(p^{2n}),\qquad \nu=\pm1/h .
$$
Indeed one of $ht\pm(x-1)$ has valuation $-2n$. Consequently
$y\equiv\nu-1\bmod p^{2n}$ by $t=xy+x+y-1$.
For $h=1$ the unit condition on $y$ forces $\nu=-1$.
The prime-power hypothesis on $Q_a$ gives a single choice of $\nu$.

Consider $N=(1-x)(g-4\nu)$, where $g=(4t-1)/S$.
At $Q_a$ we obtain
$$
 N=(1-x)\frac{4(t-\nu(x-1))-1-4\nu y}{S}
             \equiv (2\nu-1)^2\pmod {p^{2n}} .
$$
At $P$, $g$ has valuation $-2n$ since $H$ is a unit, cancelled by
$1-x$. At all other odd primes, $g$ is integral by the argument in
[the two-class lemma](axial.md#2-a-small-integer).
At 2 that argument gives $g\equiv3$ or $6\bmod8$ respectively, so
$N$ is integral also when $x$ has a factor two in its denominator.
Thus $N$ is an integer. The bounds $2<g<9$ and $0<x<4$ give
$|N|<39$. Since $p\ge13$ by the
[exclusion of 5](../four-prime-endpoints/quartic.md#6-several-primes-per-direction),
we get $N=(2\nu-1)^2$ exactly.

For $h=1$, $g\equiv3\bmod32$ by (3) of axial.md, since
$128\mid V$ and $64\mid B^2$. Further $A^2,U^2\equiv1\bmod64$,
so $x\equiv0$ or $2\bmod32$. Hence $N\equiv\pm7\bmod32$,
contrary to $N=9$. For $h=2$, $\nu=1/2$ gives $N=0$ although
$x\ne1$ and $g>2$. For $\nu=-1/2$ we have $(1-x)(g+2)=4$,
which gives
$$
                 (2x-1)(2(x+1)y+3x-3)=0 .
$$
The denominator of $x$ rules out $x=1/2$. But
$$
 G_4\left(x,\frac{3(1-x)}{2(1+x)}\right)
      =-108\frac{x^3(x-1)^4(2x-1)^3}{(x+1)^6}
$$
leaves no permissible $x$.

## 5. Level three and the two auxiliary polynomials

Now $C=3$, $h=1$, $\epsilon=1$, $\delta=-1$. We have $T>1$
and $0<x,y<2$. The [exact certificate](edge.gp) produces two
integer polynomials $f_1,f_2$ of bidegree at most $(8,8)$ with
**integer values** at the required point. Each value vanishes
modulo enough small primes to force actual vanishing. This is a
Runge argument on a fixed curve, with no bound on $e$.

For clarity, the following describes the integrality check.
Let $G=G_3$. Its degree in each variable is eight. At $Q_a$ put
$z=1/x$. At $z=0$, $z^8G(1/z,y)$ becomes
$$
           (3(y+1)^2-1)^2(36y^3+72y^2+12y+1).
$$
The first factor vanishes modulo $p$ by integrality of $K$.
It is coprime to the second modulo $p$, since the resultant of
$3(y+1)^2-1$ and the cubic is $3^3\cdot11^2$ and $p$ splits.
At $Q_b$ put $z=1/y$. At $z=0$, $z^8G(x,1/z)$ becomes
$$
                 9(x+1)^2\left(36x(x+1)^4+(x-1)^2\right).
$$
The **quintic** factor vanishes modulo $p$, since
$t/y=x+1+(x-1)/y$ is a unit. The two factors are coprime modulo $p$.

In each case lift the selected factor, made monic, together with
its complement modulo $z^8$. At each new order subtract the known
product terms and divide the error by the complementary factor
modulo the selected factor to find the monic lift's correction of
smaller degree. This works over the local integers by the stated
coprimality and the unit leading coefficients. At the point in
question the complementary factor remains a unit. Therefore the
lifted selected factor vanishes modulo $z^8$ locally.

The functions `branch` and `remainders` perform these operations
over the rationals. The latter computes the remainders of powers
through degree eight by multiplying by the variable and subtracting
the leading multiple of the monic lift. The matrix in `integralspace`
requires the remainder of $z^8 f$ to be zero modulo $z^8$ at both
branches. For example $x^i y^j$ contributes the remainder of
$z^{8-i}y^j$ at the first one. Thus every integer coefficient
vector in this kernel gives a value integral at both denominator
primes, hence an integer. Omitting one monomial only restricts
the search space.

### Local values and elimination

For the auxiliary primes $q\equiv3\bmod4$ in the script, all
coordinates are integral and $T$ is a unit. For each of the four
offsets take $A_j=(x_j+y_j)/2$, $B_j=(x_j-y_j)/2$ from the
normalized signed roots. The four $A_j+\mathrm i B_j$ lie in
one square class of the norm-one group. Indeed their squares are
the phases $W_j$, whose ratios are fourth powers by
[the full-row formula](quotients.md#2-cube-roots-at-the-remaining-primes).
The possible sign disappears since $-1=\mathrm i^2$.
Membership in the square subgroup is equivalent to $(1+A_j)/2$
being a square, including zero. This follows by halving a circle
angle algebraically, with $\pm\mathrm i$ available when $A_j=-1$.

The function `localpairs` tries each common class and tabulates
$(R_j,A_j)=(2A_j^2-1,A_j)$ at $j=2A_jB_j$. It tests the two
additional squares $2R_a\pm(R_c+R_d)$ from the axial factorization,
enumerates $p_1,p_2$, and imposes $T^2(R_a+R_b+R_c)=3$. Thus the
listed residue pairs include every possible $(x,y)$.

The remaining lattice operations choose two small polynomials in the
kernel. The script checks their residues directly and bounds their
absolute values by the sum of absolute coefficients after shifting
both variables by one. These bounds are
$$
 98493158590082012784114,\qquad 116746470002096426568588 .
$$
Both values are divisible by the product of the fourteen tested primes,
$223632650974841340691271417$. Hence both values are zero.
Finally the gcd of $\operatorname{Res}_y(G,f_i)$, up to a nonzero
constant, is
$$
     x^2(x-2)^2(2x-1)\left(36x(x+1)^4+(x-1)^2\right)^8 .
$$
This cannot vanish for $0<x<2$ with the required denominator.
That completes the proof.

Run from the repository root with PARI/GP 2.19.1. The successful run
prints the two bounds, the local residue sets and `Verified`.

~~~sh
gp -fq -s 256M research/full-parity-split/edge.gp
~~~
