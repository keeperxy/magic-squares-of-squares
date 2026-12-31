# Two primes shared on one side, large exponent ratios

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [single gcd with two prime factors](../partial-double-support/)
at either of the two largest coefficient corners of a primitive grid.
Write
$$
 \begin{gathered}
 x=p^kq^\ell,\qquad G=\gcd(x,z_t)=AB,\qquad
 A=p^g\ge B=q^h,\quad 0<g\le k,\quad 0<h\le\ell,\\
 \rho=2k/g,\qquad \sigma=2\ell/h,\qquad
 \theta=\log B/\log A .
 \end{gathered}
$$
For clarity, the seven-root hypotheses are distinct positive
integers $x,z_1,z_2,z_3,y_1,y_2,y_3$ satisfying
$$
     x^2+z_a^2=2y_a^2\quad(1\le a\le3),\qquad
     z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
The two other incident progressions are primitive, so
$\gcd(x,z_i)=\gcd(x,z_j)=1$ for $\{i,j,t\}=\{1,2,3\}$.
The equations force oddness, splitting of both primes in
$\mathbf Q(\sqrt2)$ and $z_a<\sqrt2 x$. We call $t=3$ the
diagonal. The logarithms are natural except where indicated.

**Theorem.** If $t$ is a side and $\rho\ge10^7$, then
$$
                 \log A<10^4,\qquad \log\log x<10^{10}.
$$
There is no lower bound on $\sigma$ beyond $\sigma\ge2$.
In fact only the seven roots of the three progressions are needed.
The [combined height proof](height.md) sharpens the bound to
$\log\log x<600$ for a side, including the range $\rho<10^7$.

We also give a partial result when $t$ is the diagonal.
The same bounds hold for $\rho\ge10^7$ if $\theta\ge0.49$ and
the midpoint in §3 has the same reduction sign at both primes.
Only this diagonal assertion uses one additional square.
The [opposite-sign argument](../double-diagonal/) gives the
same bounds for $\theta\ge0.62$. The [small-share argument](../side-diagonal/small-share.md)
applies to either sign when $\theta\le1/55$ and both powers
are strictly partial. For $X$ on a fixed monomial section, the
[boundary argument](../diagonal-boundary/) proves that some
place on each geometric component is missed by the reductions.

The two primes now occur in the **same** gcd. We use its ratio
$X$ in both local expansions. The leading square root is
$\sqrt{1\pm X^2}$, with a possible zero very close to the
evaluation point at 2. Two different truncation lengths avoid
any need for an upper bound on that proximity.

## 1. The common variable and height recurrence

Take $w_a=(Z_a+\sqrt2 y_a)/x$ in $K=\mathbf Q(\sqrt2)$, where
$Z_a=\pm z_a$, $x^2+z_a^2=2y_a^2$ and $a=i,j,t$. The norms are
$-1$. The two primitive lines have different sign patterns
up to inverting an entire line. In fact, if the patterns agree,
orient the primitive elements with the same orders at both primes.
Their ratio $\alpha$ is a totally positive unit different from
one, and $\alpha=C_0+D_0\sqrt2$ with integer coordinates of
absolute value below 16. But the
[primitive trace calculation](../progression-extension/README.md#3-a-trace-bounds-the-exceptional-gcd)
gives $G^2\mid C_0$ or $G^2\mid D_0$. It uses only the
agreement of **these two** elements. At either prime of $G$ the
product $w_i w_j$ has opposite nonzero orders, so the real and
irrational coordinates of $x^2w_iw_j$ are units there. The
trace of $x^2(w_i^2\pm w_j^2)$ is divisible by $G^2$ by the
corner equation, using the difference for a shared side and
the sum for a shared diagonal. Factoring as
$x^2 w_iw_j(\alpha\pm1/\alpha)$
proves the divisibility. Both coordinates are nonzero and
$G\ge7$, a contradiction.

Thus we can name the primitive lines and choose the places and
signs so $w_i,w_j,w_t$ have orders
$$
             (-k,k,-k+g),\qquad(-\ell,-\ell,-\ell+h).
$$
Indeed, choose the places first using the zeros or poles of
$w_t$, with either place available at a full power. The two
primitive patterns modulo reversal exhaust the two possibilities.
Set
$$
 X=w_t/w_i,\qquad u=1/(w_iw_j),\qquad v=w_j/w_i,\qquad
 D=uv=w_i^{-2},\qquad z=X^2 .
$$
The orders of $X,u,v$ are $(g,0,2k)$ and $(h,2\ell,0)$.
All three have norm one, are units elsewhere and are positive
with both embeddings below 16. Their conjugates are their inverses.

At a shared side let $\epsilon=1$ if $i$ is the other side
and $-1$ if it is the diagonal. The corner equation is then
$z_t^2+\epsilon(z_i^2-z_j^2)=x^2$. Using
$w_a^2+w_a^{-2}=2+4z_a^2/x^2$ and multiplying by $D$ gives
$$
            u^2+v^2=(1+\epsilon z)(1+\epsilon D^2/z)
                                      -6\epsilon D .            \tag{1}
$$
For a shared diagonal the analogous equation is
$$
            u^2+v^2=-(1-z)(1-D^2/z)+6D .                       \tag{2}
$$

We show that
$$
   \rho\ge10^7,\quad \log A\ge10^4
       \quad\Longrightarrow\quad
              |\sigma\theta/\rho-1|<0.01 .                    \tag{3}
$$
For fixed $X$ the two equations are symmetric biquadratics.
Start with $t_0=v,t_1=u$ and extend in both directions by
taking the other root at every step in the projective line.
For $t_i=[a:b]$ the three quadratic coefficients are obtained
from $(a^2,ab,b^2)$ by the matrices
$$
 \begin{pmatrix}
  1+1/s&0&-1\\0&-6\epsilon&0\\-1&0&1+s
 \end{pmatrix},\quad s=\epsilon z,\qquad
 \begin{pmatrix}
  1-1/z&0&1\\0&-6&0\\1&0&1-z
 \end{pmatrix}
$$
respectively. Both are invertible since $z>0$ and
$z+z^{-1}\ge2$. After multiplication by $z$ the entries
and those of the adjugate have degrees at most four and
eight in $X$, with coefficient sums at most six and 72.
Exactly as in the [two-side height recurrence](../asymmetric-sides/runge.md#two-explicit-thresholds),
the absolute logarithmic heights $H_i=h(t_i)$ satisfy
$$
      |H_{i-1}+H_{i+1}-2H_i|\le E=8h(X)+\log432 .
$$
Indeed the matrices bound the projective height in both
directions, and passage from a binary quadratic to its two
linear factors costs at most $\log 2$.

Now $h(X)\le\log A+\log16$, and $H_0,H_1$ are between
$\rho\log A/2,\sigma\log B/2$ respectively and those values
plus $\log16$. Nonnegativity of $H_{\pm N}$ gives
$|H_0-H_1|\le H_0/N+(N+1)E/2$. Taking $N=1000$ proves (3).

## 2. The larger prime power cannot dominate on a side

Assume the hypotheses on the left of (3) and use (1). Define
$$
       U=w_t^2+\epsilon(w_i^2-w_j^2)-3,\qquad s=\epsilon z .
$$
We have $\bar U=-U$. At the chosen place above $q$ the inverses
of all three $w$ are integral. Consequently $U$ is integral
at both places above $q$, even when $h=\ell$. Multiplication
of the formulas for $3+U,3-U$ gives
$$
 U^2=(1+s)v^{-2}+6-s-s^{-1}+(1+s^{-1})v^2 .                    \tag{4}
$$
At the chosen place above $p$ divide orders by $g$. For a sign
$\delta$, the difference $vU-\delta\sqrt{1+s}$ has order at
least $2\rho-2$, by subtracting the squares. The root here
and below is the series with constant coefficient one.

Use the [three reciprocal rows](../asymmetric-sides/unbounded.md#1-three-reciprocal-approximants)
with parameters $(d,0),(d,1),(d+1,0)$, $d=\lfloor\rho/3\rfloor$.
In a row $(j,a)$ write $P,q_0$ for its two polynomials and $M$
for the denominator. Put
$$
  P_*=s^{-j}P(s),\qquad H=s^{-j}(1+s)q_0(s),\qquad
  F=M\{P_*U-\delta(H/v-\bar H v)\}.
$$
Then $\bar F=-F$, and $F$ is integral off $p,q$. The three
values cannot all vanish. Multiplication by $s^j/M$ gives
the three-row matrix in that lemma applied to
$(U,-\delta(1+s)/v,\delta(1+1/s)v)^\intercal$.
Its determinant is nonzero since $s$ has nonzero order.

At $p$ the error in $vU$, the Padé remainder and the reflected
term give lower bounds
$$
             \rho-2-2j,\qquad 4j+2a-\rho,\qquad
             \rho-2j-2a
$$
on the scaled orders. At $q$ the order divided by $h$ is at
least $-2j-2a$, since $v$ is a unit. Thus the respective lower
bounds are $\rho/3-4$ and $-2\rho/3-2$ for all three rows.
At either real place $|U|<64$, $M\le2^{6j+2}$,
$\|P\|_1\le60(j+1)88^j$ and $\|q_0\|_1\le(2j+1)\|P\|_1$
by the [coefficient estimates](../paired-pade/polynomials.md).
In particular $|F|<2^{64j}$, using $|X^{\pm1}|,|v^{\pm1}|<16$
and absolute exponents of $X$ at most $2j+2$.
Taking the norm of a nonzero row gives
$$
 \rho/3-4\le (2\rho/3+2)\theta+
                  (\rho/3+1)\,64\log 2/\log A .
$$
In particular $\theta\ge0.49$.

## 3. A second expansion at both primes

Continue assuming $\rho\ge10^7$, $\log A\ge10^4$.
Take $\theta\ge0.49$, which is automatic for the side.
Use the orders divided by $g,h$ respectively, writing
$\omega=\rho,\sigma$ for the order of $D$ at either prime.
By (3) both are at least $0.99\rho$ since $\theta\le1$.

For a side, at the chosen place above $p$ we have $u^2\equiv1$
by (1), and similarly $v^2\equiv1$ at $q$. Take signs so
$Y=\pm(u+\tau v)$, $\tau=\pm1$, reduces to one at both places.
Use $s=\epsilon z$, $\beta=\tau-3\epsilon$.
For a diagonal use the additional midpoint $2r_i^2=z_i^2+z_t^2$.
Our sign hypothesis is that the reduction of
$2\sqrt2 r_i/(xw_i)$ at the two chosen places is the same
sign. Its square reduces to one by the formulas below.
In this case choose $Y=\pm 2\sqrt2 r_i/(xw_i)$ reducing to one
and set $s=z$, $\tau=1$, $\beta=-2$.

In both cases $C=1+s$ gives
$$
  \bar Y=\tau Y/D,\qquad
  Y^2=C(1+D^2/s)+2\beta D,\qquad
  Y=C^{-1/2}(C+\beta D)+O_{\ge2\omega-2} .                     \tag{5}
$$
The second identity for the diagonal follows by expanding
$(w_i-w_i^{-1})^2+(w_t-w_t^{-1})^2$ and multiplying by $D$.
For the last estimate square the approximation and use the
unit sum of the two roots. Here $O_{\ge c}$ denotes order at
least $c$ on the indicated scale.

Use two choices for $a$, with the other parameters as follows:
$$
 \begin{gathered}
 d=\lfloor0.47\rho\rfloor,\quad b=\lceil0.35\rho\rceil,\qquad
 a=\lfloor0.14\rho\rfloor\ \text{or}\ \lfloor0.15\rho\rfloor,\\
       k_0=d+a,\qquad m=d-2(b-a)-1 .
 \end{gathered}
$$
The three intervals
$$
 [d-b,d-a],\quad [k_0-m,k_0-1],\quad [k_0+1,d+b]
$$
are disjoint subsets of $[1,2\rho)$ of total size $d$,
with $m>0.049\rho$. Let the
[Newton polynomial](../side-diagonal/newton.md) for this union
have coefficients $b_k$ after division by $\sqrt{1+s}$.
Write
$$
  P_*=s^{-d}P(s),\quad T_0=s^{-d}\sum_{k=0}^{k_0}b_k s^k,
  \qquad T_1=s^{-d}\sum_{k=0}^{d-b-1}b_k s^k .
$$
Using $M=2^{2k_0}\mathcal D_d$ of the Newton lemma, form
$$
   Q=C T_0+\tau\beta\bar T_1,\qquad
   F=M(P_*Y-Q-\tau D\bar Q).
$$
Then $\bar P_*=P_*$ and $\bar F=\tau F/D$. All coefficients
after clearing denominators are integral. Put $J=P_* C^{-1/2}$.
The terms of $F/M$ are
$$
 C(J-T_0),\quad \beta D(J-T_1),\quad P_* O_{\ge 2\omega-2},
       \quad -\tau\beta\bar T_1,\quad -\tau D\bar C\bar T_0 .
$$
After multiplication by $M$ the gaps give lower bounds on
their orders of
$$
      2b+2,\quad\omega-2a+2,\quad 2\omega-2-2d,\quad
      2b+2,\quad \omega-2-2a .
$$
All five exceed $0.688\rho$. Consequently, for either nonzero $F$,
$$
 \begin{aligned}
 \log|\operatorname{Nm} F|
   &\ge\big(1.376\rho(1+\theta)-\rho-\sigma\theta\big)\log A\\
   &>0.04\rho\log A .
 \end{aligned}
$$
Yet $M\le2^{10\rho}$ and $\|P\|_1\le2^{5\rho}$ by the lemma.
The two truncations have coefficient sums at most $2^{6\rho}$
because $|b_k|\le\|P\|_1$. The absolute exponents of $X$ in
$P_*,T_0,T_1$ are at most $2d$, and
$|Y|<32$, $|C|<257$, $|D|<16$ at both embeddings.
Thus $|F|<2^{24\rho}$ at both, giving a contradiction
to $\log A\ge10^4$ if at least one $F$ is nonzero.

## 4. Nonvanishing even when $1+s$ is small at 2

Normalize $\nu(2)=1$ at the dyadic place, and let
$L=\lceil\log_2(2\rho)\rceil$. For either polynomial the
Newton valuation formula gives, away from the prescribed zeros,
$$
 \nu(b_k)=d-k-\nu(k!)+\sum_{\alpha\ \mathrm{in\ the\ intervals}}\nu(\alpha-k).
$$
For $0\le k\le k_0$ this differs from $2(d-k)$ by at most
$7L$. Indeed each interval of length $l$ contributes between
$\nu(l!)$ and $\nu(l!)+L$, by counting multiples of successive
powers of two. Also $l-L\le\nu(l!)\le l$ for these lengths,
and likewise for $k$. It follows that $b_{k_0}$ is nonzero
and has strictly smallest valuation through $k_0$, by a margin
greater than 10 since all preceding nonzero terms are at least
$m+1$ indices away. The valuations of the **two** last coefficients
are distinct, since they differ from $-2a$ by at most $7L$.
Every coefficient used in $T_1$ has valuation greater than 10.

All the $w$ are dyadic units. Each satisfies
$$
          w^2=1+2Z^2/x^2+2\sqrt2\,Zy/x^2
$$
with $Z,y,x$ odd. In particular $\nu(D-1)=1$,
$\nu(D+1)=3/2$ and $\nu(z-1)\ge5/2$, the last by taking
the difference of two such squares. Thus $\nu(C)\ge1$,
$C\ne0$, and $P_*$ is a dyadic unit by the Newton expression
with $R_0=1$. For either choice of $a$ we have
$$
 \nu(s^a+\tau D s^{-a-1})=\nu(1+\tau D s^{-2a-1})
   =\begin{cases}
      \nu(1+\tau\epsilon D)&\text{for a side},\\
      \nu(1+D)&\text{for the diagonal}.
     \end{cases}
$$
This value $e$ is either 1 or $3/2$, independent of $a$.
Here $s^{-2a-1}$ differs from its sign by an element of
valuation at least $5/2$.

In fact $\bar C=C/s$, so the relevant sum is
$$
  C T_0+\tau D\bar C\bar T_0
       =C\sum_{k=0}^{k_0}b_k\big(s^{k-d}+\tau D s^{d-k-1}\big).
$$
Every parenthesis has the same valuation $e$ by the odd-exponent
calculation above. Extracting the unique term of smallest
valuation therefore gives
$$
    \nu(C T_0+\tau D\bar C\bar T_0)
                    =\nu(C)+\nu(b_{k_0})+e .
$$
On the other hand $\nu(Y)$ is 1 or $3/2$. For a side,
$u+\tau v=(w_j^{-1}+\tau w_j)/w_i$ and we use oddness of
$y_j,Z_j$. For the diagonal the midpoint $r_i$ is odd.
The terms involving $T_1$ have valuation greater than 10.
Hence $F=0$ forces $\nu(C)+\nu(b_{k_0})+e=\nu(Y)$.
The two distinct values of $\nu(b_{k_0})$ rule out simultaneous
vanishing, proving $\log A<10^4$.

## 5. Bounding the full corner

View (1) or (2) as a quadratic $a(t)U^2+2b(t)U+c(t)=0$
in either of $u,v$, the other being $t$. Completing the square
gives $(a(t)U+b(t))^2=f(t)$ with
$$
 \begin{array}{ll}
 (1+1/s)t^4+(6-s-1/s)t^2+1+s,&\text{side},\\
 -(1-1/z)t^4+(6+z+1/z)t^2-1+z,&\text{diagonal}.
 \end{array}
$$
The leading and constant coefficients are nonzero by the orders
of $X$. For the side the discriminant in $t^2$ is
$(r-2)(r-14)$ with $r=s+1/s$. Neither root is possible,
since $s\ne1$ and $7\pm4\sqrt3\notin K$.
For the diagonal it is $(r+2)(r+14)$ with $r=z+1/z>0$.
Thus both quartics are squarefree.

Apply [Bérczes, Evertse and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4)
over $K$ with both real places and the four places above $p,q$.
The finite norm product is $p^2q^2\le\exp(40000)$.
The coefficient height with one adjoined is at most
$4h(X)+\log8<41000$ by clearing $z$ projectively, and all
quantities are integral off the given places.
The [degree-four numerical estimate](../asymmetric-sides/height.md#1-the-division-into-ranges)
therefore gives $h(u),h(v)<\exp(2\cdot10^9)$.
The finite contributions to those heights sum to $\log x$,
so $\log\log x<10^{10}$ as asserted.
