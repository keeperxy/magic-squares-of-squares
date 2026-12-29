# Fixed relations with zero coefficients

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [signed surface and ray conventions](nonfull.md#1-statement).
Let $X$ be a fixed geometrically irreducible proper curve in that
surface, defined over $\mathbf Q(\mathrm i)$ and preserved by
$Z\mapsto 1/\bar Z$. Suppose $Z^h=\kappa$ identically, with
primitive nonnegative integral $h$ after switches, at least one
zero coefficient and $|\kappa|=1$.

**Claim.** Primitive grids on $X$ of Gaussian rank three with
at most four primes in the center root form an effectively finite
set, apart from the case of weights $(u+v,u,v,0)$ in some order,
$u,v>0$, with $\kappa\in\mu_4$. This last case requires a
separate argument.

## 1. A fixed product of two roots

If $\kappa\notin\mu_4$, the [local theorem](local.md) suffices
unless the weights are $(1,1,0,0)$ in some order. We handle
the latter case for **arbitrary** prime support. Name the two
active slots $0,1$ and the remaining slots $2,3$ for this section
only, retaining their physical types. Write
$$
             Y=Z_0 Z_1=\kappa,\qquad P_j=Z_j^2 .
$$
Enlarge $S$ to include the places over 2, the archimedean place
and the prime support of $Y$. At primes outside $S$ the two
active slots are ordinary with opposite signs. If a remaining
slot is exceptional, the ratio of the two active offsets has
leading value among $\pm1,\pm2,\pm1/2$. Since
$P_1=Y^2/P_0$, the leading ratio of $D_0,D_1$ is $-Y^2$ or
$-Y^{-2}$ according to the orientation. Thus only the prime
divisors of the corresponding finitely many nonzero differences
can occur. Enlarge $S$ by these primes, taking both Gaussian
places above every rational prime included.

All nonzero rows outside $S$ are now of the form
$(1,-1,\sigma,\tau)$ up to scale, with $\sigma,\tau=\pm1$.
Three distinct ones would span the hyperplane of $h$, whereas
a row at a pole of $Y$ lies outside it. Thus rank three permits
at most two. If one of the last signs is fixed on those rows,
call its slot $j$. Switch that slot if needed so that $U=Z_j/Z_0$
is an $S$-unit. If both signs change, switch one of the two slots
if needed so that $U=Z_2 Z_3$ is an $S$-unit. Each of the finitely
many functions so obtained is nonconstant on $X$ because the
[local theorem](local.md) gives all four projective full vertices.

In the first case put $D_j=d D_0+f D_1$ and $a_*=d-f/Y^2$.
The phase equation gives
$$
           P_0^2=\frac{U^{-2}-\overline{a_*}}{U^2-a_*},
 \qquad
       \big(U P_0(U^2-a_*)\big)^2=(1-\overline{a_*}U^2)(U^2-a_*).
$$
Here $d,f$ are nonzero rationals and
$(|d|,|f|)$ is $(1,1),(1,2),(2,1)$ or $(1/2,1/2)$.
The constant $a_*$ is nonzero and $|a_*|\ne1$. Otherwise
$Y^2$ would be real or its real part would be one of
$\pm1,\pm1/2$, impossible for a Gaussian rational circle point
with a nonzero finite order. Thus the quartic has four simple
roots. Its displayed equation holds even without dividing by
$U^2-a_*$.

In the second case the [pair determinant](../hadamard-intermediate/README.md#5-the-pair-determinant)
gives the square of a Gaussian rational number as one of
$$
        4x^2+y^2-1,\qquad 4y^2+x^2-1,\qquad
        (1+x-y)^2+4(1+x)(1-y),
$$
with $x=\pm(U^2+U^{-2})/2$, $y=\pm(Y^2+Y^{-2})/2$, the signs
chosen according to the offsets. In the mixed case the formula is
invariant under $(x,y)\mapsto(-y,-x)$, so it covers the reversed
pairs as well. Each quadratic in $x$ has
two simple roots away from $\pm1$ since $y$ avoids $0,\pm1/2,\pm1$.
Consequently multiplication by $U^4$ gives a degree-eight
polynomial with simple roots and nonzero constant coefficient.

In both cases the ordinate is an $S$-integer by its square.
The [effective hyperelliptic bound](https://arxiv.org/pdf/1301.7168#page=4)
gives a computable finite list of $U$. Take the finite fibers
on $X$. This also proves the same rank-three assertion for
any prescribed $Y$ of nonzero finite valuation on the whole
signed surface. Indeed decompose its level curve and apply
the argument to the proper components. If a geometric component differs from a
Galois conjugate over $\mathbf Q(\mathrm i)$ or its image under
the real structure, the points we need lie in their effectively
finite intersection. The level is proper
on the surface by the independence of the two offsets.

## 2. At most two active coefficients with unit constant

From now on $\kappa\in\mu_4$, so actual rows are perpendicular
to $h$ at all primes. One active coefficient would force its
phase to be a Gaussian unit and its offset zero. For two equal
weights the product of the two corresponding $P_j$ is $\pm1$,
giving equal absolute offsets. Thus take two unequal positive
weights $A>B$. The slot of weight $A$ is always the unique
exception and has magnitude $B/A$. The other three slots
are ordinary. By the [local row argument](local.md#5-unit-constants-and-actual-rows),
each row occurs as a geometric ray. The
[four-orientation theorem](../proportional-columns/orientations.md)
gives all four rays, using the [square-relation exclusion](../phase-square/)
for $A=2$. Alternatively three rays would give the
[positive relation for three strict rows](../hadamard-intermediate/)
after the [Hadamard sign result](../repeated-directions/), contradicting
the zero entries by rank three.

One mark at every ray is necessary outside an effectively
finite set by the [one-pole argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively).
Use the [axis and degree calculation](nonfull.md#3-symmetries-forced-by-a-smooth-point-on-an-axis).
Its proof in §§3–4 still applies. The four ordinary sign triples
forbid inversion, including for an edge omission by varying the
relative corner sign. At any ordinary corner the triple flip
is forbidden by a single mark involving that corner, and the
signed sum on the other three slots cannot vanish by dominance.
It follows that the three off-diagonal moments on the other
slots are zero and the axis has only outer nodes as affine
points. We use $M_{jl}=\sum K_r r_jr_l$, with the positive
multiplicities of that calculation.

If there is an ordinary corner outside the two
positive weights, take that corner for the axis. The other
three slots include the two proportional columns, whose moment
is nonzero since their product on every ray is $-B/A$.
Otherwise both active slots are corners. Call the ordinary
one $b$ and the exceptional one $a$. The nonconstant $Z_b$
takes $1$ and $\mathrm i$ only at affine points since its
order is nonzero on every boundary branch. Above both values
$P_a=\pm\mathrm i$. From
$$
                   (\pm\mathrm i)^A Z_b^{2B}=\kappa^2
$$
at $Z_b=1$ we get $A$ even. The first factor is now independent
of sign, forcing $B$ even at $Z_b=\mathrm i$, a contradiction.

## 3. Three active coefficients without an equality

Suppose no one of the three active weights is the sum of the
other two. There is no full ray and every omitted slot has
positive weight. Every actual projective row is a ray by
[§5 of the local theorem](local.md#5-unit-constants-and-actual-rows).
Rank three needs at least three. Five or more marks give
effective finiteness by the same one-pole argument. Four
distinct rays with one mark each are [excluded](nonfull.md).
There remain three rays, all used. The
[endpoint](../endpoints/) and [one-wide-row](../one-wide-row/)
results require at least two strictly intermediate rows.
Three would give a relation with all coefficients nonzero
as in §2. Hence one row is balanced, two strictly intermediate,
and at least two of these three rays have one mark each.

The three active weights must therefore be $A,B,B$, as the
two ordinary active slots at the balanced row have opposite
signs and equal weights. The balanced slot has weight $A$.
The case $A=B$ would permit only balanced rows. Recall also
$A\ne2B$.

* If $A>2B$, all omissions are in slot $A$. For an edge
  omission the [reciprocity identity](three.md#3-edge-omissions-come-in-pairs)
  still applies. In its notation take $c$ to be the omitted
  edge. Only $C$ occurs in a denominator in the leading
  valuation $z_c=-(D/C)z_d$, and (3) just says
  $\sum K_r r_d(r_a,1)=0$ after orienting $r_b=1$.
  With three distinct ordinary sign triples there is a singleton
  in one of the two corner signs, impossible. For a corner
  omission name it $a$ and call the other weights $B_b,C,D$
  on $b,c,d$. The two single marks have distinct triples and
  rule out inversion. As in §2 all three off-diagonal moments
  on $a,c,d$ vanish. If $B_b=0$, multiply $h\cdot r=0$
  by $r_c$ and sum to get $C\sum K_r=0$, impossible.
  Otherwise one edge, say $c$, has weight $B_b=B$ and the
  other weight zero. The same calculation gives
  $\sum K_r(1+r_b r_c)=0$, so $r_b=-r_c$ on every ray,
  leaving just two possible ordinary triples.
* If $A<2B$, a strict row omits one of the two slots of
  weight $B$. Indeed an omission at $A$ must have absolute
  entry either zero or $2B/A>1$. The balanced omission
  therefore differs from both strict omissions. If it is a
  corner, its [odd gap rotation](nonfull.md#2-rotations-at-an-individual-branch)
  splits marks on both strict rows. If it is an edge, at most
  one strict row can omit a corner by the same argument.
  Three edge omissions are impossible by
  [the reciprocity identity](three.md#3-edge-omissions-come-in-pairs)
  since both edge weights are positive and a singleton relative
  corner sign is impossible. There remain two different edge
  omissions and one corner omission. The
  [different-edge calculation](three.md#6-two-edge-omissions-and-a-corner-omission)
  applies without change. In detail the unused coefficient is
  at the always ordinary corner $b$. The opposite corner and
  both edges have nonzero weights. These are precisely the
  three weights used for uniqueness of a vanishing signed sum
  at $b=0$. The rotation, the fixed corner ratios and the
  normalization $h\sim(A',1-A',T,-1)$ there allow $A'=1$
  since the last coefficient is nonzero. Its inequalities
  $K_3>2T K_2$ and $K_3\le(T-1)K_2$ contradict each other.

This proves the claim.
