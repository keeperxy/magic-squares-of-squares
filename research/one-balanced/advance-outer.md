# A compulsory nonsquare outer gcd product at a balanced corner

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [one-balanced hypotheses](README.md) with $b$ omitted,
$P=p^k$ and $r=(1,0,\epsilon,\delta)$. The products $L_b,L_a$
are taken over the two outer progressions of step $b,a$ respectively,
each progression contributing the gcd of its three integer roots.
Use the [indices $m,z$ for the missing direction](bounds.md#1-indexing-the-comparisons).

**Theorem.** Suppose each full direction contains just one prime
power. Then, without any bound on their sizes,

* for $m=1$ and $z=a$, the product $L_b$ is nonsquare if
  $\epsilon=\delta$, and $L_a$ is nonsquare otherwise,
* for $m=3$ and $\epsilon\ne\delta$, at least one of $L_b,L_a$
  is nonsquare.

For $m=1$ and $z$ an edge, [the additional argument](advance-axis.md)
completes the cases. Here $L_a$ is nonsquare if
$\epsilon=\delta$, and $L_b$ is nonsquare otherwise.
The proof also works for several primes per full direction with the
sign condition in §1. In the first assertion the full block $Q_a$
is entirely unrestricted. In particular these cases require a prime
to occur to odd order in the corresponding outer product and to divide
$\Re(\alpha_P^{4m})$ by the [outer sieve](sieve.md#1-an-integer-with-restricted-prime-factors).
Here $N(\alpha_P)=P$ with only one Gaussian prime above $p$ in its
support. A nonsquare outer product alone does not exclude a grid.

## 1. Which center primes impose a sign?

Write $a,b,c,d$ in units of $e^2$, and write $R_j=\Re W_j$ in
the [physical convention](corner.md). Take as middle and step
$(a_0,b_0)$ either $(a,b)$ or $(b,a)$, so that the two edge
offsets are $c,d_0$ with $d_0=d$ or $-d$. In both cases
$R_{d_0}=R_d$. Orient full rows positively on the middle, changing
the sign on $d$ in the second case. The four sign pairs on
$c,d_0$ distinguish the four full directions of the given parity.

Suppose the outer product for this step is square. The
[two factorizations](corner.md#2-the-axis-with-three-ordinary-slots)
in §§2–3 there imply that
$$
      p_1^2=R_{a_0}+D,\qquad p_2^2=R_{a_0}-D,\qquad
      D=(R_c-R_d)/2
$$
have rational roots with $ep_1,ep_2$ odd integers. Indeed the
factors $F_1,F_2$ or $F'_1,F'_2$ each have multiplier two, and
the extra power of $P$ in the exchanged factorization is even.
The common sign must be positive as both right sides are $1\bmod4$.
Let $A+\mathrm i B$ be the rational circle square root of $W_{a_0}$
with $A>0$. As in the [axial lemma](../full-parity-split/axial.md),
put
$$
 V=(p_1+p_2)/2,\quad U=(p_1-p_2)/2,\quad
 T=A+V,\quad H=A^2-V^2=B^2+U^2 .
$$
Thus $0<T<2$, and $eT$ is integral.

Take $Y$ to be the product of the full blocks with opposite edge
signs in these coordinates. For the ordinary middle $a$ include
$P$ in $Y$ as well if $\epsilon\ne\delta$. Put $X=e/Y$.
At every $q^v\parallel Y$ exactly one of $ep_1,ep_2$ vanishes
modulo $q^{2v}$, by the indicated factorization. The other is
congruent to $\pm2eA$ modulo $q^{2v}$ since their squares sum
to $(2eA)^2-2e^2$ and $2eA$ is a unit there. In particular one
sign choice for that root gives $q^{2v}\mid eT$. When the required
sign on each root is common across the primes requiring it,
$$
                    T=hY/X,\qquad h\in\mathbf Z_{>0}.               \tag{1}
$$
This is the sign condition used below, only on the indicated
axes and only under their square assumptions. It is automatic for
at most one prime per opposite-sign pair.

## 2. A ratio bound when the remaining edges agree

Assume $p\equiv1\bmod8$. Use the ordinary middle if
$\epsilon=\delta$ and either middle if $\epsilon\ne\delta$.
Then (1) implies
$$
                              X\ge2Y .                            \tag{2}
$$

To see this, $X,Y\equiv1\bmod8$ by the
[corner congruences](corner.md#1-statement) since the two full
class products are $N_0N_3,N_1N_2$ in some order. We have
$16\mid a,b$ in the 2-adic integers. Indeed $16\mid b$ by
the same note and the parameter of $W_a$ has norm $e\equiv1\bmod8$,
so its imaginary coordinate is divisible by four. Thus
$R_j\equiv1\bmod128$ using $R_j^2=1-j^2$ and the physical sign.
In particular $A\equiv\pm1\bmod8$. If $h$ is odd then $V$ is
even. It is divisible by eight since $U^2+V^2=R_{a_0}$ and
$2UV=D=-a_0 b_0/((R_c+R_d)/2)$. Hence $h\equiv\pm1\bmod8$,
excluding $h=3$.

If $X<2Y$, we have $T>1/2$ and $h<4$. For $h=1,2$ apply
[the small integer and two descents](../full-parity-split/axial.md#2-a-small-integer).
Here is the check of their hypotheses at the exceptional prime.
All primes in $Y$ have ordinary middle, including $p$ if present,
so $v_q(A)=-v_q(e)$ there. At the primes in $X$ the two edge
signs agree, including at $p$ when it belongs to $X$. For the
exchanged middle this uses $\epsilon\ne\delta$ and the negation
of $d$. Both edge offsets are always ordinary. Thus
$$
      e^4(a_0^2+D^2)\equiv(e^2c)(e^2d_0)\ne0\pmod q
                 \qquad(q\mid X).
$$
Indeed $e^2R_c,e^2R_d$ reduce to the same square root of $-1$
times the two integral offsets. It follows that
$v_q(H)=-2v_q(e)$ by $4H(1-H)=a_0^2+D^2$, even with exceptional
middle. This supplies all the center-prime integrality checks for
$g=(4-T^2)/H$. The checks outside $e$ and at two use just the
identities of the axial lemma and the dyadic conditions above.
Thus $g$ is an integer strictly between 2 and 9, equal to 3 or 6
by reduction modulo eight. Both values are impossible by the
two rank-zero descents there. This proves (2).

## 3. The missing direction aligns at all three ordinary slots

Suppose $m=3$, $\epsilon\ne\delta$. Then $p\equiv1\bmod8$
by [the corner theorem](corner.md). With middle $a$ the missing
direction has opposite edge signs, and $P$ takes exactly its
place among the four sign pairs. Thus (1) applies to $L_b$ square
with $Y$ comprising $P$ and one full block. It gives (2).
For the exchanged middle the two full blocks in $X$ now have
opposite edge signs. If $L_a$ were also square, (1) would give
$0<T'=h'X/Y<2$, a contradiction.

## 4. The balanced row restricts the direction indexed by $a$

Suppose $m=1$, $z=a$. Use middle $a$ when
$\epsilon=\delta$ and $b$ otherwise. If $p\equiv5\bmod8$,
the signs are equal and $L_b$ is already nonsquare. In fact
$\chi_p(\lambda_b)=\chi_p(2)=-1$ by
[the ordinary axis](corner.md#2-the-axis-with-three-ordinary-slots)
and $-1$ is a square at $p$. Hence take $p\equiv1\bmod8$.

Write $Q=Q_a$, $G=Q_cQ_d$. The full direction indexed by $a$
differs from the missing direction at both edges. Hence these
directions have equal edge signs in the chosen coordinates, and
the other two directions have opposite edge signs, one of each
type. Consequently a square outer product would give (2) with
$X=PQ$, $Y=G$. We show this is impossible.

For clarity, specialize the [Vieta height argument](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration).
Let $g=\log P$ and let height be the log norm of the reduced
Gaussian denominator. For the four Hadamard vertices obtained by
multiplying the square roots of the four phases with the respective
row signs, the missing vertex has height $g$. The vertices indexed
by $a,c,d$ have heights
$$
                4\log Q+3g,\quad 4\log Q_c+g,\quad 4\log Q_d+g.
$$
Indeed the balanced row has absolute dot products $1,3,1,1$
respectively, and the full rows are orthogonal. For each of the
two pairs $(a,j)$ with $j=c,d$ the cited biquadratic proof uses
the missing vertex or its inverse for $\tau$. Its nonzero absolute
order at the chosen prime is $k$, and both starting vertices
have absolute order at least $k$. The proof requires only these
valuation conditions to propagate the lower height $g$ at every
replacement. The upper recurrence, from the product formula for
the two roots, uses $S=g+\log5$. Starting with the replacement
of the vertex indexed by $a$, three alternating replacements give
$$
         0\le4(4\log Q_j)-3(4\log Q+2g)+12S .
$$
This is the cited recurrence with $g$ subtracted from every
height. It does not need the starting heights to be ordered.

Sum over $j=c,d$ and use $Q\ge2G/P$ from (2). This gives
$$
       24\log Q+12g\le16\log G+24S,\qquad
                       G\le(5/2)^3 P^{9/2}.
$$
But $G>P^6/(2\sqrt2)$. For opposite balanced edge signs use
[the two comparisons with $a$](bounds.md#1-indexing-the-comparisons),
one of sign product $+1$ and the other $-1$. For equal signs use
[the product congruence (4)](advance.md#2-a-corner-and-a-sixth-order-cancellation)
with $B_a=1$, giving $G>P^8/2$. In either case
$P^{3/2}<125\sqrt2/4$, impossible for $P\ge17$.

## 5. Alignment indexed by an edge

There are two further consequences for $m=1$ with $z$ an edge.
Take $z=c$ after changing the sign of $b$ if needed. Put
$Q=Q_c$, $B=Q_d$, $S_0=Q_a$, and denote their logarithms by
$q,b_1,s$ respectively. Write $g=\log P$, $l=\log5$.

**If all three ordinary signs of the balanced row agree, $L_a$
is nonsquare**, subject only to the common sign condition on
$Q,B$. This holds in particular with four prime divisors. We give
a short finite calculation for the last three values of $P$.

**If $\epsilon\ne\delta$ and the ordinary axis has common signs
on $PQ,B$, then $L_b$ is nonsquare.** Here $P$ and $Q$ have the
same sign pair, so even with four prime divisors this second
statement needs the indicated compatibility.

Indeed the direction indexed by $a$ and the missing direction
have the same type of edge signs. The other type consists of $Q,B$
and contains the matching direction of the balanced row. Use the
exchanged middle for the first claim and the ordinary middle for
the second. The two full blocks $Q,B$ then have opposite edge signs
in these coordinates. If the asserted nonsquare is square, we have
$$
          s\ge q+b_1+u,\qquad
          u=\begin{cases}
                -\log2&\text{first claim},\\
                g+\log2&\text{second claim}.
             \end{cases}
$$
In the second case this is (2) with $Y=PQB$, $X=S_0$. In the
first case $P$ divides both $ep_i$ by the exchanged factorization
(4) of [the corner note](corner.md#3-the-axis-with-exceptional-middle).
It also divides $eA$ because the middle is exceptional. Thus
$P(QB)^2\mid eT$ and $T<2$ gives $S_0>QB/2$.

As in §4, start at the pairs of vertices indexed by $a,c$ and
$a,d$. Make two replacements in each, replacing $a$ first. Their
initial heights after subtracting $g$ are $4s,4q+2g,4b_1$
respectively. Hence
$$
    2s\le 3q+3g+3l/2,\qquad
    2s\le 3b_1+3(g+l)/2.
$$
Eliminating $s,q$ gives $b_1\le5g/2+3l/2-2u$.
In the second case this contradicts $B>P^2/\sqrt2$ by the
[comparison at $z,a$](bounds.md#1-indexing-the-comparisons)
and $P\ge17$.

In the first case that comparison gives
$$
                P^4/2<B,\qquad B^2\le2000P^5.
$$
Consequently $P^3<8000$ and $P=5,13,17$. To exclude these, take
the vertex products of the missing direction and the one indexed
by $d$. Their product and quotient are, up to inversion and order,
$$
            \rho(\alpha_B)^4,\qquad
            \rho(\alpha_B)^4\rho(\alpha_P)^{\pm2}
            \qquad(\rho(z)=z/\bar z).
$$
Indeed their balanced exponents both have magnitude one. They
agree on the omitted slot $b$ and $d$ up to orientation, hence
the [mixed determinant](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions)
requires $(1+x-y)^2+4(1+x)(1-y)$ square for some signs of the
two real parts $x,y$. The order can be fixed because interchanging
and negating both leaves this expression unchanged.

The [enumeration](advance_corner.py) takes $\alpha_B=u_0+\mathrm i v_0$
with positive coprime coordinates, $u_0$ odd, $v_0$ even, after
rotation and simultaneous conjugation. It tries both relative
orientations of $\alpha_P$ and all four signs. The common denominator
$P^2 B^4$ clears both real parts. Checking the numerator over its
square by integer square root excludes every case. With assertions
enabled, run `python3 -B advance_corner.py` from this directory.
The numbers of coordinate pairs excluded are
~~~
5 229 pairs excluded
13 1781 pairs excluded
17 1638 pairs excluded
~~~
