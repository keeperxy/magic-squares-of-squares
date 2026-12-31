# No single partial side of gcd seven

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

**Theorem.** In the [single-side setting](README.md) the gcd $G=7$
is impossible, with no restriction on either input exponent.

The [square half-trace calculation](square-trace.md) and
[two-exponent Jacobi argument](rotations.md) reduce this to
$$
 \epsilon=1,\qquad t=\frac{11+6\sqrt2}{7},\qquad
 T=t^{2k}\lambda^{2m},\qquad (k,m)\equiv(1,j)\pmod{5737172641200}
 \quad (j=\pm1).
$$
The class representatives themselves give degenerate squares.
We compare their images on an elliptic curve at three good primes
with the depth of the required pole at 7.

## 1. Elliptic projection

Put $a+b\sqrt2=(3-\sqrt2)T$ and $A=7U/(2\sqrt2)$.
Then $a^2-2b^2=7$ and the
[trace-zero identity](README.md#1-a-trace-zero-square-root-supported-at-one-prime)
gives
$$
                  A^2=11a^2-50=22b^2+27.
$$
In fact $T^2/t=(a+b\sqrt2)^2/7$ and $t+t^{-1}=22/7$.
Consequently
$$
 D=(2A^2,44Aab)\in E(\mathbb Q),\qquad
 E:\quad y^2=x(x+100)(x-54).
$$
The following are the points $D_j$ at $T=t^2\lambda^{2j}$,
choosing $A>0$.

| $j$ | $a$ | $b$ | $A$ | $D_j$ |
| ---: | ---: | ---: | ---: | --- |
| $-1$ | $19/7$ | $-3/7$ | $39/7$ | $(3042/49,-97812/343)$ |
| $1$ | $251/7$ | $177/7$ | $831/7$ | $(1381122/49,1624428828/343)$ |

## 2. An elementary rank bound

Write $a_1=46$, $b_1=-5400$, so $E$ has equation
$y^2=x(x^2+a_1x+b_1)$. First consider
$$
 E':\quad v^2=u(u^2-92u+154^2).
$$
Every nonzero rational $u$ on $E'$ is a square. Indeed $u>0$
by the negative discriminant of the quadratic. Its valuations
are even outside $2,7,11$ by comparing the extreme terms of the
cubic. At 7 and 11 a negative valuation or one above 1 is again
even by the extreme terms. For valuation one the reduction of
$(v/u)^2$ would be $-92$, a nonsquare at both primes.
Only the square class 2 remains to check. Substituting
$u=2r^2/s^2$ with coprime $r,s$ makes
$$
          2r^4-92r^2s^2+(154^2/2)s^4
$$
an integer square, impossible since it is 2 modulo 3.

On $E$ the map to rational square classes taking a point to its
$x$ coordinate, with values 1 at infinity and $b_1$ at $(0,0)$,
is a homomorphism. For a nonvertical line the product of the three
intersection abscissas is the square of the intercept. If the
intercept is zero the two other abscissas have product $b_1$.
These statements include tangencies, and vertical lines give
inverse points.

To check that the kernel is $2E(\mathbb Q)$, suppose $x$ is a
nonzero square. The equation
$$
         u^2-(4x+2a_1)u+(a_1^2-4b_1)=0
$$
has discriminant $16y^2/x$ and a nonzero rational root $u$.
Then $(u,2u\sqrt x)$ lies on $E'$, so $u$ is a square.
The equation $z^2+(a_1-u)z+b_1=0$ has discriminant $4xu$,
giving a rational point $(z,z\sqrt u)$ on $E$. Doubling this
point gives abscissa
$$
     \frac{(z^2-b_1)^2}{4z^2u}
          =\frac{(u-a_1)^2-4b_1}{4u}=x .
$$
The two signs are immaterial for divisibility. The exceptional
class $b_1$ is nonsquare.

The image is supported on $-1,2,3,5$ by the valuations of $b_1$.
Thus $|E(\mathbb Q)/2E(\mathbb Q)|\le16$. The three rational
points of order two and the [Mordell–Weil theorem](https://websites.umich.edu/asnowden/teaching/2013/679/L04.html)
give rank at most two. There is no rational 7-torsion by
[good reduction](https://websites.umich.edu/asnowden/teaching/2013/679/L08.html)
at 13, where the group has order 20. In particular
$E(\mathbb Q)/7E(\mathbb Q)$ has dimension at most two.

## 3. Recovering the class up to sign

At $\rho=19,53,101$ the orders of $t^2,\lambda^2$ divide
$\rho-(2/\rho)$, respectively $20,54,102$. All three divide
the modulus above. Thus $T$ reduces to $t^2\lambda^{2j}$,
so $D$ reduces to $\pm D_j$ with an independent sign at each
prime. Write $D_-=D_{-1}$ and $D_+=D_1$. The following table
gives the maps obtained by reducing and multiplying by
$n_\rho=\#E(\mathbb F_\rho)/7$. Each map kills $7E(\mathbb Q)$.

| $\rho$ | $\#E(\mathbb F_\rho)$ | $n_\rho D_-$ | $n_\rho D_+$ |
| ---: | ---: | --- | --- |
| 19 | 28 | $O$ | $(1,10)$ |
| 53 | 56 | $(17,36)$ | $(16,11)=3(17,36)$ |
| 101 | 112 | $(23,75)$ | $(23,75)$ |

The first two rows prove that $D_-,D_+$ form a basis modulo 7.
Write $D\equiv hD_-+iD_+$. If $j=-1$, the first row forces
$i=0$ and the second $h=\pm1$. If $j=1$, the first row gives
$i=\pm1$. Negate $D$ if necessary to take $i=1$. Then
$h+3=\pm3$ and $h+1=\pm1$ modulo 7, so $h=0$.
In either case
$$
                     D\equiv\pm D_j\pmod{7E(\mathbb Q)}.     \tag{1}
$$

The small good-prime computations can be reproduced in PARI/GP.

~~~gp
Dmin = [3042/49,-97812/343];
Dplus = [1381122/49,1624428828/343];
{
  forprime(p=13,101,
    if(!setsearch([13,19,53,101],p), next);
    E = ellinit([0,46,0,-5400,0],p);
    n = ellcard(E);
    print(p," ",n);
    if(p==13,next);
    R = ellmul(E,Dmin,n/7);
    S = ellmul(E,Dplus,n/7);
    print(lift(R)," ",lift(S));
    if(p==53 && ellmul(E,R,3)!=S,error("multiple"))
  )
}
~~~

## 4. The contradiction at 7

Use the [local reduction and formal group](https://websites.umich.edu/asnowden/teaching/2013/679/L08.html)
of $E$ at 7. The equation is minimal since its discriminant has
valuation 2. Write $E_1$ for the kernel of reduction to infinity,
and $E_2$ for the subgroup where the formal parameter $-x/y$
has valuation at least two. The linear term of formal addition
gives $E_1/E_2$ killed by 7.

For every $R\in E(\mathbb Q_7)$ the double $2R$ has nonsingular
reduction. Indeed its abscissa, when finite, is a square by the
doubling formula, whereas the singular point on $y^2=x(x-5)^2$
has abscissa 5, a nonsquare. The smooth group has order eight
by counting over $\mathbb F_7$, so $16R\in E_1$. In particular
$16\cdot7R\in E_2$.

At the pole of $T$ the trace-zero identity gives $v_7(A)=1-2k$.
Hence the formal parameter of $D$ has valuation $2k-1\ge13$
by $k>6g$ and $g=1$, while
both $D_j$ have parameter of valuation one. This follows from
$v_7(y)=3v_7(x)/2$ for negative $v_7(x)$. Thus $D\in E_2$,
but $D_j\in E_1\setminus E_2$. Multiplying (1) by 16 now
forces $16D_j\in E_2$, impossible since $7\nmid16$.
