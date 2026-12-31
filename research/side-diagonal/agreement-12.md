# Excluding agreement of the two sides at a mixed corner

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [side and diagonal hypotheses](README.md#1-the-three-patterns)
with $x=p^kq^\ell$, the side gcds $A=p^g,1$, the diagonal
gcd $B=q^h$, $0<g<k$, $0<h<\ell$. Put $\tau=2k/g-1$ and
$\nu=2\ell/h-1$.

**Theorem.** Under the seven-root hypotheses and $\tau\ge39$,
lines 1 and 2 cannot agree. For a primitive magic grid of nine
distinct positive squares, with $x$ one of the two largest
coefficient roots, this excludes their agreement at every height
without a slope assumption.

Indeed the [individual side bound](../mixed-lines/mixed_side_tail.md)
gives $\tau>39$ in the nine-root setting. Its order for the lines
is side, diagonal, other side, so agreement here is its case
$\theta=-1$. The rest of the proof uses the seven roots only.

## 1. A small side gcd

Assume the two sides agree. Use the notation $X,u,v,W$
of [§1 of the unbalanced estimates](unbalanced.md#1-the-two-sides-agree),
so the orders of $X,u,v$ are $(g,\tau g,0)$ and
$(0,-h,\nu h)$, with the opposite orders at the conjugate
places. In particular $B^2<A$ and $1+X^2$ has order $2h$
at both places over $q$.

Use the three rows there, with
$$
       d=\left\lfloor\frac{\tau+2/3}{3}\right\rfloor,\qquad
       (j,a)=(d,0),(d,1),(d+1,0).
$$
Now $d\ge13$. One row $F$ is nonzero by the same determinant.
The factor $1+X^2$ in $H$ and its conjugate makes each row
integral at $q$, just as there. At both places over $p$ its order
is at least
$$
      g\min(\tau-3-2d,4d-1-\tau)\ge g(d-11/3) .                 \tag{1}
$$
Indeed $3d-2/3\le\tau<3d+7/3$.

Here we sharpen the real bound. We have $X+1/X<6$,
$u^{\pm1}<8$ at both embeddings. By the
[discriminant identity](../asymmetric-sides/unbounded.md#2-a-discriminant-with-a-second-order-error),
$$
   W^2=(1+X^{-2})u^{-2}+6-X^2-X^{-2}+(1+X^2)u^2 .
$$
Thus $|W|<69$, for instance by
$W^2<37(64+1)+6$. With $S=X^2>0$ the
[real polynomial estimates](../asymmetric-sides/numerical.md#1-the-discriminant-triple)
give $q_0(S)\le2P(S)$ and
$$
     |X^{-2j}P(S)|\le 60(j+1)88^j.
$$
In fact $X^{-2j}P(S)$ is a sum of the positive coefficients
$R_i$ times $(X+1/X)^{2i}$, and the bound in (9) of the
[polynomial lemma](../paired-pade/polynomials.md) applies at 6.
With $D\le4\cdot64^j$ we obtain
$$
 |F|<(69+2\cdot2\cdot6\cdot8)\,240(j+1)5632^j<2^{14j}.
$$
The final inequality holds at 13 and the ratio to $2^{14j}$
decreases thereafter. Taking the norm in (1) gives
$$
      \log_2 A<14(d+1)/(d-11/3)\le21 .                          \tag{2}
$$
For the finite checks we allow $A<2^{22}$, $B<2^{11}$.

## 2. A bound for the remaining exponents

Write $T=\log x$ with natural logarithms. We use the
[three-logarithm estimate](../asymmetric-sides/direct-height.md#3-the-logarithm-estimate)
with the coordinates of [the unbalanced estimates](unbalanced.md#3-a-logarithmic-form-at-one-prime).
At the chosen place over $p$,
$$
            \Lambda=(1+X^2)v^2-1,\qquad
            \operatorname{ord}_{\mathfrak p}\Lambda=2k .       \tag{3}
$$
Indeed the first-order term $6Xuv$ has this order, and all
other terms from the quadratic have order at least $2\tau g$.

We have $T<4k\log p$. To see this take
$w_1^2+w_2^2-w_3^{-2}$ with the orders of the unbalanced
estimates. At $q$ the orders of the sum and its conjugate
are $2(\ell-h),0$ by the trace. At $p$ the second term
gives the unique minimum $-2k$ and the conjugate has the
same order. Thus the
[signed norm estimate](README.md#2-two-ratios-and-a-signed-norm)
gives $q^{\ell-h}<8p^{2k}$. Since $\ell/h>4$ and $k\ge20$,
this implies $\ell\log q<3k\log p$.

Put $\eta=3+2\sqrt2$. For the split prime $q$ choose a
positive norm-one element $\pi$ supported only above $q$
with orders $1,-1$ in either order and $1<\pi<\eta$.
As in [the unit decomposition](../asymmetric-sides/direct-height.md#2-a-product-at-the-opposite-prime),
$$
             v=\pi^j\eta^s,\qquad |j|=2\ell-h,\quad |s|<|j|+2 .
$$
Indeed $1/8<v<8$ and the positive norm-one units are the
powers of $\eta$. The exponents in $(1+X^2)\pi^{2j}\eta^{2s}$
have absolute values below $4T$.
For absolute logarithmic heights,
$$
 \begin{aligned}
   \mathsf h(1+X^2)&\le2\mathsf h(X)+\log2<\log A+\log12<18,\\
   \mathsf h(\pi)&=(\log q+\log\pi)/2<5,\qquad
   \mathsf h(\eta)<0.89 .
 \end{aligned}
$$
Use the same finite-place bound as §3 of the three-logarithm
estimate, with its constant $C<6\cdot10^{16}$. By (2), (3)
and monotonicity of $p/\log p$ for $p\ge7$,
$$
 \begin{aligned}
  T&< 2C\frac{2^{22}}{\log(2^{22})}\,18\cdot5\cdot0.89
                                                 \log(4T)\\
   &<3\cdot10^{24}\log(4T).
 \end{aligned}
$$
Since $T/\log(4T)$ increases for $T\ge2$ and exceeds
$3\cdot10^{24}$ at $10^{27}$, we have
$$
                      |j|,|s|<10^{28}.                         \tag{4}
$$

## 3. The trace list

Write $X=(c+v_0\sqrt2)/A$. We may take $v_0>0$ by simultaneous
conjugation of the elements and places. By the
[short ratio calculation](README.md#2-two-ratios-and-a-signed-norm),
$$
      A<c<3A,\quad c^2-2v_0^2=A^2,\quad
      \gcd(c,A)=1,\quad \operatorname{ord}_q c=2h.
$$
It gives
$$
       A=|r^2-2s_0^2|,\quad c=r^2+2s_0^2,\quad v_0=2rs_0
$$
with positive coprime $r,s_0$ and $r$ odd. Here
$r^2\le(c+A)/2<2A$ and $s_0^2\le(c+A)/4<A$.
The [checker](agreement_12.py) uses these limits with
$A<2^{22}$, keeping $A=p^g$ for a split prime $p$. It lists
all distinct $q\equiv1\bmod8$ with positive even order $2h$
in $c$ and $q^{2h}<A$. The resulting list has 2,859 rows.
For each such $q$, the same enumeration with denominator $q$
supplies $\pi=(U+V\sqrt2)/q$. The checker verifies
$q<U<3q$, $U^2-2V^2=q^2$ and $\gcd(U,q)=1$, so $\pi$
has the required properties. Both orientations are covered
by the two signs of $j$ in (4).

## 4. A linear congruence and its exclusion

For each row choose the least $m_0\ge1$ with $P=p^{m_0}\ge2^{224}$.
The checker verifies $m_0+1\le40g\le2k$. For any local unit $z$
put
$$
       \lambda(z)=\frac{z^{(p-1)p^{m_0-1}}-1}{P}
                                 \pmod P .
$$
The numerator is divisible by $P$ by Fermat's theorem followed
by $m_0-1$ successive $p$-th powers. The function converts
multiplication to addition modulo $P$, by expanding a product
of two terms of the form $1+P a$. It vanishes on
$1+p^{m_0+1}\mathbf Z_p$, since taking the same powers sends
that group into $1+P^2\mathbf Z_p$. Thus (3) implies
$$
        a J+b S\equiv y\pmod P,\qquad
        a=\lambda(\pi^2),\quad b=\lambda(\eta^2),\quad
        y=\lambda(1+X^2),\quad (J,S)=(-j,-s).                  \tag{5}
$$
Each value uses only arithmetic modulo $P^2$. The chosen
place sends $\sqrt2$ to the lift of $-c/v_0\bmod p$,
since $X$ has positive order. The lift $z$ is obtained by
Newton iteration and checked by squaring. Use
$X=A/(c-v_0 z)$ to divide only by units.

Divide (5) by the gcd of $a,b,P$ if it divides $y$,
otherwise the row is excluded. Interchanging variables if
necessary, make the second coefficient a unit. Normalize to
$\alpha J+S\equiv\beta\bmod M$ for the reduced modulus $M$.
The Euclidean algorithm supplies integers $t,r$ with
$t\alpha\equiv r\bmod M$. The checker verifies this congruence
and the strict inequality
$$
       \min_{n\in\mathbf Z}|t\beta-nM|>10^{28}(|r|+|t|).
$$
This is impossible by (4), since the minimum is at most
$|rJ+tS|$. Every row is excluded.

## Reproduction

From the repository root, use standard Python 3.9 or later with
assertions enabled, and PARI/GP for the size comparisons.

~~~sh
python3 -B research/side-diagonal/agreement_12.py
gp -fq research/side-diagonal/agreement_12.gp
~~~

The Python output is

~~~text
traces 2859 side primes 2850
all congruences excluded
~~~
