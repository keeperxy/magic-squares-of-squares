# A squarefree large corner sharing exactly one prime

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $x=c$ or $d$ be one of the two largest coefficient corner roots
in a primitive magic square of nine distinct positive squares. Suppose
$$
        x=pqr,\qquad G_b=p,\qquad G_i=G_j=1
$$
for three different primes, where $G_h=\gcd(x,z_h)$ and $z_h$ are
the other three corner roots. Call $b$ the shared line. Write $y_h$
for the midpoint root of $x,z_h$ and take
$$
 w_h=(Z_h+\sqrt2\,y_h)/x,\qquad Z_h=\pm z_h,\qquad
 \lambda=1+\sqrt2,\quad w_*=\sqrt2+\sqrt3 .
$$
Each $w_h$ is positive of norm $-1$, and changing the endpoint
sign inverts it. The primes are all $\pm1\bmod8$ and at least 7.
At an unshared prime the three orders are $\pm1$, and at $p$
the order of $w_b$ is zero while the other two orders are $\pm1$.
These facts and $w_*^{-1}<w_h<w_*$ follow from the
[corner calculation](../progression-extension/two-primes.md#1-from-two-primes-to-one-unit).

**Theorem at seven.** We must have $p\ne7$. In fact this
exclusion holds with arbitrary exponents on the other primes,
$$
 x=7q^k r^\ell,\quad k,\ell>0,\quad G_b=7,\quad G_i=G_j=1
 \quad\Longrightarrow\quad\text{no such grid}.
$$
Thus if either large corner root has just three distinct prime
factors, one of them 7 to the first power, at least one of the
other two primes must also be shared. Indeed
[the character at 7](../three-primitive-characters/small-primes.md#2-counting-zero-endpoints-at-7)
forces sharing at 7.

The [eight-gcd argument](characters.md) further shows that for
a single shared prime $p\le100000$, the shared line must be a side.
In the right table below its norm sign must be $\nu=+1$. The
unshared primes may have any positive exponents. At $p=17$ the
[rank-one argument](seventeen.md) also rules out the remaining
right-table quotient. The left table at 17 is open. If $7\parallel x$
and no prime is partially shared, [the second shared power](../three-squarefree-two/)
must be on the diagonal.

The sign row at a prime means its orders, up to simultaneous
negation. The two unshared rows must differ. There are two cases.

* **The two primitive columns differ between rows.** This means
  their relative sign at $q$ is different from that at $r$.
  Exactly one primitive column, called $i$, has the same relative
  sign to $b$ at both primes. After orienting as in §1 and naming
  the primes accordingly, the following restrictions hold.
  $$
  \begin{array}{c|c|c|c}
   b & \text{lower bound on }q& \text{upper bound on }q&
          \text{upper bound on }r\\ \hline
   \text{side}&p^2/\sqrt3<q&q<19r^2&r<8q^2\\
   \text{diagonal}&p/\sqrt3<q&q<29pr^2&r<8q^2
  \end{array}
  $$
  On a side we also have $p^4<8qr$, hence $p^4<152r^3$.
  If $p\equiv7\bmod8$ and the norm sign $\nu$ in §1 is
  positive, the side bound improves to $p^4<\tfrac{1+\sqrt3}{2}q$.
  For one of the two norm signs on the diagonal the lower bound
  improves to $p^2/(1+\sqrt6)<q$.

  Put $t=w_i/w_b=(u+v\sqrt2)/p$. The integer $u$ is **never a
  square**, by the [two unshared primes argument](square-trace.md).
  In particular **$p=7$ is impossible**. It would force
  $u=11$, $|v|=6$. The [neighboring-line proof](seven-side.md)
  and the [side-diagonal proof](seven-mixed.md) rule out the
  resulting ratio even for arbitrary proper rational grids. On a
  shared side both $q,r$ must see $u$ as a nonzero square.
* **The two primitive columns keep their relative sign.** The
  shared column alone then differs between the two rows. The
  single-prime quotient is now $t=w_i/w_j=(u+v\sqrt2)/p^2$.
  Section 3 gives square, fourth-power and size restrictions
  in both cases, including a character of $qr$ modulo $p$ in
  this second case. For $p=7$ the only possible numerators
  are [51](seven-pair.md) and [113](seven-113.md). Both
  contradict the midpoint equations.

There is no input height bound. These are necessary conditions
and leave the general configuration open.

## 1. The three orientations

First align all three columns at $q$. If they also align at $r$,
the primitive columns have opposite orders at $p$, since otherwise
they are in one unit orbit, contrary to the
[one-step theorem](../progression-descent/one-step.md).
Then $w_iw_j/w_b^2$ is a positive unit. The
[whole-power argument](../progression-extension/two-primes.md#2-four-primitive-coordinates)
applies with its $G=p$ and $J=qr$. Indeed $Jw_b$ has coprime
coordinates, as at each prime of $J$ one of the conjugates is
a unit. The remaining argument there uses that $G$ is a prime
power and the coprimality of these coordinates, and places no
prime-power condition on $J$. This rules out identical rows.

When the relative sign of the primitive pair varies, choose $i$
as in the statement and orient it to agree with $b$ at both
unshared primes. Invert $j$ if needed to give opposite orders
to $i,j$ at $p$. Name the unshared prime where everything now
agrees $q$. When the relative sign is constant, align the
primitive columns at both unshared primes, so their orders at
$p$ must again be opposite by the one-step theorem. Orient $b$
to agree with them at $q$. Choosing the places gives the two
tables
$$
  \begin{array}{c|rrr}
    &w_b&w_i&w_j\\ \hline
   p&0&1&-1\\
   q&1&1&1\\
   r&1&1&-1
  \end{array}
  \qquad\qquad
  \begin{array}{c|rrr}
    &w_b&w_i&w_j\\ \hline
   p&0&1&-1\\
   q&1&1&1\\
   r&-1&1&1 .
  \end{array}                                                   \tag{1}
$$

In either table let $Q=q$ on the left and $Q=qr$ on the right,
and put $P=x/Q$. Write
$$
 A=\sqrt{w_iw_j}=(R+H\sqrt2)/Q,\qquad
 T=\sqrt{w_i/w_j}=(a+b'\sqrt2)/P .
$$
These positive square roots belong to $\mathbf Q(\sqrt2)$
by the [square-root factorization](../partial-double-support/README.md#1-proof-of-lemma-1).
Indeed all finite orders of the products are even, the ring
$\mathbf Z[\sqrt2]$ is norm Euclidean and the remaining totally
positive units are squares. The integer coordinates satisfy
$$
 R^2-2H^2=\nu Q^2,\qquad a^2-2b'^2=-\nu P^2,\qquad \nu=\pm1,
$$
with each pair coprime. Both $a,b'$ are units modulo $p$, as
$PT$ has order zero at one place and two at the other.
The real bounds on $A,A^{-1}$ give
$$
 |R|<\sqrt3 Q,\quad |H|<\sqrt{3/2}\,Q,\qquad
 Q^2\le R^2+2H^2<5Q^2 .
$$
In fact $R^2+2H^2<3Q^2$ if $b$ is the diagonal since then
$A^2+A^{-2}=w_iw_j+(w_iw_j)^{-1}<6$ by the
[two-side estimate](../diagonal-series/README.md#1-two-ratios-supported-at-one-prime).
Both $R,H$ are nonzero because $Q>1$.

Since $w_i=AT$ and $w_j=A/T$,
$$
 z_i^2-z_j^2=8RH ab',\qquad
 x^2+z_i^2+z_j^2=(R^2+2H^2)(a^2+2b'^2).                       \tag{2}
$$
For the second identity expand the two squares and use the
norms. The appropriate left side is divisible by $p^2$ by
the corner identity. Since $a^2+2b'^2$ is a unit modulo $p$,
$$
 \begin{cases}
    p^2\mid RH & (b\text{ a side}),\\
    p^2\mid R^2+2H^2 & (b\text{ the diagonal}).
 \end{cases}                                                    \tag{3}
$$
In the first case one coordinate is divisible by $p^2$.
In the second case with $\nu=-1$ the expression factors as
$(2|H|-Q)(2|H|+Q)$ with coprime positive odd factors.
This gives all the stated lower bounds on $q$ in the left
table and the same bounds on $qr$ in the right table.

For a side with $\nu=1$ and $p^2\mid H$, the two positive
integers $(R\pm Q)/2$ multiply to $H^2/2$. At most one
is divisible by $p$, since their difference is $Q$. Hence
$$
                 p^4\le (R+Q)/2<(1+\sqrt3)Q/2 .
$$
In particular $p^2\mid H$ is automatic for this norm sign
when $p\equiv7\bmod8$, since $p\mid R$ would make $-2$
a square modulo $p$.

## 2. Two transfers in the left table

Write $s_h=1$ for a side and $s_h=-1$ for the diagonal.
The [signed sum](../progression-extension/partial-side.md#1-the-two-factors)
is
$$
     L=\sum_h s_h (x w_h)^2=3x^2+2\sqrt2\, Y,\qquad
                      |Y|<3x^2 .
$$
At the chosen place over $q$, all three summands have order
four, so the conjugate sum has order two by the trace. Thus
$Y=q^2Y_0$, $Y_0\in\mathbf Z$, and
$$
 3p^2r^2+2\sqrt2\,Y_0=(R+H\sqrt2)(C_0+C_1\sqrt2),\qquad
              C_0,C_1\in\mathbf Z.                             \tag{4}
$$
Indeed $R+H\sqrt2$ has orders two and zero over $q$ and is a
unit elsewhere. Dividing explicitly using $|Y_0|<3p^2r^2$ gives
$$
            |C_0|<19p^2r^2/q,\qquad |C_1|<15p^2r^2/q .
$$

If $b$ is a side, the rational coordinate of (4) gives
$R C_0+2H C_1=3p^2r^2$. By (3), the coordinate $C_1$ or
$C_0$ opposite the one divisible by $p^2$ is divisible by $p^2$
itself. Neither coordinate can vanish. In fact $r\nmid RH$
by (2), since $r\mid RH$ would imply $r\mid z_b$ by the
corner identity. If one coordinate vanished, the other would
be divisible by $r$ by the rational coordinate equation.
But $L$ is a unit at the chosen place over $r$, where only
$x w_j$ is a unit. Hence $q<19r^2$.

If $b$ is the diagonal, multiply (4) by $R-H\sqrt2$ and
reduce the two coordinates modulo $p^2$. This gives
$$
          q^4(C_0^2+2C_1^2)\equiv8Y_0^2(R^2+2H^2)\pmod{p^2}.
$$
The sum on the left is positive and divisible by $p^2$.
Using the two real bounds gives $q<29pr^2$.

For either shared line, invert $w_j$ alone. Now $r$ is
aligned and the two primitive columns have the same order
at $p$. In the new signed sum $L'$ the orders over $r$ are
at least four and two, and those over $p$ are both at least
two. For the latter assertion use the place where the two
primitive summands have order four and the shared summand has
order two, then take the trace. Consequently
$$
       L'/(p^2r^2)=3q^2+2\sqrt2 Y',\qquad
       Y'\in\mathbf Z,\qquad |Y'|<3q^2.
$$
At one place over $r$ this quotient still has order at least
two. Its norm is nonzero, so
$$
          r^2\le |9q^4-8Y'^2|<63q^4,
$$
giving $r<8q^2$.

For a shared side, one more bound holds in **both** tables.
Use the [two parallel rows](../least-corner-method/README.md#1-a-tenth-power-from-two-second-differences)
next to the row with roots $x,y_b,z_b$. Their roots are
units at $p$ by primitivity and the midpoint equations.
Here $p^2$ divides $h=(z_b^2-x^2)/2$ and $y_b^2$.
The calculation there with signed second differences $D_1,D_2$
therefore gives $p^{10}\mid8D_1^2-D_2^2$, even though the
valuation of $h$ need not be exactly two. Explicitly, the
two values $16D_i^2/h^4$ are congruent modulo $p^2$ to the
inverse sixth powers of the corresponding middle roots.
The bottom middle root squared equals twice the center
squared minus $y_b^2$, so $16(8D_1^2-D_2^2)/h^4$ vanishes
modulo $p^2$. Neither difference is zero since the step is
nonzero, and 8 is not a rational square. Both are even with
absolute value less than $4d$, giving
$$
         4p^{10}\le |8D_1^2-D_2^2|<128d^2<256x^2 .
$$
Hence $p^4<8qr$.

## 3. Characters from the shared and unshared primes

At $p$ the residue of $A$ in either table satisfies
$$
   A^4\equiv 1\pmod{p^2}\quad(b\text{ a side}),\qquad
   A^4\equiv-1\pmod{p^2}\quad(b\text{ the diagonal}).
$$
This follows by taking the difference or sum of $A^2$ and
$A^{-2}$ in (3). In particular the diagonal requires
$p\equiv1\bmod8$. Whenever $p\equiv1\bmod8$, let $\chi_p$
denote the quadratic character at either place over $p$.
Then
$$
   \chi_p(Q)=\chi_p(\lambda)^{(1-\nu)/2}
    \begin{cases}
       1 & (b\text{ a side}),\\
       (-1)^{(p-1)/8} & (b\text{ the diagonal}).
    \end{cases}                                                \tag{5}
$$
Indeed $QA$ is a square in $\mathbf Z[\sqrt2]$ times
$\lambda^{(1-\nu)/2}$ by its even ideal orders and its norm
sign. Apply the character, using $A^{(p-1)/2}=(A^4)^{(p-1)/8}$.
The two places give the same character of $\lambda$ as
$(-1/p)=1$.

For the unshared primes, take $(h,k)=(i,b)$ in the left table
and $(i,j)$ in the right, and put
$$
 t=w_h/w_k=(u+v\sqrt2)/P_0,\qquad
 P_0=p\ \text{on the left},\quad P_0=p^2\ \text{on the right}.
$$
Thus $P_0 t$ is the square of an integral element $\pi$ by
the same argument, since $t$ has norm one. At each $\ell=q,r$
choose the place where both $w_h,w_k$ have poles. Then
$Z_h/Z_k\equiv t\pmod{\ell^2}$ by $2Z_h=x(w_h-w_h^{-1})$
and the corresponding formula for $Z_k$. The midpoint $m$
between $z_h,z_k$ gives
$$
   (m/Z_k)^2\equiv(1+t^2)/2=u t/P_0
                             =u(\pi/P_0)^2\pmod{\ell^2}.        \tag{6}
$$
Consequently $u$ is a square modulo each of $q^2,r^2$, allowing
zero. In the left table with $b$ a side, $u<4p$ by the bounds
on the three lines. For two neighboring lines use
$t+t^{-1}<6$, and for a side and diagonal use
$\lambda w_*+(\lambda w_*)^{-1}<8$. Now $q^2>4p$ by §1,
and $p^4<152r^3$ implies $r^2>4p$ for $r\ge17$.
The case $r=7$ would force $p<17$, impossible.
Thus neither residue in (6) is zero here.

Independently, at each $\ell=q,r$ the primitive ratio
$z_i^2/z_j^2$ is a fourth power of a unit modulo $\ell^2$.
Indeed at a place where $w_i$ has a pole, $Z_i/Z_j$ reduces
to $w_i/w_j=T^2$ for a second pole and to $-w_iw_j=-A^2$
for a zero. The expressions on the right are local units
in their respective cases. In the right table this yields a
test using the $p$-supported quantity $t$ alone. Name $i$
the other side if $b$ is a side. For each $\ell$ put
$D=t^2$ at the chosen place. The equations give the following
squares modulo $\ell^2$, allowing zero.
$$
 \begin{array}{c|ccc}
 b&\multicolumn{3}{c}{\text{squares}}\\ \hline
 \text{side}&1+D&1-D&2-D\\
 \text{diagonal}&1+D&1+2D&2+D
 \end{array}
$$
In fact $z_b^2/z_j^2$ reduces to $1-D$ or $1+D$
respectively, and the other entries come from the midpoint
equations, since 2 is a square. The right table uses $t^2$
with $t$ itself a square in $\mathbf Q(\sqrt2)$.

For example, suppose $p=7$ in the right table. The shared line
is necessarily a side. Invert all three lines if needed so the
orders of $t$ match those of $\mu^2$, $\mu=(11+6\sqrt2)/7$.
Then $t=\mu^2\lambda^{2j}$ by total positivity. The bounds
$t,t^{-1}<\lambda w_*$ leave only $j=-1,-2$, since
$\mu^2>\lambda w_*$ and $\lambda^6/\mu^2>\lambda w_*$.
Consequently
$$
          t=(51+10\sqrt2)/49\quad\text{or}\quad
          t=(113-72\sqrt2)/49 .
$$
Both numerators $u=51,113$ of the rational coordinate are
squarefree. Thus (6) forces both $q$ and $r$ to see $u$ as
a nonzero square. The [rank-three argument](seven-pair.md)
excludes $u=51$, and [two square classes modulo 7](seven-113.md)
exclude $u=113$.

## 4. Arbitrary exponents away from seven

Let $x=7q^k r^\ell$ as in the theorem. At the two unshared
primes divide each row of orders by its common magnitude $k$
or $\ell$. The orientation argument of §1 is unchanged. Indeed
identical normalized rows give the same unit quotient with
$G=7$ and $J=q^k r^\ell$, and the reduced coordinates are
coprime at both primes. The diagonal cannot be the shared line
since $-1$ is not a square modulo 7.

In the left table the quotient $w_i/w_b$ is still supported
only at the two places over 7, with orders $1,-1$. The
[square-trace argument](square-trace.md) works with both
multiplicities, so the two [neighboring](seven-side.md) and
[mixed](seven-mixed.md) exclusions still apply. In the right
table $w_i/w_j$ again has orders $2,-2$ above 7 and zero
elsewhere. Hence the same real bounds give the same two
numerators. Neither exclusion uses any bound on the number
or multiplicities of the primes of $x/7$. This proves the
theorem.
