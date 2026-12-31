# Equal fractions on the two sides at a large corner

**Proposed computer-assisted proof, AI-generated and unrefereed.**

At either of the two largest coefficient corners of a primitive
proper grid let $x=p^k q^j$ be the root, with two distinct prime
divisors. Suppose the two incident sides have progression gcds
$A=p^a>1$ and $B=q^b>1$ respectively.

**Theorem.** If the fractions $a/k$ and $b/j$ are equal, their
common value is at most $1/8$. The proof uses the
[two-side trace bounds](partial.md), the finite reduction below
and [twelve Laurent polynomials](side-run.md) for the exceptional
identities at $1/3,1/5,1/7$.

A [bivariate argument](two-sides.md) gives a stronger bound
without requiring equal fractions. Together with the
[single-agreement norm bound](sign-norm.md), it gives a strict
upper bound of $1/12$ for equal fractions. The proof here provides
an alternative route, including the seven-root calculation below.

## 1. Signs and an integer divisor

Write the common fraction as $g/n$ in lowest terms, so that
$$
     x=M^n,\qquad A B=M^g,\qquad M=p^{k/n}q^{j/n}\ge119 .
$$
Indeed $p,q$ are distinct and $\pm1\bmod8$. Write $P=p^k,Q=q^j$.
The inequalities $A^4<5Q^2/(2B)$ and $B^4<5P^2/(2A)$ give
$M^{5g-2n}<25/4$, so $5g\le2n$. On the two lines primitive
at $p$ the relative signs at $p$ and $q$ must disagree. Agreement
would imply $A^4<5B/2$ and hence $A^{17}<(5/2)^5 P^2$. But
$17a-2k\ge a+2\ge3$ and $7^3>(5/2)^5$. The argument for the
two lines primitive at $q$ is identical.

Number the sides 1 and 2, the diagonal 3. Use the other endpoints
$z_i$ and midpoints $y_i$, all positive roots. With signed
endpoints $Z_i=\pm z_i$, put
$$
 w_i=(Z_i+\sqrt2 y_i)/x,\quad t=w_2/w_1,\quad W=w_1w_2,
 \quad \lambda=1+\sqrt2 .
$$
Each $w_i$ is positive of norm $-1$. At one place over $p$ the
orders can be taken to be $(k/n)(n-g,n,n)$ by changing signs of
the endpoints. At one place over $q$ they are then
$(j/n)(n,n-g,-n)$ by the two disagreements. The orders at the
other two places are their negatives. There are no other finite
orders. These statements follow by factoring the midpoint equations
as in the [trace bounds](partial.md).

Consequently
$$
 t=\frac{u+v\sqrt2}{M^g},\qquad
 W=\frac{U+V\sqrt2}{M^{2n-g}},\qquad
                    w_3^g=\lambda^m t^n.                       \tag{1}
$$
The first two fractions have integer numerators in the integral
basis, with exact denominators given by the orders. In particular
$u^2-2v^2=M^{2g}$ and $\gcd(uv,M)=1$. The last identity follows
from the positive units of $\mathbf Z[\sqrt2]$. Here $m\equiv g\bmod2$
by norms, and simultaneous inversion allows $m\ge0$. Put
$\ell=\log\lambda$. We have
$$
 |\log w_3|<\ell,\qquad |\log t|<2\ell,\qquad m\le 2n+g-2.
$$
Indeed $|\log w_i|=\operatorname{arsinh}(z_i/x)$,
$z_3<x$, $z_1^2+z_2^2=x^2+z_3^2<2x^2$, and the function
$s\mapsto\operatorname{arsinh}\sqrt s$ is concave. Also $t\ne1$
by the orders, so $u>M^g$.

Let $\Re$ mean the rational coordinate and $P_i=\Re(\lambda^{2i})$.
The grid identity gives
$$
       2\Re W\Re t=3+\Re(w_3^2).
$$
Work modulo $u$ with denominators supported on $M$. Then
$t^2\equiv-1$ and $\Re(w_3^2)\equiv-3$. For a norm-one element
$w$, $\Re(w^a)=T_a(\Re w)$ with $T_a$ the Chebyshev polynomial
of the first kind. Using (1) we obtain
$$
          u\mid C_m=P_m-(-1)^{n+g} P_g .                         \tag{2}
$$

## 2. A bound on the numerator of the common fraction

For $a\ge1$ let $r$ be a nearest integer to $an/g$ and
$b=|an-rg|$. The element $Z=w_3^a/t^r$ has denominator $M^b$
by the finite orders. The same calculation gives
$$
              u\mid M^{2b}\big(\Re(Z^2)-(-1)^{a+r}P_a\big).
$$
The right hand side is nonzero if $b>0$. Indeed a zero would imply
$Z=\lambda^{\pm a}$ by positivity and norm, impossible by the
orders. For $b=0$ we have $a/g=r/n$ and hence
$Z=\lambda^{ma/g}$. A zero then requires $m=g$ and $a+r$
even. In applying this bound use $1\le a\le g$. Thus $b=0$
requires $a=g,r=n$, and a zero gives precisely $C_m=0$.

So when $C_m\ne0$, for each such $a$ with $2b<g$ we have
$$
          M^{g-2b}<P_{a+2r}+P_a.                              \tag{3}
$$
Here $|\log Z|<(a+2r)\ell$ gives the real bound. If $g\ge40$
two of the four residues $0,n,2n,3n$ on the circle modulo $g$
have circular distance at most $g/4$. Thus we can take $a\le3$,
$b\le g/4$ and $r\le24$ since $n<8g$. This contradicts
$119^{20}>P_{51}+P_3$. It remains to check $1\le g\le39$.

## 3. The zero in (2)

Suppose $C_m=0$. Then $m=g$ and $g,n$ are both odd. Since
$\gcd(g,n)=1$, Bézout's identity in (1) gives a positive norm-one
element $\zeta$ with
$$
                t=\zeta^g,\qquad w_3=\lambda\zeta^n .
$$
It has exact denominator $M$. Write $\Re\zeta=c/M$ and
$Q_0=u/c$. This is an integer by expanding the odd power, prime
to $M$, and $Q_0>M^{g-1}$ if $g>1$, since
$\cosh(g\log\zeta)>\cosh(\log\zeta)$.

In the quadratic ring modulo $Q_0$ put $s=-\zeta^2$. Then
$$
 \sum_{j=0}^{g-1}s^j=0,\qquad s^g=1,\qquad
             (s^n-1)(\lambda^4 s^n-1)=0 .
$$
The geometric sum before reduction is
$\zeta^{g-1}\Re(\zeta^g)/\Re\zeta$. The last equality follows
by substituting $w_3^2=-\lambda^2 s^n$ into
$w_3^2+w_3^{-2}\equiv-6$. Multiplying by the geometric sum of
length $g$ in $\lambda^4 s^n$ gives
$(s^n-1)(\lambda^{4g}-1)=0$. Since $n$ is invertible modulo
$g$, we may replace $s^n-1$ by $s-1$. The first sum now gives
$g(\lambda^{4g}-1)=0$. If $\lambda^{2g}=P_g+B_g\sqrt2$ this
says $Q_0\mid 2gB_g$ after multiplying by $\lambda^{-2g}$.
But $Q_0$ is odd, so $Q_0\le g B_g<g6^g<119^{g-1}$ for
$g\ge3$, a contradiction.

Thus $g=1$ and $n=3,5,7$, with $w_3=\lambda t^n$. These three
identities are excluded by the [midpoint calculation](side-run.md).
An [independent proof](coherent-sides.md) works with the seven
roots on the three incident progressions alone.

## 4. Checking (2) when its right hand side is nonzero

We use a parametrization twice. For an odd denominator $D$ and
coprime integers $u,v$ with $u>D$ and $u^2-2v^2=D^2$,
$$
 u=i^2+2j^2,\qquad v=\pm2ij,\qquad D=|i^2-2j^2|
$$
for coprime $i,j>0$ with $i$ odd. Indeed $(u+D)/2$ and
$(u-D)/2$ are coprime with product $v^2/2$. They are a square
and twice a square in some order.

### Numerators one through three

For $g\le3$ factor $|C_m|$. The prime factors of $u$ are
$1,3\bmod8$ by the parametrization, since $-2$ is a square
modulo every such prime. Enumerate the divisors $u>119^g$
supported there. For each, the primitive representations by
$i^2+2j^2$ are computed by PARI's `qfbsolve` with flag one.
The only proper automorphisms are the simultaneous signs, and
both signs of $v$ are tested. Keep $|i^2-2j^2|=M^g$ only for
integers $M\ge119$.

To check the trace without extracting a power in a quadratic
field, take all rational roots $z$ of
$$
     T_g(z)=\Re(\lambda^{2m} t^{2n}).
$$
We must have $z=\Re(w_3^2)\in(1,3)$ for one of them. Then
$$
              U=(3+z)M^{2n}/(2u),\qquad
              V^2=(U^2-M^{4n-2g})/2
$$
must give an integer and an integer square. No candidate passes.

### Larger numerators

For each coprime pair $4\le g\le39$, $5g/2\le n<8g$,
take the minimum of the integer upper bounds (3) for
$1\le a\le\min(g,10)$ with $2b<g$. Let $B_g$ be the maximum
over $n$. We can enumerate a single norm-one parameter for all
$n$ at this $g$.

In fact choose $i_0,j_0$ with $i_0 n+j_0 g=1$. The positive
norm-one element $(w_3/\lambda)^{i_0}t^{j_0}$ has denominator
$M$ by the orders in §1. Multiply by a power of $\lambda^2$,
and invert if needed, to get $\zeta$ with
$0<\log\zeta\le\ell$. The denominator excludes $\zeta=1$. Thus $M\Re\zeta<3M/2$. By construction the two
possibilities for $\Re t$ are the rational parts of
$\zeta^g\lambda^{-2h}$ and $\zeta^g\lambda^{-2h-2}$, where
$1<\zeta^g\lambda^{-2h}<\lambda^2$. Indeed up to inversion
$t$ differs from $\zeta^g$ by a positive unit of norm one
and $|\log t|<2\ell$. The strict bounds in this choice of $h$
hold by the denominator.

Apply the parametrization with $D=M$ to $M\zeta$. It suffices
to take $i^2\le5B_g/4$ and $j^2\le5B_g/8$, by the sum and
difference formulas above. The verifier takes every such pair
with $119\le M\le B_g$, $2(i^2+2j^2)\le3M$, and the required
coprimality and parity. It calculates both $u$ and checks them
against all applicable nonzero $C_m$. A product of the $|C_m|$
serves as a preliminary divisibility filter. No individual term
is divisible by $u$.

### Reproduction

Run the [verifier](equal_sides.gp) with PARI/GP.

~~~sh
gp -fq -s256M equal_sides.gp
~~~

For $g=1,2,3$ the entries count denominators $n$, divisors,
primitive representations and admissible powers before the
rational-root test. For $g\ge4$ they are the number of $n$
with bound at least 119, the maximum bound, the number of
parameters and the number of divisor tests against products.
The final line of counts sums the three counts and takes the
maximum of the bounds over the indicated range.

~~~
1 [5, 67, 464, 432]
2 [6, 2425, 49918, 46]
3 [11, 19321, 1247076, 0]
4 [11, 2273378, 313502, 886372]
5 [20, 116288817, 16036845, 70915818]
6-39 [110, 1119833, 167290, 576532]
all checks passed
~~~
