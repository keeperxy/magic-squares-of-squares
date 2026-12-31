# Agreement of the two sides with a partial diagonal

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use the [side and diagonal notation](README.md#1-the-three-patterns).
Here the progression to the opposite corner has gcd $B$.
The two sides have gcds $A$ and 1.

**Theorem.** The two sides cannot agree when
$$
                             n\ge m\ge93 .
$$
Both exponents may be rational. This argument uses only the
three progressions through $x$ and the corner identity. The additional midpoint in
[the common expansion](common-branch.md) is not needed.

## 1. Two rational square roots

Suppose 1 and 2 agree. By [the sign proof, §4](README.md#4-agreement-of-1-and-2),
with $R=n-1$, $r=m-1$, put
$$
     X=\frac A{B^2},\qquad S=\frac{L}{H^2}
              = X^R B^{2(n-m)},\qquad 1<X<X^R\le S<3 .
$$
The identities $u=3B^2$ and $c=1$ proved there yield two
auxiliary roots (here $y_1$ is local to this calculation)
$$
                y_0^2=\frac{9-X^2}{8},\qquad
                y_1^2=\frac{9-S^2}{8}                            \tag{1}
$$
in $\mathbf Z[1/(pq)]$. Indeed the first norm is
$9B^4-2v^2=A^2$ with $v$ even and the second is $9H^4-8Y^2=L^2$.
Both $y_i$ are 2-adic units since $X,S\equiv\pm1\bmod8$.
At $p$ the orders of $X,S$ are $g,gR$.
At $q$ they are $-2h,-2hr$.

We have $B\ge41$. Otherwise $q\equiv1\bmod8$ gives $B=17$.
But $1<X<3^{1/92}<65/64$ implies $289<A<294$, impossible for
$A\equiv\pm1\bmod8$.

Set $s=X^2/9$. Choose the signs of the roots so that at $p$
the ratio $y_1/y_0$ reduces to one. At $q$ the ratio divided
by $S/X$ reduces to a sign $\tau$. Thus the expansions are
$$
 \begin{aligned}
 \frac{y_1}{y_0}
    &=(1-S^2/9)^{1/2}(1-s)^{-1/2}                  &&\text{at }p,\\
 \frac{Xy_1}{Sy_0}
    &=\tau(1-9/S^2)^{1/2}(1-1/s)^{-1/2}           &&\text{at }q .
 \end{aligned}                                                     \tag{2}
$$
Every series uses the branch with constant term one.
The arguments $s,1/s$ have positive order at the respective
places.

## 2. One estimate in every degree

Let $P_d,q_d$ be the [Padé polynomials](../paired-pade/polynomials.md)
of parameters $(d,1)$, and put
$$
 \begin{aligned}
 D_d&=2^{2d}\binom{4d+2}{2d+1},\\
 F_d&=9^{2d}D_d\left(P_d(-s)y_1
      -y_0\Big[q_d(-s)+\tau(S/X)s^{2d}q_d(-1/s)\Big]\right).
 \end{aligned}                                                     \tag{3}
$$
This is a rational integer away from $p,q$, since $9^{2d}$
clears the denominators from substituting $s$ and $D_d$
clears the polynomial coefficients.

Write $E_d(u)=\min(6d+2,u-1)$. At $p$ divide orders by $g$.
In (2) the first square-root factor differs from one to order
$2R$. The Padé error for the other factor starts at degree
$3d+1$ in $s$, giving order at least $6d+2$. Finally
$s^{2d}q_d(-1/s)$ is a polynomial, and $S/X$ has order $R-1$.
Thus $v_p(F_d)\ge g E_d(R)$.

At $q$ divide $F_d$ by $y_0(S/X)s^{2d}$ and orders by $2h$.
By reciprocity $P_d(-s)=s^{2d}P_d(-1/s)$, so the same calculation
in the second row of (2) gives order at least $E_d(r)$ for
the quotient. Both calculations apply to the cleared
polynomials, whose missing blocks are followed by integral
coefficients at $p,q$ because the binomial series has only
dyadic denominators. Since $v_q(y_0)=-2h$ we obtain
$$
                     v_q(F_d)\ge2h(E_d(r)-r-4d).
$$
If $F_d\ne0$, removing its $p,q$-parts now gives
$$
    |F_d|\ge A^{E_d(R)} B^{2(E_d(r)-r-4d)}
        \ge B^{2\min(8d+4-r,\,r-4d-2)},                          \tag{4}
$$
using $A>B^2$ and $R\ge r$.

On the real side $0<s<1$, $|y_i|<1$ and $S/X<3$.
By positivity of the coefficients and $q_d(1)\le2P_d(1)$,
$$
                      |F_d|<9\cdot9^{2d}D_d P_d(1).
$$
For clarity, the [binomial bound](../paired-pade/polynomials.md#5-a-uniform-bound)
at this argument gives
$$
 P_d(1)\le6(d+1)\sum_{i=0}^d
       \binom di\binom{2d+i}i\binom{d+1}i
        \le 6(d+1)\,4^{2d+1}.
$$
For the second inequality use the product of the binomial sums
at $2,1/4,2$, respectively. The weights of the three terms with
the same index multiply to one. Therefore
$$
                       |F_d|<864(d+1)\,82944^d.                  \tag{5}
$$

## 3. Two consecutive degrees suffice

The last coefficient of $q_d$ has 2-adic order $-2d$,
strictly below all its other coefficients. This follows from
the [coefficient formula](../paired-pade/polynomials.md#1-the-missing-block):
the order at $k$ is at least $d-k+v_2(d!)-v_2(k!)$ with
equality at $k=2d$. Also $P_d$ is 2-integral. Hence
$Q_d(s)=2^{2d}q_d(-s)$ reduces to $s^{2d}$ modulo 2.
If $F_d=0$, (3) and (1) give
$$
             Q_d(s)+\tau(S/X)s^{2d}Q_d(1/s)
                        \equiv0\bmod 2^{2d}.
$$
If $F_{d+1}=0$ as well, the determinant of the rows
$[Q_j(s),s^{2j}Q_j(1/s)]$ for $j=d,d+1$ vanishes modulo
$2^{2d}$. As a polynomial it is divisible by $s^2-1$, because
the columns agree at $s=\pm1$. Its quotient is a unit at
every odd $s$, reducing to $s^{2d}$ modulo 2. However
$$
                   v_2(s^2-1)=v_2(X^4-81)=4
$$
since $X\equiv\pm1\bmod8$. Thus the two vanishings are
impossible for $d\ge3$.

Finally put $d=\lfloor(r-2)/6\rfloor\ge15$. For
$6d+2\le r<6d+8$, both exponents in (4), for $d$ and $d+1$,
are at least $4d-8$. The nonzero member would require
$$
                     41^{4d-8}<864(d+2)\,82944^{d+1}.
$$
The reverse inequality holds already at $d=15$ and persists
because $41^4>2\cdot82944$. This contradiction proves the
theorem.
