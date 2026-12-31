# Eight progression gcds at a fixed quotient

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

At a large coefficient corner $x=c$ or $d$ of a primitive proper
grid write the roots in coefficient order as
$$
 \begin{pmatrix}
 x&y_s&z_s\\
 y_t&e&r_s\\
 z_t&r_t&z_d
 \end{pmatrix}.
$$
The subscript $d$ denotes the diagonal through $x$. Put
$w_j=(Z_j+\sqrt2\,y_j)/x$ with $Z_j=\pm z_j$ and $y_d=e$.
Write $G_j=(x,z_j)$ for the gcd. Suppose exactly one of the
three gcds is $P>1$ and the others are 1. Relabel the sides
so that $G_s=1$.

**Theorem.** For every nonsquare $P\le100000$, the following
three quotients are impossible. The denominator is exact in
$\mathbf Z[\sqrt2]$. In the last row the extra condition is
$N(\sqrt{w_d/w_s})=+1$, equivalently $N(\sqrt{w_dw_s})=-1$.

| Shared line | Quotient | Denominator | Extra condition |
|---|---|---:|---|
| Diagonal | $w_d/w_s$ | $P$ | None |
| Diagonal | $w_t/w_s$ | $P^2$ | None |
| Side $t$ | $w_d/w_s$ | $P^2$ | Positive norm of the square root |

Consequently in the [two sign tables](README.md#1-the-three-orientations)
a shared prime $p\le100000$ must be on a side. In the right
table it must have $\nu=+1$. These consequences hold for arbitrary
positive exponents at the two unshared primes. The exact
denominator follows from the orders in the tables, whose
unshared rows simply get multiplied by their respective
exponents. In the left table with shared diagonal use its
matching primitive side as $s$. In the right table with shared
side use the primitive side as $s$ and the diagonal as numerator.

The theorem only uses the stated gcds and denominator.
There is no restriction on the size or factorization of $x/P$.
Sections 1 through 3 also give necessary conditions without
a bound on $P$ or an assumption that $P$ is nonsquare.

## 1. Five divisors of four integers

Put $g=G_t$, $U=G_d$, so $gU=P$. Write the eight progression
gcds in the order
$$
     (1,g,U,V,X,Y,M,L),\qquad
 \begin{array}{lll}
 V=(z_s,z_t),& X=(e,y_s),& Y=(e,y_t),\\
              &M=(z_s,z_d),&L=(z_t,z_d).
 \end{array}                                                     \tag{1}
$$
Each gcd is the content of the three roots on its progression.
The [eight-gcd reciprocity proof](../progression-descent/reciprocity.md)
gives pairwise coprimality, odd roots, primes $1\bmod4$ in $X,Y$,
primes $1\bmod8$ in $U,V$, and primes $\pm1\bmod8$ in $g,M,L$.
Its notation here is $R_+=1$, $R_-=L$, $S_+=g$, $S_-=M$.

Let $h=d$ or $t$ be the numerator line, and let $G$ denote
the denominator in the theorem. Simultaneous inversion allows
$$
 \tau=\frac{w_h}{w_s}=\frac{u+v\sqrt2}{G}>1,\qquad
 u^2-2v^2=G^2,\qquad (u,v)=1 .
$$
Indeed the norm equation and exact denominator force
coprimality. By the [real bounds](README.md#3-characters-from-the-shared-and-unshared-primes)
we have $u<4G$ for $h=d$ and $u<3G$ for $h=t$.
Set
$$
            C=(u^2+G^2)/2,\qquad D=|u^2-2G^2| .
$$
Then each of the five entries in the top row divides the
corresponding entry below it.
$$
 \begin{array}{c|ccccc}
       &V&X&Y&M&L\\\hline
 h=d &u&v&C&v&D\\
 h=t &v&C&C&D&D
 \end{array}                                                     \tag{2}
$$

To prove this use
$$
 G Z_h=uZ_s+2v y_s,\quad G y_h=v Z_s+u y_s,\quad
 G Z_s=u Z_h-2v y_h .                                           \tag{3}
$$
For $h=d$ use $(Z_s,y_s)=1$ and $(e,z_s)=V$ in the middle
identity to get $V\mid u$, $X\mid v$. The first identity gives
$M\mid v$. Since $z_t^2=x^2+z_d^2-z_s^2$, the inverse identity
gives
$$
 G^2 y_t^2\equiv C x^2\pmod e,\qquad
 G^2 z_t^2\equiv (G^2-2v^2)x^2\pmod {z_d}.
$$
Since $Y,L$ are coprime to $x$ these give (2). Indeed a common
prime would also divide $g$ by the $t$ progression.

For $h=t$ the first identity gives $V\mid v$. Reduction modulo
$y_s$ and $z_s$, respectively, gives
$$
 G^2e^2\equiv C z_s^2\pmod {y_s},\qquad
 G^2 z_d^2\equiv(2v^2-G^2)x^2\pmod {z_s}.
$$
Here $2e^2=z_s^2+z_t^2$ and $z_d^2=z_s^2+z_t^2-x^2$.
Since $G_s=G_t=1$, these congruences and their versions
with the sides exchanged give the second row.

## 2. Reciprocity and two unrestricted consequences

For each odd prime $l$ let $\chi_l$ be the quadratic character,
extended by zero. Write $\eta(n)=1$ if $n\equiv\pm1\bmod16$
and $-1$ if $n\equiv\pm7\bmod16$. For primes $l\equiv1\bmod8$
write $[2/l]_4=2^{(l-1)/4}\bmod l$ as a sign and extend
multiplicatively over such primes. Apply
[relations (1)–(3)](../progression-descent/reciprocity.md#1-statement)
there with $R_+=1$. They give the following restrictions.

* At $l\mid g$ we have $\chi_l(V)=\chi_l(Y)=1$ and $\chi_l(X)=\eta(l)$.
* At $l\mid U$ we have $\chi_l(V)=\chi_l(M)=\chi_l(L)=1$ and
  $\chi_l(X)=\chi_l(Y)=[2/l]_4$.
  At $l\mid V$ we have $\chi_l(P)=\chi_l(M)=\chi_l(L)=1$ and
  the same rule for $X,Y$.
* At $l\mid M$ we have $\chi_l(Y)=\chi_l(U)=\chi_l(V)$ and
  $\chi_l(X)=\eta(l)\chi_l(U)$. At $l\mid L$ exchange $X,Y$.
* Globally, $\eta(gM)=(2/X)$, $\eta(L)=(2/Y)$ and
  $[2/V]_4=[2/U]_4=\delta$. If $\delta=-1$, each of $X,Y$
  has a prime $5\bmod8$ to odd multiplicity.

**A diagonal test.** When $U=P$ and $[2/P]_4=-1$, the entry
under $V$ in (2) must have a prime factor $l\equiv1\bmod8$
with $[2/l]_4=-1$ and $\chi_l(P)=1$. For example $P=17$
has $[2/17]_4=-1$. In the first row of the theorem $u=19,33$
are the only possibilities, and in the second row $v=182,228$
are the only possibilities by §4. None has even a prime factor
$1\bmod8$. This excludes the shared diagonal at 17 without the
finite-field tests below.

**A side test.** Suppose $g=P$ and the last row of the theorem
applies, with no bound on $P$. By §4 write
$$
 \sqrt{\tau}=(a+b\sqrt2)/P,\qquad
 a+b\sqrt2=(m+n\sqrt2)^2,\qquad |m^2-2n^2|=P.
$$
Define $R,H$ by
$$
 xw_d=(a+b\sqrt2)(R+H\sqrt2),\qquad
 xw_s=(a-b\sqrt2)(R+H\sqrt2).
$$
Then the following Jacobi symbol is prescribed.
$$
                      (2/\gcd(m,H))=\eta(P).                    \tag{4}
$$
Indeed $aR,bR,aH,2bH$ are integers by taking half sums and
differences. Since $a$ is odd and $(a,b)=1$, both $R,H$ are
integers, coprime by primitivity at $s$. Thus
$$
 X=\gcd(aH+bR,aH-bR)=\gcd(a,R)\gcd(b,H).
$$
In this equality $X$ is odd, so the possible factor two in
taking half sums does not intervene. Every prime $l\mid X$ is
$1\bmod4$. For such $l$ dividing $a=m^2+2n^2$ we have
$P\equiv\pm4n^2\bmod l$. For $l\mid X$ dividing $b=2mn$ the character of $P$ is 1 when $l\mid n$ and
$\chi_l(2)$ when $l\mid m$. Hence
$$
             \eta(P)=(X/P)=(P/X)=(2/\gcd(m,H)),
$$
using reciprocity at $g$ and then ordinary quadratic reciprocity.
In particular for $P\equiv7,9\bmod16$ a prime $5\bmod8$ must
occur to odd order in $\gcd(m,H)$. At numerator 113 over 49
one has $(m,n)=(1,2)$, impossible by (4).

## 3. Local characters away from the denominator

Choose all root signs to be $1\bmod4$. For a signed progression
$(a,b,c)$ of gcd $d$, put $d^*=(-1)^{(d-1)/2}d$. Both
$2b\pm(a+c)$ are $d^*$ times squares, by the
[signed progression rule](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression).
They vanish simultaneously modulo an odd prime $l$ exactly
when the whole line vanishes. Thus the character of the first
nonzero choice (or zero if both vanish) is $\chi_l(d^*)$.

The positive roots $y_s,y_h$ already have the prescribed signs.
Indeed the midpoint divided by the line gcd is an odd primitive
Pythagorean hypotenuse, hence $1\bmod4$, and $G_s,G_h$ are
$1\bmod4$. We may also reverse all four signed corners together,
since this just exchanges the two expressions on lines where they
occur. Arrange that the chosen sign of $z_s$ gives $Z_s$.
The other signed corner on the numerator line is then
$\epsilon Z_h$ where $\epsilon\in\{1,-1\}$ is $uG\bmod4$,
by (3) and $2\mid v$.

At any auxiliary odd prime $l\nmid P$, normalize projectively by
$x=1$ when possible, and otherwise by $Z_s=1$ since $G_s=1$.
List the pairs $Z_s,y_s$ with $2y_s^2=x^2+Z_s^2$ and use (3)
to get $\epsilon Z_h,y_h$. The corner equation determines the
remaining corner square. The three remaining midpoint squares
follow from the endpoints. Take all their signed square roots
over $\mathbf F_l$ and both signs of the whole vector of eight
characters, since the projective normalization can multiply
all characters by $-1$. The vector
$(\chi_l(d^*))_d$ in the order (1) must occur. This includes
primes dividing one of the unknown gcds and primes dividing $x/P$.

## 4. Completeness of the finite certificate

Since $\tau$ has norm one, $G\tau$ is totally positive and has
square norm. Its conjugates are coprime as ideals because
$(u,v)=1$ and $G$ is odd. In the norm Euclidean ring
$\mathbf Z[\sqrt2]$ it is a square, since every totally positive
unit is a square. In the first row of the theorem we can thus
write
$$
               u+v\sqrt2=(m+n\sqrt2)^2,\qquad
                        |m^2-2n^2|=P .
$$
In the other two rows write $u+v\sqrt2=(r+t\sqrt2)^2$ with
$r,t>0$ and $r^2-2t^2=\pm P^2$. If this sign is positive,
$r+t\sqrt2$ is again a square by the same argument. If it is
negative, divide by $1+\sqrt2$ first. The latter possibility
is used only for the diagonal. In both cases the resulting
square is $(m\pm n\sqrt2)^2$ with $|m^2-2n^2|=P$.
We can take $m,n>0$ coprime and $m$ odd. Neither coordinate
vanishes by primitivity and $P>1$.

In all cases $m^2+2n^2<4P$. For the two right-hand cases this
quantity is either $r<2P$ or $2t-r<2P$, using $u<3P^2$ in the
negative-sign case. Therefore $2m^2<5P$ and $4n^2<5P$. These
bounds suffice for the complete list. In the positive-sign case
the sign between $m,n\sqrt2$ must be plus since $t>0$.

Run the [certificate](characters.py) with Python 3.10 or later
and PARI/GP on the executable path.

~~~sh
python3 -B research/three-squarefree-one/characters.py
~~~

The script certifies the prime factors with GP's *isprime* and
checks their products. It uses (2) and §2 to list possible
gcds, then intersects their character conditions at the auxiliary
primes in the order given in the source. It halts with an
error on any surviving quotient. The number of quotient rows
eliminated at each stage is summarized below. A zero key in
the output means that no choice of gcds survives §2.

| Shared line and table | Quotients | Eliminated through §2 | Eliminated by §3 | Largest auxiliary prime needed |
|---|---:|---:|---:|---:|
| Diagonal, left | 7,875 | 4,628 | 3,247 | 47 |
| Diagonal, right | 6,724 | 3,311 | 3,413 | 53 |
| Side, right with $\nu=-1$ | 14,724 | 6,342 | 8,382 | 113 |

No grid heights enter the calculation. The remaining norm sign
on the right with a shared side, both side cases on the left,
and square shared gcds are outside this finite assertion.

## 5. The remaining side quotient at 17

The [rank-one argument](seventeen.md) excludes the quotient
derived here. This completes the **right** sign table at 17.

Take the right table with $g=P=17$ and $h=d$. Invert both lines
if necessary so that $\tau>1$. Write $u+v\sqrt2=(a+b\sqrt2)^2$
as in §4. From $a^2-2b^2=\pm289$ and $a^2+2b^2<4\cdot289$
we get $1\le b\le19$. Checking which of $2b^2\pm289$ are
positive squares gives the coprime pairs $(a,b)=(19,6),(7,13)$.
The first has positive norm for $\sqrt{\tau}$, so the theorem
leaves only
$$
            \tau=(387+182\sqrt2)/289=((7+13\sqrt2)/17)^2.
$$
In the notation $Q=x/17$ and
$R+H\sqrt2=Q\sqrt{w_dw_s}$ of the sign tables, we claim
$$
                 V=1,\qquad X=13,\qquad M=7,\qquad 182\mid H.
$$

Indeed $V\mid387=3^2\cdot43$ forces $V=1$ by its prime support.
Since $X,M$ divide $182=2\cdot7\cdot13$, their supports give
$X\in\{1,13\}$ and $M\in\{1,7\}$. We have $5\nmid x$ since
2 is a nonsquare modulo 5 and $G_s=1$. Thus each of
$z_s^2,z_t^2,z_d^2$ is $\pm x^2$ modulo 5, as zero would
contradict the midpoint equation. If $z_s^2=-x^2$, the
corner equation forces $z_t^2=x^2$ and $z_d^2=-x^2$,
giving $5\mid X$. Hence $z_s^2=x^2$ and $z_t^2=z_d^2$.

Apply the signed rule of §3 to the four progressions joining
$\{x,z_s\}$ to $\{z_t,z_d\}$ modulo 5. Their midpoints have
the same square. Changing the sign of a midpoint does not
affect the character because $-1$ is a square. The character
therefore depends only on whether the two endpoint signs
agree relative to fixed representatives of the two endpoint
squares. Each endpoint occurs twice, so each of the two
possibilities occurs an even number of times. Consequently
$\chi_5(gUVM)=1$, forcing $M=7$. Now $\eta(gM)=(2/X)$
forces $X=13$.

Finally
$$
 Z_d=7R+26H,\quad Z_s=-7R+26H,\quad
 e=13R+7H,\quad y_s=13R-7H.
$$
As in §2 these give integral $R,H$ by coprimality of 7 and 13.
The sum of the two signed endpoints and the difference of
the two midpoints show that $7\mid H$ and $13\mid H$,
respectively. Since $R^2-2H^2=Q^2$ with $Q$ odd, $H$ is
even. This gives the asserted divisibility.
