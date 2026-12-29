# A balanced ray among three nonfull rays forces six marks

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

Use the [signed surface](nonfull.md#1-statement)
$$
 w_j=Z_j^2,\qquad w_j-w_j^{-1}=2\mathrm i D_j,\qquad
 (D_a,D_b,D_c,D_d)=(a,b,a+b,a-b).
$$
Let $X$ be a geometrically irreducible curve defined over
$\mathbf Q(\mathrm i)$ and preserved by $Z\mapsto1/\bar Z$.
Assume the offsets are nonzero and distinct up to sign as functions,
and $Z^h=\kappa\in\mu_4$ for a primitive integral normal
$h=(A,B,C,D)$ with at most one zero coefficient. Every omitted
slot must have nonzero coefficient.

**Theorem.** Suppose the geometric rays are exactly three independent
directions, one balanced and two strictly intermediate. Then there
are at least six marks. In particular the primitive grids on this
fixed curve with at most five center primes form an effectively
finite set.

This extends the balanced cases of [the three-ray proof](three.md)
and [the zero-coefficient proof](zeros.md#3-three-active-coefficients-without-an-equality).
When all actual rows use these three directions and at least one is
balanced, the [endpoint](../endpoints/) and [one-wide-row](../one-wide-row/)
results in rank three give the required two strict directions.
If either field invariance fails, take the effective finite
intersection with the corresponding conjugate instead.

## 1. Signs and degrees

Use pole orders on the smooth projective normalization, divided by
their maximum absolute value and taken up to reversal. Write $o$ for
the omitted slot of a ray $r$, so $|r_o|<1$ and the other three
entries are signs. Write $K_r$ for the sum of $k$ over the points
with pole vector $kr$, $k>0$, abbreviating $K_{r_i}$ to $K_i$.
The opposite end has the same sum by the real structure.
The ordinary leading multipliers are
$$
\begin{array}{c|rrrr}
 o&a&b&c&d\\ \hline
 a&0&1&1&-1\\
 b&1&0&1&1\\
 c&1&-1&0&2\\
 d&1&1&2&0 .
\end{array}
$$
A mark records the values of $\eta_{jl}=Z_j^{r_j}/Z_l^{r_l}$
for all ordinary pairs of equal absolute multiplier on that ray.
Their squares are $r_jr_l m_j/m_l=\pm1$ for multipliers $m_j,m_l$.
Use the same exponents at both ends, so the real structure preserves
the values. Call a pair fixed on a ray if its value is unique there.
By [the contact estimate](three.md#2-marks-and-degrees-in-the-balanced-case),
$$
 \sum_q K_q |r_j q_j-r_l q_l|=\deg\eta_{jl}
 \ \ge\ 2(1-|r_o|)K_r,                                      \tag{1}
$$
with twice this lower bound for a fixed pair. Indeed at both ends
the difference from the local value vanishes to order at least
$2k(1-|r_o|)$, with at most two values to count. The ratio cannot
be constant since its square would be $\pm1$, identifying offsets
up to sign.

Suppose there are at most five marks. Some ray has a single mark.
We use the following consequences of [branch rotation](nonfull.md#2-rotations-at-an-individual-branch).
In primitive orders of width $k$ write $n=k(1-|r_o|)$.

* Odd $n$, including a balanced omission, gives a sign flip of $Z_o$
  up to simultaneous sign. It splits every pair involving $o$
  on other rays.
* Even $n$ gives a symmetry $Z_j\mapsto\mathrm i^{u_j} Z_j$,
  $u_j=\pm1$. On its own ordinary slots $u$ agrees projectively
  with the ray signs. At any ray it reverses exactly those ratios
  for which $u_j r_j\ne u_l r_l$. In particular $u$ agrees
  projectively with the ordinary triple of any corner omission
  having one mark.

We may switch columns by $Z_j\mapsto\mathrm i/Z_j$, and exchange
corners or edges with the corresponding offset sign change.
The weights in linear identities may thus be signed and rescaled.
The character itself always uses the integral weights.

There are zero or two edge omissions. If any edge is omitted,
name one such edge $c$ and orient edge rays at $r_b=1$.
For each fixed $r_a$ one has
$$
        \sum_{r:\,o\in\{c,d\}} K_r
        \begin{cases}
            r_d & o=c,\\
            -(C/D)r_c & o=d
        \end{cases}
        =0 .                                                 \tag{2}
$$
Indeed let $d_Q,z_Q$ be the vectors of pole orders and of dyadic
valuations of leading coefficients at a boundary point.
[Weil reciprocity](three.md#3-edge-omissions-come-in-pairs) gives
$\sum_Q d_Q\wedge z_Q=0$. Normalize the parameter so one ordinary
leading coefficient has valuation zero. At a corner omission
all valuations vanish by the multiplier table and $h\cdot z_Q=0$.
At an edge omission normalize at $b$. Both corner valuations
vanish, and the valuation in slot $d$ is half the displayed
summand without $K_r$, negated at the opposite end. This uses
$D\ne0$ only when $d$ is omitted. Pairing $d$ with both corners
separates the two possible $r_a$, proving (2).
There can be no singleton for a given $r_a$, and
the line $Cx+Dy=-Ar_a-B$ has at most two nonfull endpoints
with active omission. The two edge rays therefore have the same
corner signs.

## 2. A corner axis allowing strict omissions

Take a corner $p$ which is never balanced and occurs in some fixed
pair. On the other three slots $I$, let $m_j$ be the multipliers
for omission $p$. Define
$$
 M_{jl}=\sum_r K_r r_jr_l+
             \sum_{o=p}(1-|r_p|)K_r r_jr_l,\qquad j,l\in I,\ j\ne l .
$$
Then
$$
                  M_{jl}=-\sum_s \rho_s s_js_l,\qquad \rho_s\ge0,       \tag{3}
$$
where $s$ runs over projective sign triples on $I$. A positive
coefficient requires at least one of the following.

1. $\sum_{j\in I} h_j s_j=0$.
2. An inversion $Z_j\mapsto\lambda_j/Z_j$, $\lambda_j=\pm1$,
   preserves $X$ and $\lambda_j\lambda_l=m_jm_l s_js_l$ on $I$.

Any such inversion must satisfy
$$
             \lambda_j\lambda_l=r_jr_l m_j(r)/m_l(r)           \tag{4}
$$
for every pair fixed on any ray $r$, by its action on $\eta_{jl}$.
Here $m_j(r)$ uses the omission of $r$.

For the proof put $w'_j=m_j w_j$. The difference of zero degrees of
$F_-=w'_j/w'_l-1$ and $F_+=w'_jw'_l+1$ is
$-4\sum_r K_r r_jr_l$ by their poles. Their product is
$2\mathrm i w'_j(m_jD_j-m_lD_l)$, with the offset difference a
nonzero multiple of $D_p$. Boundary zeros occur only when $p$
is omitted. There the ordinary adjusted offsets have equal leading
terms. For equal signs $F_-$ vanishes, and for opposite signs
$F_+$ vanishes. The order is exactly $2k(1-|r_p|)$ by the product,
since $D_p$ has pole order $2k|r_p|>0$. Thus the difference from
both ends is $4(1-|r_p|)K_r r_jr_l$, giving the second sum in $M$.

The affine part is the [axis calculation](nonfull.md#3-symmetries-forced-by-a-smooth-point-on-an-axis).
At $D_p=0$ away from common adjusted offset $\pm1$, write
$w'_j=s_j t^{2s_j}$ with $t$ the other corner root. The difference
of zero orders is $s_js_l\operatorname{ord}D_p$. Unless the signed
sum vanishes, the character fiber is smooth there and $t$ is torsion.
If its order is divisible by eight, Galois conjugation over
$\mathbf Q(\mathrm i)$ negates $t$, flipping the three slots in $I$.
This would preserve $X$ by uniqueness of the component at the image,
contrary to the fixed pair involving $p$. Otherwise $t=\xi t_0$
with $\xi\in\mu_4$ and $t_0$ of odd order. Galois inversion of $t_0$
gives the inversion in condition 2 by the same uniqueness, with
$\lambda_j=m_j s_j\xi^2$ on $I$ and $\lambda_p=Z_p^2$.
At common offset $\pm1$ the [local order calculation](nonfull.md#4-degrees-seen-from-a-corner-axis)
gives zero differences or a positive multiple of $s_js_l$ with
vanishing signed sum. This proves (3).

We need one further observation at $p=b$. If
$$
                        A^2>2(C^2+D^2),                       \tag{5}
$$
**no** point of $X$ has $b=0$, $a=\epsilon=\pm1$.
At such a point put $w_j=\mathrm i\epsilon\exp(\mathrm i x_j)$
for $j=a,c,d$. The real structure is ordinary conjugation in
these variables. The $b$ coordinate is determined locally since
$b=(c-d)/2$ vanishes to order at least two and its phase map
is unramified. The character has linear term proportional to
$A x_a+C x_c+D x_d$. Eliminate $x_a$. The equation $c+d=2a$
has quadratic part up to scale
$$
          x_c^2+x_d^2-2(Cx_c+Dx_d)^2/A^2 .
$$
It is positive definite, so the fiber has two smooth local
branches with distinct conjugate tangent lines. The real structure
fixes the point and exchanges the branches, so $X$ contains both.
Galois conjugation negating the eighth roots $Z_a,Z_c,Z_d$ and
fixing $Z_b\in\mu_4$ places the flipped point on $X$ too. The
triple flip thus preserves the character fiber and takes $X$ to
a component through the original point. It must be $X$ since
both branches are already on $X$, contradicting the fixed pair.

## 3. Only one corner omitted

Let every omission be $a$. The three ordinary sign triples are
distinct since $A\ne0$. Switch the missing projective triple
to $(1,1,1)$ and write the rays $r_b,r_c,r_d$ with just the
indicated ordinary sign negative. Denote the exceptional entries
by $x_b,x_c,x_d$, and take $A>0$. Apply (3) at $b=0$, normalizing
$s_a=1$. By (4) the single mark on some ray prescribes one common
value $\chi$ of $s_cs_d$ for all inversion terms.

If $x_b=0$, then $B=C+D$, $A x_c=-2D$, $A x_d=-2C$.
Thus $A>2\max(|C|,|D|)$, giving (5) and excluding every vanishing
signed sum. All points over $b=0$ therefore have $s_cs_d=\chi$.
Yet for $c,d$ both $F_-$ and $F_+$ have poles since both relative
signs occur. Each must have zeros, all affine over $b=0$, and
they require opposite $s_cs_d$. This is impossible.

Otherwise exchange the edges so $x_c=0$. Now $C=B+D$,
$A x_b=-2D$, $A x_d=-2B$, and $A>2\max(|B|,|D|)$. We have
$$
 M_{ac}+M_{ad}=2K_b x_b,\qquad M_{ac}-M_{ad}=2K_d x_d .
$$
Both are nonzero. No term with $s_c=-s_d$ has vanishing signed
sum since $|C-D|=|B|<A$. Thus the difference requires $\chi=-1$.
The sum now requires $s_c=s_d$ with $A=|C+D|$. All such terms
give the sum the sign of $C+D=B+2D$, hence the sign of $D$
since $A>2|B|$. This contradicts $A x_b=-2D$.

## 4. Both corners omitted

Let $a$ be balanced. Its flip gives two marks at each $b$ omission.
Some $a$ omission therefore has a single mark. Each $b$ omission
has even gap, and its rotation agrees on $b,c,d$ with that
single-mark triple. In particular the relative $c,d$ signs agree.
They cannot agree on all three rays, since this would give a normal
supported on $c,d$, contrary to independence and the hypothesis on $h$.

Thus there is one $b$ omission, and its rotation splits the marks
of the other $a$ omission. By switches and an edge exchange write
$$
       r_1=(x,1,1,1),\qquad r_2=(y,1,1,-1),\qquad
       r_3=(1,z,1,1)
$$
with $r_1$ single, $r_2,r_3$ double, $xy=0$ and $z\ne0$.
The even rotation from $r_3$ exchanges the two marks at $r_2$
without changing the $b,c$ ratio. The balanced flip exchanges
the two marks at $r_3$ without changing the $c,d$ ratio.
The fixed $c,d$ ratios at $r_1,r_3$ have opposite squares,
excluding inversion.

Use (3) at $b=0$ and put $H=(2-|z|)K_3$. Then
$$
 M_{ac}+M_{ad}=2(xK_1+H),\qquad
 M_{ac}-M_{ad}=2yK_2,\qquad M_{cd}=K_1-K_2+H .
$$
Here $|A|>2|D|$ since $A(x-y)=-2D$ and exactly one of $x,y$
vanishes. Also $B=-C\pm D$. If $|C+D|=|A|$, the equation
$Bz=-A-C-D$ gives either $z=0$ or $|B|>2|A|$, impossible since
$|B|\le |C+D|+2|D|$. Thus no term has $s_c=s_d$.
The first moment sum forces $x\ne0$, so $y=0$. The difference
now vanishes, excluding the remaining terms since $A\ne0$
allows at most one projective solution with $s_c=-s_d$.
Hence $K_2=K_1+H$. But (1) at the fixed pair $b,c$ of the
balanced $r_2$ gives $4K_2\le(1-z)K_3$, a contradiction.

## 5. Two edge omissions

Let the corner omission be $a$ and orient all rays at $r_b=1$.

**Balanced corner.** Switch to make the balanced ray $(0,1,1,1)$
and the two ordinary corner pairs $(1,1)$. Both edge rays have
two marks by the balanced flip, so the corner ray has one.
Both edge rotations must have even gap and agree with $(1,1,1)$
on $b,c,d$. Thus each ordinary edge sign is positive, forcing
different omissions. Write the two rows $(1,1,x,1),(1,1,1,y)$.
Then $A=C(1-x)=D(1-y)$, so after scaling $A,C,D>0$ and
$A<2\min(C,D)$. In (3) at $b=0$, inversion requires
$s_c s_d=-1$ by the fixed $c,d$ ratio, while $s_c=s_d$ cannot
give a vanishing signed sum. Yet $M_{ac}+M_{ad}>0$ by the two
edge rows.

**Balanced edge.** Normalize as in [the three-ray proof](three.md#6-two-edge-omissions-and-a-corner-omission),
$$
 r_1=(1,1,0,1),\qquad r_2=(1,1,x,y),\qquad r_3=(z,1,u,v),
 \qquad h\sim(A,1-A,T,-1),\quad T>0 .
$$
Here $u,v=\pm1$, $0<|z|<1$. The weight on $d$ cannot vanish,
since then $x=0$ as well. The switch at $c$ allows $T>0$.
The line and the third row give
$$
                  y=1+Tx,\qquad A(1-z)=1+Tu-v .              \tag{6}
$$
The balanced flip of $c$ splits the marks at $r_3$. Thus some
edge has a single mark, fixing $a,b$. Also $r_3$ has exactly
two marks, since its marks come in pairs under this flip.
Consequently $b,d$ is fixed there. By (1) at $r_1$,
$$
              (1-z)K_3\ge 2K_1,\qquad H=(2-|z|)K_3>K_1 .     \tag{7}
$$

Apply (3) at **$a=0$**, with $s_b=1$. Inversion terms require
$s_d=v$ by (4) at $r_3$, since the adjustment on $d$ is $-1$.
Represent $(M_{bc},M_{bd},M_{cd})$ by weights in a table whose
cell $(\sigma,\tau)$ contributes its weight times
$(\sigma,\tau,\sigma\tau)$. Each edge ray distributes its $K$
between the two sign endpoints by linear interpolation of its
omitted entry. The third ray adds $H$ to $(u,v)$.
By (3), adding $\rho_s$ to the corresponding cells makes all
four weights equal, since the three signed sums then vanish.
In column $\tau=-v$ additions require
$$
                      1-A+T\sigma-\tau=0 .                   \tag{8}
$$
At most one of the two cells satisfies this. Hence the larger
weight in that column must be a global maximum, and if the two
differ the smaller must satisfy (8).

For $0<T<2$ the other endpoint is $(-1,1-T)$ and (2) gives
$K_1=T K_2$. With $K_2=1$ as unit, the edge contributions alone
are as follows, with $+$ first on each index.
$$
                     \begin{pmatrix}T/2&0\\1&T/2\end{pmatrix}.
$$
If $v=1$, the opposite column has maximum $T/2<1$, impossible.
Thus $v=-1$, and the smaller cell $(+,+)$ gives $A=T$ by (8).
Then $T(1-z)=2+Tu$ forces $u=-1$ and $T>2/3$ since $1-z<2$.
The $(-,-)$ cell now has $T/2+H>3T/2>1$ by (7), again impossible.

For $T>2$ the other endpoint is $(-m,-1)$, $m=2/T$, and (2)
gives $K_1=K_2$. In these units the table before adding $H$ is
$$
                    \begin{pmatrix}1/2&(1-m)/2\\1/2&(1+m)/2\end{pmatrix}.
$$
The opposite column has maximum below one, whereas $H>1$.
At $T=2$ the other endpoint is full. This exhausts the cases.

Thus six marks are necessary. The [one-pole function argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively)
applies with one point of a chosen orientation for each mark.
Different marks on a ray differ by a sign on some Gaussian ratio,
so each rational prime can see at most one mark. With at most
five center primes some point is missed, yielding effective
finiteness. Clearing denominators and removing the gcd recovers
the primitive scale.
