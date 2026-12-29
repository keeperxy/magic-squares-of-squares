# Two more quartics and the exclusion of denominator thirteen

**Proposed computer-assisted proof, 2026-12-29. AI-generated research, unrefereed.**

**Theorem.** Let $J=119$. For coprime integers $m,l$ the two quartics
$$
 J^2(m^2-l^2)^2+2Jhml(m^2-l^2)-4J^2m^2l^2,
 \qquad h=71,409,                                                \tag{1}
$$
are simultaneously nonzero squares exactly for
$$
                    l/m\in\{0,\infty,-12/5,5/12\}.
$$
Equivalently the rational circle points $C+\mathrm iD$ for which
$J\{J(C^2-D^2)+hCD\}$ is a nonzero square for both $h$ are
$$
                    \pm1,\qquad \pm(-119-120\mathrm i)/169.
$$

**Grid consequence.** No [vertex](common-parts.md#1-statement) of
a primitive magic square of nine distinct positive squares has
least denominator thirteen.

We adapt the [argument for denominator five](five-dyadic.md).
We use the [Gaussian factor suggested by Schwarz](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8198683768).
The new elliptic curve is defined over $\mathbf Q(\mathrm i,\sqrt{53})$.
There is just one dyadic place. Local two-torsion is larger than
global two-torsion, which the descent takes into account.

## 1. One real quadratic class

The circle parametrization is
$C+\mathrm iD=(m+\mathrm il)/(m-\mathrm il)$.
Rotating $(m,l)$ to $(-l,m)$ preserves (1).
Odd $m,l$ give $12\bmod16$, so make $m$ odd. Then $4\mid l$
since $l\equiv2\bmod4$ would give $5\bmod8$.

Put $B=\sqrt{53}$, $p=409+65B$ and
$$
              A=J(m^2-l^2)+pml .
$$
Since $\operatorname{N}(p)=-4J^2$, the norm of $A$ over
$\mathbf Q$ is the second square of (1). We show that
$$
 [A]=
 \begin{cases}
     119 & 13\nmid m-5l,\\
     -13 & 13\mid m-5l
 \end{cases}
 \quad\text{in }\mathbf Q(B)^\times/\mathbf Q(B)^{\times2}.       \tag{2}
$$

The ramified prime over 53 has even order by the norm.
At any prime away from $2,5,7,13,17,53$ the conjugate factors
are coprime. A common prime would divide $130Bml$, and then
both $m,l$. Thus these primes also have even order.
We have $A\equiv-1\bmod4$.

* At five, $A\equiv-(m-2l)^2\bmod5$. If this vanishes, then
  $A/l^2\equiv5B\bmod25$ by substitution of $m/l\equiv2\bmod5$,
  since the derivative there vanishes modulo five.
  But $\operatorname{N}(B)=-53$ is a nonsquare unit modulo five,
  contradicting the square norm of $A$.
* Both seven and seventeen split. For $r$ either of these primes,
  reducing (1) modulo $r^2$ gives $r\mid ml(m^2-l^2)$.
  Above $r$, the orders of $p$ are two and zero.
  When $r\mid ml$, the order of $A$ at the first prime is one.
  Otherwise $A$ is a unit at the second. Hence the common parity
  at the two primes is one exactly when $r\mid ml$.
  Call these parities $e,f$ for $r=7,17$ respectively.
* Thirteen splits and $A\equiv2(m-5l)^2\bmod13$.
  Write $\nu=1$ if $13\mid m-5l$ and $\nu=0$ otherwise.
  When $\nu=1$ substitution at $m/l=5$ gives
  $A/l^2\equiv13\cdot25B\bmod169$, since the derivative vanishes
  modulo thirteen. As $B\equiv\pm1\bmod13$, the order is one
  and the unit part is square at each prime.
  When $\nu=0$, the residue of $A$ is a nonsquare.

The Minkowski bound $\sqrt{53}/2$ and inertness of two and three
give class number one. The unit $(7+B)/2$ has norm $-1$,
so every positive-norm unit is a square up to sign by the unit
theorem. Thus $[A]=\pm7^e17^f13^\nu$.
The character at thirteen gives $e=1-\nu$ since seven is a
nonsquare there and $-1,17$ are squares.

At seventeen, if $f=1$, the prime where $p$ has order two gives
$A/17\equiv7(m^2-l^2)\bmod17$, a nonsquare.
If $f=0$, the prime where $p$ is a unit gives
$A\equiv\pm2\cdot409l^2\bmod17$, a square.
As $-1,13$ are squares and seven is a nonsquare, this gives $f=e$.
Finally the sign follows from $A\equiv-1\bmod4$, since a square
congruent to one modulo two is one modulo four at this inert
prime. This proves (2).

## 2. A curve over a quartic field

Set
$$
 F=\mathbf Q(\mathrm i,B),\qquad H=F(\sqrt{365}),\qquad
 b=2J\mathrm i,\qquad q=71+13\sqrt{365}.
$$
A prime on a symbol will denote the nontrivial automorphism of
$H/F$, fixing $\mathrm i$. Put $r=l/m$ and
$$
 t=-\frac r{J(1-r^2)},\qquad g(t)=(1-qt)(1-q't),\qquad
 j=\begin{cases}1&\nu=0,\\-1547&\nu=1.\end{cases}
$$
Here $g(t)$ is a rational square by the first condition in (1),
using $qq'=-4J^2$. The identities
$$
 A=Jm^2(1-r^2)(1-pt),\qquad 1-bt=(1+\mathrm ir)^2/(1-r^2)
$$
and (2) give
$$
              j(1-pt)(1-bt)g(t)\in F^{\times2}.                  \tag{3}
$$

Define
$$
  R=j(p-q')(b-q)/4,\qquad u=j(p-q)(p-q')/4=169jp .
$$
On $E_j:y^2=x(x-R)(x-R')$ there is consequently an $F$-point
$P(t)$ with
$$
 x(t)=u\frac{1-bt}{1-pt},\qquad
 y(t)=\frac{u(p-b)\sqrt{j(1-pt)(1-bt)g(t)}}{2(1-pt)^2}.         \tag{4}
$$
These equations follow by substitution. For the reference point
$P_0=P(t_0)$ take
$$
 (r_0,t_0)=(0,0)\quad(j=1),\qquad
 (r_0,t_0)=(-12/5,-60/119^2)\quad(j=-1547).
$$
Indeed $(m,l)=(5,-12)$ gives $A=-13(50+3B)^2$ and
the two quartics equal $(7^2\cdot13\cdot17)^2$ and
$(7\cdot13\cdot17^2)^2$ respectively.

## 3. The finite calculation

Use the [descent by the two conjugate roots](five-dyadic.md#2-a-finite-divisibility-test).
The Kummer map $\delta$ is given by $x-R$ up to squares in $H$.
Its norm determines the remaining class at zero. At a split
place of $H/F$ take the two classes $x-R,x-R'$ in the same
completion, using the derivative of the cubic at a vanishing factor.
Both the global and local Kummer maps thus have kernel twice the
respective group. In the split case the same half-point formula
takes the three square roots in the local base field, with product
$-y$.

The unique place $v$ of $F$ above two has ramification and
residue degrees two, since $53\equiv5\bmod8$ and $\mathrm i$
generates a ramified quadratic extension. It splits in $H$
because $365/53\equiv1\bmod8$. Use the following three subspaces
or classes in the local Kummer target at $v$.

* $S$ denotes the localization of the surviving global classes
  in the finite calculation, containing $\delta(E_j(F))$.
* $T$ denotes the image of the **local** two-torsion.
* $Y$ is the class represented in $H$ by $1+4R'$.

For both twists the [certificate](thirteen_dyadic.gp) gives

| Surviving dimension before localization | $\dim S$ | $\dim T$ | $\dim(S+T)$ | $\dim(S+T+\langle Y\rangle)$ |
|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 3 | 4 |

In particular global Kummer classes inject under localization,
$S\cap T$ is generated by $\delta((0,0))$, and $Y\notin S+T$.
The assertion about the intersection follows since
$(0,0)$ is a global two-torsion point with nontrivial local
image, the full two-dimensional local two-torsion mapping
injectively.

The [independent Python verification](thirteen-injection.md)
gives the same dimensions, with no class group computation.
Either finite check suffices.

To reproduce the table with PARI/GP run
`gp -fq -s 64M research/hadamard/thirteen_dyadic.gp`
in a fresh session. Check both dimension vectors, the final
`Certified.` line and the absence of errors. The calculation uses the same
[local image and kernel method](five-dyadic.md#2-a-finite-divisibility-test)
with these data.

1. The support comprises the 30 primes of $H$ above
   $2,5,7,13,17,53,73$. It contains every prime dividing
   $RR'(R-R')$. The class number is 1920 and these primes generate
   the class group. Thus all necessary classes are covered by
   34 generators of the group of units outside the support.
   The script checks generation by Hermite normal form and
   certifies the field data with `bnfcertify`.
2. These primes lie over 17 places of $F$. Above five and
   seventy-three the extension $H/F$ is totally ramified of
   degree two. All other listed places split. In testing the
   ordinate at a ramified place we therefore divide the order
   in $H$ by two and test the resulting unit in the unchanged
   residue field.
3. At a split place identify $F_w$ with the first completion
   $H_{w_1}$. A sampled abscissa $X$ there need not belong
   globally to $F$. Its second Kummer component $X-R'$ is
   recorded at the partner prime $w_2$ as $X'-R$. This
   transports the coordinate system of local square classes as
   well. The same convention applies to the point $(R,0)$.
   At two, valuation parity and unit coordinates modulo
   $(1+\mathrm i)^5$ suffice.
4. The local dimensions reached by the samples are six at two,
   one at the ramified places and two at all other listed
   places. These exhaust the images by the local dimension
   formula. The script imposes the corresponding constraints
   by binary linear algebra before computing the displayed ranks.

## 4. Halving at the dyadic place

Use congruences modulo powers of **two** in $F_v$.
The coefficients $R,R',u$ are integral there, since $p,q,q',b$
are all even. Both $t,t_0$ belong to $4\mathbf Z_2$.
The radicands in (4) are $1\bmod4$, since each is
$j\bmod8$ and $j\equiv1\bmod4$. Thus each square root is
$1\bmod2$ by comparing its difference and sum with one.
The ratio of the two radicands is $1\bmod8$. Choose the sign
so that the ratio of the two roots is $1\bmod4$, using the
square root near one supplied by Hensel's lemma.
There is only one dyadic place to consider.

If $t\ne t_0$, take $h=v_2(t-t_0)\ge2$ in $\mathbf Q$.
The slope of the chord for $P(t)-P_0$ is
$$
          \lambda=\frac{y(t)+y(t_0)}{x(t)-x(t_0)} .
$$
The denominator equals
$u(p-b)(t-t_0)/((1-pt)(1-pt_0))$. The numerator divided by
$u(p-b)$ is one modulo two by (4) and the sign choice.
Hence $2^h\lambda\equiv1\bmod2$ and the integral input
coordinates give
$$
        z(P(t)-P_0)\equiv2^h\pmod{2^{h+1}},\qquad z=-x/y .
$$

Write $E_n$ for the formal disk $z\in 2^n\mathcal O_v$,
$n\ge1$. The integral doubling series $2z+O(z^3)$ makes
$[2]:E_n\to E_{n+1}$ bijective, taking $z$ to $2z\bmod2^{n+2}$.
For $z\equiv2\bmod4$ the expansion
$x=z^{-2}+R+R'+O(z^2)$ gives
$$
            (x-R)z^2\equiv1+4R'\pmod8 .
$$
This represents precisely $Y$ by Hensel's lemma.

Start with the global point $G=P(t)-P_0$. As long as its current
formal depth is at least two, it is locally divisible by two,
hence globally divisible by two by the injection in §3. Choose
a global half. Its difference from the desired formal half is
a local two-torsion point. If the formal half still has depth at
least two, it has trivial Kummer class. The difference therefore
has class in $S\cap T$, so it is global by injectivity on local
two-torsion. Subtract it and continue. At the last step the
formal half has $z\equiv2\bmod4$. Its class would have to belong
to $S+T$, contradicting the calculation of $Y$. Thus $t=t_0$.

## 5. Reference points and the grid

When $t_0=0$ we have $r=0$. Otherwise $r=-12/5$ or $5/12$,
of which only the first has $4\mid l$, $m$ odd. Restoring the
rotation of $(m,l)$ proves the theorem.

The only primitive circle numerators at denominator thirteen
have absolute coordinates 5 and 12. The real part has odd
numerator congruent to one modulo four by the
[phase convention](common-parts.md#2-denominators-and-a-norm-identity).
For the grid choose the putative vertex $U=(5-12\mathrm i)/13$
up to overall reversal of the signs $s$. Both seven and seventeen
have three as a nonsquare, so the [common divisor theorem](common-parts.md#1-statement)
forces $L=119$ from $K_s=-119$. With $V$ the vertex with both
edge signs reversed and $C+\mathrm iD=Z_c^{s_c}Z_d^{s_d}$, the
[aligned square classes](../aligned-curve/areas.md#1-removing-the-denominators)
give
$$
   \Re(UV)\pm\tfrac12\Im(U/V)
      =\frac{-119(C^2-D^2)-(240\mp169)CD}{169}
      \in-119\mathbf Q^{\times2} .
$$
The circle theorem applies. The two real points force equal
absolute edge offsets. The remaining two give
$X=\Re(UV)=-119/169$, $Y=\Re(U/V)=-239/28561$.

As in [the exclusion at five](five-dyadic.md#5-the-rational-points-and-the-grid-consequence),
exchange the corner offsets $a,b$ in the two conics if necessary
to put the coefficient $1+Y$ on $a^2$ in the second conic.
With $v=s_as_b\,b/a$ we obtain
$$
 (1-Y^2)(1+2Xv+v^2)-2(1-X^2)((1+Y)+(1-Y)v^2)
   =-\frac{57600}{137858491849}v(40391v+3370318)=0 .
$$
Thus $b=0$ or $a^2=28680^2/11552385282481$.
The latter has odd valuation at 29. Both cases are impossible.
