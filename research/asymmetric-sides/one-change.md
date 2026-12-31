# Excluding one sign change for two partial sides

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [seven-root hypotheses](README.md) with $x=p^kq^\ell$,
$A=p^g$, $B=q^h$, $0<g<k$, $0<h<\ell$. As there, agreement
means that two lines have the same relative signs of their orders
at the two primes.

**Theorem.** The one-change pattern is impossible. Consequently
in any such septuple the two sides agree with one another and
neither agrees with the diagonal.

Indeed the all-agreement pattern has already been excluded in
[§1 of the reduction](README.md#1-separating-the-two-supports).
Suppose we have one change. Interchange the sides and primes
if necessary so lines 1 and 3 agree. Put
$$
   \rho=2k/g-1,\qquad \sigma=2\ell/h-1,\quad
   X=w_1/w_2,\qquad u=1/(w_1w_3),\qquad v=w_2/w_3 .
$$
Use the places and endpoint signs of that reduction. The orders of
$X,u,v$ are $(\rho g,g,0)$ and $(h,0,\sigma h)$, respectively.
All three elements are positive of norm one. The
[trace bounds](../progression-extension/partial.md) and
[signed norm](../progression-extension/sign-norm.md), with
their primes exchanged since lines 1 and 3 are primitive at $q$,
give
$$
 B^4<5A/2,\qquad 3g\le2k,\qquad 8h\le\ell,\qquad
 q^{\ell-h}<8p^{2k}.                                            \tag{1}
$$
These arguments use only the seven roots in the hypotheses.
In particular $A>960$, $\rho\ge2$ and $B<A$ since $p,q\ge7$.

## 1. Bounding the larger gcd

For $2\le\rho\le39$ the [nine intervals](one-change-low.md)
give $A<2^{23}$. Assume now $\rho\ge39$. Use the
[discriminant triple](unbounded.md#2-a-discriminant-with-a-second-order-error)
with
$$
 T=u,\quad R=X,\quad S=-T^2,\qquad
 d=\left\lfloor(\rho+2/3)/3\right\rfloor,\quad
 (j,a)=(d,0),(d,1),(d+1,0).
$$
Here $j$ denotes the degree parameter of a row and $d\ge13$.
At either real embedding we have $X+1/X<6$ and
$u+1/u<8$. For the first bound use
$z_1^2+z_2^2<2x^2$ as in [the interval proof](one-change-low.md).
For the second, $u$ and its inverse are bounded above by
$(\sqrt2+\sqrt3)(1+\sqrt2)$, so their sum is less than
$2\sqrt6+2\sqrt2$. The same bounds hold for $v$ as for $u$.
The discriminant identity gives $W^2<37\cdot65+6<69^2$.

In the [real estimate](numerical.md#1-the-discriminant-triple)
use $8^2/6^2$ in place of $9^2/6^2$. In detail, by positivity
and the polynomial bounds there,
$$
  |T^{-2j}P(S)|,\quad \tfrac12|T^{-2j}q(S)|
       \le 60(j+1)88^j(16/9)^j .
$$
The extra factor in $H$ has absolute value
$|T^{-1}(1+S)|<8$. Thus $D\le4\cdot64^j$ gives
$$
   |F|<(69+4\cdot8\cdot6)\,240(j+1)(5632\cdot16/9)^j
             <2^{15j}.
$$
The last comparison holds at $j=13$ and the ratio to $2^{15j}$
decreases thereafter. At least one of the three rows is nonzero
by the determinant in the discriminant argument. Its norm gives
$$
    \min(\rho-3-2d,4d-1-\rho)\log_2 A
                    \le \log_2 B+15(d+1).
$$
By (1), $\log_2 B<(\log_2 A)/4+1/3$. The minimum is at least
$d-11/3$ by the choice of $d$. For $d=13$ it is at least
$29/3$ because $\rho\ge39$. Therefore
$$
 \log_2 A<
 \begin{cases}
 (210+1/3)/(29/3-1/4)&d=13,\\
 (15(d+1)+1/3)/(d-11/3-1/4)&d\ge14 .
 \end{cases}
$$
Both expressions are below 23, the second being decreasing.
Thus in all cases
$$
                      A<2^{23},\qquad q\le B\le67.               \tag{2}
$$

## 2. Two bounds for the unit exponents

Write $L=\log x$ using natural logarithms. By (1),
$q^\ell<8p^{2k}B<8p^{3k}$ and $L<5k\log p$. The
[surface equation](README.md#1-separating-the-two-supports)
gives
$$
  v^2-(1-u^2)=6Xuv-X^2(u^2+v^2-u^2v^2).
$$
At the chosen place over $p$ the first term on the right has
order $(\rho+1)g=2k$, strictly below the order of the second.
Hence with $\gamma=(1-u^2)^{-1}$,
$$
            \operatorname{ord}_{\mathfrak p}(\gamma v^2-1)=2k. \tag{3}
$$

Put $\eta=3+2\sqrt2$. Choose a norm-one element $\pi$
with $1<\pi<\eta$, orders $\pm1$ above $q$ in either order
and no other finite support. By the
[unit decomposition](direct-height.md#2-a-product-at-the-opposite-prime),
$$
      v=\pi^j\eta^t,\quad |j|=2\ell-h,\quad |t|<|j|+2 .
$$
The absolute logarithmic heights satisfy
$$
 \begin{aligned}
 H(\gamma)&\le2H(u)+\log2\le\log A+\log16<19,\\
 H(\pi)&=(\log q+\log\pi)/2<4,\qquad H(\eta)<0.89 .
 \end{aligned}
$$
Apply the [finite-place estimate](direct-height.md#3-the-logarithm-estimate)
to (3) with exponents $1,2j,2t$ of absolute value below $4L$.
Its constant is below $6\cdot10^{16}$. Since $p/\log p$
increases for $p\ge7$,
$$
  L<\tfrac52\cdot6\cdot10^{16}\frac{2^{23}}{\log(2^{23})}
              \,19\cdot4\cdot0.89\log(4L)
    <6\cdot10^{24}\log(4L).
$$
The function $L/\log(4L)$ is increasing for $L\ge2$ and
exceeds $6\cdot10^{24}$ at $10^{27}$. Thus $L<10^{27}$ and
$$
                         |j|,|t|<10^{29}.                       \tag{4}
$$
For the short congruence below we will also use
$$
 p^{2k}<2^{263}\quad\Longrightarrow\quad
 |j|,|t|<2L/\log7+2<5\cdot263\log2/\log7+2<480.                \tag{5}
$$

## 3. Enumerating the short ratio

Write $u=(c+w\sqrt2)/A$, where $c,w$ are integers because
$Au$ is integral. They satisfy
$$
      A<c<4A,\qquad c^2-2w^2=A^2,\qquad \gcd(c,A)=1.
$$
Indeed $u\ne1$, $u+1/u<8$ and $Au$ is a unit at the opposite
place over $p$. We may take $w>0$ by simultaneously conjugating
the elements and the places, which inverts $u,v$ and preserves
the absolute bounds. At the chosen place over $q$ we have
$$
  (1+X^2)u^2-1=v\big(6Xu-v(1+X^2-X^2u^2)\big)
$$
of order $(\sigma+1)h>2h$. As $X^2u^2$ has order $2h$,
$u^2-1$ has order exactly $2h$. Since $u$ is a unit there,
$u-1/u=2w\sqrt2/A$ gives
$$
                           \operatorname{ord}_q w=2h.           \tag{6}
$$

The integers $(c+A)/2,(c-A)/2$ are coprime with product
$w^2/2$. Here $c$ is odd and $w$ is even by the norm equation
modulo 8. The odd factor is a square $r^2$, and the even
factor twice a square $2s^2$. Thus
$$
   A=|r^2-2s^2|,\quad c=r^2+2s^2,\quad w=2rs,\qquad
   r^2<5A/2,\quad s^2<5A/4 .
$$
The [checker](one_change.py) enumerates positive coprime $r,s$
in this range with $r$ odd, using $2^{23}$ as the upper bound
for $A$. It keeps $A=p^g$ for a split prime $p$, $c<4A$ and
all other split primes $q$ satisfying (6) for some $h>0$
with $2q^{4h}<5A$. This gives 37,706 tuples $(A,p,g,q,h,c,w)$
with 36,717 distinct first primes.

For each required $q$ a second enumeration supplies
$\pi=(U+V\sqrt2)/q$. The checker verifies $q<U<3q$,
$U^2-2V^2=q^2$ and $\gcd(U,q)=1$, so $\pi$ has the required
properties. Either orientation gives the same exponent bounds.

## 4. Two congruences per tuple

For $m\ge1$ put $P=p^m$. On local units define
$$
            \lambda(z)=\frac{z^{(p-1)p^{m-1}}-1}{P}
                                              \pmod P .
$$
Fermat's theorem followed by $m-1$ successive $p$-th powers
shows that the numerator is divisible by $P$. Multiplication
of two elements of the form $1+P a$ gives additivity modulo $P$
after subtracting one and dividing by $P$. The map vanishes on
$1+p^{m+1}\mathbf Z_p$ since the same powers send that group
into $1+P^2\mathbf Z_p$. Thus whenever $m+1\le2k$, (3) gives
$$
     \lambda(\pi^2)j+\lambda(\eta^2)t
                         \equiv\lambda(1-u^2)\pmod P.           \tag{7}
$$
All computations use residues modulo $P^2$. The chosen place
sends $\sqrt2$ to the lift of $-c/w\bmod p$ since $u$ has
positive order. The checker uses Newton iteration and verifies
the square of the lift $z$. It computes $u=A/(c-wz)$ to divide
only by a unit.

Let $m_*$ be least with $p^{m_*}\ge2^{240}$.

* If $2k\ge m_*+1$, use (7) with $m=m_*$ and cap
  $C=10^{29}$ on $|j|,|t|$ by (4).
* Otherwise $p^{2k}\le p^{m_*}<p\,2^{240}<2^{263}$, so (5)
  gives $C=480$. Take the least integer $k_0$ satisfying
  $2k_0\ge3g$ and $8p^{2k_0}>q^{7h}$. By (1), $k\ge k_0$.
  Use (7) with $m=2k_0-1$.

Write (7) as $aj+bt\equiv y\bmod P$. Divide by $\gcd(a,b,P)$
if it divides $y$, and otherwise discard the tuple. Since $P$
is a prime power, after interchanging variables if necessary
one can normalize the equation to $\alpha j+t\equiv\beta\bmod M$
for the reduced modulus $M$. The Euclidean algorithm provides
integers $r_0,t_0$. The checker directly verifies
$$
   t_0\alpha\equiv r_0\bmod M,\qquad
   \min_{n\in\mathbf Z}|t_0\beta-nM|>C(|r_0|+|t_0|).
$$
This contradicts (7), since the minimum would be at most
$|r_0j+t_0t|$. Both tests exclude every tuple. This completes
the proof.

## Reproduction

From the repository root use standard Python 3.9 or later
with assertions enabled and PARI/GP.

~~~sh
python3 -B research/asymmetric-sides/one_change_low.py
gp -fq research/asymmetric-sides/one_change.gp
python3 -B research/asymmetric-sides/one_change.py
~~~

The first script verifies nine closed intervals and 17 vectors.
The last prints

~~~text
traces 37706 first primes 36717
both congruences excluded for every trace
~~~
