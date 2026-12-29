# The last case at denominator 65

**Proposed computer-assisted result, 2026-12-30. AI-generated research, unrefereed.**

**Theorem.** A proper primitive grid cannot have the vertex
$(-63+16\mathrm i)/65$ in the aligned case where both 5 and 13
divide the edge denominator. Together with the
[two cyclic exclusions](sixty-five.md) and
[the mixed exclusion](sixty-five-halves.md), this rules out
denominator 65.

We use the three rows of
[the residual calculation](sixty-five-residual.md#2-tests-for-a-local-half)
and the [uniqueness test on the dual](sixty-five-residual.md#4-a-uniqueness-test-on-the-dual-curve).
The new [standalone checker](sixty_five_dual.gp) uses explicit
points on two conics. Verification needs no class group or norm
solver. The checker passes on PARI/GP 2.17.3 and 2.19.1.

~~~sh
gp -fq -s128M research/hadamard/sixty_five_dual.gp
~~~

## 1. The local half on the dual

Use the notation of the residual calculation. Here $F=\mathbf Q(a)$
is the real cyclic quartic, $w$ is its unique dyadic place,
$b=(1+a)/(1-a)$ and $U=(16+63a)(16+63b)(b-a)/(a-1)^2$.
Write
$$
 E:y^2=x(x^2-2Ux+2U^2),\qquad
 E':y^2=x(x^2+4Ux-4U^2).
$$
Let $\phi:E\to E'$ be the quotient by $(0,0)$ and
$\hat\phi:E'\to E$ the dual. Put
$H=F(\mathrm i)$, $H'=F(\sqrt2)$ and write a bar for the
nontrivial automorphism of either extension. Each field has
only one place above $w$. On the dual use the root
$R=2U(-1+\sqrt2)$ and the two-Kummer coordinate
$\delta_2(P')=[x(P')-R]$ in $H'$ with the usual conventions
at the roots and the origin of the group.

By [§3 of the residual calculation](sixty-five-residual.md#3-the-obstruction),
a proper grid would produce $P\in E(F)$ of class $[221]$
and a lift $P'\in E'(F)$ with $\hat\phi P'=P$. Locally
$P=4Q$ and $P'=2\phi Q$. Here $Q$ is the **second formal half**
of the point where $[221]$ occurs in the halving chain.
Consequently $\delta_2(Q)$ is either trivial or the class $Y$
of [the last formal step](sixty-five-residual.md#1-cyclic-curve-and-formal-depth).
This restriction on $Q$ matters. The argument concerns the
chain from the grid.

Call a two-Selmer class *hidden* if it is trivial at $w$,
and call a two-class *relaxed* if it is locally Kummer at
every place except possibly $w$. The class $\eta=\delta_2(P')$
is hidden with $N_{H'/F}\eta=[221]$.
The map $\hat\phi_*$ on two-classes takes the norm from
$H'$ to $F$ followed by extension to $H$. Indeed in the
three-root sign coordinates the two nonkernel basis points
both map to $(0,0)$, so the coordinate for a nonrational
target root is the product of those two coordinates on the
source. The same description with $H,H'$ interchanged holds
for $\phi_*$.

The checker supplies a relaxed class $h'$ represented by
the element labelled H65. It verifies
$$
        N_{H'/F} h'=[-\beta_3]\quad\text{in }F.
$$
Hence $\hat\phi_* h'=h_3$ on $E$ since $-1$ is square in $H$.
By adjointness of the dual isogenies for the Weil pairings
and the third row of the residual calculation,
$$
 (h'_w,\delta_2(\phi Q))_w
 =(\hat\phi_* h'_w,\delta_2(Q))_w=+1.                         \tag{1}
$$

## 2. Why a single class suffices

For a hidden class $\xi$ and a relaxed class $h$ on the same
curve, let $\Lambda_E(\xi,h)$ be the product away from $w$
in the [omitted-place lemma](relaxed-halves.md#1-statement),
using a lift of $h$ to a four-class. Here such lifts always
exist. The two projected conics over $F$ and $H$ have points
everywhere except possibly at the single dyadic place of each
field. Hilbert reciprocity gives solubility there too, so both
conics have rational points over their respective fields by
the Hasse principle. Their tangents give the lift as in
[the tangent construction](relaxed-halves.md#3-evaluating-the-products).
The same reasoning applies to $H'$ and $E'$.

For clarity, choose a lift $L$ of $h$ and write
$L_v=\delta_4(X_v)+\iota_*c_v$ at each $v\ne w$, where
$\delta_2(X_v)=h_v$ and $\iota$ includes two-torsion into
four-torsion. The local factor is $(c_v,\xi_v)_v$.
Replacing $X_v$ by $X_v+2Z_v$ changes $c_v$ by
$\delta_2(Z_v)$ up to $\ker\iota_*$. This kernel consists of
Kummer classes of local rational two-torsion by the exact
sequence for multiplication by two on four-torsion. Isotropy
therefore leaves the factor unchanged. Two global
lifts differ by an included global two-class. Its product of
pairings with $\xi_v$ away from $w$ is trivial by reciprocity
and $\xi_w=0$. Thus $\Lambda$ is bilinear. Using the pushforward
of a lift as lift on the other curve proves
$$
  \Lambda_{E'}(\phi_*\xi,h')=\Lambda_E(\xi,\hat\phi_*h').
$$

We can also evaluate $\Lambda_{E'}(\theta,h')$ in reverse,
using tangents for the hidden class $\theta$ and a local point
over the origin at $w$. To see this even when $\theta$ is
only a Selmer class, pair the two global four-class lifts and
use reciprocity. Away from $w$ expand both as above. Pairs of
Kummer terms vanish by isotropy, and pairs of included two-classes
vanish by adjointness of inclusion and multiplication by two.
The two cross terms are the direct and reverse factors. At $w$
the lift of $\theta$ is an included two-class since $\theta_w=0$.
There only the reverse factor occurs. This proves equality of
the two products.

The checker constructs one hidden class $\theta$ of norm $[221]$.
By [the uniqueness test](sixty-five-residual.md#4-a-uniqueness-test-on-the-dual-curve)
the quotient $\eta/\theta$ is either trivial or $\phi_*\xi$ for
a hidden class $\xi$ on $E$. In both cases the third row of the
residual calculation gives
$$
      \Lambda_{E'}(\eta,h')=\Lambda_{E'}(\theta,h').
$$
By the omitted-place lemma and (1) the left side must be $+1$.
We will obtain $-1$ on the right.

## 3. The conics

The checker uses the basis $1,a,a^2,a^3$ followed by its
multiples by $\sqrt2$. The value labelled D65 specifies
$\theta=-D/R=u+v\sqrt2$. Put $n=\theta\bar\theta$.
The checker verifies $n/221$ is square in $F$. The equations
of the covering are
$$
 n z_0^2=\theta z_1^2+R t^2=\bar\theta z_2^2+\bar R t^2 .
$$
Write $X=(z_1+z_2)/2$, $Z=(z_1-z_2)/(2\sqrt2)$.
The projected conic omitting $z_0$ is
$$
      v(X^2+2Z^2)+2uXZ+2Ut^2=0.
$$
The triple C065 gives a point $(X_*,Z_*,t_*)$ on it over $F$,
with tangent
$$
 L_0=(vX_*+uZ_*)X+(uX_*+2vZ_*)Z+2Ut_* t.
$$
For the projection omitting $z_2$, the triple
C265 gives $(p,q,r)$ over $H'$ with
$$
             p^2-Dq^2=\bar\theta r^2.
$$
This means $(z_0,z_1,t)=(r,p,\theta q)$ is on the conic.
Its tangent is
$$
                 L_2=nr z_0-\theta pz_1+Dq t .
$$
Both points are checked by exact substitution.
The reverse evaluation is the product over the places
$\mathfrak q$ of $H'$ of
$$
               (\bar h',L_0 L_2)_{\mathfrak q}.               \tag{2}
$$
Indeed the zero-root coordinate of the test triple is
$N(h')$, so its symbol with $L_0$ over $F$ can be taken
against $\bar h'$ over $H'$ by the projection formula.
The conjugation in the other factor reflects the omitted
coordinate $z_2$.

## 4. Local checks and the sign

Put $S=\{2,5,13,17,47,79,101\}$. The checker proves that $U$
is an $S$-unit and both $h'$ and $\theta$ have even orders
outside $S$. At odd primes with $U$ of even order, scaling
gives good reduction and the unramified square classes are
locally Kummer. At odd order the checker verifies membership
of $h'$ in the span of the local two-torsion images. These
are $[-R]$ and, at a split prime, also the pair
$([R(R-\bar R)],[R-\bar R])$ at the two roots in the chosen
component. In the conjugate completion the second entry is
transported by conjugation. At real places the coordinate
corresponding to the negative root must be positive, which
describes the local image. Thus $h'$ is relaxed.

The following evaluations also establish the required local
conditions for $\theta$.

* At real places both components of $\theta$ are positive.
  Take $t=0$, $z_1=1/\sqrt\theta$, $z_2=1/\sqrt{\bar\theta}$
  with positive roots and $z_0=z_1z_2$. The signs of
  $L_0/z_1$ and $L_2/z_1$ each reduce to the sign of a sum
  with one square root, which the checker determines by
  comparing squares when the two terms have opposite signs.
* At the unique dyadic place of $H'$ normalize the valuation
  by $\nu(2)=4$. Again take $t=0$, now with
  $z_1^2=1/\theta$, $z_2=\bar z_1$, $z_0=z_1z_2$.
  After removing an even valuation the checker finds a root
  of the unit modulo the ninth power of the maximal ideal.
  Hensel's lemma applies since $9>2\nu(2)$. Newton iteration
  raises the residual precision to at least 26, hence the root
  precision to at least 22 relative digits. The valuation
  of each tangent minus the minimum valuation of its terms
  is checked to be less than $22-8$. This determines both
  square classes and proves that $\theta$ is hidden.
* At odd primes above $S$ and the remaining support of
  $(\theta)$, namely 233 and 1663, take a point over the
  origin if the square roots exist. Otherwise use $t=1$
  and choose $x$ with $x/n,(x-R)/\theta,(x-\bar R)/\bar\theta$
  all squares, allowing zero. The only nonsplit finite
  choices used have $x=0$, so $z_0=0$ there. Nonsplit
  $z_2$ is always obtained by conjugation. At a split pair
  the checker computes a triple in one completion and
  transports $(z_0,z_2,z_1)$ by conjugation to the other.
  Hensel lifts have at least nine relative digits, and the
  checker bounds cancellation in each tangent by less
  than nine digits.
* At every other odd prime the conic coefficients in the
  original $z_j,t$ coordinates are units, as are all root
  differences. Scale the covering point to primitive coordinates.
  Each projected point remains primitive by the other equation.
  On a smooth unimodular conic a primitive tangent cuts twice
  a section, so its value on a primitive point has even
  valuation when nonzero. This is the
  [same content calculation](sixty-five.md#4-a-tangent-pairing-for-the-second-row)
  used on the first curve. Points can be taken away from
  tangent zeros. Thus only the sum of the two tangent content
  orders matters for (2). The checker factors their coefficient
  ideals and tests the unit part of $\bar h'$ when this sum
  is odd, since its valuation is even.

The following products use the explicit tangents in the
checker. The first three rows are controls. They use the
rational two-torsion on $E'$, the image under $\phi$ of the
reference point on $E$, and the self-pairing. For the second
row the checker verifies that
$(a^2+1)(16+63b)^2/(a-1)^2$ is the abscissa of an $F$-point
on $E$. Its class extended to $H'$ gives the two-Kummer
coordinate of the image.

| Test against $\theta$ | Real | Dyadic | Other content | Listed odd | Product |
|---|---:|---:|---:|---:|---:|
| Two-torsion | −1 | +1 | −1 | +1 | +1 |
| Reference | +1 | −1 | −1 | +1 | +1 |
| $\theta$ | +1 | +1 | −1 | −1 | +1 |
| $h'$ | −1 | −1 | −1 | +1 | **−1** |

The last row contradicts (1). This excludes the remaining
aligned case.

### Cross-checks

PARI/GP 2.17.3 and 2.19.1 gave the same products. An alternate
calculation reflected both conic points, changed the local square
roots coherently and used residue characters at the odd primes.
At two it checked each Hilbert symbol $(a,b)$ by testing
$aX^2+bY^2=Z^2$ modulo $8\mathcal O_{H'}$. After removing squares
the coefficients have valuation zero or one. A primitive local
solution must have $X$ or $Y$ a unit, so set one of them equal to
one. The other squares range over 26,370 residues obtained by
squaring all $4^8$ elements modulo four. Conversely any such
solution modulo eight lifts by Hensel's lemma, since the partial
derivative in a unit coordinate has valuation at most five and
the modulus has valuation twelve. This gave the same four signs
at two and the same final products.
