# Using all three ordinary slots at a balanced prime

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [one-balanced hypotheses](README.md). Write $P=p^k$ for
the unique balanced prime power in the primitive center root $e$.
The three full directions are of one parity and may each contain
any number of prime powers.

**Theorem.** At all heights,
$$
 \boxed{e>P^7/14\text{ for a corner},\qquad
        e>P^4/3\text{ for an edge}.}
$$
In the notation of [the earlier bounds](bounds.md#1-indexing-the-comparisons),
multiply the right sides by $Q_z$ when $m=1$. At a corner with all
three ordinary signs equal the bound improves to $e>P^9/16$, again
with the factor $Q_z$ when applicable. At an edge with $r_a r_b=1$
the earlier $e>P^{21/4}/4$ is stronger than the uniform edge bound.

By the [fixed-midpoint count](../four-prime-endpoints/count.md)
the numbers of grids with $e\le H$ are at most $H^{1/7+o(1)}$ for
a corner and $H^{1/4+o(1)}$ for an edge. Indeed sum the completion
bound over $P$. The proofs below use exact local arithmetic, with
no exceptional equations. The following additional results
also apply without a height bound.

* The [corner calculation](advance-corner.md) gives
  $e>\max(2^{-27}P^9,2^{-116}P^{10})$, and for $m=1$
  also $e>\max(2^{-42}P^{12},2^{-216}P^{17})$. Thus the counts
  improve to $H^{1/10+o(1)}$ and $H^{1/17+o(1)}$ respectively.
* The [edge calculation](advance-edge.md) gives $e>2^{-27}P^5$
  and for $m=1$ also $e>2^{-16}P^8$.
* [Each individual full direction](advance-individual.md)
  bounds the entire grid by $e<(8Q_i)^{35/3}$, with stronger
  bounds at a corner or when $m=1$.
* A [separate height and curve argument](advance-count.md)
  gives counts $H^{2/11+o(1)}$ for edges and $H^{2/27+o(1)}$
  for edges with $m=1$. It also gives an independent
  $H^{2/19+o(1)}$ for corners.
* For $m=1$ the [Vieta argument](advance-vieta.md)
  gives elementary bounds $e>P^{19/4}/7$ for edges and
  $e>P^8/100$ for corners.

There is also an [outer-gcd obstruction](advance-outer.md) for a corner.
With one prime per full direction it forces a nonsquare product
on a specified axis for [every $m=1$ case](advance-axis.md), and
on at least one axis for $m=3$ with opposite balanced edge signs.
For an [omitted edge with $m=1$ and $z=c$](advance-edge-axis.md),
a specified outer product is nonsquare under the same singleton
assumption except possibly at $P=73^2,89^2,113^2$ with $e<2^{133}$.

## 1. Putting the ordinary triple in one form

Use [physical signs](../global-gaussian/one-full.md#1-normalization),
with $D=(a,b,c,d)=(a,b,a+b,a-b)$ in center-one units and
$W_j-W_j^{-1}=2\mathrm i D_j$. As in the earlier bounds take the
omission $o=b$ or $d$, so all three ordinary multipliers are
positive. Write $r$ for the balanced row. Put
$$
 V_j=r_j W_j^{r_j}\quad(j\ne o).
$$
Choose the place $\pi$ above $p$ where the three $V_j$ have poles
of order $2k$. We still have $V_j-V_j^{-1}=2\mathrm iD_j$.
For the three ordinary slots there are Gaussian phases $X_j$ and
one common phase $C$ such that
$$
        V_j=C r_j X_j^4,\qquad
        X_j=\alpha_j/\bar\alpha_j,\quad N(\alpha_j)=B_j.
        \tag{1}
$$
Here each $B_j$ equals a separate full block product or 1. Put
$G=\prod_{j\ne o} B_j$. Then
$$
      e=PG\quad(m=3),\qquad e=PGQ_z\quad(m=1).
$$

Indeed multiply the three ordinary columns of the row matrix by
the corresponding signs $r_j$. Orient each full row so at least
two of these three new signs are negative. A row having one
positive sign, at $j$, contributes its Gaussian ratio to $X_j$.
All three ordinary slots have a common factor from its exponent
$-2$, and the positive slot has exponent four more. A row with
all three signs negative contributes only to $C$. The restrictions
of the four same-parity directions to these columns are all
different up to negation, since parity recovers the omitted sign.
The all-negative case occurs exactly for the full direction
agreeing with $r$ up to sign on the ordinary slots. This is the
missing direction for $m=3$ and the occupied direction $z$ for
$m=1$. In the latter case set the unused $X_j=1$, $B_j=1$.
Thus at most one $B_j$ is 1. All the $\alpha_j$ can be chosen with
odd real part and even imaginary part, giving $X_j\equiv1\bmod4$.

We use two elementary observations. Any pair ratio $X_i/X_j$
is nontorsion by the disjoint Gaussian supports. For
$X=\alpha/\bar\alpha$ with norm $N(\alpha)$ prime to $p$, if
$X^4\equiv1\bmod\pi^l$ then $X\equiv\epsilon\bmod\pi^l$ for some
$\epsilon\in\mu_4$, since the four roots are distinct modulo $\pi$.
If $X$ is nontorsion then
$$
                        p^{2l}<2N(\alpha).                         \tag{2}
$$
In fact $p^l$ divides one of the two integer coordinates of
$\alpha$ or their sum or difference. These four integers are
nonzero and their squares are less than $2N(\alpha)$.
For any norm-one phase $x$ with $x\equiv1\bmod\pi^l$, the same
congruence holds at $\bar\pi$ by conjugation and inversion.

## 2. A corner and a sixth-order cancellation

At a corner let $y_c=V_c/V_a$, $y_d=V_d/V_a$. Both are
$1\bmod\pi^{2k}$ because the omitted offset $b$ is integral
at $p$. More precisely
$$
 y_c+y_d-2=V_a^{-2}(y_c^{-1}+y_d^{-1}-2)
                      \equiv0\pmod{\pi^{8k}}.                       \tag{3}
$$
The equality follows from $c+d=2a$. The parenthesis equals the
negative of the left side modulo $\pi^{4k}$ by expansion at 1.
Since $V_a^{-2}$ has order $4k$, this proves the congruence.

Suppose first $r_a=r_c=r_d$. For $j=c,d$ take
$x_j=\epsilon_j X_j/X_a$ with $\epsilon_j\in\mu_4$ chosen so
$x_j\equiv1\bmod\pi^{2k}$. Then $x_j^4=y_j$, and (3) gives
$x_c+x_d-2\equiv0\bmod\pi^{4k}$ by the binomial theorem.
This holds also at $\bar\pi$ by the last observation of §1
and the same first-order expansion of the inverses. The sum
is nonzero since the phases are on the unit circle and neither
equals 1. Multiplication by $\bar\alpha_c\bar\alpha_d\alpha_a$
gives a Gaussian integer divisible by $P^4$ and of absolute value
less than $4\sqrt G$. Thus $G>P^8/16$.

If $r_c=r_d=-r_a$, apply (2) to $X_c/X_d$ with $l=2k$ and to
$X_cX_d/X_a^2$ with $l=4k$. The latter fourth power is
$y_c y_d\equiv1\bmod\pi^{4k}$ by (3). Consequently
$$
                 P^4<2B_cB_d,\qquad
                 P^8<2B_cB_d B_a^2,\qquad G>P^6/2.               \tag{4}
$$
These same two inequalities also apply when all three signs agree.

It remains to consider $r_d=r_a=-r_c$ after interchanging $c,d$
if needed. Choose
$$
        x=\epsilon X_d/X_a,\qquad z=\delta (X_c/X_a)^2,
        \qquad \epsilon\in\mu_4,\quad\delta\in\{\mathrm i,-\mathrm i\}
$$
so both are $1\bmod\pi^{2k}$. This is possible since $x^4=y_d$
and $z^2=y_c$. Use the following polynomial
$$
\begin{aligned}
 f(x,z)={}&26x^4z-9x^4-80x^3z+16x^3-6x^2z^2+106x^2z-6x^2\\
           &+16xz^2-80xz-9z^2+26z .
\end{aligned}
$$
Then $f(x,z)\equiv0\bmod\pi^{12k}$. To check, write $t=x-1$ and
$$
        Z=1-2t-5t^2-12t^3-37t^4-134t^5 .
$$
By multiplication $Z^2\equiv2-x^4\bmod t^6$. Equation (3)
therefore gives $z-Z\equiv0\bmod\pi^{8k}$ since $z+Z$ is a unit.
Direct substitution gives $t^6\mid f(1+t,Z)$ and
$t^2\mid f_z(1+t,Z)$. Taylor expansion in $z$ proves the assertion.

The quotient $F=f(x,z)/(2x^2z)$ is rational. In fact
$$
 F=53+\Re\big(26x^2-9x^2/z-80x+16x/z-6z\big).
$$
We have $|F|<190$ by the triangle inequality and nontorsion of $x$.
Also $F\ne0$. At two, $x\equiv\epsilon$, $z\equiv\delta\bmod4$,
and substitution of the eight unit pairs gives $f\equiv2\mathrm i\bmod4$
in the Gaussian integers. Finally $G^2F$ is an integer. In the
five terms inside the real part every exponent of every $X_j$
has magnitude at most two, and
$X_j=\alpha_j^2/B_j$. Thus
$$
                         P^{12}\le G^2|F|<190G^2 .
$$
This gives $G>P^6/14$. In the all-equal case the estimate
$G>P^8/16$ suffices for this conclusion since $P\ge5$.

## 3. An edge and a Gaussian integer quotient

Suppose now $o=d$. Put $y=V_b/V_a$ and $w=V_c/V_a$.
Here $y\equiv1\bmod\pi^{2k}$ since $d$ is integral. If
$r_a=r_b$, (2) gives $P^4<2B_aB_b$ directly.
Otherwise $y=-(X_b/X_a)^4$. Write
$\alpha_b\bar\alpha_a=u+\mathrm i v$. The congruence
$(X_b/X_a)^4\equiv-1\bmod\pi^{2k}$ gives
$(X_b/X_a)^2\equiv\pm\mathrm i\bmod\pi^{2k}$, hence
$$
    P^2\mid u^2-v^2\pm2uv,\qquad P^2<\sqrt2 B_aB_b .             \tag{5}
$$
The integer in the middle cannot vanish by irrationality of
$\sqrt2$, and equality in the absolute bound would require
$(u^2-v^2)^2=(2uv)^2$.

Since $c=a+b$, we have $w=1+y\bmod\pi^{4k}$ by dividing the
phase equation by $V_a$. Hence $w^2-4y$ vanishes modulo $\pi^{4k}$
because $(1-y)^2$ does. The negative sign in $y$ is useful here.
Put
$$
 U=X_c^2/(X_a X_b)=\Gamma/\bar\Gamma,\qquad
 \Gamma=\alpha_c^2\bar\alpha_a\bar\alpha_b.
$$
Now $U^4=-w^2/y\equiv-4\bmod\pi^{4k}$. Since $(1+\mathrm i)^4=-4$,
there exists $\gamma\in(1+\mathrm i)\mu_4$ with
$$
 B=\frac{\Gamma-\gamma\bar\Gamma}{\pi^{4k}}
           \in\mathbf Z[\mathrm i]\setminus\{0\}.                \tag{6}
$$
Here $\pi$ denotes a Gaussian prime generator. Nonvanishing follows
from $|\gamma|=\sqrt2$. By (5),
$$
      1\le |B|\le\frac{(1+\sqrt2) B_c\sqrt{B_aB_b}}{P^2}
                   <\frac{3G}{P^3}.
$$
This proves the edge assertion. When $m=1$ the
[unequal-pole estimate](bounds.md#2-a-stronger-estimate-at-the-remaining-block)
gives $Q_z\ge(P/33)^{1/4}$, so also $e>P^{17/4}/8$ in that case.

The local arguments leave all four block products unbounded.
