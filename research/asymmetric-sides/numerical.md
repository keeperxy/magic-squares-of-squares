# An explicit bound on the larger gcd at large slope

**Proposed proof, AI-generated and unrefereed.**

Use the [seven-root hypotheses](README.md) and the notation
of [the limiting-ratio argument](unbounded.md). Thus $A\ge B$
and $\rho=2k/g-1$ is the slope at $A$. We show, for either
sign pattern of that note,
$$
                    \rho\ge10000\quad\Longrightarrow\quad A<2^{108}. \tag{1}
$$
This part of the argument uses only elementary height estimates
and the two explicit Padé constructions. All logarithms are base 2.

## 1. The discriminant triple

In §§1–2 of the cited argument take $d=\lfloor\rho/3\rfloor$.
The bound $C_1=2^{14}$ in (3) there suffices for $d\ge100$.
In detail, $T,R$ and their inverses have real absolute values
below 8, since $w_1,w_2$ and their inverses are less than
$\sqrt2+\sqrt3$, $w_3$ and its inverse are less than
$1+\sqrt2$, and the quotient $w_1/w_2$ and its inverse are
less than 6. The discriminant formula gives $|W|<128$.
For $a=0,1$ the coefficients of $q$ are positive and
$q(y)\le2P(y)$ for every $y>0$. This last inequality is
proved for all positive $y$ in the $a=0,1$ part of §3 of
[the polynomial lemma](../paired-pade/polynomials.md#3-two-real-estimates), since
$q(y)\le P(y)/\sqrt{1+y}+R_d y^{2d}$ there. For $S=\pm T^2$
we therefore have
$$
 |T^{-2d}P(S)|,\ \tfrac12|T^{-2d}q(S)|
    \le \sum R_i (T+T^{-1})^{2i}
    \le (81/36)^d\cdot60(d+1)88^d
$$
by (9) in that polynomial lemma. This also applies to the
conjugate expressions. With $D\le4\cdot64^d$, we obtain
$$
   |F|\le (128+2\cdot2\cdot9\cdot8)\,240(d+1)12672^d<2^{14d}
$$
for $d\ge100$. The final inequality holds at 100 and each
step multiplies the left bound by at most $12672\cdot102/101$.

Write $a_0=\log A$, $b_0=\log B$, and suppose for contradiction
$a_0\ge108$. The discriminant triple gives
$$
   (\rho/3-5)a_0\le J_{d+1}b_0+14(\rho/3+1).
$$
For one change $J_{d+1}=1$, impossible as $b_0\le a_0$.
For two changes $J_{d+1}=2d+3$, and hence
$$
            b_0/a_0\ge
            \frac{\rho/3-5-7(\rho/3+1)/54}{2\rho/3+3}>0.434.    \tag{2}
$$

## 2. A one-sided height recurrence

For two changes use $X,u,v$ as in the cited asymmetric-sides
argument, so
$(1+X^2)(u^2+v^2)=1+6Xuv+X^2u^2v^2$.
Extend $t_0=u,t_1=v$ in both directions by taking the other
root at each step, using projective coordinates and allowing
repeated roots. For absolute logarithmic heights $H_i=h(t_i)$
we have
$$
        H_{i-1}+H_{i+1}\le 2H_i+2h(X)+4 .                       \tag{3}
$$
Indeed when $t_i=[a:b]$ the quadratic has coefficient triple
$$
      ((1+X^2)b^2-X^2a^2,\ -6Xab,\ (1+X^2)a^2-b^2).
$$
This is never identically zero, as one sees first from the
middle coefficient. The projective height of this triple is
at most $2H_i+2h(X)+\log 6$ by the local maximum bounds.
At finite places the maximum coefficient norm of a product
of linear forms equals the product of their maximum norms.
At the real places it is at least half the product. To see the
latter normalize each factor to maximum coefficient one. If
the maxima are at opposite ends and the outer coefficients
of the product are both below $1/2$ in absolute value, then
the middle coefficient has absolute value above $3/4$.
This proves (3).

Iterating (3) for $m$ steps gives
$$
      0\le H_{-m}\le (m+1)H_0-mH_1
                 +m(m+1)(2h(X)+4)/2 ,
$$
and likewise after exchanging indices 0 and 1. By the orders
and the real bounds on these positive norm-one elements,
$$
 \begin{aligned}
   2h(X)&\le a_0+b_0+3,\\
   \rho a_0&\le2H_0\le\rho a_0+3,\qquad
   \sigma b_0\le2H_1\le\sigma b_0+3.
 \end{aligned}
$$
Taking $m=60$ gives
$$
   \sigma b_0\le(61/60)(\rho a_0+3)+61(2a_0+7)
                          <1.03\rho a_0
$$
and $\rho a_0\le(61/60)(\sigma b_0+3)+61(2a_0+7)$.
Together with (2) and $b_0\le a_0$ this yields
$$
                      0.97<\sigma/\rho<2.38.
$$

## 3. A smaller common denominator for the four rows

Use the notation and four rows of [the boundary argument](boundary.md).
Here $n\equiv2\bmod4$, $n\ge4998$ and $d=(7n+2)/4$,
independent of the degree in §1. We claim the stronger estimate
$$
          f_n(\rho)a_0+f_n(\sigma)b_0<40n .                       \tag{4}
$$
Keep the first multiplier $d!L$ from §3 there. The coefficient of
$U^k$ in the scaled $a$ is an integer multiple of $4^{d-k}$,
since $\binom{2d-2k}{d-k}$ divides $L$. Consequently $b$ already
has integer coefficients. In multiplying $a$ by $\sqrt{1+U}$ the
coefficient used at index $j$ has denominator dividing $4^j$ and
we only use $j\le d-k$ with this term of $a$.

For $r$ use the same coefficient formula with
$P(d-1/2-k)$ instead of $P(k)$ for $0\le k<M$. The four
binomial arguments in (6) there become
$$
   -3/2-k,\qquad n-1/2-k,\qquad k-M,\qquad d-1/2-k .
$$
The second binomial is cleared by the factor $4^{h_0}$ already
present, and the third is integral. The first and fourth need
at most $4^{g_0+3}$. Since $d-k\ge n+1$, an additional common
multiplier of
$$
               4^{g_0+3-(n+1)}=4^{h_0+1}
$$
therefore suffices for all four columns.

To bound their sizes, return to $P(k)$ for $0\le k\le d$.
The four binomials in (6) are now bounded by
$2^{3n},2^n,2^{n+h_0},d^3$. For the second one use
$-M\le k-M\le n$ and $M+h_0=n$. For the third, bound its
falling product by the rising product from $n+1$.
Including $4^{h_0}$ gives $|P(k)|\le 2^{23n/4}d^3$.
For the remaining factors use
$$
 L\le 2^{4d},\quad \binom dk\le 2^d,\qquad
 \frac{4^{d-k}}{\binom{2d-2k}{d-k}}\le 2d+1
$$
by the central term of the binomial sum. Forming $b,r$ by
convolution, taking the coefficient sum and applying the extra
multiplier now gives for each column
$$
  \|P_{\rm column}\|_1 \le
   2^{23n/4+5d+2(h_0+1)}(2d+1)d^3(d+1)^3
       \le 2^{15n+4}(4n+1)^7 < 2^{(15+1/32)n}.
$$
The last inequality follows at $4998$ by raising to power 32,
and the ratio of successive values of $(4n+1)^{224}$ is then
less than two and decreasing.

At either real embedding we can bound the absolute value of
$F$ by $2^{(15+1/32)n}\max(1,U)^d\cdot2049$, by the same
estimate on $X,Y,Z$ as in the boundary argument. Since the
two real values of $U$ are reciprocal and less than 36, the
absolute norm is below
$$
        2^{(30+1/16)n+24}\,36^d<2^{40n}
$$
using $36^5<2^{26}$ and $d<1.751n$. This proves (4).

## 4. Combining the estimates

Choose $n\equiv2\bmod4$ with $|n-\rho/2|\le2$. Thus
$n\ge4998$, $1.999<\rho/n<2.001$, and $\sigma/n>1.93$.
Consequently
$$
        f_n(\rho)>0.497n,\qquad
        f_n(\sigma)>\min(0,4.499n-\sigma).
$$
For the second term we retain the weight $b_0$. By (2) and §2,
$$
 (4.499n-\sigma)b_0>
       (4.499\cdot0.434-1.03\cdot2.001)n a_0>-0.109n a_0 .
$$
Then the left side of (4) exceeds $0.388n a_0\ge0.388\cdot108n>40n$,
a contradiction. This proves (1).

This restricts the two side gcds for large $\rho$. It gives no
absolute upper bound on the corner $x$ itself.

The [optional check](boundary.gp) also tests integrality with
the smaller multiplier and the bound before the last exponential
estimate in §3 on the eleven small examples in the boundary note.
