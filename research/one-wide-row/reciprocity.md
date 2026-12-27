# A Jacobi-symbol obstruction at aligned pairs

**Proposed proof, 2026-12-27.** The finite Jacobi-symbol checks use
[reciprocity.py](reciprocity.py). This argument is unrefereed.

**Theorem.** In the [remaining aligned patterns](local.md), a corner
exception requires $k$ odd. An edge exception requires
$k\equiv3\bmod4$ unless $P=257,577$ or $1601$.

The proof uses square factors of the aligned determinant. It selects
two auxiliary moduli from the exact power of two in an exponent.
Their sizes are unbounded, but the Jacobi symbols reduce to a
two-periodic calculation after one initial step.

## 1. Two separate squares

Use the following choices, with $C=N(\beta)$ in this note.

| Exception | $n$ | $\beta$ | $z=(\beta/\bar\beta)^2$ | $v$ |
| --- | ---: | --- | --- | ---: |
| Corner | 1 | $\alpha$ | $X$ | $2k$ |
| Edge | 2 | $\alpha^2$ | $X^2$ | $1-k$ |

In the edge case $k$ is odd by normalization. Thus $v$ is nonzero
and even in both rows. Write $z=x+iy$. The [aligned square
condition](aligned.md#1-the-square-condition) says that
$4(\Re z^{v-1})^2-(\Im z^v)^2$ is a rational square. In fact **both**

$$
 D_\pm=\frac{\Re z^{v-1}\pm\Im z^v/2}{x}
       =\Re z^v+\frac{2y\pm1}{2x}\Im z^v \tag{1}
$$

are rational squares.

To see this, their product is a square. At any odd prime outside
$C$, $\Re z^{v-1}$ and $\Im z^v$ generate the ideal of $x$ locally.
Indeed they are both divisible by $x$ because $v-1$ is odd and $v$
even, by factoring $z^{2v-2}+1$ and $z^{2v}-1$ by $z^2+1$.
Conversely

$$
 z\Re z^{v-1}-i\Im z^v=x z^{1-v}.
$$

Thus the two quantities in (1) are integral and coprime there, giving
even valuations. At $p^l\parallel C$ the two terms in each numerator
have distinct valuations $-2l|v-1|$ and $-2l|v|$, both even, as is
the valuation of $x$. Finally $x\equiv1\bmod 4$ and $8\mid y$ at 2,
so both $D_\pm$ are $1\bmod4$. This excludes zero and the negative
square class. It proves (1).

## 2. Moduli depending on the exponent

Write $v=2^a u$ with $u$ odd, of either sign. We exclude $a\ge2$
outside the three stated bases. Put

$$
 A+iB=\beta^4,\qquad d_\pm=2A(2B\pm C^2),\qquad
 E+iF=\beta^{2^{a+1}},\qquad M_\epsilon=E+\epsilon F
 \quad(\epsilon=\pm1).
$$

Both signed moduli are $1\bmod8$. This follows by squaring a
Gaussian fourth power of odd norm. They are coprime to $C$ by
primitivity. At any odd prime dividing $M_\epsilon$, we have
$E=-\epsilon F$ with $F$ a unit. Consequently

$$
 z^{2^a}=\frac{(E+iF)^2}{E^2+F^2}\equiv-\epsilon i,\qquad
 z^v\equiv-\epsilon i u_4 ,
$$

where $u_4=1$ or $-1$ represents $u\bmod4$. Here and below a
congruence of Gaussian rationals can be read on both coordinates.

Neither $d_+$ nor $d_-$ has a common odd divisor prime with either
modulus. At a divisor prime of $A$ one has $z^2=-1$.
At a prime dividing $2B\pm C^2$ we have $z-z^{-1}=\mp i$,
which gives $z^{12}=1$ by multiplying the quadratic equation for
$z$ by the complementary linear factor to obtain $z^3=\pm i$.
In either case $z^{12}=1$, incompatible with
$z^{2^a}=-\epsilon i$ for $a\ge2$. These divisor primes are outside
$C$ since $\beta,\bar\beta$ are coprime.

The coefficients of $\Im z^v$ in (1) are $d_\pm/(2A)^2$. Hence
we need all four Jacobi symbols

$$
 \left(\frac{-\epsilon u_4 d_\pm}{|M_\epsilon|}\right)=1. \tag{2}
$$

For a fixed signed modulus $M\equiv1\bmod8$ and any nonzero
numerator $b$ with $b_0$ its positive odd part, quadratic reciprocity
gives

$$
 \left(\frac b{|M|}\right)=
 \left(\frac M{b_0}\right)
 \begin{cases}
  1 & b>0,\\
  \operatorname{sgn}M & b<0.
 \end{cases}
$$

In fact the sign from reversing the Jacobi symbol when $M<0$
is exactly the sign from replacing $|M|$ by $M$ in the numerator.
The factor of two costs nothing.

## 3. Period and finite calculation

For $a\ge3$ we have $2^{a+1}-2^{a-1}$ divisible by 12. The
calculation above gives $z^{12}=1$ modulo the **entire odd part**
of each $d_\pm$. More explicitly, $A$ is coprime to $2B\pm C^2$
away from 3 since $A^2+B^2=C^4$, and $3\nmid A$ since $z$ reduces
to a square on the norm-one group of order four at 3. The quadratic
identities apply modulo the full factors, including repeated prime
powers. As

$$
 M_\epsilon=C^{2^a}
  \left(\Re z^{2^{a-1}}+\epsilon\Im z^{2^{a-1}}\right),
$$

increasing $a$ by two changes the residue of $M_\epsilon$ up to
a unit square only. Therefore one need only check $a=2,3,4$,
allowing both choices of $u_4$ and **both signs for each modulus
independently**. In the program $|d_\pm|/2$ is the positive odd
part of the constant.

For the corner case there are 39 primitive orientations of norm
less than 256 up to units and conjugation. None passes (2) for
any of the three exponents. For the edge case the fourth-power
test and $P^2<2^{23}$ leave 47 orientations. At each of the three exponents the
surviving orientations are precisely $\alpha=1+16i,1+24i,1+40i$ up
to units and conjugation.
The theorem follows on translating $a=1$ through the first table.

Run from the root with Python 3.11 or newer.

~~~sh
python3 -B research/one-wide-row/reciprocity.py
~~~
