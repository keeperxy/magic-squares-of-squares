# Denominator 53 via a single sign and a tangent pairing

**Proposed computer-assisted proof, 2026-12-30. AI-generated research, unrefereed.**

**Theorem.** No vertex of a proper primitive grid has denominator 53.
This places no bound on the center or its prime multiplicities.

Run the [certificate](fifty_three.gp) from the repository root with
PARI/GP 2.17.3 or later. It loads the field and local class routines
from the [shared descent](../prime-vertices/descent.gp).

~~~sh
gp -fq -s128M research/hadamard/fifty_three.gp
~~~

## 1. Two linked support bits

Use the [prime denominator reduction](../prime-vertices/README.md#2-reduction-to-one-circle-variable)
with $p=53$, $A=45$, $B=28$, $J=1241=17\cdot73$.
The only possible column of its four-norm matrix is 73, and
$(73/53)=-1$. Thus $[J]=[\ell]$, in particular $73\mid L$.
As $2$ is nonsquare modulo 53, the deficient slot is a corner.
Call it $b$ as in that reduction. Its central gcd has order one
at 53, and all other slots are full at every prime.
Write
$$
 U=(A+\mathrm i B)/p,\qquad C+\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}
       =\left(\frac{m+\mathrm i l}{N}\right)^2.
$$
Here $m^2+l^2=N^2$, $(m,l)=1$, $m$ odd and $4\mid l$.

Take only $h=-4AB-p^2=-7849$, for which
$h^2+4J^2=265^2\cdot965$. Set
$F=\mathbf Q(\sqrt{965})$ and $\alpha=(h+265\sqrt{965})/(2J)$.
The [rational class tests](../prime-vertices/README.md#3-rational-square-classes-of-the-quartics)
give $q\in F^\times$ and a signed squarefree integer $k$ with
$$
                 q^2=k(C+\alpha D).
$$
All their hypotheses hold, including $\gcd(J,h)=1$,
$265=5\cdot53$ squarefree and $53\nmid965$.
After omitting $193\mid965$, the class $k$ is supported on
$5,17,53,73$. All are $1\bmod4$, so $k\equiv1\bmod4$ forces
positive sign. Write $e_r=[r\mid k]$. All four primes are
nonsquare modulo 193, so $\sum e_r=0\bmod2$. At 17 the
characters of $5,53,73$ are $-,+,-$ and
$(2h\cdot73/17)=+1$, hence $e_5=e_{73}$ and $e_{17}=e_{53}$.

We claim
$$
                    e_{73}=[s_c=s_d]=e_{53}.                  \tag{1}
$$
At 73 the midpoint whose outer gcd is divisible by 73 must
be on the $a$ axis by the
[local character rule](edge-denominator.md#1-local-character-rules)
since $(53/73)=-1$. Therefore $a=\pm1$, $b=0$ modulo 73
and $Z_c^2=Z_d^2=\pm\mathrm i$ there with the same sign.
The product $(C+\mathrm iD)^2$ is $-1$ for equal exponents
and $1$ otherwise. As $73\nmid e$ for the center root $e$,
we have $73\nmid N$. Thus $73\nmid ml$ exactly for equal
exponents, giving the first equality by the test at $J$.

At 53 use the Gaussian place $\pi$ with $\mathrm i=-A/B$
in the residue field, so $v_\pi(U)=1$. Let $j=v_{53}(e)$.
The orders of $Z_c,Z_d$ both have magnitude $j$ and are
equal. Indeed, if opposite, the identities
$Z_f^2-Z_f^{-2}=2\mathrm i f$ for $f=c,d$ would give
$(Z_c Z_d)^2\equiv-1$ since $c/d\equiv1$. But $Z_c Z_d$
is a circle square by fullness of both slots, and $-1$ is
not a fourth power modulo 53.

Consequently $v_\pi(C+\mathrm iD)=0$ for opposite exponents,
and $-2j$ for equal exponents. The other possible order $2j$
would require $v_\pi(Z_a^{s_a}Z_b^{s_b})=2j+1$, impossible.
Since $C+\mathrm iD=(m+\mathrm i l)/(m-\mathrm i l)$ in reduced
odd residue characteristic, negative order is equivalent to
$m=\mathrm i l\bmod53$. As $-h/(2J)=\mathrm i\bmod53$,
this is precisely the test for $53\mid k$ at the conductor.
This proves (1), leaving only
$$
                      k=1,\quad 328865=5\cdot17\cdot53\cdot73.
$$

## 2. Two classes in the dyadic kernel

Apply the [dyadic calculation](../prime-vertices/README.md#5-the-dyadic-calculation)
with the following change to the global dimension bound. For either
$k$, put
$$
 M=1+\alpha^2,\quad r=\sqrt M,\quad K=F(r),\quad R=kr,\qquad
 E_k:\ y^2=x^3-R^2x.
$$
Write a bar for conjugation over $F$. The roots are $0,R,-R$.
With coordinate $[x-R]$ in $K$, the script checks the Selmer
conditions at all places over $S=\{2,5,17,53,73,193\}$ and
at infinity. The verified square class dimensions for even
orders off $S$ are $11,17$ over $F,K$ respectively.
In the $17$ variables over $K$ the local conditions have rank
$13$, so the two-Selmer dimension is at most four.

The last two columns in the script's local matrices are separate
tests of two elements $c,\beta$ of $K$, where $c\in F$.
Both have even orders off $S$, are totally positive, are
locally Kummer over $S$ and are locally square at two. They are
therefore Selmer classes. The script uses the basis
$1,\sqrt{965},r,r\sqrt{965}$ for the explicit data.

## 3. The pairing

We use the [tangent calculation at 65](sixty-five.md#4-a-tangent-pairing-for-the-second-row),
with the same root order. On the cover representing $c$ take
$$
           c^2z_0^2=c z_1^2+R w^2=c z_2^2-R w^2
$$
with $z_1,z_2$ conjugate. For the conic omitting $z_0$
take $(z_1,z_2,w)=(1-R/(2c),1+R/(2c),1)$. For the conic
omitting $z_2$ the script verifies $X^2-cY^2=RZ^2$ in $K$,
giving $(z_0,z_1,w)=(X/c,Y,Z)$. The tangent forms are
$$
 \begin{aligned}
 L_0&=(c/(2R)-1/4)z_1+(-c/(2R)-1/4)z_2+w,\\
 L_2&=cXz_0-cYz_1-RZw .
 \end{aligned}
$$
The Cassels pairing is the product over all places of $K$ of
$(\bar\beta,L_0L_2)_v$. The conjugate here corresponds to the
root $-R$, whose coordinate $z_2$ is omitted in $L_2$.

At two and infinity $\bar\beta$ is locally square.
At odd primes over $S$ where $c$ is locally square take
$(z_0,z_1,z_2,w)=(st,s,t,0)$ with $s^2=1/c$. Use $t=\bar s$
at nonsplit places and $t=s$ in the chosen component at split
places. The other cases are split over 73 and use
$(0,s,t,1)$ with $s^2=-R/c$, $t^2=R/c$ in the chosen component.
For the partner of a split place the script evaluates in the
same component with conjugated coefficients and test class,
swapping $z_1,z_2$. Thus the choices describe one local point
over $F$. Each odd square root is computed with at least eight
relative digits, checked by the order of its squared residual.
For each tangent the order of the computed sum exceeds the
least term order by less than eight, fixing its square class.

Off $S$, the elements $c,R$ and the root differences are units.
The [unimodular conic argument](sixty-five.md#4-a-tangent-pairing-for-the-second-row)
shows that a tangent evaluated on a primitive lift has valuation
parity equal to that of its coefficient ideal. The first form
has content one there. For the second form we check the residue
character of the unit part of $\bar\beta$ at each prime of
odd order in $(cX,cY,RZ)$. The product off $S$ is $+1$ and the
odd product over $S$ is $-1$ for each twist.

## 4. Conclusion

The pairing is alternating and kills the image of $E_k(F)/2$.
The nontrivial value thus bounds that image by dimension two.
The script verifies the two reference points from the
[prime denominator argument](../prime-vertices/README.md#5-the-dyadic-calculation),
one for each twist, at $t_0=0,-28/45$ respectively.
In each case the class of the reference point, that of
$(0,0)$, and $[1-4R]$ are independent at two. Consequently
$E_k(F)/2$ injects locally and misses $[1-4R]$. The formal
halving argument there forces $l/m=t_0$, and the
[two references](../prime-vertices/README.md#6-the-two-references)
are both impossible in a proper grid. In fact (1) forces equal
edge exponents in the second case, so only the valuation
argument there is needed.

The checker passed under PARI/GP 2.17.3 and 2.19.1. A separate
run changed the dyadic coordinates to Hilbert symbols, exchanged
the chosen split components and changed both tangent points on
each covering. It reproduced local constraint rank 13 and the
pairing value $-1$ on both curves.
