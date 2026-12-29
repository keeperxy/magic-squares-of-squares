# Excluding a Hadamard block of norm 1217

**Proposed computer-assisted proof, 2026-12-29. AI-generated, unrefereed.**

**Claim.** In a primitive proper grid with all center primes full and
exactly four occupied directions, all of the same parity, no block
has norm 1217. This
allows arbitrary sizes and multiplicities in the other three blocks.
There is no assumption on the outer gcds. In particular this covers
the 1217 case of [issue 2](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2),
where the two nonsquare products alone force four occupied
directions by the [empty-row argument](outer-characters.md#1-normalization-and-support).
For four full primes with the same sign product and unrestricted
outer gcds, the [endpoint rank theorem](../endpoints/) supplies
this last step.

We use a single [signed-coordinate curve](../four-prime-endpoints/signed.md).
Reduction at 1217 distinguishes two different points of order two.
A Gaussian descent and two successive divisions by two modulo the
marked subgroup force the wrong one. The argument needs no elliptic
rank computation.

## 1. Restricting the slope

Use the [Hadamard convention](README.md#1-orientation) with signed
half phases $Z_j$ in slot order $a,b,c,d$, and four rows $s_i$
starting with $+1$ and having product $+1$. Here we use **integral**
offsets $(a,b,c,d)=(a,b,a+b,a-b)$, so
$\Im Z_j^2=j/e^2$. Put $p=1217$ and use the orientation in which its
Gaussian factor is $31+16\mathrm i$. Conjugating every parameter
negates every offset and is allowed. Write $s$ for this row. Then
$$
 U_s=\prod_j Z_j^{s_j}=(B+\mathrm i A)/n,\qquad
 B+\mathrm i A=(31+16\mathrm i)^8,\quad n=p^4,\quad K=B^2-A^2.
$$
This follows by orthogonality. In particular
$$
 K=257\cdot1151\cdot1206017\cdot3081673031039.
$$
Each of the four primes is a square modulo $p$.

Any prime $q$ of an outer progression gcd divides $K$. Indeed all
roots are odd, and fullness gives $q\nmid e$. On reducing the
coefficient grid modulo $q$, one of the two corner offsets divided
by $e^2$ is zero and the other is $\pm1$, so both edge offsets
divided by $e^2$ are also $\pm1$. Thus one $Z_j^2$ is $\pm1$ and
the others are $\pm\mathrm i$. The real part $K/n^2$ of $U_s^2$
vanishes. Consequently every outer gcd is a square modulo $p$.

Work at the Gaussian prime of $p$ where the orders of the $Z_j$
are $s_j$. We write congruences in its residue field. The quantities $e Z_j^{-s_j}$ are units here and
$$
 (e Z_j^{-s_j})^2\equiv -2\mathrm i s_j j\pmod p.
$$
Indeed $e^2(Z_j^2-Z_j^{-2})=2\mathrm i j$, and $eZ_j^{s_j}$
vanishes at this place. Each left side is a fourth power. Indeed $e Z_j^{-s_j}$ is the
square of a product of four Gaussian block factors, each possibly
conjugated, by the Hadamard convention. Moreover the product of
the four left sides is an eighth power. The chosen block occurs
four times in one orientation, and every other block occurs twice
in each orientation by orthogonality. The constants $-1,2,\mathrm i$
are fourth powers and $(-2\mathrm i)^4$ is an eighth power modulo
$p$. Thus $t=b/a$ must have $t,1+t,1-t$ nonzero fourth powers
and $t(1-t^2)$ an eighth power. Here $a$ is itself a fourth
power, and $abcd=a^4t(1-t^2)$.

For integer roots $u,v,w\equiv1\bmod4$ on an outer progression
with gcd $G$ and middle square $v^2$, put
$z=(u+w)/2,\ z'=(u-w)/2$. Then $v^2=z^2+z'^2$,
$\gcd(v,z)=G$ and the integers $(v\pm z)/2$ have gcd $G$ and
product $(z'/2)^2$. For the gcd equality, any divisor of $v,z$
divides $z'$ as well and all three original roots are odd. Thus
$(2v+u+w)/4$ has square class $\pm G$.

On the progression with middle square $e^2+a$, the middle root
is a nonzero square modulo $p$. Hence with $r=u/v,\ w_0=w/v$,
$$
 r^2=1+t,\quad w_0^2=1-t,\quad 2+r+w_0\text{ is a square modulo }p .
$$
The last expression cannot vanish since $r^2+w_0^2=2$ and $t\ne0$.
Apply the same test to $1/t$ on the progression with middle square
$e^2+b$. The [certificate](block_1217.py) finds six initial slopes
and only $78,1139$ after both progression tests. In particular
$t^2=-1$ modulo $p$.

## 2. A forced reduction

Take $r_j=s_j(+,-,+,-)_j$, and $V=\prod Z_j^{r_j}$, the other
vertex in the mixed pairing $ac,bd$. Orthogonality makes $V$
integral at $p$ and a fourth power on the rational circle. At
the chosen Gaussian place, cancellation of the powers of $e$
uses $s\cdot r=0$. Since $\prod_j s_j=1$ we obtain
$$
 V^2\equiv\prod_j(-2\mathrm i s_j j)^{-s_jr_j}
      =\frac{t(1-t)}{1+t}=1 .
$$
Thus $\Im V\equiv0\bmod p$. Indeed the imaginary coordinate is
$(V-V^{-1})/(2\mathrm i)$.
The [mixed determinant](../four-prime-endpoints/README.md#2-a-square-from-the-two-mixed-pairs)
gives a square
$$
 w^2=(1-2uv)^2+4(u-v)^2,\quad u=A/n,\quad v=s_a s_c\,\Im V.
$$
Here we have changed both coordinate signs together if necessary.
Since $V$ is a circle square, $1-v=z^2$ with $z$ rational and
nonzero.

Write
$$
 D=n^2+A^2,\quad h=2(2D-3An),\quad c_0=2K,\quad M=h^2+c_0^2,\qquad
 E:\ Y^2=X((X-h)^2+c_0^2).
$$
By substitution
$$
 R=(4Dz^2,4Dnzw)\in E(\mathbb Q),\qquad X(R)\equiv16\bmod p .
$$
The curve has good reduction at $p$ with cubic roots $0,47,1202$.
We use bars for reduction. The finite chord calculation gives
$$
 19\bar R=(47,0).                                                   \tag{1}
$$

For later use put $T=(0,0)$ and take points $P_1,P_2,P_3$ on $E$
of abscissas
$$
 4D(n-A)/n,\qquad 2Dn/(n+A),\qquad 2(n-A)(3n-2A+2B).
$$
The certificate checks rational ordinates by exact square tests.
Write $H_0=\langle P_1,P_2,P_3,T\rangle$. Then $\bar P_1=O$ and
$2\bar H_0=0$.

## 3. Gaussian square classes

Write $\rho=h+\mathrm i c_0$. On $E(\mathbb Q)$ the map
$$
 \delta(P)=X(P)-\rho \pmod{\mathbb Q(\mathrm i)^{\times2}},\qquad
 \delta(O)=1
$$
is a homomorphism with kernel $2E(\mathbb Q)$. For the group law
evaluate the difference of the cubic and the square of a line at
$\rho$. The product of the three classes at its intersections is
trivial, counting multiplicity. Vertical lines give the same rule.
For the kernel, if $v^2=X-\rho$ write $v'=\bar v$ for its Gaussian
conjugate and $u=-Y/(vv')$. Then $u^2=X$. Setting
$t_0=uv+vv'+v'u$ gives the rational half
$$
 (X+t_0,\ -Y-(u+v+v')t_0)
$$
by substitution in the tangent law. Here $X,Y$ denote the coordinates
of $P$. The norm class of $\delta$ is $X$ for $X\ne0$, is $M$ at $T$,
and is 1 at $O$.

We now bound the image using only necessary conditions. Represent
each class by a Gaussian integer $g$, and write $m=\mathrm N g$.
At a prime where $X$ has negative order this order is even, by
the cubic equation. Away from the factors of $2\rho c_0$, the three
factors $X,X-\rho,X-\bar\rho$ are pairwise coprime locally for
integral $X$, so $X-\rho$ has even order there. At an odd prime
$q\mid K$, the real part $h$ is a unit. If $q$ is split, the two
orders of $X-\rho$ above $q$ have the same parity. Indeed they
can be positive only when $X\equiv h\bmod q$, in which case $X$
is a unit and the sum of their orders is even. This leaves only
the rational generator $q$ for either split or inert $q\mid K$.

For odd $q\mid M$ exactly one Gaussian prime above $q$ divides
$\rho$. Work in the two split components. If $X$ is divisible
by $q$, the component of $X-\rho$ at which $\rho$ is a unit
reduces to $-2h$. If $X$ is a unit, the component at which $\rho$
vanishes reduces to $X$. Its product with $X$ is a unit reducing
to a nonzero square, hence a local square. By the cubic equation
the **other** component is a square even if it is a nonunit. Thus only the prime dividing $\rho$ can
occur in $g$. Here and below a unit argument at $X=0$ is replaced
by direct evaluation $\delta(T)=-\rho$.

The prime 5 can be omitted entirely. There $v_5(M)=2$ and
$-2h$ is a nonsquare. If $v_5(X)=1$ then $Y^2/X^2$ reduces to
$-2h$, impossible. If $v_5(X)\ge2$, the order of $X-\rho$ in the
component with $v_5(\rho)=2$ is exactly two or, when $v_5(X)=2$,
even by the cubic equation.

Accordingly the certificate takes all subset products of these
16 generators:

* $\mathrm i,1+\mathrm i$,
* the ten Gaussian primes dividing $\rho$ above the odd primes of
  $M$ other than 5,
* the four rational primes of $K$.

The following tests suffice, with $\chi_q$ the Legendre symbol.

1. For each of the ten primes $q$, put $i_q=h/c_0\bmod q$.
   Evaluating $g$ at $\mathrm i=i_q$ gives the component where
   $\rho$ reduces to $2h$. Its character must be $\chi_q(-2h)$
   if $q\mid m$ and $+1$ otherwise. Indeed $v_q(M)=1$, so for
   $v_q(X)>0$ the order in the other component is odd. This is
   immediate for $v_q(X)>1$ and follows from the cubic for
   $v_q(X)=1$. For a pole the leading unit of $X$ is a square
   by the cubic.
2. For each inert $q\mid K$, $v_q(c_0)=1$. If $X\equiv h\bmod q$,
   then $v_q(X-\rho)=1$ and the norm class is $X$. Consequently
   $\chi_q(m/q^2)=\chi_q(h)$ when $q\mid m$. Otherwise
   $\chi_q(m)=1$ since the norm of $X-\rho$ reduces to
   $(X-h)^2$ at integral $X$, and its leading unit is a square
   at a pole.

Exactly 32 representatives survive, with 32 different rational norm
classes. All 32 satisfy
$$
 \chi_p(g|_{\mathrm i=-78})=1,                                    \tag{2}
$$
and exactly 16 have $\chi_p(m)=1$.
The norm classes of $P_1,P_2,P_3,T$ are respectively
$D,2D,2(3n-2A+2B),M$. The certificate checks all nonempty subset
products are nonsquares and each class is a square modulo $p$.
Thus **every** rational point with $\chi_p(m)=1$ belongs to
$H_0+2E(\mathbb Q)$. Moreover $R$ has the same norm class $D$ as
$P_1$, so $R=P_1+2Q$ for some rational $Q$.

## 4. The incompatible points of order two

For a finite reduction of abscissa $x$, condition (2) reads
$\chi_p(x-47)=1$. At $x=47$ use $47(47-1202)$ in place of
$x-47$, since the other two factors of the cubic give the same
local square class. Likewise the norm character is $\chi_p(x)$
with $M$ substituted at $x=0$. Both characters are positive at
infinity by the pole calculation.

Enumerating the points of the reduced cubic verifies two facts:

* For every point satisfying (2), its 76-fold multiple is $O$ or
  $(1202,0)$.
* Every point killed by 76 has positive norm character.

Now $76\bar Q=38\bar R=O$ by (1). Thus $Q=J+2W$ with $J\in H_0$,
$W\in E(\mathbb Q)$. Since $\bar P_1=O$ and $2\bar J=O$, we have
$$
 (47,0)=19\bar R=76\bar W,
$$
contradicting (2) and the first finite fact. This excludes the block.

## Reproduction

Run the [certificate](block_1217.py) from the repository root.

~~~sh
python3 research/hadamard/block_1217.py
~~~

It uses only the Python standard library. The prime checks factor
$q-1$ by trial division and verify a witness of order $q-1$.
The finite loops concern residue fields and square classes only.
There is no search cutoff on any other block.
