# One square root suffices for the three reciprocal fractions

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the two-side notation of [the equal-fraction reduction](equal-sides.md).
We exclude the cases remaining in its §3,
$$
            g=1,\qquad n=3,5,7,\qquad w_3=\lambda t^n,
            \qquad \lambda=1+\sqrt2 .
$$
Only the three progressions through the large corner are needed.
The calculation uses neither a class group nor a rank bound.

## 1. Two homogeneous squares

Write $x=M^n$, with $M$ odd, $M\ge119$, and exactly two distinct
prime divisors $p,q$. Put
$$
 w_i=(Z_i+\sqrt2 y_i)/x,\quad t=w_2/w_1=(u+v\sqrt2)/M,
 \quad W=w_1w_2=(U+V\sqrt2)/M^d,\quad d=2n-1 .
$$
The three $w_i$ have norm $-1$. The endpoints have signs as in the
reduction, with $p\mid Z_1$, $q\mid Z_2$, $\gcd(Z_3,M)=1$.
We have $u^2-2v^2=M^2$, $\gcd(uv,M)=1$ and
$$
       M<u<3M,\qquad M^d\le U<3M^d.
$$
Indeed $|\log t|<2\log\lambda$ and $t\ne1$. For the second
bound use $W>0$ of norm one and
$2\Re W\Re t=3+\Re(w_3^2)<6$.

Parametrize
$$
 u=r^2+2s^2,\qquad v=2rs,\qquad \delta=r^2-2s^2=\pm M
$$
by coprime integers with $r>0$ odd and $s\ne0$. Indeed the
coprime integers $(u\pm M)/2$ multiply to $v^2/2$, so one is
an odd square and the other twice a square. Thus
$t=(r+s\sqrt2)^2/M$.

Use the following polynomials, with $D=X^2-2$ and $\Re$ denoting
the rational coordinate.
$$
\begin{aligned}
 C(X)&=\Re(\lambda(X+\sqrt2)^{2n}),\\
 H(X)&=\frac{3D^{2n}+\Re(\lambda^2(X+\sqrt2)^{4n})}{2(X^2+2)},\\
 R(X)&=(H(X)-D^d)/2,\qquad S(X)=(H(X)+D^d)/4 .
\end{aligned}
$$
The verifier checks integrality and degrees. A subscript $*$ means
homogenization at $(r,s)$, with degrees $2n$ for $C$ and $2d$ for
$H,R,S$. Thus $C_*=Z_3$ and $H_*=U$, the latter by the trace identity.

Set
$$
                  \alpha+\sqrt2\beta=M^{n-1}(r+s\sqrt2)w_1.
$$
The square of this element is $M^d W$ and its norm is $-\delta^d$.
Thus
$$
          \alpha^2=R_*,\qquad \beta^2=S_*,\qquad
          |\alpha|,|\beta|<2M^{d/2}.
$$
Both coordinates are integers since they are rational with
integral squares.

## 2. A common sign at all primes of the denominator

From the same definition,
$$
        r\alpha-2s\beta=(\delta/M)Z_1,\qquad
        r\alpha+2s\beta=Z_2 .
$$
For either prime dividing $M$, $r,s,C_*$ are units and
$u\equiv 2r^2\equiv4s^2$. The identity
$\Re(\lambda^2(r+s\sqrt2)^{4n})=2 C_*^2+\delta^{2n}$
gives $U\equiv C_*^2/u$. Hence each of
$$
                  2r\alpha/C_*,\qquad 4s\beta/C_*
$$
reduces to a sign. They agree at $p$ and are opposite at $q$.
It follows that one of them has the same sign at both primes.
After negating the chosen root if necessary, one of the following
two congruences holds at both primes, with $X=r/s$.
$$
 \begin{array}{c|c|c}
 F&Y&Y/s^d\pmod{p,q}\\ \hline
 R&\pm\alpha & C(X)/(2X)\\
 S&\pm\beta  & C(X)/4
 \end{array}
$$
In the second row, $C(X)/4=C_*/(4s^{d+1})$ as required.

## 3. The certificate

For each of the six choices $(n,F)$ use $h=28$ and $m=19$.
Lift the initial square root in the table to a polynomial
$Q\in\mathbf Z[1/2][X]$ satisfying
$$
             Q^2\equiv F\pmod{D^m} .
$$
The verifier starts by taking the indicated residue modulo $D$.
It adds a multiple of $D^i$ at step $i$ by dividing
$(F-Q^2)/D^i$ by $2Q$ modulo $D$. It checks the denominators of the
final coefficients and the polynomial identity. Since $s$ is a unit
at both primes and $D(r/s)=\delta/s^2$, the factored difference
of squares gives
$$
                   Y/s^d\equiv Q(r/s)\pmod{M^m}.
$$
Indeed their sum is a unit at both primes by the selected sign.

The verifier finds integer polynomials $P,K$ with
$\deg P\le h$, $\deg K\le h-d$ satisfying
$$
 P+QK\equiv0\pmod{D^m},\qquad
 \sum_{j=0}^h \big(|P_j|+2|K_j|\big)2^{\lceil j/2\rceil}<2^{60}.
$$
The subscripts are coefficients of $X^j$. The search uses an
integer kernel basis and lattice reduction. Verification checks
the displayed conditions directly. It also checks that
$$
              N=(P^2-FK^2)/D^m
$$
is integral of degree at most $2h-2m=18$ and finds a prime
where the coefficient of degree 18 is nonzero and $N$ has no
root. Thus the homogenization of $N$ to degree 18 never vanishes
on a primitive integer pair.

Homogenize $P,K$ to degrees $h,h-d$ respectively. Then
$$
             I=P_*+K_*Y
$$
is an integer divisible by $M^m$. It is nonzero since
$(P_*+K_*Y)(P_*-K_*Y)=\delta^m N_*\ne0$.
Using $r^2<2M$, $s^2<M$ from §1, the coefficient bound gives
$$
                    M^{19}\le |I|<2^{60}M^{14},
                    \qquad M<4096 .
$$

## 4. Small parameters

Enumerate odd positive $r\le\sqrt{8192}$ and nonzero $|s|\le64$
with $\gcd(r,s)=1$, $119\le |r^2-2s^2|<4096$ and
$r^2+2s^2<3|r^2-2s^2|$. There are 2000 pairs. None makes
$R_*$ a square for any of the three exponents. This contradicts
§1 in both sign cases.

Run the [PARI/GP verifier](coherent_sides.gp).

~~~sh
gp -fq -s256M coherent_sides.gp
~~~

For each $n$ it prints the weighted sum and the prime witnessing
nonvanishing, first for $R$ and then for $S$. The last pair gives
the number of small parameters and the number passing the square test.

~~~
3 [33329596368896, 3] [22031531395072, 11] [2000, 0]
5 [1158366334627840, 17] [2000863097595904, 5] [2000, 0]
7 [305783581279075840, 13] [312395956240460800, 11] [2000, 0]
all checks passed
~~~
