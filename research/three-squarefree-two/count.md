# A genus-three curve for the variable shared power

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Use the [three-power setting and sign table](README.md).
Thus $x=c$ or $d$ is a large coefficient corner in a primitive
proper grid of nine squares, $x=PQR$ with three powers of distinct
primes, and the product of the three corner gcds is $PQ$.
Orient the three lines to agree at $R$. Label the powers so
the two primitive lines at $Q$ have opposite orders there.
The sign table guarantees that this is possible. When a side
is shared, choose $P$ on a side.

**Theorem.** For each fixed $P$ the number of such grids, allowing
arbitrary $Q,R$, is
$$
                 \exp\!\left(O\left(\frac{\log P}
                                  {\log\log(3P)}\right)\right).
                                                                  \tag{1}
$$
In particular there are only finitely many. For $x\le Y$ the
number of grids in this setting is
$$
 \begin{cases}
  O_\epsilon(Y^{1/5+\epsilon}) & \text{if a side is shared},\\
  O_\epsilon(Y^{1/4+\epsilon}) & \text{if both powers are on the diagonal}.
 \end{cases}                                                      \tag{2}
$$
These are count bounds for any $\epsilon>0$. They provide no
effective upper bound on the heights in (1). For fixed $P$,
finiteness alone already follows from Faltings' theorem in §1.

## 1. Eliminating the unshared power

Use $K=\mathbf Q(\sqrt2)$ and its norm $N$. With the
[oriented elements](README.md#1-the-free-power-and-the-signs)
put
$$
              a=w_1/w_3,\qquad b=w_2/w_3,\qquad H=a^2+b^2-1 .
$$
The elements $a,b$ have norm one. The identity
$w_i^2+w_i^{-2}=2+4z_i^2/x^2$ gives
$$
                     H w_3^2=3+\sqrt2\,y,\qquad y\in\mathbf Q.
$$
In particular $H\ne0$. Taking the norm gives
$$
        2y^2=9-N(H)=6+a^2+a^{-2}+b^2+b^{-2}-(a/b)^2-(b/a)^2.
                                                                  \tag{3}
$$
There are two possible types of variable $Q$.

* If $Q$ lies on a side, label that side 1. Its order row at
  $Q$ is $(0,1,-1)$ up to the common exponent and a change of
  place. By the sign table $P$ lies on side 2 with row
  $(1,0,-1)$. Take $t=a$, $C=b/a^2=w_2w_3/w_1^2$.
  Substituting $b=Ct^2$ in (3) gives
  $$
        2y^2=W^2-(C-C^{-1})W+8,\qquad W=Ct^2-C^{-1}t^{-2}.
                                                                  \tag{4}
  $$
* If $Q$ lies on the diagonal its row is $(1,-1,0)$.
  Take $t=a$, $C=ab=w_1w_2/w_3^2$. Substituting $b=C/t$ gives
  $$
        2y^2=8+(C+C^{-1})W-W^2,\qquad W=t^2/C+C/t^2 .
                                                                  \tag{5}
  $$

In both cases $C$ is positive of norm one with no finite orders
outside $P$. If $P=p^e$, its two orders there are $\pm je$
for $j=1,2$ or $3$. In (4) we have $j=3$. In (5) a shared
side at $P$ gives $j=1$ or 3, and a shared diagonal at $P$
gives $j=2$ by its equal orders. Thus $C$ is never a unit.
Also $C,C^{-1}<(\sqrt2+\sqrt3)^4<100$, from the real bounds
on the $w_i$. For fixed $P$ there are only an absolutely
bounded number of possible $C$. Indeed for each choice of the
orders the choices differ by powers of $3+2\sqrt2$.

Each of (4) and (5) defines a smooth projective model of genus
three over $K$. In (4) the discriminant of the quadratic in $W$
is $(C-C^{-1})^2-32$. Vanishing would give $C=3\pm2\sqrt2$
by positivity, contrary to the nonzero orders. Its roots are
different from $\pm2\sqrt{-1}$, the finite branch values of
the degree-four map $t\mapsto W$. In (5) the discriminant is
$(C+C^{-1})^2+32>0$, and the roots avoid the finite branch
values $\pm2$ since $C>0$, $C\ne1$. The assertions on branch
values follow by differentiating $W$. Thus the double cover of
the $t$-line has eight simple branch points and no others, since
the poles at zero and infinity are of even order. This also
proves geometric irreducibility.

For each such point with $t\ne0,\infty$, the values $a,b,y$
recover $w_3^2=(3+\sqrt2 y)/H$ whenever it comes from a grid.
Positivity determines all three $w_i$. The ratios
$z_i/x=|w_i-w_i^{-1}|/2$ determine the rest of the grid up
to scale, which primitivity fixes. Choices of labels and
symmetries have bounded multiplicity. Thus [Faltings'
theorem](https://link.springer.com/article/10.1007/BF01388432)
already gives finiteness for fixed $P$.

## 2. A rank bound from the branch points

Let $\mathcal C$ be one of the models and $J$ its Jacobian.
Multiplying (4) or (5) by $P^6t^4$ gives
$$
                   2(P^3t^2 y)^2=f(t)
$$
with $f\in\mathcal O_K[t]$ of degree eight. Indeed $P^3C^{\pm1}$
are integral and the coefficients before scaling use at most
the second powers of $C^{\pm1}$. The coefficients are $O(P^6)$
at both infinite places. With $f_8$ the leading coefficient, put
$$
             \Delta=2f_8\operatorname{disc}(f),\qquad
             S=\{\mathfrak p:\mathfrak p\mid\Delta\}.
$$
Then $0<|N(\Delta)|\ll P^{180}$, since the discriminant has
degree fourteen in the coefficients. Outside $S$ the double
cover has good reduction, as is seen on the two charts $t$
and $1/t$ using the separability and the leading unit.
The Jacobian also has good reduction there. Since any rational
prime has at most two places above it,
$$
                  |S|\ll\frac{\log P}{\log\log(3P)}.              \tag{6}
$$
For example $m$ distinct rational prime divisors require an
integer of size at least $(m+1)!$.

The eight branch points split in a Galois extension of degree
a power of two. First split the quadratic in $W$, then solve
the two quadratics in $t^2$, then take square roots of all
four values. The resulting field contains all roots and each
adjoining step has degree one or two. These points generate
$J[2]$ by their pairwise differences. Indeed, naming them
$B_1,\ldots,B_8$, the seven classes $B_i-B_8$ for $i<8$ are
killed by two, by using quotients of linear factors in $t$.
There is no relation from a nonempty proper subset of the
seven. A function with such a divisor would be an eigenfunction
of the hyperelliptic involution, as its divisor is fixed.
It would then have either even orders at all eight points or
odd orders at all eight, contrary to that divisor. Since
$\dim_{\mathbf F_2}J[2]=6$, this proves the generation assertion.

Let $G_{K,S}$ be the Galois group of the maximal extension
unramified outside $S$ and the infinite places. The
[Kummer injection for weak Mordell–Weil](https://open.umich.edu/sites/default/files/downloads/2014-math679-asnowden-lecture04-handout.pdf#page=6)
gives
$$
              J(K)/2J(K)\hookrightarrow H^1(G_{K,S},J[2]).
$$
Indeed outside $S$, multiplication by two on the abelian scheme
is finite étale. Both the two-torsion and the halves of any
rational point are therefore unramified there.

By the splitting argument the action on $J[2]$ factors through
a finite 2-group. Over $\mathbf F_2$ it has a flag with six
trivial one-dimensional factors. To see this, the odd number of
nonzero vectors forces a fixed vector by orbit counting, and
one repeats in the quotient. The cohomology exact sequences give
$$
 \operatorname{rank}J(K)
 \le\dim_{\mathbf F_2}H^1(G_{K,S},J[2])
 \le6\dim_{\mathbf F_2}H^1(G_{K,S},\mathbf F_2)\le6(|S|+2).
$$
The last group parametrizes quadratic characters. Their square
classes have even orders off $S$, so are generated by one prime
element per place in $S$ and the units $-1,1+\sqrt2$, since
$\mathcal O_K$ is principal.

## 3. Counting grids

By [Dimitrov, Gao and Habegger, Theorem 1.1](https://arxiv.org/pdf/2001.10276#page=1)
there is an absolute constant $c=c(3,2)$ with
$$
                         \#\mathcal C(K)\le c^{1+\operatorname{rank}J(K)} .
$$
Together with (6) and the bounded number of choices in §1, this
proves (1). In particular the count is $O_\epsilon(P^\epsilon)$.

If a side is shared choose $P$ on that side. The
[side estimate](../progression-extension/four-whole.md#1-a-power-on-a-side)
gives $P^{10}<12x^2$. If both powers are on the diagonal,
take $P$ with equal orders. Then $P^2<5Q^2$ by the
[quotient argument](README.md#2-a-unique-opposite-pair-must-be-on-the-diagonal)
with denominator $Q^2$. Also $(PQ)^4<3x^2$ by the
[two-power diagonal estimate](../progression-extension/four-whole.md#3-up-to-three-powers-on-the-diagonal).
Thus $P\ll x^{1/5}$ in the first case and $P\ll x^{1/4}$ in
the second. Summing (1) gives (2).
