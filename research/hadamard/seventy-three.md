# Denominator 73 via the two outer primes

**Proposed computer-assisted proof, 2026-12-30. AI-generated and unrefereed.**

**Theorem.** A proper grid cannot have a signed vertex of least
denominator 73.

Here $2^{18}\equiv1\pmod{73}$, so the fourth-power test in the
[prime-denominator argument](../prime-vertices/README.md#2-reduction-to-one-circle-variable)
does not rule out an exceptional edge. Two inert primes resolve
this issue and restrict the twists for one aligned quartic.

Run the [certificate](seventy_three.gp) from the repository root.
It uses the [existing descent](../prime-vertices/descent.gp).
Tested with PARI/GP 2.17.3 and 2.19.1.

~~~sh
gp -fq -s128M research/hadamard/seventy_three.gp
~~~

## 1. The exceptional slot

Use normalized phases as in [the common divisor theorem](common-parts.md).
Write $e$ for the primitive center root and $g_j$ for the gcd of
the two integer roots in the opposite pair at $1\pm j$. Since
$73=3^2+8^2$, simultaneous sign reversal allows us to take
$$
     U=\prod_j Z_j^{s_j}=(A+\mathrm i B)/73,\qquad
     A=-55,\quad B=48,\qquad J=A^2-B^2=721=7\cdot103.
$$
We follow the sign convention for $J$ in the prime-denominator
argument. At each center prime at least three indices have full
magnitude. The signed sum has absolute value one at 73 and is
zero elsewhere. Thus exactly one slot at 73 is deficient by one,
and every other index is full. The exceptional slot has $g_j=73$,
the other three have $g_j=1$.

Both $q=7,103$ satisfy
$$
       q\equiv7\pmod8,\qquad (3/q)=(73/q)=-1.
$$
Thus the [common factor calculation](common-parts.md#3-where-the-common-factors-occur)
puts both primes in the product of the outer line gcds, since
both divide $J$ and $(3/q)=-1$. In particular
at each $q$ we have $a=\pm1,b=0$ or $b=\pm1,a=0$ modulo $q$.
Three slots therefore have offsets $\pm1$. In each of these
$Z_j^2=\pm\mathrm i$ modulo $q$, so $Z_j$ has order eight in
$\mathbf F_{q^2}^\times$.

By the [phase factorization](common-parts.md#2-denominators-and-a-norm-identity),
$Z_j=\gamma_j/\bar\gamma_j$ for a Gaussian integer of norm $e/g_j$.
Since $q\nmid e$ and conjugation reduces to Frobenius,
$$
 Z_j^{(q+1)/2}
 =\frac{\gamma_j^{q+1}}{(e/g_j)^{(q+1)/2}}
 =\left(\frac{e/g_j}{q}\right)
 \qquad \text{in }\mathbf F_{q^2}.
$$
The three elements of order eight have the same left side.
If one of their slots were exceptional, its right side would
differ from the other two by $(73/q)=-1$. Thus the exceptional
slot is the one with zero offset at **both** primes.

Exchange $a,b$ and invert the phase at $d$ if needed, changing
the signs accordingly. Then $b$ is exceptional, so
$v_{73}(b/a)>0$, and $b=0$, $a=\pm1$ at both outer primes.
In particular $Z_c^2=Z_d^2=\pm\mathrm i$ there.

## 2. One twist list

Since the edges are full at every prime, use the
[prime-denominator reduction](../prime-vertices/README.md#2-reduction-to-one-circle-variable)
from its definition of the neighboring vertex $V$ onwards. Write
$$
 C+\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}=
 \left(\frac{m+\mathrm i l}{N}\right)^2,
 \quad m^2+l^2=N^2,\quad (m,l)=1,\quad m\text{ odd},\quad 4\mid l.
$$
At both $q=7,103$ the denominator $N$ is a unit. The square of
$C+\mathrm iD$ is $-1$ when $s_c=s_d$ and $1$ otherwise.
Hence $C=0$ in the first case and $D=0$ in the second, so
$q\nmid ml$ in the first case and $q\mid ml$ in the second.
This is the same choice at both primes.

Choose
$$
 h=-4AB-73^2=5231,\qquad h^2+4J^2=f^2\Delta,
 \qquad f=365,\quad \Delta=221=13\cdot17.
$$
Put $F=\mathbf Q(\sqrt\Delta)$ and
$\alpha=(h+f\sqrt\Delta)/(2J)$. Use
[the local tests for the twist](../prime-vertices/README.md#3-rational-square-classes-of-the-quartics)
$k$ for which $k(C+\alpha D)$ is square in $F$.
Their hypotheses hold since $\gcd(h,J)=1$, $f=5\cdot73$ is
squarefree, $\Delta\equiv5\pmod8$ and $73\nmid\Delta$.
At $q\mid J$ we have $q\mid k$ exactly when $q\nmid ml$.
Thus the two prime factors of $J$ occur together. Omitting
17 by the square $\Delta$ leaves
$$
        k=721^u 5^v 13^w 73^z,\qquad u,v,w,z\in\{0,1\},
$$
where the sign is positive since $k\equiv1\pmod4$.

At 17 the test $(k/17)=1$ gives $u+v+z=0$ modulo two.
The two primes dividing $f$ split in $F$. For $r=5,73$ the
required character of the unit part of $k$ at $r$ is $1$
when $r\nmid k$. When $r\mid k$ it is
$$
      \left(\frac{-2h(f/r)}{r}\right)
      \Delta^{(r-1)/4}\pmod r,
$$
equal to $+1$ at 5 and $-1$ at 73. Thus $w=z$ and $v+w=z$
modulo two. This gives $v=0$, $u=w=z$, so the only twists
are $1$ and $721\cdot13\cdot73=684229$.

## 3. Descent and references

For $t=l/m$, take the references $t_0=0$ at $k=1$ and
$t_0=-B/A=48/55$ at $k=684229$. The
[dyadic descent](../prime-vertices/README.md#5-the-dyadic-calculation)
applies verbatim to $y^2=x^3-k^2(1+\alpha^2)x$.
The checker obtains Hilbert ranks $2,6$, global square-class
dimensions $13,19$, and the four final dimensions
$(2,2,2,3)$ for **each** reference. Thus the global group
modulo doubling injects locally at two and misses the last
formal class. The same formal halving argument forces $t=t_0$.

The [reference exclusions](../prime-vertices/README.md#6-the-two-references)
apply since $b$ is exceptional. In detail the first gives
$D=0$, impossible in a proper grid. The second gives
$C+\mathrm iD=\bar U^2$, hence $V=U^{-3}$. With
$X=J/73^2$ and $\rho=(1-2X^2)/(2X^3)$, equal edge signs
would require $s_a s_b a/b=\rho$, impossible since
$v_{73}(\rho)=2$. Opposite signs would require
$a^2=(1-X^2)/(1+2X\rho+\rho^2)$, checked to be nonsquare.
This rules out both references.

As a cross-check, changing the choice of component at each split
prime and computing the square classes at two by Hilbert pairings
gave the same ranks and dimensions in both GP versions.
