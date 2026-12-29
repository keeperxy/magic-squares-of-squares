# The Gaussian square class of a mixed point

**Proposed argument, 2026-12-29. AI-generated and unrefereed.**

Use the [Hadamard orientation](README.md#1-orientation) with the
four occupied directions of one parity and all center primes full.
Write $a,b,c=a+b,d=a-b$ for normalized offsets and
$W_j=Z_j^2=R_j+\mathrm iD_j$, so $D_a=a$ and similarly for the
other slots. Let $G_{+a},G_{-a},G_{+b},G_{-b}$ be the positive
gcds of the integer roots along the four lines with the indicated
midpoint offsets. Write $L_b=G_{+a}G_{-a}$, $L_a=G_{+b}G_{-b}$,
$L=L_bL_a$. The subscripts denote the step along a line.
The [axial twist theorem](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/248c6841c40b3d9beb5884a60bae8d9cbd101562/research/hadamard/axial-twist.md#1-recovering-the-products)
already recovers the two products from any two blocks.
We give the mixed identity in coordinates to compute a class on
the elliptic curve.

Fix a row $s=(1,s_b,s_c,s_d)$ with $s_bs_cs_d=1$ and let
$$
 U=\prod Z_j^{s_j}=(A+\mathrm i B)/n,\qquad
 V=s_c Z_a Z_b^{-s_b} Z_c^{s_c} Z_d^{-s_d}=(D+\mathrm i E)/m .
$$
Here $n,m$ are the fourth powers of the two distinct block norms.
In particular $\gcd(n,m)=1$ and the numerator coordinates of
each vertex are coprime. Put
$K=A^2-B^2$. Then
$$
\begin{aligned}
 \gcd(nm-2BE,Bm-nE)&=\gcd(K,Bm-nE)=L,\\
 \gcd(K,Bm-nE,Am+nD)&=L_b,\\
 \gcd(K,Bm-nE,Am-nD)&=L_a .
\end{aligned}                                                    \tag{1}
$$
Use the [mixed curve](../four-prime-endpoints/README.md#3-one-elliptic-curve-for-both-choices-of-coordinate)
$Y^2=X((X-3n^2)^2+16K^2)$ with $R$ taken at $t=E/m$ and
the mark $P_B$ at $t=B/n$. The
[Gaussian descent](block-1217.md#3-gaussian-square-classes)
gives the following identity for either choice of ordinate.
$$
             \boxed{\delta(R+P_B)=K/L\quad
                 \text{in }\mathbb Q(\mathrm i)^\times/\mathbb Q(\mathrm i)^{\times2}.}
$$
In particular $R+P_B\in 2E_U(\mathbb Q)$ whenever $|K|/L$
is a square. This includes every assignment of the four signed
gcd classes whose product equals $K$ up to a rational square and
a sign. Repeated prime factors are allowed.

## Proof of (1)

No prime of $nm$ divides $Bm-nE$, since the two denominators
are coprime and a prime of either denominator cannot divide a
numerator coordinate at that denominator. Thus the first two
gcds are equal by
$$
 n(nm-2BE)-2B(Bm-nE)=mK .
$$
Both gcds are odd. Work locally at any odd prime $q$ of these
gcds, with $q^j$ the exact common power. We have
$$
 B/n=E/m,\qquad 2(B/n)^2=1\pmod{q^j}.
$$
Consequently $A/n$ is a unit and $D/m=\pm A/n\bmod q^j$.
The two signs are disjoint modulo $q$. In the local Gaussian
algebra they give $V=-U^{-1}$ and $V=U$, respectively for
negative and positive sign.

If $V=-U^{-1}$, the identity $UV=s_cW_a W_c^{s_c}$ gives
$$
              W_a\equiv -s_c W_c^{-s_c}\pmod{q^j}
$$
when $q\nmid e$. For a possible $q\mid e$, multiply this
comparison by the center square $e^2$ before reducing. This is
valid since $UV$ is integral and $e^2 W_c^{-s_c}$ has integral
coordinates. The imaginary parts would then give
$e^2a=e^2c\bmod q$, so $e^2 b=0\bmod q$, contradicting fullness.
Likewise if $V=U$, use $U/V=s_c W_b^{s_b}W_d^{s_d}$. Multiplying
by $e^2$ gives $e^2 b=-e^2d\bmod q$ if $q\mid e$, again
impossible. Thus $q\nmid e$ in both branches.

In the first branch we now have $b=0$ and $R_a=-s_cR_c$ modulo
$q^j$. The real part of $U/V=-U^2$ vanishes modulo $q^j$, so
$R_bR_d=0\bmod q^j$ and hence $q^j\mid R_d$ since $R_b$ is a unit.
The identity
$$
                 2R_a^2=R_c^2+R_d^2+2b^2
$$
shows that $q^j$ divides both $R_a$ and $R_c$ as well. Indeed,
if their common order were $v<j$, divide the identity by $q^{2v}$
and reduce modulo $q$ to get twice a nonzero square equal to
itself. It follows that $a,c,d$ are all the same sign of 1
modulo $q$, and the corresponding three disappearing roots are
each divisible by $q^j$, since the opposite roots are units.
Thus $q^j\mid L_b$.

In the second branch $a=0$, $R_b=s_cR_d$ modulo $q^j$, and
$\Re(UV)=\Re U^2=0\bmod q^j$ gives $q^j\mid R_c$. The identity
$2R_b^2=R_c^2+R_d^2+2a^2$ gives $q^j\mid R_b,R_d$ as above.
Here $b,c,-d$ have the same sign of 1 modulo $q$, giving
$q^j\mid L_a$.

Conversely, an odd prime of an outer gcd is away from $e$ and
determines a unique line by [the outer gcd argument](outer-classes.md).
If $q^k\mid L_b$, then $a,c,d$ are the same sign of 1 modulo
$q^{2k}$ and $b=0\bmod q^{2k}$. Thus $W_a,W_c,W_d$ are the
same sign of $\mathrm i$ and $W_b$ a sign of 1 modulo $q^k$.
It follows that $q^k\mid K$ and $UV=-1\bmod q^k$. This gives
the negative sign above with at least the required order. If
$q^k\mid L_a$, then $W_b,W_c,-W_d$ are the same sign of
$\mathrm i$ and $W_a$ a sign of 1 modulo $q^k$. This gives
$q^k\mid K$, $U/V=1\bmod q^k$. These implications prove (1).

## The class of the mixed point

Set $x=E/m$, $\beta=B/n$, $C=5n^2+8B^2-12Bn$,
$\rho=3n^2+4\mathrm iK$. The two abscissas are
$X(t)=C(1+t)/(1-t)$ at $t=x,\beta$. A direct factorization gives
$$
 X(t)-\rho
 =\frac{C-\rho}{n-2\mathrm iB}
   \frac{n-2Bt-2\mathrm i(B-nt)}{1-t}.
$$
The quantities $1-x,1-\beta$ are nonzero rational squares since
both phases are rational circle squares. In particular for
$s_c=-1$, the negative of a fourth power $z^4$ is still
$(\mathrm i z^2)^2$. For a circle square $(u+\mathrm i v)^2$,
one minus its imaginary part is $(u-v)^2$. Neither phase can be
a unit in $\mathbf Z[\mathrm i]$ because both directions are
occupied. Consequently
$$
 \delta(R+P_B)=\frac{X(x)-\rho}{X(\beta)-\rho}
 \equiv \frac{nm-2BE-2\mathrm i(Bm-nE)}{K}
             \pmod{\mathbb Q(\mathrm i)^{\times2}},
$$
using also that $n/m$ is a square. By the
[mixed determinant](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions)
the Gaussian numerator has square norm. Its real part is odd,
and by (1) its two coordinates have gcd $L$. Dividing by $L$
gives a primitive Gaussian integer of square norm and odd real
part. Unique factorization makes it a square up to a unit. The
odd real part rules out the units $\pm\mathrm i$ and both
remaining units are squares. The resulting
class $L/K$ is equal to $K/L$ modulo squares.
