# An unused midpoint sign for a diagonal carrying both primes

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use [equation (2) of the common-variable setup](../double-series/README.md#1-the-common-variable-and-height-recurrence)
and the midpoint $T=2\sqrt2\,r_i/(xw_i)$ from §3 there.
The two prime reductions of $T$ may have **independent signs**.
We prove that each geometric component has a boundary place missed by
these reductions. One midpoint suffices. The only exception in the
abstract family forces equal squares in the grid.

The proof sums residues of $T\,dv/v$ and $T\,du/u$ on the normalization.
The terms from the corner equation and the midpoint equation have
different coefficients. Even when a high power in a local expansion
contributes to a residue, the two sums cannot both vanish with the
prescribed signs.

## 1. Statement

Let $a,b,d>0$, $c\ge0$ be integers with
$$
 \gcd(a,b)=\gcd(c,d)=1,\qquad
 0<a/b\le1/2,\qquad 0\le c/d\le1/2 .
$$
For a nonzero real algebraic $\mu$ set
$$
 v=U^b,\quad u=V^d,\quad D=uv,\quad X=\mu U^a V^c,\quad
 m=\mu^2,\quad P=X^2,\quad Q=D^2/X^2 .
$$
Work in the torus with the equations
$$
 \begin{aligned}
 F&=(1+u^2)(1+v^2)-P-Q-6D=0,\\
 T^2&=G=1+D^2+P+Q-4D .
 \end{aligned}                                                   \tag{1}
$$
Take smooth projective models of the irreducible components over
$\mathbf C$. At $U=0$ the value of $T$ is $\pm1$, and at $U=\infty$
the value of $T/D$ is $\pm1$. The same holds for $V$ when $c>0$.

**Boundary theorem.** Fix any $\sigma,\tau\in\{1,-1\}$. On every
component of (1) at least one of the following prescriptions fails
at some place, omitting the second row for $c=0$.
$$
 \begin{array}{c|cc}
       & 0 & \infty \\ \hline
 U     & T=\sigma & T/D=\sigma\\
 V     & T=\tau   & T/D=\tau
 \end{array}                                                     \tag{2}
$$
Equivalently, on at least one pair of opposite edges the indicated
values include **both** signs. The sole exception is
$$
        2a=b,\qquad 2c=d,\qquad m+m^{-1}=6,                       \tag{3}
$$
and then (2) holds throughout precisely on the sheets
$T=\sigma(1+D)$ with $\tau=\sigma$.

For $c=0$ we prove more. The base curve $F=0$ is geometrically
irreducible and $G$ is nonsquare in its function field. Both signs
occur over each of the two points of $U=0$.

Every conclusion about a missed sign persists on **each** component
after adjoining the other midpoint
$$
                     T_j^2=-(1-D)^2+2(P+Q).
$$
Indeed adjoining $T_j$ gives a finite free extension, so every
component maps onto a component of (1), also on the projective
models. In (3) one has
$T_j^2=(u+v)^2$. In the grid, (3) implies
$$
 m=X^2/D=w_t^2,\qquad 6=w_t^2+w_t^{-2}=2+4z_t^2/x^2 .
$$
Thus $z_t^2=x^2$, excluded by distinctness.

The [common pole and height calculation](height.md) gives
$\log x\le24(12bd)^9(1+H(\mu))$ under the support and real bounds
of the grid, with $H$ the absolute logarithmic Weil height.

## 2. Boundary geometry and the two residue sums

First let $c>0$. On closing $F=0$ in
$\mathbf P^1\times\mathbf P^1$, all four corner coefficients in
bidegree $(2b,2d)$ are one. The curve misses the four corners.
On $U=0,\infty$ the edge equation is $1+V^{2d}=0$, with simple
roots, and on $V=0,\infty$ it is $1+U^{2b}=0$. The vanishing
coordinate or its inverse is a local parameter. The cover is
unramified there, using $T/D$ at infinity. In fact simultaneous
inversion
$$
       (U,V,m,T)\longmapsto (U^{-1},V^{-1},m^{-1},T/D)          \tag{4}
$$
preserves (1) and the prescriptions (2).

On a constant-coordinate component of the base, either $u^2=-1$
or $v^2=-1$ by evaluating at the other coordinate zero. Then
$P+Q=-6D$ and $G=1-10D+D^2$. This has simple zeros in the
nonconstant coordinate, since $D$ is a nonzero constant times a
positive power of it. Hence $G$ is nonsquare and both signs occur
at zero in that coordinate.

On a component with both coordinates nonconstant assume (2) at
every indicated place. Let $n_U$ be the number of places over $U=0$,
also the number over $U=\infty$, and likewise for $n_V$. These are
the degrees of the two functions. Write
$$
              \omega_v=T\,dv/v,\qquad \omega_u=T\,du/u .
$$
They have no poles away from the four edges, even above singularities
in the torus, since $u,v$ are units and $T^2$ is regular there.
Define the corrections $e_U,g_U,e_V,g_V$ at individual places by
the following residue table. At the zero edges the entries are
immediate.
$$
\begin{array}{c|rr}
  & \operatorname{res}\omega_v & \operatorname{res}\omega_u\\ \hline
 U=0      & b\sigma & 0 \\
 V=0      & 0 & d\tau \\
 U=\infty & -b\sigma(1+e_U) & b\sigma(3+g_U) \\
 V=\infty & d\tau(3+g_V) & -d\tau(1+e_V)
\end{array}                                                      \tag{5}
$$
Denote the averages on each infinity edge by $E_U,G_U,E_V,G_V$,
respectively. The global residue theorem gives
$$
 \begin{aligned}
     b n_U\sigma E_U &= d n_V\tau(3+G_V),\\
     d n_V\tau E_V &= b n_U\sigma(3+G_U).
 \end{aligned}                                                   \tag{6}
$$

### The local coefficients

We also use the correction $h_U$ defined by
$\operatorname{res}_{U=\infty}D\,dv/v=-b(3+h_U)$, with $h_V$
defined by exchange. Write $H_U,H_V$ for their averages.

At $U=\infty$ put $s=1/U$, $y=1/V$, $\zeta=y(0)$,
$\eta=\zeta^d$, so $\eta^2=-1$. Define $Z$ by
$$
       Y=y^d=\eta(1+Z)^{1/2},\qquad Z(0)=0 .
$$
Put $r=c/d$, $n=b/(2a)$. If $n>1$ is nonintegral, then
$e_U=g_U=h_U=0$. If $n$ is an integer greater than one, put
$$
 \begin{gathered}
    \lambda=\eta^{-1}(-m^{-1}\zeta^{2c})^n,\qquad \delta=rn,\\
    A_j=[t^j](1-t)^{-1/2}(1+t)^{\delta-3/2},\qquad
    A=A_{n-1},\quad B=A_{n-2}.
 \end{gathered}
$$
Then
$$
 e_U=-\frac{\lambda A}{n},\qquad
 g_U=-\frac{\lambda(A-B)}{2n},\qquad
 h_U=-\frac{\lambda}{2n}\binom{\delta-3/2}{n-1}.                \tag{7}
$$
If $n=1$, both monomials $P,Q$ contribute, and
$$
 e_U=m^{-1}\zeta^{2c-d}+m\zeta^{d-2c},\qquad
                       g_U=h_U=e_U/2 .                          \tag{8}
$$
The formulas on the other edge exchange $(U,a,b,v)$ and $(V,c,d,u)$.

To prove these identities, apply (4) and work modulo $s^{b+1}$.
With $W=T/(\sigma D)$, the two equations give
$$
 \begin{aligned}
 -Z&\equiv m^{-1}s^{2a}y^{2c}
       +m s^{2b-2a}y^{2d-2c}+6\eta s^b,\\
 W^2&\equiv 1-Z-10\eta s^b .
 \end{aligned}
$$
In particular for $f(t)=\sqrt{(1-t)/(1+t)}$ we have
$$
 T=\frac{\sigma s^{-b}}{\eta}
          \big(f(Z)-5\eta s^b+O(s^{b+1})\big),\qquad
 D=\frac{s^{-b}}{\eta}(1+Z)^{-1/2}.
$$
Here $dv/v=-b\,ds/s$ and $du/u=-dZ/(2(1+Z))$.
The term $-6\eta s^b$ in $Z$ gives the constants $1,3,3$ in
the definitions of $e_U,g_U,h_U$, using $f'(0)=-1$ and the
$-5\eta s^b$ in $T$. This also proves (8) by retaining the two
further terms of order $b$.

For $2a<b$ the other contribution to $Z$ through order $b$ is
the solution $Z_0$ of
$$
       Z_0=L(1+Z_0)^r,\qquad L=-m^{-1}\zeta^{2c}s^{2a}.
$$
Indeed $Z\equiv Z_0-6\eta s^b$ modulo $s^{b+1}$. Only integral
$n$ can contribute. For a series $J$ use
$$
      [L^n]J(Z_0)=\frac1n[t^{n-1}]J'(t)(1+t)^{rn},
$$
obtained by substituting $L=t/(1+t)^r$ in the formal residue
of $L^{-n}\,dJ(Z_0)$. For $e_U$ use $J=f$, with
$f'(t)=-(1-t)^{-1/2}(1+t)^{-3/2}$. For $g_U$ use a primitive
with $J'(t)=f(t)/(1+t)=-(1-t)f'(t)$, since
$[s^b]s\,dJ(Z_0)/ds=b[s^b]J(Z_0)$. For $h_U$ use
$J(t)=(1+t)^{-1/2}$. These give (7).

## 3. Both slopes strictly between zero and one half

First,
$$
                            b n_U=d n_V .                       \tag{9}
$$
Indeed the differential $X^{-2}\,du/u$ is regular away from
$U=0,V=0$. At $U=0$, writing $V(0)=\zeta$, one has
$$
      V=\zeta\big(1-m\zeta^{2c}U^{2a}/(2d)+O(U^{2a+1})\big),
$$
so the residue is $-a$. At $V=0$ the exchanged expansion gives
$U^{-2a}=U(0)^{-2a}+(am/b)V^{2c}+O(V^{2c+1})$, hence residue
$ad/b$. Summing proves (9).

Use (4) to take $m\ge1$, so $|\lambda|\le1$ on both infinity
edges. Exchange the coordinates if necessary so
$$
                       1< b/(2a)\le d/(2c).
$$
We claim
$$
 |E_U|,|G_U|\le 1/2,\qquad
                       |G_V|\le (|E_V|+1)/2.                   \tag{10}
$$
These are incompatible with (6) and (9), which require
$|E_V|\le7/2$ and $|G_V|\ge5/2$, whereas (10) gives
$|G_V|\le9/4$.

### Coefficient bounds for (10)

Use the local notation of (7) on either edge. There is nothing
to bound when $n$ is nonintegral. Write
$$
 c_j=[t^j](1-t)^{-1/2}=4^{-j}\binom{2j}{j},\qquad c_{-1}=0 .
$$
For $0\le\delta\le2$, rewrite the series defining $A_j$ as
$(1-t^2)^{-1/2}(1+t)^{\delta-1}$. Each coefficient of the
second factor has absolute value at most one. For $j\le n-1$,
$$
    |A_j|\le\sum_{i=0}^{\lfloor(n-1)/2\rfloor}c_i\le n/2
$$
since $c_0=1$, $c_i\le1/2$ for $i\ge1$, and $n\ge2$.
Thus both corrections are at most $1/2$ in absolute value.
This applies in particular at $U=\infty$, where
$\delta=bc/(2ad)\le1/2$.

If $\delta>2$ then $n\ge5$ since $r<1/2$. Split the binomial
series $(1+t)^h$, $h=\delta-3/2$, after index $\lfloor h\rfloor+1$.
The first part has nonnegative coefficients. All coefficients in
the tail have absolute value at most one, by the binomial recurrence.
Write $A_+,B_+$ for the contributions of the first part. Since
$c_{j-1}\le2c_j$ for $j\ge0$,
$$
                  0\le B_+\le2A_+,\qquad |A_+-B_+|\le A_+ .
$$
The tail contributes at most $\sum_{j=0}^{n-1}c_j\le(n+1)/2$ to
$|A|$, and at most $\sum_{j=0}^{n-1}|c_j-c_{j-1}|<2$ to $|A-B|$.
Consequently
$$
                 |A-B|\le |A|+(n+5)/2\le |A|+n .
$$
On averaging (7) the same factor, the average of $\lambda$,
multiplies both coefficients. Its absolute value is at most one,
proving the second bound of (10).

## 4. A half-slope

Take $2a=b$ by exchange. The differential
$$
                         (T-\sigma D)\,du/u
$$
is regular at both $U$ edges. At infinity $T/D-\sigma$ vanishes
to order at least $b$ by (1) and (4). Its residues at the two
$V$ edges therefore give
$$
                        \tau E_V=\sigma(3+H_V).                \tag{11}
$$

If $2c=d$ also, (8) gives $E_V=m+m^{-1}$ and $H_V=E_V/2$.
Equation (11) forces $\tau=\sigma$ and $m+m^{-1}=6$.
Now (1) gives $G=(1+D)^2$, as asserted in §1.

In fact when both slopes are $1/2$ the only other split case is
$m=1$, where $G=(1-D)^2$ and the signs change between zero and
infinity on each sheet. To see this, write $M=m+m^{-1}$ and
$R=v/u$. The base equation and the midpoint become
$$
   D+D^{-1}+R+R^{-1}=M+6,\qquad G=1+(M-4)D+D^2 .
$$
The function $D$ is nonconstant on each component, since fixing
$D$ leaves only finitely many $R,u,v,U,V$. For $M>2$, $M\ne6$,
the two roots of $G$ in $D$ are simple and nonzero. Above either
root, $R+R^{-1}=2M+2>2$, so $R\ne\pm1$. Thus $D$ is unramified
there by the displayed base equation and the invertible logarithmic
Jacobian of $(U,V)\mapsto(D,R)$. This gives simple zeros of $G$ on
every base component.

Suppose $2c<d$. In the exchanged notation of (7) we have
$n=d/(2c)>1$, $r=1/2$. A nonintegral $n$ would give
$E_V=H_V=0$. For integral $n$ the multiplier is
$$
             \lambda=(-m^{-1})^n\eta^{n-1},\qquad \eta^2=-1 .
$$
If $n$ is even, both corrections in (11) are purely imaginary,
impossible on taking real parts. If $n$ is odd, then $n\ge3$,
$\lambda$ is constant along the edge, and $H_V=0$ since
$\binom{(n-3)/2}{n-1}=0$. Thus (11) and its image under (4)
give
$$
                  m^{-n}|A|/n=3=m^n|A|/n ,
$$
so $m=1$ and $|A|=3n$. But
$$
    A=[t^{n-1}](1-t)^{-1/2}(1+t)^{(n-3)/2}
$$
is not an integer. The coefficients $c_j$ above satisfy
$c_j/c_{j-1}=(2j-1)/(2j)$ for $j\ge1$, so their 2-adic orders
strictly decrease. In $A$ the summand $c_{n-1}$ has coefficient
one and uniquely least order, which is negative. This proves the
contradiction.

## 5. Zero second slope

Here $c=0$ and $d=1$. Write
$$
        t=v^2=U^{2b},\qquad z=P=mU^{2a},\qquad
        w=t/z=m^{-1}U^{2b-2a}.
$$
Then $Q=wu^2$ and (1) takes the form
$$
 \begin{gathered}
    A u^2-6v u+B=0,\qquad G=E u^2-4v u+C,\\
    A=1+t-w,\qquad B=1+t-z,\qquad E=t+w,\qquad C=1+z .
 \end{gathered}
$$
The base quadratic is primitive over $\mathbf C[U]$ since its
linear coefficient is a monomial and $B(0)=1$. Its discriminant
divided by four, $9t-AB$, is $-1$ at $U=0$ and
$4+2(m+m^{-1})>0$ at $U=1$. It has a real zero of odd order
and is nonsquare even over $\mathbf C(U)$. This proves geometric
irreducibility.

Let $\operatorname{Nm}$ denote the norm from the quadratic function
field to $\mathbf C(U)$. Put
$$
 \begin{aligned}
 K&=AC-BE=1+z-2w+t(2z-w)-t^2,\\
 L&=3E-2A=t+5w-2,\qquad M=3C-2B=1+5z-2t .
 \end{aligned}
$$
Then $AG=K+2vLu$. The sum and product of the two roots, together
with $3K+BL=AM$, give
$$
              N=A^2\operatorname{Nm}(G)=K^2+4tML.              \tag{12}
$$
If $G$ were square, $N$ would be a square polynomial. Choose
$S^2=N$ with $S(0)=1$. Its degree is $4b$. Take
$\varepsilon\in\{1,-1\}$ to be the **negative** of its leading
coefficient, so that $\varepsilon S\sim-t^2$ at infinity.

At zero, division of $4tML$ by $S+K$ yields
$$
                      S=K-4t+O(U^{2b+1}) .
$$
At infinity $K\sim-t^2$ and $ML\sim-2t^2$. Division by
$\varepsilon S+K$ gives
$$
                \varepsilon S=K+4t+O(U^{2b-1}) .
$$
The coefficient of $U^{2b}$ in $K$ is zero, so comparison gives
$\varepsilon=-1$. The two expansions now determine every
coefficient, forcing
$$
                    S=1+z-2w-4t-t(2z-w)+t^2 .
$$
But substitution in (12) yields
$$
               N-S^2=8t(z^2+w^2+10zw-3z-3wt)\ne0 .
$$
Indeed $-3z$ has strictly least order in parentheses since
$0<2a\le b\le 2b-2a$. This proves that $G$ is nonsquare.
At $U=0$ the two base points have $u=\pm i$ and are smooth,
and $G=1$ there. Thus each has two lifts on the unique component
of (1). Inversion gives the analogous assertion at infinity.
