# Four successive halving tests at 7529

**2026-12-29. Proposed computer-assisted argument, AI-generated and
unrefereed.** Consider a primitive proper grid with all center primes
full, four occupied directions of one parity and one whole block of
prime norm $p=7529$. The other blocks may have arbitrarily many prime
factors with multiplicity.

After the orientation below, the fixed row must be $+-+-$ and the
block in row $++++$ must have norm
$$
                         J>10^{880}.
$$
In particular this lower bound applies to the center root $e$.
If the block in row $+--+$ is a prime power, the
[axial upper bound](axial-bound.md) gives $J<10^{445}$, a
contradiction. Thus **7529 is impossible for a center root with
exactly four prime divisors** under the stated hypotheses.

## 1. An oriented point

Use the [residual assignment and slope calculation](residual-slopes.md)
and write $B+\mathrm i A=(77+40\mathrm i)^8$, $n=p^4$, $K=B^2-A^2$.
Choose axes so that the first two outer gcds are 1, using the
quarter-turn $(a,b,c,d)\mapsto(b,-a,-d,c)$ if necessary. Use the
common parity and orientation of that calculation, conjugating all
phases if necessary, so the fixed vertex is
$U=(B+\mathrm i A)/n$. Thus the row $s=(1,s_b,s_c,s_d)$ is one of
$++++,++--,+-+-$ and the signed gcd tuple is $(1,1,B+A,B-A)$. Indeed the quarter-turn takes the row before
normalization to $(s_b,-1,-s_d,s_c)$. If $s_b=-1$, negate
the row and conjugate all parameters to preserve $U$.

For $V_j$ in [the simultaneous projections](residual-slopes.md#3-simultaneous-projections)
put
$$
 V=s_c V_2,\qquad W=s_d V_3,\qquad x=\Im V,\quad y=\Re W,\quad
 \alpha=B/n,\quad\beta=A/n.
$$
Here $W$ has the opposite sign from the variable $Y$ in that note.
Write $Z'_j=Z_j$ in positive slots and $Z'_j=\mathrm i/Z_j$ in
negative slots. This preserves the offsets. With
$\epsilon=\mathrm i^{\#\{j:s_j=-1\}}=\pm1$ the all-positive and
two mixed products of the $Z'_j$ are respectively
$u=\epsilon U,v=\epsilon V,w=\epsilon W$. For example, the
extra sign on the second product relative to $\epsilon$ is
$s_bs_d=s_c$. The [fixed-product equation](../free-support/fixed-vertex.md#1-a-genus-one-quotient)
is homogeneous under this joint sign change, giving
$$
 (3x-2\beta)y+\Re V\Im W=-2\alpha x.
$$
Put
$$
 z=(1-x^2)y-(3x-2\beta)\Re V\Im W,\qquad
 C=5n^2+8A^2-12An,\quad h=3n^2,\quad d=4K,\quad M=h^2+d^2.
$$
Square the line equation after multiplication by $\Re V$ and add $z^2$
to both sides. Since $y^2+(\Im W)^2=1$, this gives
$z^2=(1-x^2)((1-2\beta x)^2+4(\beta-x)^2)$.
On $E:Y^2=X((X-h)^2+d^2)$ take
$$
 R=\left(C\frac{1+x}{1-x},\frac{2Cnz}{(1-x)^2}\right),\qquad
 X_P=C\frac{n+A}{n-A},\qquad P=(X_P,2KX_P/B).
$$
These are the [mixed point and a marked point](../direction-index/README.md#9-why-swapping-the-mixed-pairing-does-not-give-a-fourth-point).
The mixed block has nontrivial valuations, so $x\ne\pm1$.
The coordinate $x$ is integral at $p$ whereas $A/n$ is not. Hence $X(R)\ne X_P$
and $R+P$ is finite and nonidentity.

## 2. A chain of rational halves

Apply the [Gaussian descent](block-1217.md#3-gaussian-square-classes)
with $\rho=h+\mathrm i d$ to the map
$\delta(Q)=X(Q)-\rho$ modulo Gaussian squares. Its kernel is
$2E(\mathbb Q)$. Its norm class is $X(Q)$ modulo rational squares,
with values $M,1$ at $T=(0,0),O$ respectively. The two
abscissas of $R,P$ have class $C$, since both $1-x^2$ and
$1-\beta^2$ are nonzero squares.

Use the [local restrictions for the Gaussian generators](signed-blocks.md#2-obtaining-a-half)
with $d$ here in place of the imaginary coefficient $c$ there.
The odd prime factors of $d$ are exactly the distinct primes of
$K$. Here $M$ is odd, so discard any representative divisible by
$1+\mathrm i$ to odd order. Indeed $v_2(X)$ is even by the cubic, using the
constant term $M$ for positive valuation and the leading term
for negative valuation. The certificate gives 32 candidates, of
which only the identity has square norm. Therefore
$$
                           R+P=2Q_1.
$$

Suppose $R+P=2^j Q_j$ for some $j\ge1$. At each test prime $q$
there is good reduction and a chosen $i^2=-1\bmod q$. Determine
a set containing $\bar R$ as in §3. For each point $L$ on the
reduced curve whose $2^j$-multiple belongs to this set translated
by $\bar P$, record both quadratic characters of $\delta(L)$.
Only the abscissas of the multiples are needed, since negating
$L$ preserves its characters. With $r,s=h\pm i d$ the characters
are those of $X(L)-r,X(L)-s$, using $r(r-s)$ or $s(s-r)$ at a
vanishing difference and $(+,+)$ at infinity, as in the
[1217 calculation](block-1217.md#4-the-incompatible-points-of-order-two).
Retain a Gaussian candidate $g$ for $\delta(Q_j)$ only if its
character pair at $\mathrm i=\pm i$ occurs at every tested prime.

At each level **start over with all 32 candidates**. The first
level excludes $++++$ and the second excludes $++--$. For each
row surviving a level the only two remaining classes are those
of $O,T$, determined by their norm classes. Hence
$Q_j\in\{O,T\}+2E(\mathbb Q)$. Since $2^j T=O$, we have
$R+P=2^{j+1}Q_{j+1}$ for another rational point. The four levels
in [the certificate](halving_7529.py) thus give
$$
                    s=+-+-,\qquad R+P=2^5 Q_5.
$$

## 3. Local images of the oriented point

At $p$ choose $i=-77/40$. For each slope $t$ in the union of the
two residual lists test both choices
$$
                V^2=t(1-t)/(1+t),\qquad W=t/V
$$
in the chosen split component. Use
$\Re V=(V+V^{-1})/2$, $\Im V=(V-V^{-1})/(2i)$ and similarly for
$W$. The expression for $nz$ is integral and reduces to
$2A\Re V\Im W$. More generally at each test prime evaluate $nz$
before division by $(1-x)^2$. If $x$ reduces to 1 use infinity
since $C$ is a unit.

At the other primes choose the smaller root $i$ and use the
[two outer character tests](outer-classes.md).
If the center branch admits the required tuple of characters,
skip this prime for this row. Otherwise enumerate the
ordinary branch directly in the split component. The four phases
have common quadratic character. For each pair $Z_a,Z_b$,
enumerate $Z_c$ with this same character and offset equal to
the sum of their offsets. The fourth phase $Z_d$ is
determined uniquely by the product $U=\prod Z_j^{s_j}$. Check
its offset and character and all four line characters. Here the
offsets can be computed as $Z_j^2-Z_j^{-2}$ up to a common
nonzero factor. Each surviving quadruple supplies the two mixed
coordinates $V,W$ in §1.

## 4. Height growth

For a finite point with abscissa $u/v$ in lowest terms, $v>0$,
write $\lambda=\sqrt M$ and $H=\max(u,\lambda v)$, using $u\ge0$
from the real equation. For a rational double $Q$ with $2Q\ne O$,
we claim
$$
                         H(2Q)>H(Q)^4/10^9.                    \tag{1}
$$
In fact the unreduced duplication fraction is
$$
       \frac{(u^2-Mv^2)^2}{4uv((u-hv)^2+d^2v^2)} .
$$
If $\min(u,\lambda v)<H/2$ the numerator exceeds $9H^4/16$.
Otherwise the denominator times $\lambda$ is at least
$d^2H^4/(4M)>H^4/100$.

We bound the common factor by $2^7 5^6$ prime by prime.

* At 2 a common factor requires odd $u,v$. Since $v_2(d)=2$,
  the sum of squares in the denominator has order at most 5.
* At an odd prime dividing $u$, a common factor requires $q\mid M$.
  Apart from 5 every such $q$ divides $M$ once. A double has
  square abscissa by duplication, so $q\mid u$ would give
  $v_q(u)\ge2$ even. The quadratic factor in the cubic would have
  order one, impossible. At 5 the order of $M$ is three, so the
  numerator has order at most six when $5\mid u$.
* Any other odd common prime must divide $d$ and give
  $u=hv\bmod q$ by subtracting the two vanishing polynomials.
  Indeed, for $x=u/v$ we have $x^2=M$ and $hx=M$ in the residue
  field, so $x=h$. But no double can have this residue. To see it
  write $Q=2L$ with $X(L)=a/b$ in lowest terms. The numerator
  for $X(2L)-h$ before reduction is
  $$
      (a-hb)^4-2d^2 b^2(a^2+2hab-h^2b^2)+d^4 b^4 .
  $$
  This is a unit unless $a=hb\bmod q$. In that case it has order
  exactly two, since $q\parallel d$ and $h,b$ are units. The
  denominator then has order at least two.

This proves (1). Put $S=2Q_5$. All of $S,2S,4S,8S,16S$ are
finite since $16S=R+P\ne O$. Start with
$H(S)\ge\lambda>10^{31}$ and apply (1) four times to obtain
$$
                  H(R+P)>10^{28\cdot4^4+3}=10^{7171}.
$$

For completeness the translation has the upper bound
$$
                   H(R+P)\le 8H(R)^2 H(P)^2/\lambda.
$$
For $X(R)=r/s,X_P=u/v$ the addition formulas give the polynomial
with roots $X(R\pm P)$ and coefficients
$$
 (us-rv)^2,\quad -2[(us+rv)(ur+Mvs)-4huvrs],\quad (ur-Mvs)^2 .
$$
The first coefficient is nonzero by §1. By Gauss's lemma the
product of the two reduced denominators divides the leading
coefficient. The roots are nonnegative, so each reduced numerator
is at most the absolute middle coefficient. Bounding these two
coefficients by $H(R)^2H(P)^2/\lambda^2$ and
$8H(R)^2H(P)^2/\lambda$ respectively gives the assertion.

With the surviving row $s=+-+-$ the product $V$ is the $++++$
vertex, of denominator $J^4$. Thus $H(R)\le2\max(C,\lambda)J^4$
and $H(P)\le2\max(C,\lambda)n$. The certificate verifies
$$
          H(R+P)\le128\max(C,\lambda)^4 n^2 J^8/\lambda
                        <10^{131}J^8,
$$
proving the bound.

## Reproduction

From the repository root run

~~~sh
python3 -B research/hadamard/halving_7529.py
~~~

There are no third-party dependencies. The four rows of test
primes are given by LEVELS in the script. Neither an elliptic
rank calculation nor a height cutoff on the input is used.
