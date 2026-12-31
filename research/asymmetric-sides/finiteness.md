# Finiteness for two partial sides using seven roots

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Let $x,z_1,z_2,z_3,y_1,y_2,y_3$ be seven distinct positive
integers such that
$$
   x^2+z_i^2=2y_i^2\quad(i=1,2,3),\qquad
   z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
Suppose for distinct primes $p,q$ that
$$
 \begin{gathered}
   x=p^kq^\ell,\quad A=\gcd(x,z_1)=p^g,\quad
   B=\gcd(x,z_2)=q^h,\qquad 0<g<k,\quad 0<h<\ell .
 \end{gathered}
$$

**Theorem.** There are only finitely many such septuples.
The primes and all four exponents can vary.

This includes the two partial side gcds at either of the two
largest coefficient corners of a primitive magic square of
nine distinct positive squares. The two remaining midpoints
are not required. The proof gives no height cutoff and does
not exclude isolated solutions. The [effective version](runge.md)
uses the two gaps below and gives a [numerical bound](height.md).

## 1. Reduction to the large exponents

Suppose $x\to\infty$ along such a sequence. Use the orientations
and the norm-one elements $X,u,v$ from the
[finite-share theorem](README.md). Write
$$
   r=k/g,\qquad s=\ell/h,\qquad \rho=2r-1,\quad \sigma=2s-1.
$$
That theorem gives $r,s\to\infty$. By
[the discriminant and height argument, §§1–3](unbounded.md),
we can use the two-change orientation with
$$
     A\ge B,\qquad A\to\infty,\qquad
     \liminf\frac{\log B}{\log A}\ge\frac12,\qquad
     \sigma\log B\sim \rho\log A.                               \tag{1}
$$
In particular $\min(\rho,\sigma)\sim\rho$.
Only (1) is needed here. The more precise limit in §4 of
that argument is optional.

The main step below uses two disjoint gaps in a single
reciprocal expansion. The higher gap controls the constant
term of a square root, and the lower gap controls its first
correction. Both are used at both primes. An additional gap
leaves one coefficient of strictly smallest 2-adic valuation
among those through the higher truncation,
as in the [common-branch calculation](../side-diagonal/common-branch.md).

## 2. The common expansion and the two gaps

At the chosen places the orders of $(X,u,v)$ are
$(g,\rho g,0)$ and $(h,0,\sigma h)$. They satisfy
$$
 (1+X^2)(u^2+v^2)=1+6Xuv+X^2u^2v^2,\qquad Xuv=w_3^{-2}.
$$
Thus $v$ reduces to a sign at $p$ and $u$ to a sign at $q$.
Choose $\epsilon_1,\epsilon_2\in\{1,-1\}$ so that
$Y=\epsilon_1 u+\epsilon_2 v$ reduces to one at both places.
Put
$$
    \epsilon=\epsilon_1\epsilon_2,\quad Z=\epsilon uv,\quad
    \beta=1+3\epsilon X+X^2,\quad G=(1+X^2)^{-1/2}.
$$
Then $\bar Y=Y/Z$, $\bar Z=1/Z$, and
$$
    (1+X^2)Y^2=1+2\beta Z+X^2 Z^2,\qquad
    Y=G(1+\beta Z)+O(Z^2).                                      \tag{2}
$$
The last expression holds in the convergent series at both
places, with the remainder in $Z^2\mathbf Z[1/2][[X,Z]]$.
In the rest of the proof use orders divided by $g$ at $p$ and
by $h$ at $q$. Thus $X$ has order one and $Z$ has order
$\omega=\rho$ or $\sigma$.

Set
$$
   d=\lfloor47\rho/100\rfloor,\qquad
   a=\lfloor 3\rho/20\rfloor,\qquad b=\lceil7\rho/20\rceil .
$$
Make two choices $\eta=0,1$. For each put
$$
    k_0=d+a+\eta,\qquad m=d-(b-a+1)-(b-a-\eta).
$$
Use as the set $\mathcal B$ of zero coefficients the following
three integer intervals:
$$
    [d-b,d-a],\qquad [k_0-m,k_0-1],\qquad [k_0+1,d+b].         \tag{3}
$$
Here and below only sufficiently large $\rho$ are required.
The intervals are positive and disjoint since
$m=(7/100)\rho+O(1)$, and all indices are below $2\rho$.
Their total size is $d$ and $2d<\rho$.
The [Newton lemma](../side-diagonal/newton.md) thus gives
a reciprocal polynomial $P$ of degree $2d$ with
$$
     P(z)(1+z)^{-1/2}=\sum_{i\ge0} b_i z^i,\qquad
     b_i=0\quad(i\in\mathcal B).
$$
Define the Laurent polynomials
$$
 \begin{aligned}
   P_*&=X^{-2d}P(X^2),\\
   T_0&=X^{-2d}\sum_{i=0}^{k_0} b_i X^{2i},\qquad
   T_1=X^{-2d}\sum_{i=0}^{d-b-1} b_i X^{2i}.
 \end{aligned}
$$
Thus $\bar P_*=P_*$. After multiplying by the common
denominator $D_0=2^{2k_0}\mathcal D_d$ of the Newton lemma,
these have integral coefficients. The last and first gaps
in (3) respectively imply
$$
 \begin{aligned}
   \operatorname{ord}\big(D_0(P_*G-T_0)\big)&\ge 2b+2,\\
   \operatorname{ord}\big(D_0(P_*G-T_1)\big)&\ge -2a+2 .
 \end{aligned}                                                   \tag{4}
$$
Indeed the first possible omitted indices are $d+b+1$
and $d-a+1$. The remaining coefficients of $D_0P_*G$ are
integral at both primes since $G$ has only dyadic denominators.

## 3. The auxiliary elements

Take
$$
        Q=T_0+\overline{\beta T_1},\qquad
        F=D_0(P_*Y-Q-Z\bar Q).                                  \tag{5}
$$
Then $\bar F=F/Z$. The five terms in
$$
  F/D_0=(P_*G-T_0)+Z\beta(P_*G-T_1)
          +P_*O(Z^2)-\overline{\beta T_1}-Z\bar T_0
$$
after multiplication by $D_0$ have orders at least
$$
      2b+2,\quad \omega-2a+2,\quad 2\omega-2d,\quad
      2b,\quad \omega-2a-2\eta .
$$
For the fourth bound the largest exponent of $T_1$ is
at most $-2b-2$, and for the fifth the largest exponent
of $T_0$ is $2a+2\eta$. By (1) all five bounds are at least
$(7/10-o(1))\rho$ at either place.

The elements $F$ are integral away from $p,q$. Their real
absolute values at both embeddings are at most $\exp(O(\rho))$.
Indeed $D_0$ and the coefficient sum of $P$ have this bound
by the Newton lemma, and $|b_i|\le\|P\|_1$ by the binomial
series. All Laurent exponents are $O(\rho)$ and $X,u,v$
and their inverses have absolutely bounded real sizes.

If either $F$ is nonzero, its rational norm $F^2/Z$ therefore
satisfies
$$
 \begin{aligned}
   O(\rho)
     &\ge\log|\operatorname{Nm}F|\\
     &\ge(7/5-o(1))\rho(\log A+\log B)
                                -\rho\log A-\sigma\log B\\
     &\ge(1/10-o(1))\rho\log A .
 \end{aligned}
$$
The last step uses (1). This is impossible since $A\to\infty$.

## 4. An isolated 2-adic coefficient

Normalize $v_2(2)=1$. For $k\notin\mathcal B$, the
[Newton formula](../side-diagonal/newton.md) gives
$$
 v_2(b_k)=d-k-v_2(k!)+
                 \sum_{i\in\mathcal B}v_2(i-k).
$$
Each interval of length $l$ contributes at least $v_2(l!)$
to the sum. For $k=k_0$ both adjacent intervals give equality.
The remaining interval contributes at most
$v_2(l!)+O(\log\rho)$, since for each power of two up to
$2\rho$ there can be at most one excess multiple.
As the sum of the three factorial valuations is at most
$v_2(d!)$, we obtain
$$
 \begin{aligned}
       v_2(1/b_{k_0})&\ge k_0-d-O(\log\rho),\\
       v_2(b_k/b_{k_0})&\ge k_0-k-O(\log\rho)\qquad(k<k_0).
 \end{aligned}
$$
In the second line every nonzero $b_k$ considered has
$k_0-k\ge m+1$ by (3). Both lower bounds thus exceed eight
for all sufficiently large $\rho$.

The coefficients of $P$ are integral at two. Also $X,u,v$
are units there, so $Y,\beta$ are integral and $Z$ is a unit.
If $F=0$, divide its defining expression by $D_0 b_{k_0}$
and reduce modulo $2^8$. Only the two terms from the last
coefficient of $T_0$ survive, giving
$$
             X^{2a+2\eta}+Z X^{-2a-2\eta}\equiv0\bmod 2^8.
$$
If both choices vanished we would obtain $X^4\equiv1$,
then $Z\equiv-1$ and $w_3^8=(XZ)^{-4}\equiv1\bmod 2^8$.

But $w_3=c+e\sqrt2$ with $c,e$ odd rationals of odd
denominator and $c^2-2e^2=-1$. Hence
$w_3^2=1+2c^2+2ce\sqrt2$, giving
$v_2(w_3^2-1)=1$, $v_2(w_3^2+1)=3/2$ and
$v_2(w_3^4+1)=1$. Thus $v_2(w_3^8-1)=7/2$, a contradiction.
One of the two elements must be nonzero, completing the proof.
