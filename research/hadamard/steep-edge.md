# The remaining positive slopes for an intermediate edge

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Assume the hypotheses of the
[intermediate edge theorem](intermediate-edge.md), with
$9k/11<m<k$. In particular the row at $p$ agrees in three
coordinates with the missing direction, whose edge signs are
opposite, and the other matching block $N$ is a prime power.

**Theorem.** The product $L_b$ of the outer root gcds at $1\pm a$
is nonsquare. Together the two results cover all signed
$0<|m|<k$. The [balanced case](https://github.com/keeperxy/magic-squares-of-squares/blob/e1fb4a7f8d1d87ed87a3a1b202d48def02aff13b/research/hadamard/edge-three.md) covers $m=0$.

Write $B=k-m$ and $C=k+m$, so $C>10B$. The proof constructs a
nonzero integer divisible by $2^{40}p^{8B}$ and of absolute value
below $2^{40}\cdot73^{16}$. For the three remaining small primes
an extra factor of $p$ gives the contradiction.

## 1. Axial coordinates at the exceptional prime

Suppose $L_b$ square. We use the notation and formulas of
[the axial integer obstruction, §§2–3](../axial-integers/#2-coordinates-and-certificate).
In particular $Z_j^2=R_j+\mathrm i j$, $w=(R_c+R_d)/2$,
$D=(R_c-R_d)/2$, $A=\Re Z_a$, $x=A^2$ and $p_\pm^2=R_a\pm D$.
The product identity giving these two rational roots holds
without fullness. Choose the root $p_{-\eta}$ at the one prime
of $N$ as in that proof, taking $p_{-\eta}/Z_a\equiv-1$
at the pole of $Z_a$. Its sign is still independent of $p_\eta$.
At every full row the local calculations of that proof apply
unchanged. The prime of $N$ is of type $Y$ and the remaining
full rows are of type $X$. In fact the proof here allows a
composite $N$ with any number of primes if this sign choice is
coherent across $N$.

At the exceptional prime choose the place with
$$
 v(Z_a)=-k,\qquad v(Z_b)=\epsilon k,\qquad
 v(Z_c)=-\eta k,\qquad v(Z_d)=\eta m .
$$
Use $\sim$ to denote equality up to a factor of residue one.
Since $c=a+b$ and $d=a-b$,
$$
 p_{-\eta}^2=Z_a^{-2}-\frac{\eta}2
                   (Z_c^{-2\eta}-Z_d^{2\eta}).
$$
The last summand has strictly smallest order $2m$.
Thus $v(p_{-\eta})=m$, whereas
$p_\eta^2=2R_a-p_{-\eta}^2\sim Z_a^2$.
Choose $p_\eta\sim-Z_a$. Then
$$
 V=(p_++p_-)/2\sim-A,\qquad
 U=(p_+-p_-)/2\sim-\eta A .
$$
Consequently $r=p_+p_-$ and $h=(1-r)/2=x-V^2$
have order $-B$, while $t=h/(A-V)^2$ has order $C$.

At this place $a\sim b$, $R_b\sim-\mathrm i\epsilon b$,
$w\sim\mathrm i\eta b$. For $J=h(1-h)$, $q=\epsilon R_b U w/(Ar)$,
these relations and $a^2=4x(1-x)$ give
$$
 q\sim-b^2/r\sim4x^2/r,\qquad Jq\sim-rx^2\sim2hx^2 .
$$
Since $x=h(1+t)^2/(4t)$, this fixes the sign at the exceptional
prime as
$$
 z=16t^2Jq\sim 2h^3.
$$

## 2. Three orders and the weighted expansion

Use the eight basis entries of (2) in the axial proof. Each
of the four polynomials $f$ in the [coefficient file](steep_edge.json)
is specified by its eight coefficient arrays in $h,W$, with rows in
ascending powers of $W$ and columns in ascending powers of $h$.
In the notation of (3) and its following display in that proof,
replace degree 20 by degree 26. Write $f=(P+Qz)/M$ and $z^2=F$.

For a polynomial in $h,t$ take its order to be the least weight of
a nonzero term, and its initial part to be the sum of those terms.
Use the following weights and initial parts for $z$.

| Place | Weights of $h,t$ | Initial part of $z$ |
|---|---|---|
| $X$ | $(-1,0)$ | $2h^3(t^2-1)(t^2+6t+1)$ |
| $Y$ | $(0,1)$ | $(2h-1)h^2$ |
| Exceptional | $(-1,10)$ | $2h^3$ |

In each case [the verifier](steep_edge.py) checks that the initial part of $F$
is the indicated square, and that of $P$ is minus the initial
part of $Q$ times the indicated expression. Thus $P-Qz$ has
order equal to that of $P$. The difference
$$
        g=\operatorname{ord}(P^2-FQ^2)
           -\operatorname{ord}(P)-\operatorname{ord}(M)
$$
gives the order of $f$. As in the axial proof this is a formal
calculation before specialization. Orders zero at $X,Y$
ensure integrality at the full rows. Integrality outside the center
also follows from the same formulas. At two, $A,r$ are units,
$U,V$ are integral and $s=\rho(1-h)W/x$ is integral.

For the exceptional prime one further point is needed. Put $H=1/h$.
The polynomial $H^6 F(1/H,t)$ has constant term four. Its square
root with constant term two is a power series in $H,t$ over
$\mathbf Z[1/2]$. It specializes to $H^3z$ by §1. The denominator
$M$ is a monomial times a unit in the same power series ring.
Thus $f$ has a Laurent expansion with exponents bounded below
separately. At $t=0$ the chosen root has value $2-H$, so the
same expansion, read in $\mathbf Q((H))((t))$, is the one at $Y$.
In particular its terms $H^i t^j$ all have $j\ge0$.

In each of the four cases the exceptional order is eight.
Hence each term $H^i t^j$ with nonzero coefficient has $i+10j\ge8$.
Its order after specialization is at least
$$
            Bi+Cj = B(i+10j)+(C-10B)j\ge8B .
$$
Equality is possible only for $i=8,j=0$. Thus $p^{8B}\mid f$,
with one further factor of $p$ whenever this single coefficient
vanishes modulo $p$.

To check the coefficient, the initial monomials of $P$ and $M$
at the exceptional weights are $c_0 h^{27} t^{44}$ and
$d_0 h^{27} t^{56}$ respectively. The initial part of
$(P-Qz)M$ is therefore $2c_0d_0 h^{54}t^{100}$. From
$(P-Qz)Mf=P^2-FQ^2$ it follows that
$$
       [H^8t^0]f=\frac{[h^{46}t^{100}] (P^2-FQ^2)}{2c_0d_0}.
$$
The verifier computes this rational number exactly and checks
that its reduced denominator is a power of two and its numerator
is divisible by $2857,4201,4657$. This calculation is in
characteristic zero. The coefficient belongs to the integral
series above, so no specialized value of $P$ or $c_0$ needs to
be a unit.

## 3. Local calculations at two and three

At two the offsets $a,b,c$ are all multiples of 16. Indeed for any
of these three full slots $j$ the Gaussian parameter $x_0+\mathrm i y_0$
with odd real part has norm $e$. Taking the imaginary part of
its fourth power divided by $e^2$ gives
$$
      j=4x_0 y_0(x_0^2-y_0^2)/e^2,\qquad j/8\equiv y_0/2\pmod2 .
$$
The last parity is zero for $e\equiv1\pmod8$ and one for
$e\equiv5\pmod8$, so it agrees across the three slots.
Now $c=a+b$ forces it to be zero.

Use the [local evaluations of the axial proof](../axial-integers/#4-local-calculations-at-two-and-three).
At two choose $A\equiv1\pmod4$, negating $A,U,V$ simultaneously
if necessary. We can evaluate with $\epsilon=1$ by replacing
$b$ by $-b$ and interchanging $p_+,p_-$ and $R_c,R_d$ if
$\epsilon=-1$. This preserves the basis and uses no condition on
the new row pattern. The four polynomials are in the order
$(+,+),(-,-),(+,-),(-,+)$ of the signs of $p_+,p_-$ relative
to the roots congruent to one modulo four. Take the polynomial
corresponding to the actual pair.

Write $a=16u$, $b=16v$ with $u,v\in\mathbf Z_2$. The terms of
total degree $2l>0$ in each $R_j=\sqrt{1-j^2}$ have coefficients
of order at least $6l+1$, since $\binom{1/2}{l}$ has order at
least $1-2l$. The next radicands $(1+R_a)/2,R_a\pm D$ have
nonconstant coefficients of order at least $6l$ in degree $2l$.
Thus their square roots have order at least $4l+1$ in the same
degree. Half-sums and half-differences leave $4l$. Products and
inversion of series with unit constant term preserve the bound $4l$ for
coefficients of positive degree $2l$. In the basis use
$s=\rho(1-h)W/x$, with $x$ a unit. No odd total degrees occur.

Consequently $f$ modulo $2^{40}$ is represented by a polynomial
of degree at most 19 in $u,v$. For the selected sign pair its
values at the 210 nonnegative integer pairs $u+v\le19$ vanish
modulo $2^{40}$. These determine the coefficients in the
integer-valued binomial basis by forward differences, proving
$2^{40}\mid f$ on the whole dyadic domain.

At three the four $R_j$ are all one modulo three. Indeed $e$ is
prime to three and $a,b$ vanish by the square conditions $1\pm a$,
$1\pm b$. Each Gaussian parameter of norm $e/g_j$, with $g_j$ the
central gcd at the slot $j$, gives $R_j=Z_j^2\bmod3$ equal to the
quadratic character of that norm. Here $g_a=g_b=g_c=1$ and
$g_d=p^B$. If $B$ is odd, $p\equiv1\pmod3$ by the
[central gcd congruence](common-parts.md#1-statement). Thus the
four characters agree. Now $D\equiv0$ and $R_a$ is a nonzero
square by the equation of $p_+$.

Simultaneously negating $A,U,V$ leaves all basis elements unchanged.
Thus at three take $A\equiv1$. The possibilities for $(V,U)$
are $(\pm1,0),(0,\pm1)$. The sign $\epsilon$ can be absorbed in
$U$ in these evaluations. The verifier takes $x=W=1$,
$h=1-V^2$, $q=U(1-2h)$ and $s=V(1-h)$, and checks all four
residues of each polynomial are nonzero. Thus each function
gives a nonzero integer.

## 4. Real bound and conclusion

Use [the real estimate](../axial-integers/#5-real-estimate-and-conclusion)
with degree 26 in place of 20 and $T=2^{40}\cdot73^{16}$. The
verifier subtracts the squared upper estimate there from $T^2u^{56}$
and checks strict positivity on the same four boxes by positivity of
all transformed coefficients. This gives $|f|<T$ for each polynomial.

Since $f$ is a nonzero integer divisible by $2^{40}p^{8B}$,
this forces $p^B<73^2$. The
[base prime tests](intermediate-edge.md#4-two-bounds-on-the-base-prime)
give $p\ge73$ and hence $B=1$. The odd-gap tests in the same
argument leave only $2857,4201,4657$ below $73^2$. Section 2 then
gives $2^{40}p^9\mid f$, contradicting $2857^9>73^{16}$.

## 5. Reproduction

Run from the repository root with python-flint 0.9.0, with
assertions enabled.

~~~sh
python3 -B research/hadamard/steep_edge.py
~~~

Each line gives the sign pair, the three orders in the order of §2,
the coefficient $[H^8t^0]f$, the number of dyadic evaluations
and the four residues at three.

~~~
(1, 1) [0, 0, 8] 519952688988982826389411489589003/4 210 [2, 1, 1, 1]
(-1, -1) [0, 0, 8] -26856800242594281142872901020961/16 210 [2, 2, 2, 1]
(1, -1) [0, 0, 8] -58689227005038243720024489704175441/256 210 [2, 2, 2, 2]
(-1, 1) [0, 0, 8] -10214192604804066457444676839268579/256 210 [1, 1, 2, 2]
~~~

The search used rational linear equations for cancellation at
$X,Y$ and the exceptional weights. The resulting integer lattice
was restricted by congruences on the dyadic samples and on the
single coefficient of §2, then reduced using a norm from real
samples. The proof uses only the supplied coefficients and the
exact checks above.
