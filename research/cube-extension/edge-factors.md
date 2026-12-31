# A large cube divisor for an unchanged edge

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Use the [cube notation](README.md#1-the-local-parameter-and-axial-square-roots)
with unchanged edge $A$. Write the smaller vertex as
$$
           U_s=(a+\mathrm i b)/N=(x+\mathrm i y)^2/N
$$
in lowest terms with $x$ odd and $12\mid y$. Put $S=s_Bs_Cs_D$.
For a sign $c=\pm1$ set $F_S=|b|$ and $F_{-S}=|a|$.

**Theorem.** If $s_C=s_D$, take **both** signs $c$.
If $s_C=-s_D$, take $c=-s_C$. For each indicated sign use
the following pair of integers.

| Sign | $F_c$ | Pair |
|---|---|---|
| $S$ | $\lvert b\rvert$ | $x,y$ |
| $-S$ | $\lvert a\rvert$ | $x+y,x-y$ |

Each member $\ell$ of the indicated pairs has an odd positive
cube divisor $h_\ell^3$ satisfying
$$
                 h_\ell>N^{1/24}/17.
$$
Thus $F_c$ has an odd cube divisor $h_c^3$, with $h_c$ the product
of the two coprime bases, satisfying
$$
      h_c>N^{1/12}/289,\qquad
      \log h_c=\tfrac16\log N+O(\sqrt{\log N}).
$$
Every prime in $h_c$ occurs to a multiple of three in $F_c$ and
is used there to its full exponent in $h_c^3$. In particular **two**
of the four coprime integers $x,y,x+y,x-y$ must contain nontrivial
odd cubes, and **all four** must when $s_C=s_D$.
The [finer sign calculation](fibre-signs.md) gives
$\log h_\ell=(\log N)/12+O(\sqrt{\log N})$.

There is also an exact constraint on the common divisor of the
two integral edge offsets,
$$
             G=\gcd(N^4D_A,N^4D_B).
$$
One has
$$
        4|ab|/G=
        \begin{cases}
            2h^2 & s_C=s_D,\\
            4h^2 & s_C=-s_D
        \end{cases}
        \qquad h\mid G,\quad h^3\mid |ab| .                    \tag{1}
$$
In particular **every odd prime of $ab$ divides both offsets**.
The integer $h$ includes all the indicated $h_c$ as pairwise
coprime factors. Section 4 gives a further factorization of each
of $a,b$ and explains the exponent $1/6$.

## 1. Three simple branches and one triple branch

Use $T=c t$ and change $V_B$ to $c V_B$. Interchange $V_C,V_D$
if $c=-1$. Keep the letters $V_j$ for the resulting three phases.
Write $T=k+\mathrm i m$, $w=\Im V_B$, so
$$
 \begin{aligned}
 k&=1-2F_c^2/N^2,& m&=cS\,2ab/N^2,\\
 \Im V_C&=km+w/2,& \Im V_D&=km-w/2,& V_BV_CV_D&=\bar T .
 \end{aligned}
$$
In particular $w=cD_B$. The real parts of the **physical** corner
phases $W_C,W_D$ are positive since all four outer gcds are one,
by the [signed progression identity](../hadamard/outer-classes.md#1-signed-classes-on-the-four-outer-progressions).
Thus the real signs of $V_C,V_D$ are
$$
      (u,v)=
      \begin{cases}
         (s_C,s_D)&c=1,\\
         (s_D,s_C)&c=-1.
      \end{cases}
$$
The signs $c$ in the theorem are precisely those with
$(u,v)\ne(1,-1)$.

At an odd $q\mid F_c$ we have $k=1,m=0\bmod q$. The two other
imaginary parts are then $w/2,-w/2$. Write
$\rho=\Re(V_CV_D)=\Re V_B\bmod q$. The norm identity for the two
phases gives
$$
     1-\rho^2=(1-\rho)w^2/2,\qquad w^2=1-\rho^2
$$
modulo $q$. Hence $(1-\rho)(1+\rho)^2=0$ and $w=0$.
The real coordinates reduce to a triple of signs $\lambda$
of product one. For $2\mid F_c$ we have $c=S$ and take the signs
of the real parts modulo four. These are $(uv,u,v)$ since
$R_j\equiv1\bmod8$ at two. Also $v_2(m)\ge4$ and $v_2(w)\ge4$
by the [edge slot congruences](../hadamard/cube-relations.md#4-congruences-and-size).
For the latter, each center prime is one modulo eight, so $e/G_B$
is one modulo eight for the central pair gcd $G_B$.

Take $k=\sqrt{1-m^2}$ with initial value one. For the three
imaginary parts $y_j=w,km+w/2,km-w/2$ set
$$
      V_j=\lambda_j\sqrt{1-y_j^2}+\mathrm i y_j,\qquad
      f(w,m)=\Im(V_BV_CV_D)+m.
$$
The constant term of each square root is one. We must have $f=0$.
The linear part is $\alpha w+\beta m$ with
$$
      \alpha=\lambda_B+(\lambda_C-\lambda_D)/2,\qquad
      \beta=1+\lambda_C+\lambda_D.
$$
For $(1,1,1),(1,-1,-1),(-1,-1,1)$ the three values of $\alpha$
are $1,1,-2$. These **simple branches** admit $m$ as parameter
at every odd prime. The recursive series for $w$ has dyadic
coefficients and zero constant term. Thus $v_q(w)\ge v_q(m)$.

For $(-1,1,-1)$ we have $\alpha=0,\ \beta=1$, so $w$ is the
parameter. This is the **triple branch**, since
$$
  f(w,0)=w\left(\sqrt{1-w^2}\sqrt{1-w^2/4}-1+w^2/2\right)
        =-\frac{w^3/4}{\sqrt{1-w^2}\sqrt{1-w^2/4}+1-w^2/2}.
$$
The quotient $(f(w,m)-f(w,0))/m$ has constant term one. Thus
$v_q(m)=3v_q(w)$, also at three. The series for $m$ starts with
$w^3/8$. At all odd primes the recursions converge and agree
with the given values by uniqueness modulo successively higher
powers of the prime.

**At two**, write $l=v_2(m)$ and $j=v_2(w)$. Substituting
$w=8Y,m=8X$ gives an integral series $f(8Y,8X)/8$ whose
nonlinear coefficients are multiples of four. Indeed $k-1$ has
coefficients divisible by 32, and for each $y_i$ divisible by four
the coefficients of $\sqrt{1-y_i^2}-1$ are divisible by eight.
These statements follow by squaring and comparing coefficients.
Since $\beta$ is odd and $X,Y$ are even, the equation gives
$l=j$ for $\alpha=\pm1$ and $l=j+1$ for $\alpha=-2$. For example,
in the latter case the two linear terms have orders $j-2,l-3$,
and the other terms have order strictly greater than their minimum.
On the triple branch the rationalized formula above gives
$l=3j-3$ since the denominator has order one and the difference
quotient is odd.

On each simple branch the coordinates are integral series in $m/16$
at two. For $\alpha=-2$ use $f(8Y,16X)/16$ to get a unit coefficient
of $Y$. For $\alpha=\pm1$ the previous substitution already suffices.
On the triple branch the corresponding parameter is $w/8$.
These series agree with the grid whenever the scaled parameter has
positive order. For order zero we use only integrality of the grid.

## 2. The common divisor

There are no center primes in $G$ since $A$ is full. For an odd
prime away from the center, $D_A=2km$ and $w$ cannot both vanish
modulo the prime when $k=0$. Otherwise all three $V_j$ would be
real signs whereas $T$ would be purely imaginary. Thus every odd
prime in $G$ divides $ab$. At an odd $q\mid F_c$,
$v_q(D_A)=v_q(m)=v_q(F_c)$. The exponent in $G$ is the full
exponent on a simple branch and one third of it on the triple
branch.

At two we have $v_2(D_A)=l+1>j$, hence $v_2(G)=j$. The exponent
of two in $4|ab|/G$ is $l+1-j$. It is one for equal signs, two
for opposite signs on a simple branch, and $2j-2$ on the triple
branch. This last case requires opposite signs. Thus (1) holds
with odd part of $h$ given by the product of $q^{v_q(w)}$ at all
odd triple-branch primes. The factor of two in $h$ is one except
on the triple branch, where it is $2^{j-2}$. Since $v_2(ab)=l-1$,
both divisibilities in (1) follow.

## 3. Forcing two separate odd cubes at every height

Fix $c$ as in the theorem and one member $\ell$ of its pair.
Let $h_\ell$ be the product of $q^{v_q(w)}$ for the odd
triple-branch primes of $\ell$, and write $|\ell|=h_\ell^3 M_\ell$.
All primes of $M_\ell$ follow simple branches, including two if
present. Use a square root $\xi$ of $T$ selected by $\ell$.

| $\ell$ | $\xi$ | $\Re\xi$ |
|---|---|---|
| $x$ | $-U_s$ | $1-2x^2/N$ |
| $y$ | $U_s$ | $1-2y^2/N$ |
| $x+y$ | $\mathrm i U_s$ | $1-(x+y)^2/N$ |
| $x-y$ | $-\mathrm i U_s$ | $1-(x-y)^2/N$ |

Thus $\xi$ reduces to one at all odd primes of $\ell$.
Its coordinates are the series
$$
           z=\sqrt{(1+k)/2},\qquad m/(2z)
$$
with $z$ starting at one. These are integral at two after
substituting $m=16X$. If $\ell$ is even it is $y$, and $\Re\xi$
is one modulo four, selecting the indicated root whenever
$v_2(m)>4$.

Use the two edge sums $J$ in the [finite verification](corner-factors.md#4-bounding-each-factor-separately).
Their 53 columns are real parts $\Re(\xi^r V^e)$, where the
fourth bit of the record is $r=0,1$. The absolute coefficient
sum $H$ of either witness is less than $10^{49}$, and
$r+\sum |e_j|\le6$. The checker verifies
$|2v\cdot e+r|\le12$ on all center rows. Indeed the center
parameter is now $\xi$, with $T=\xi^2$. Changing the sign $c$
is the [row symmetry](README.md#1-the-local-parameter-and-axial-square-roots).
At row 0 the two coefficients of $\xi^{-12}$ in $2J$ have
coprime odd parts. Since row 0 occurs, some $J$ is nonzero,
and $N^{12}J$ is an integer.

On **each** simple branch the sums vanish through degree 31 in
$m$. Thus
$$
             M_\ell^{32}\le 4^{32} N^{12}|J|.                    \tag{2}
$$
At every odd prime of $M_\ell$, $v_q(m)=v_q(\ell)$ by coprimality
of $x,y,x+y,x-y$. At two when $\ell=y$ the scaled parameter
has order $l-4=v_2(y)-2$, accounting for the factor $4^{32}$.

We also need an estimate at the real place. Put $u_0=|\ell|/\sqrt N$.
We claim
$$
             |J|\le 22H(32u_0)^{32}.                            \tag{3}
$$
For $u_0\ge1/32$ this follows from $|J|\le H$. Otherwise
$k>0$, $\Re\xi>0$ and $|m|\le4u_0<1/8$ by the table.
Write $\tau=\arcsin m$,
$\theta_i=\arcsin y_i$ for $i=C,D$ using principal real values.
Both $|y_C|,|y_D|<5/8$. The product identity gives
$$
             V_B=uv\exp(-\mathrm i(\tau+u\theta_C+v\theta_D)).
$$
For $u=v$, the mean value theorem gives
$|\theta_C+\theta_D|\le(4/3)|2km|$ since the derivative of
arcsine is at most $4/3$ here. Thus $|\tau|<1/6$ and
$|\tau+u(\theta_C+\theta_D)|<1/2$.
For $(u,v)=(-1,1)$ we get $w=\sin(\tau-\theta_C+\theta_D)$.
The argument lies between $-\pi/2$ and $\pi/2$ since
$\cos(2\arcsin(5/8))=7/32>1/8$, and
$\theta_C-\theta_D$ has the sign of $w$ and magnitude at least
$|w|$. Thus $|w|\le|\tau|$. In either case the signs of the real
parts are $(uv,u,v)$ and $|w|<1/2$.

For completeness the three simple branches are analytic on
$|m|\le1/8$ with $|w|<1/2$. Use the equivalent equation
$$
    \lambda_B\arcsin w+\lambda_C\arcsin(km+w/2)
               +\lambda_D\arcsin(km-w/2)+\arcsin m=0 .
$$
On $|w|=1/2$ all arguments have magnitude at most $1/2$.
The power series give $|\arcsin x-x|\le2|x|^3/9$ there
(use the decreasing coefficients starting at $1/6$) and
$|k-1|\le 2|m|^2$. Hence after subtracting $\alpha w$ the
remainder has magnitude at most
$3/8+1/9+4/8^3<1/2$. Rouché's theorem gives one simple
root, so the branch is analytic and the real point just checked
lies on it. Each $V_j$ and its inverse have magnitude below $5/3$
on that disk since $\sqrt{1+1/4}+1/2<5/3$. The same bound holds
for $\xi$ and its inverse since $\xi^2=T=k+\mathrm i m$.
Extend real parts as the half sum of a monomial and its inverse.
The sum is bounded by $(5/3)^6 H<22H$, and division by $m^{32}$ and
the maximum principle give (3).

Substitution in (2) cancels the size of $\ell$, giving
$$
             h_\ell^{96}\ge \frac{N^4}{22H\,128^{32}} .
$$
This proves the first bound since $22H\,128^{32}<17^{96}$.
The lower bound $N>10^{30}$ from the [height calculation](../hadamard/cube-height.md)
makes both cube bases greater than one.

## 4. Balance at the four branches

For either sign $c$, let $P_\lambda$ be the product of the prime
powers of $F_c$ on the indicated branch, using exponent $v_q(m)$
on a simple branch and $v_q(w)$ on the triple branch. Write
$d_\lambda=1,3$ respectively. The product of $P_\lambda^{d_\lambda}$
is $F_c$ up to a factor between 1 and 16 by §1. Put
$$
   P_\lambda^*=
   \begin{cases}
     P_\lambda (N/F_c)^{1/d_\lambda} & \lambda=(uv,u,v),\\
     P_\lambda & \text{otherwise}.
   \end{cases}
$$
Then uniformly
$$
               \log P_\lambda^*=\tfrac16\log N+O(\sqrt{\log N}).
$$
In particular, in the cases of the theorem the triple branch has
$P_\lambda^*=h_c$.

To prove the upper bound use the [high-layer argument](corner-factors.md#5-balance-without-a-height-cutoff)
with the edge phases. Use both real and imaginary parts up to
layer $w_0$. At a single branch require vanishing below order
$d=12(w_0-9)$ in its parameter. The series now have rational
coefficients, so $d$ conditions suffice. The same proof gives
$J\ne0$ of height $2^{O(w_0^2)}$ for $w_0$ asymptotic to a small
positive constant times $\sqrt{\log N}$. The two-adic parameter
scalings in §1 cost at most $16^d$, giving
$$
               P_\lambda^d\le 16^d N^{2w_0}|J|.
$$

For the distinguished real branch $\lambda=(uv,u,v)$ we also
have $|J|\le2^{O(w_0^2)}(F_c/N)^{d/d_\lambda}$. Indeed as
$F_c/N\to0$ the real points approach $T=1,w=0$ by the same
norm identity as in §1. The signs of the two corners are fixed,
so they approach precisely this branch. The implicit function
theorem gives a fixed complex disk in its parameter. The
parameter is $O((F_c/N)^{1/d_\lambda})$ by §1, including the
triple branch since $m=w^3/8+O(w^4)$. On a smaller disk the
phases and their inverses are uniformly bounded. Apply the same
maximum principle as in (3), absorbing fixed exponential costs
into $2^{O(w_0^2)}$. Away from zero the estimate follows by
enlarging the constant.

These bounds give $\log P_\lambda^*\le(\log N)/6+O(\sqrt{\log N})$.
Since $\sum d_\lambda=6$ and the weighted product equals $N$
up to a bounded factor, they give the corresponding lower bounds
as well.
