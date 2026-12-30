# Two exclusions at a vertex of denominator 65

**Proposed computer-assisted proof, 2026-12-29. AI-generated research, unrefereed.**

Use the [signed phases](common-parts.md#1-statement) of a proper
primitive grid. If a vertex has least denominator 65, conjugate
it if necessary to write
$$
     U_s=(A+\mathrm i B)/65,\qquad (A,B)=(33,56)\text{ or }(-63,16).
$$
Indeed Gaussian factorization gives these two choices with $B>0$
and $A\equiv1\bmod4$. Consider the edge product
$$
       Z_c^{s_c}Z_d^{s_d}=\frac{m+\mathrm i l}{m-\mathrm i l},
       \qquad \gcd(m,l)=1,\quad m\text{ odd}.
$$

**Theorem.** For $A=33$ neither 5 nor 13 divides $m^2+l^2$.
For $A=-63$ both divide it. Equivalently, of the four possible
combinations of orientation and edge behavior in §1, the following
two are excluded.

| $A$ | Excluded edge behavior | Reference $(m_0,l_0)$ |
|---:|:---|:---|
| 33 | Both primes divide $m^2+l^2$ | $(33,56)$ |
| $-63$ | Neither divides $m^2+l^2$ | $(1,0)$ |

The [certificate](sixty_five.gp) runs with
`gp -fq -s128M research/hadamard/sixty_five.gp` in a fresh
PARI/GP session. Tested with 2.17.3 and 2.19.1. It uses explicit
square-class generators without class-group computations.

## 1. Two reference classes

Put $J=B^2-A^2$, so $J=2047=23\cdot89$ or
$J=-3713=-47\cdot79$. Let $L$ be the product of the outer
progression gcds. By the [common divisor theorem](common-parts.md#1-statement)
we have $L\mid |J|$ and $89\mid L$ or $79\mid L$, respectively.
The [center character rule](aligned-support.md) gives
$\chi_5(L)=\chi_5(2)=-1$ in multiplicative notation. In both
cases $L=|J|$.

At each of 5 and 13 the four signed Gaussian orders have sum of
absolute value one. At any other center prime the sum is zero.
At least three orders have full magnitude, namely the order $k$
of the center root at that prime. Thus at 5 and 13 exactly one
magnitude is $k-1$, and the other center primes are full.
Neither edge can be deficient at 5 or 13 since two is a nonsquare
at both primes, as in the
[center character calculation](aligned-support.md). Thus both
edges are full everywhere. Their edge product is a circle square
by halving the Gaussian exponents. In particular $m^2+l^2$ is a
square and $4\mid l$ by the normalization of the phases.

Use the [orientation convention](vertex-ranks.md#2-denominators-and-mixed-pairs)
$s_a=1$, $s_b=s_c s_d$. The first sign can be arranged without
changing $U_s$ by reversing both offsets and all four signs,
and the second by reversing $b$ if needed. Put
$$
  h_\epsilon=-4AB+\epsilon65^2,\quad d_\epsilon=5\cdot65^2-8\epsilon AB,
  \quad A_\epsilon=J(m^2-l^2)+(h_\epsilon+65\sqrt{d_\epsilon})ml.
$$
Both $A_\epsilon$ have nonzero square norms by the
[aligned equations](uniform-aligned.md#5-neither-reference-point-can-occur-in-a-proper-grid).

Here are the kernels of the [aligned matrix](aligned-matrix.md),
modulo its two vectors toggling the odd-order primes of each
$d_\epsilon$. Within each block the columns are in the order shown.
This small calculation can be done by taking the binary scalar
products with the rows of `matrix(A,B,65)` in
[aligned_matrix.py](aligned_matrix.py).

| $A$ | $B_0$ | $B_+$ | $B_-$ | Representatives |
|---:|:---|:---|:---|:---|
| 33 | 5,13,23,89 | 17,373 | 149,241 | 00000000, 11111010 |
| $-63$ | 5,13,47,79 | 17,101 | 37,353 | 00000000, 11110010, 10111000, 01001010 |

For $A=-63$ note $d_+=17^2\cdot101$, so the toggle in
$B_+$ changes only the 101 entry. By the
[axis and center formula](aligned-support.md#1-support), the
prime entries at $J$ encode the selected axis product $\Lambda$,
which is therefore 1 or $L$ in either row. The same center rule
as above gives $\chi_p(\Lambda)=-1$ exactly when the two signed
edge orders agree at $p=5,13$. Since $\chi_p(L)=-1$ at both, the
two entries at 5 and 13 must agree. These entries are precisely
the indicators of $p\mid m^2+l^2$, the edge order sum having
magnitude $2k$ or zero. This removes the last two vectors.

Thus the classes $[JA_\epsilon]$ agree with one of the
[two references](uniform-aligned.md#4-two-explicit-classes-with-reference-points),
using $(m_0,l_0)=(1,0)$ when neither prime divides and $(A,B)$
when both do. Write $r=l/m$ and $r_0=l_0/m_0$. The reference
parameters themselves are [impossible in a proper grid](uniform-aligned.md#5-neither-reference-point-can-occur-in-a-proper-grid).
We now treat the two combinations in the theorem's table.

## 2. An adjacent pair on the plus quartic

Take $h=h_+$, $d=d_+$, $D=65^2d$. With
$W=J(1-r^2)+hr$, the quartic $Y^2=W^2-Dr^2$ has points above
$r$ and $r_0$. Use the [rational descent](twenty-five.md#2-a-rational-descent)
on the isomorphic curve
$$
 V^2=X(X^2-4J^2D),\qquad X=2J(W+Y)/r^2.
$$
For $r\ne0$ the two choices of sign give abscissas of product
$4J^2D/r^2$ and both have class $[JA_+]$ over $\mathbf Q(\sqrt d)$.
Thus the points above $r$ and $r_0$ can be chosen to have equal
abscissa class over $\mathbf Q$. At $r_0=0$ take $Y=J$,
corresponding to infinity with class 1.

On the partner $y^2=x(x^2+M)$, $M=J^2D$, only classes $1,d$
occur. Here is a short check. Abscissas are nonnegative and have
even order at two and away from $M$. Test the squarefree divisors
of the product of the six odd primes below. At each prime the
unit part $u$ of $M$ is square. Outside a tie $2v_p(x)=v_p(M)$
the dominating term forces the unit part of $x$ to be square.
At order one of $M$ there is no tie. At order two the tie has
$v_p(x)=1$, so $x/p$ must reduce to a square root of $-u$.
Testing in the indicated order gives the following counts.

| $A$ | Primes | $u$ modulo the primes | Counts after each test | Survivors |
|---:|:---|:---|:---|:---|
| 33 | 5,13,17,23,89,373 | 1,4,1,4,8,36 | 32,16,8,2,2,2 | 1,6341 |
| $-63$ | 5,13,17,47,79,101 | 4,4,1,6,13,31 | 32,16,8,2,2,2 | 1,101 |

Since $d$ is the class of the kernel point, the chosen points
therefore agree modulo doubling.

Let $F=\mathbf Q(a)$ for a root $a$ of
$$
     (1-z^2)^2+(2h/J)z(1-z^2)-4z^2,
     \qquad b=(1+a)/(1-a),\qquad \pi=a-1.
$$
The polynomial is irreducible by the script. Its cyclic orbit is
$a,b,-1/a,-1/b$. Set
$$
       j=(l_0-m_0a)(l_0-m_0b),\quad U=j(b-a)/\pi^2,
       \quad E:\ y^2=x(x^2-2Ux+2U^2).
$$
By [the adjacent-factor argument](twenty-five.md#3-two-adjacent-factors-over-a-cyclic-quartic)
the square class of $(r-a)(r-b)$ is $[j]$ in $F$. When the
reference maps to infinity, the leading coefficient of $X-X(T)$
there is one in the parameter $-X/V$, so the same argument applies.
Since $1+r^2$ is a square, formula (3) there gives points
$P(r),P(r_0)$ on $E(F)$.

The [dyadic comparison](twenty-five.md#5-the-dyadic-comparison)
now applies without change. Indeed $d\equiv5\bmod8$,
$\omega=(1+\sqrt d)/2$ generates the quadratic residue field
at two, and
$\pi^2/2=a(h+65\sqrt d)/(2J)-\pi$ has residue $\omega$ or
$\omega+1$. Here take $\sqrt d=(J(a-1/a)-h)/65$.
In particular $v(2)=2$, $v(U)=-1$. The formal parameter has
order two at $2P(r_0)$ and odd order $2v_2(r-r_0)-1\ge3$
at $P(r)-P(r_0)$ after choosing the signs. Hence $E(F)$ has
rank at least two. The remaining sections contradict this.

## 3. First descent over the cyclic quartic

Use $H=F(\mathrm i)$, $R=U(1+\mathrm i)$ and write a prime
for the involution over $F$, so $E$ has roots $0,R,R'$.
In the [conjugate-root descent](five-dyadic.md#2-a-finite-divisibility-test)
the Kummer class is $[x-R]$ in $H$. Equivalently the full
triple of classes is $([\mathrm N\alpha],[\alpha],[\alpha'])$
for this $\alpha$, with $\mathrm N$ the relative norm. The
square-norm kernel in the étale algebra $F\times H$ identifies
with $H^\times/H^{\times2}$ by the second entry.

Let $S$ contain all places of $H$ over $2\cdot65Jd$, also
including all those over 31 and 137 when $A=-63$. Complex
places can be omitted. As in the
[global dimension calculation](twenty-five.md#4-rank-over-the-cyclic-quartic),
localization on the classes of even order outside $S$ is
injective. Indeed $H$ is Galois of degree eight with a unique
dyadic place, so any nontrivial kernel would contain a nontrivial
invariant class from $\mathbf Q$. Its squarefree support can
involve only ramified primes, hence $2,5,13,17$ and one more
prime, 373 or 101. Since $-1$ and $d$ are squares in $H$ we
need only the first four, whose localizations are independent
by the script.

By Hilbert reciprocity the global dimension is at most
$\#S+4$, half the total local dimension. The script constructs
this many independent classes from explicit elements and their
conjugates, checking their supports. For each place of $F$
below $S$ it imposes the local Kummer image in the corresponding
factor or factors of $H$.

* At an odd place of even $v(U)$, scaling gives good reduction,
  and the local subspace is the classes of even order. Indeed
  valuations are even by the distinct reduced roots, and the
  dimension agrees with the local group formula.
* At odd $v(U)$, the nonzero point above $x=0$ contributes
  $[-R]$. In a split pair add the point above $R$, using the
  derivative in its own coordinate. Valuation parities give
  independent classes.
* At two, $H/F$ is unramified quadratic locally. The script
  tests ordinate squares in $F$ by checking valuation and unit
  residues modulo $\pi^5$, sufficient by Hensel. It uses the
  integral basis $1,\pi,\omega,\omega\pi$ locally. The samples
  reach dimension five, the full dimension since $[F_v:\mathbf Q_2]=4$
  and there is only one nonidentity point of order two locally.

These are precisely the local conditions for the two-Selmer
group. At odd places outside $S$, the even-order condition
suffices by good reduction. The computation gives

| $A$ | $\#S$ | Global basis | Two-Selmer dimension | Dimension at two |
|---:|---:|---:|---:|---:|
| 33 | 25 | 29 | 2 | 2 |
| $-63$ | 35 | 39 | 4 | 2 |

The first row gives rank at most one. For the second row we
exhibit a nonzero Cassels pairing.

## 4. A tangent pairing for the second row

We use the Cassels pairing over a number field as in
[Fisher, Schaefer and Stoll, §4 and Theorem 6.3](https://www.mathe2.uni-bayreuth.de/stoll/papers/yoga.pdf#page=5).
It is alternating and kills the image of the Mordell-Weil
group. A single nonzero value therefore bounds the radical in
our four-dimensional group by dimension two, giving rank at
most one.

Put $\beta=221$. The certificate verifies that the class
$[\beta]$ lies in the two-dimensional kernel of localization at
two inside the Selmer group. Its full tuple is $(1,\beta,\beta)$.
Use the associated two-covering with homogeneous coordinates
$(s_0,s_1,s_2,w)$, in which $s_1,s_2$ are conjugate over $F$,
$$
 s_0^2-\beta s_1^2=Rw^2,\qquad s_0^2-\beta s_2^2=R'w^2.
$$
The projection has $x=s_0^2/w^2$ and
$y=\beta s_0s_1s_2/w^3$. For the conic omitting $s_0$ use
the point $(s_1,s_2,w)=(1+\mathrm i v,1-\mathrm i v,1)$
with $v=-U/(2\beta)$. For the conic omitting $s_2$ the script
gives a point $(u_0,u_1,u_w)$ and checks the first equation.
The corresponding tangent forms are
$$
 \begin{aligned}
 L_0&=\frac{\beta}{2\mathrm i}
       ((1+\mathrm i v)s_1-(1-\mathrm i v)s_2)+Uw,\\
 L_2&=u_0s_0-\beta u_1s_1-Ru_w w,\qquad L_1=L_2'.
 \end{aligned}
$$

To see the pairing hypotheses explicitly, for distinct
$i,j,k\in\{0,1,2\}$ take $f_i=L_jL_k/w^2$.
Their product is a square and they are equivariant. Each
$L_j$ cuts twice a degree-two fiber $D_j$ of the projection
omitting $s_j$. Hence the half-divisor of $f_i$ has class
$[D_j-D_k]$, since the hyperplane class is $2D_k$.
The deck involution $\iota_j$ flips $s_j$, so
$D_j\sim(P)+(\iota_j P)$. The composition
$\iota_j\iota_k$ translates by the two-torsion point $T_i$
above the remaining root, proving $[D_j-D_k]=T_i$.
Indeed over an algebraic closure identify the covering map
with doubling. The square root of $x(2P)-e_i$ at root $e_i$
is, up to sign,
$$
       ((x(P)-e_i)^2-c_i)/(2y(P)),\qquad
       c_i=(e_i-e_j)(e_i-e_k).
$$
It is invariant under translation by $T_i$, which sends
$x-e_i$ to $c_i/(x-e_i)$ and $y$ to $-c_i y/(x-e_i)^2$.
Of the three double sign flips only $\iota_j\iota_k$ fixes
that square root.

For a second class $\alpha$ in the same dyadic kernel,
take the local Hilbert symbols componentwise against
$(\mathrm N\alpha,\alpha,\alpha')$. A common factor in all
three functions drops out by the norm relation. Dividing by
$f_0$ gives $f_1/f_0=L_0/L_1$ in the coordinate for $R$ and
$f_2/f_0=L_0/L_2$ in the coordinate for $R'$. Using the latter
as the representative of the conjugate pair, we obtain the
product over the places of $H$ of
$$
                   (\alpha',L_0L_2)_v.                          \tag{1}
$$
The local lifts used for a split pair are always taken over the
same base point. Evaluations where $w=0$ or some unused tangent
vanishes can equivalently be taken by continuity on the smooth
covering, provided $L_0L_2$ and its required conjugates do not
vanish.

At two the symbol is trivial. At each odd place over
$5,13,17,47,79,101$, $\beta$ is locally square in $H$. With
$s^2=\beta$ evaluate over infinity using $s_0=1$, $s_1=1/s$,
$s_2=1/s'$ and $w=0$. At a split pair use conjugate choices
of $s$, so $s'=s$ in the split algebra. This gives
$$
     L_2=u_0-su_1,\qquad
     L_0=\begin{cases}-U/(2s)&s'=s,\\s/\mathrm i&s'=-s.\end{cases}
$$
Both are nonzero since $u_w\ne0$. For an approximate root
$\tilde s$ the precision guaranteed by Hensel is
$v(\tilde s^2-\beta)-v(\tilde s)$. The script checks this
gives the correct unit character of $L_2$.

At every other odd place the coefficients $\beta,R,R'$ and
root differences are units. Take a primitive integral local
lift. Its triple on either conic is primitive too, by the other
equation. After dividing a tangent form by its content, its
value then has even order. In fact the unimodular conic can be
written as $XY=Z^2$ over the local ring with its tangency point
at $(1,0,0)$, by extending a primitive isotropic vector to a
hyperbolic pair and rescaling. The tangent coordinate $Y$ has
even order on a primitive point, being a unit or $Z^2/X$ with
$X$ a unit. Thus $L_0L_2$ has valuation parity equal to that
of the content ideal $(u_0,u_1,u_w)$, since $L_0$ is primitive.
Here $\alpha'$ has even order, so only its unit character at
the odd-order primes of that ideal matters. This also covers
the two auxiliary rational primes 31 and 137.

The routine `pairtest` computes (1) as a binary linear functional
on the two-dimensional dyadic kernel. It is nonzero, proving
the rank bound and completing the two exclusions.
