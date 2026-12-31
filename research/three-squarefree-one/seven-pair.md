# A primitive side and diagonal at 7

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Use a primitive grid with $7\parallel x$ at a coefficient corner.
Suppose a neighboring endpoint is divisible by 7, while the
other side $j$ and the diagonal $i$ are primitive at $x$.

**Theorem.** For any endpoint signs,
$$
                     w_i/w_j\ne (51+10\sqrt2)/49 .
$$
This excludes the first of the two denominator-49 possibilities
in [the second sign table](README.md#3-characters-from-the-shared-and-unshared-primes).
Inverting the two lines also excludes the reciprocal. No bound
on the number of primes of $x/7$ is needed.

## 1. The local condition on two coordinates

Put $s=\sqrt2$ and suppose the forbidden equality holds.
Since $(1+5s)^2=51+10s$ we can write
$$
              xw_i=(1+5s)(A+sB),\qquad
              xw_j=(-1+5s)(A+sB).
$$
Thus $A=(Z_i-Z_j)/2$ and $B=(y_i-y_j)/2$ are integers,
and $10A=y_i+y_j>0$. They are coprime by primitivity on
line $i$. Taking norms gives
$$
                A^2-2B^2=(x/7)^2 .
$$
In particular $A$ is odd and $5\nmid A$, since $-2$ is a
nonsquare modulo 5. Also $7\nmid A$ since $7\nmid x/7$
and $-2$ is a nonsquare modulo 7. If $z_b$ is the shared
endpoint, then
$$
         40AB=z_i^2-z_j^2=z_b^2-x^2,\qquad 49\mid B .           \tag{1}
$$
We have $B\ne0$ by distinctness.

The midpoints between $z_i,z_j$ and between $z_i,z_b$ give
the two squares
$$
    A^2+100B^2,\qquad W=25A^2+30AB+B^2 .
$$
For the latter use $z_b^2=x^2+40AB$.
The element $A+sB$ is a square in $\mathbf Q(s)$. Indeed
it is totally positive with square norm, and coprime to its
conjugate in the norm Euclidean ring by parity and primitivity.
Similarly $A+10\mathrm i B$ is a square in $\mathbf Q(\mathrm i)$
by the first midpoint, since $5\nmid A$ and the odd real part
rules out $\pm\mathrm i$ times a Gaussian square.

## 2. A curve with rank at most three

Write $K=\mathbf Q(\omega)$ for $\omega=\zeta_8$ with
$s=\omega-\omega^3$ and $\mathrm i=\omega^2$. Put
$$
 z=\frac B{A+sB},\qquad
 f(z)=(1+(10\mathrm i-s)z)
                  \big(25(1-sz)^2+30z(1-sz)+z^2\big).
$$
Since $f(z)=(A+10\mathrm i B)W/(A+sB)^3$ we obtain a point
$P=(z,Y)$ on $E:\ Y^2=f(z)$ over $K$. Define three comparison
points using the rows of the following table.
$$
 \begin{array}{c|rr|ccc}
       &A&B&\sqrt{A+sB}&\sqrt{A+10\mathrm i B}&\sqrt W\\\hline
    Q_0&11&6&3+s&6+5\mathrm i&71\\
    Q_1&9&-4&1-2s&5-4\mathrm i&31\\
    Q_*&1&0&1&1&5
 \end{array}
$$
For $Y$ multiply the last three entries and divide by $(A+sB)^2$.

The [rank certificate](seven-side.gp), run with
`gp -q research/three-squarefree-one/seven-side.gp`,
gives the row $[\text{pair51},17,38,33,3]$. Indeed for the
three roots $r_j$ of $f$ put $D=\prod_j(z(Q_0)-r_j)$.
The map $(z,Y)\mapsto(z/D,Y/(D Y(Q_0)))$ gives the monic
model with roots $r_j/D$ used in the certificate. By the
[quartic-field descent](seven-mixed.md#3-the-rank-two-projection),
38 global coordinates and 33 independent constraints bound
the rank by three after accounting for the two torsion dimensions.

## 3. Three directions over 7

Write $f(z)=a+bz+cz^2+dz^3$. The curve has good reduction
at both places over 7, with $d$ a unit. Indeed the last
quadratic factor has distinct roots at each place, while the
linear factor has its root outside the prime field.
Use the integral monic model $(x',y')=(dz,dY)$ and the formal
parameter $T=-x'/y'=-z/Y$. At the two places the completions
are $\mathbf Q_7(\mathrm i)$, with $s$ reducing to $3,-3$
respectively. Record an element by four coordinates, in the
basis $1,\mathrm i$ at each place in that order.

On the kernel of reduction use the [formal logarithm](https://doi.org/10.1007/978-0-387-09494-6)
$L$, given by integration of $dz/(2Y)$. It is additive and
$$
                        L=T+cT^3/3\pmod{7^4}.
$$
Indeed $x'=T^{-2}-c+O(T^2)$ gives the indicated first two
terms. The remaining terms come from integrating an even
series with integral coefficients, and $j-v_7(j)\ge4$
for $j\ge5$.

All three points $15Q_0,15Q_1,15Q_*$ reduce to the identity
at both places. The following rows give $L/7$ modulo $7^3$.
$$
 \begin{array}{c|rrrr}
          U_0&182&182&171&127\\
          U_1&140&217&330&166\\
          U_*&112&97&205&244
 \end{array}
$$
Here is the complete local calculation in PARI/GP. The
coordinates of $1/x'$ vanish modulo 49 in each row, verifying
the reductions. In the conversion to four coordinates,
$s=2166,-2166\bmod2401$ and $\omega=s(1+\mathrm i)/2$.

~~~gp
K=bnfinit(y^4+1,1);
w=Mod(y,K.pol); s=w-w^3; ii=w^2;
f=(1+(10*ii-s)*x)*(25*(1-s*x)^2+30*x*(1-s*x)+x^2);
[a,b,c,d]=vector(4,i,polcoef(f,i-1));
E=ellinit([0,c,0,b*d,a*d^2],K);
Q0=[6*d/(11+6*s),d*(3+s)*(6+5*ii)*71/(11+6*s)^2];
Q1=[-4*d/(9-4*s),d*(1-2*s)*(5-4*ii)*31/(9-4*s)^2];
Qs=[0,5*d];
coordinates(z)={
  my(t=lift(z),A=polcoef(t,0),B=polcoef(t,1),C=polcoef(t,2),D=polcoef(t,3));
  [A+(B-D)*1083,C+(B+D)*1083,A-(B-D)*1083,C-(B+D)*1083]
}
{
  for(i=1,3,
    Q=[Q0,Q1,Qs][i];
    P=ellmul(E,Q,15); T=-P[1]/P[2];
    print([ellisoncurve(E,Q),lift(coordinates(1/P[1])*Mod(1,49)),
           lift(coordinates(T+c*T^3/3)*Mod(1,2401))/7])
  )
}
~~~

Regard $U_0,U_1,U_*$ as the actual logarithm vectors divided
by 7, and set
$$
        V=(U_1-5U_0)/7\equiv (37,48,23,31)\pmod{49}.
$$
This is integral. The three rows $U_0,V,U_*$ are independent
even modulo 7, as seen in (2) below. By the rank bound their
$\mathbf Q_7$-span contains the logarithm vector of every
point in $E(K)$ formal at both places.

## 4. Comparing the two signs

By (1), $z\equiv0\bmod49$ at both places, so $P$ reduces
modulo 49 to $Q_*=(0,5)$ or its negative at each place.
The reductions modulo 49 here use $(z,Y)$ coordinates.
Negate $P$ to choose the positive sign at the first place.
Write $U_*^-$ for the result of negating the last two
coordinates of $U_*$. The determinant with the given rows is
$$
         \det(U_0,V,U_*,U_*^-)\equiv 1\pmod 7 .               \tag{2}
$$
If the signs differ, $15P$ is formal at both places and
$L(15P)/7\equiv U_*^-\pmod7$. This contradicts (2).

With equal signs $P-Q_*$ is formal at both places. Put
$h=B/A\in49\mathbf Z_7\setminus\{0\}$. Then
$z=h/(1+sh)$, and translation from $(0,5)$ gives
$$
                 L(P-Q_*)/h\equiv1/10\pmod{49}
$$
at both places. Indeed $dz/(2Y)$ has constant term $1/10$
in the variable $h$ at zero and the terms of higher degree
after integration and division by $h$ have order at least two.
But
$$
          \det(U_0,V,U_*,(1,0,1,0))\equiv21\pmod{49},
$$
contrary to membership in the span. This proves the exclusion.
