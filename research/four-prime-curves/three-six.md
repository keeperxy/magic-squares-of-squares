# Seven marks with a balanced ray among three nonfull rays

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

Use the [signed surface and marks](three-five.md#1-signs-and-degrees)
$$
 w_j=Z_j^2,\qquad w_j-w_j^{-1}=2\mathrm i D_j,\qquad
 (D_a,D_b,D_c,D_d)=(a,b,a+b,a-b).
$$
A geometric ray records the pole orders of the $Z_j$ on the smooth
projective normalization, divided by their largest absolute value,
up to reversal. At a nonfull ray the three ordinary entries $s_j$
are signs. The omitted entry has magnitude less than one, zero
for a balanced ray and nonzero for a strictly intermediate ray.
At a corner omission a mark specifies the two values of
$Z_j^{s_j}/Z_l^{s_l}$ for $j=c,d$ relative to the ordinary corner
$l$. At an edge omission it specifies the corresponding ratio of
the two corners. Their squares are fixed signs by the ordinary
multipliers, so the values lie in $\mu_4$.

**Theorem.** Let $X$ be a geometrically irreducible curve on this
surface over $\mathbf Q(\mathrm i)$ preserved by the real structure
$Z\mapsto 1/\bar Z$. Assume the offsets are nonzero and distinct up
to sign as functions, and $Z^h=\kappa\in\mu_4$ for a primitive
integral normal $h=(A,B,C,D)$ with at most one zero coefficient
and nonzero coefficient at every omission. Suppose the geometric
rays are exactly three independent directions, one balanced and two
strictly intermediate. Then there are at least seven marks.
Consequently the primitive grids on this fixed curve with at most
six center primes form an effectively finite set.

The first two lemmas apply to any number of rays. They use the
[dyadic argument](dyadic.md), with $v(2)=1$. In both, $X$ may be
defined over any number field, the real structure is unnecessary,
and $\kappa$ need only be a unit at the chosen dyadic place.
We require the same nondegeneracy of the offsets and an integral
character with nonzero weight at the omission under consideration.
Column switches $Z_j\mapsto\mathrm i/Z_j$ allow signed weights.

## 1. Four marks at a strictly intermediate corner

**Lemma.** At any strictly intermediate corner omission all four
marks occur at the chosen orientation.

Use the notation of [the dyadic calculation](dyadic.md#1-following-the-ray-inward).
Let $o$ be the omitted corner, $l$ the other corner, $r_o=m/k$
in lowest terms and $n=k-|m|>0$. Write
$$
 z=Z_l^{-s_l},\quad u=v(z),\quad w=r_o u,\quad g=u-|w|,
 \qquad U_j=z Z_j^{s_j}/\alpha_j\quad (j=c,d),
$$
where $D_j=p_j D_l+q_j D_o$ and $\alpha_j^2=s_js_l p_j$.
Here $p_j,q_j$ are signs and $q_c/p_c=-q_d/p_d$. Thus
[the ordinary equations](dyadic.md#2-the-residue-at-the-first-weight)
are
$$
 (U_c^2-1)(1+z^4/U_c^2)=E,\qquad
 (U_d^2-1)(1+z^4/U_d^2)=-E,\qquad
 E=s_l(q_c/p_c)z^2(Z_o^2-Z_o^{-2}).
$$
For each Gauss weight $u>0$ there is an extension with
$v(U_c)=v(U_d)=0$ and $-v(Z_o)=w$. Indeed the continuation in
[§1 there](dyadic.md#1-following-the-ray-inward) works throughout
this interval since all the ordinary leading valuations are zero
and $g>0$. On these extensions $v(E)=2g$ as $m\ne0$.

Put $R=U_c/U_d$. Subtracting the equations gives
$$
 (R^2-1)\left(1+\frac{z^4}{U_c^2 U_d^2}\right)
              =\frac{2E}{U_d^2}.                              \tag{1}
$$
In particular $v(R^2-1)=1+2g$. First take $g=1/2$, so both
$R-1$ and $R+1$ have value one. With $H$ the residue of
$(R-1)/2$, division of (1) by four gives
$$
                    H^2+H=\overline{E/2}=\gamma t^{2n},
                    \qquad \gamma\ne0.                        \tag{2}
$$
Indeed the $U_j$ have residue one. The scaled residues of $z,Z_o$
generate $F(t)$ over the algebraically closed residue constants
$F$, and have the form $t^k,\gamma' t^{-m}$, by the
[character calculation](dyadic.md#2-the-residue-at-the-first-weight).
Only the term with exponent $2(k-|m|)$ survives in $E/2$.
Equation (2) is irreducible over $F(t)$ by reduction of its
single monomial to odd degree modulo $H^2+H$.

Follow the two places at $t=0$ as in
[the return to the boundary](dyadic.md#3-returning-to-the-geometric-boundary),
including $R-1,R+1$ in the valuation list. The places specialize
$H$ to zero and one, respectively. They yield extensions just above
$g=1/2$ with $v(R-\epsilon)>1$ for each $\epsilon=\pm1$.
For $g>1/2$ this inequality forces $v(R-\epsilon)=2g$ by (1).
Each choice therefore persists by openness and closedness up to
and including $g=1$.

At $g=1$ fix either such extension. Now apply the original
[residue splitting](dyadic.md#2-the-residue-at-the-first-weight)
to $U_c,U_d$. Their residues after subtracting one and dividing
by two satisfy the same irreducible Artin–Schreier equation with
one monomial, since $w\ne0$. At the two places over zero both
specializations toggle together. The choice of $\epsilon$ is
preserved on both continuations since $v(R-\epsilon)=2$ at this
weight. For all $g>1$ the chosen differences of $U_j$ from their
signs have value $2g-1$, and $v(R-\epsilon)=2g$ still holds.
Thus the same continuation and geometric limit give two opposite
pairs of signs for $(U_c,U_d)$ with quotient $\epsilon$.
Doing this for both $\epsilon$ proves the lemma.

## 2. Two marks at a balanced edge with the other edge active

**Lemma.** If the omitted slot $o$ is a balanced edge and the
other edge $e$ has $h_e\ne0$, both corner ratio marks occur at
the chosen orientation.

Take $k=1,m=0$ in [the dyadic argument](dyadic.md).
The function $w(u)=s_e h_e/(2h_o)$ is a nonzero constant.
The continuation to $u_*=1+|w|$ uses only that $g=u-|w|$
increases to infinity and the strict inequalities for the
corrections there. At $u_*$ the scaled residue of $Z_o$ is
constant by the character and the scaled residue $T$ of the
ordinary parameter is transcendental. The equation for the
other corner is therefore $H^2+H=\gamma T^2$ with $\gamma\ne0$,
since just one term survives. This is irreducible as above.
The [two places and continuation](dyadic.md#3-returning-to-the-geometric-boundary)
give both signs.

## 3. A balanced corner and two edge rays are impossible

Suppose these are all the rays, with the two edge rays having
the same relative corner signs. Switch columns and exchange
corners as needed so that the balanced ray is $(0,1,1,1)$ and
both edge rays start with $(1,1)$. The weights are now signed,
with $A\ne0$ and $B+C+D=0$. Consider
$$
                 z=Z_a/Z_b,\qquad f=w_c/w_b .
$$
Only the balanced ray supplies zeros and poles of $z$. At each
edge end $z^2=\pm1$ by the leading multipliers. The real structure
pairs these ends, keeping $z$ unchanged in value and reversing
the order of $f$. Consequently the residues of
$$
                         z^{-2}\,df/f
$$
at the edge ends cancel in pairs. At poles of $z$ the differential
is regular, and away from the boundary both functions are units.

At a zero $Q$ of $z$ write $e_Q=\operatorname{ord}_Q z$ and
$T=Z_a(Q)$. Here $w_c/w_b$ tends to one and $w_d/w_b$ to minus
one. Since $B+C+D=0$, the character gives $T^A\in\mu_4$, so
$|T|=1$. The exact identity
$$
             (f-1)\left(1+\frac1{w_b w_c}\right)
                     =z^2(1-Z_a^{-4})                         \tag{3}
$$
follows by subtracting the phase equations for $c,b$. The
parenthesis on the left tends to one. Thus $f=1+(1-T^{-4})z^2$
up to terms of order greater than $2e_Q$. The residue is
$2e_Q(1-T^{-4})$. Its real part is nonnegative, with equality
only when $T^4=1$. The residue theorem forces equality at every
zero of $z$.

In fact $T^4=1$ is impossible. Otherwise let
$q=\operatorname{ord}_Q(Z_a-T)>0$, finite since $a$ does not
vanish identically. By (3) the order of $f-1$ is $2e_Q+q$.
The same is true of $-w_d/w_b-1$ by replacing $w_c$ by $-w_d$
and negating the right side, since $-d=b-a$. Hence both
$Z_c/Z_b$ and $Z_d/Z_b$ differ from their limiting nonzero
values to order $2e_Q+q$. But
$$
                Z_a^A(Z_c/Z_b)^C(Z_d/Z_b)^D=\kappa
$$
is then impossible to order $q$, since $A\ne0$ in characteristic
zero. This contradicts the existence of a zero of $z$.

## 4. Counting the marks

The [edge pairing by reciprocity](three-five.md#1-signs-and-degrees)
gives zero or two edge rays, and in the latter case their relative
corner signs agree. With no edge rays the two strictly intermediate
corners already give eight marks by §1. With two edge rays the
balanced ray must be an edge by §3. Its other edge has nonzero
weight. Indeed if the balanced omission is $c$ and $D=0$, the
common corner signs and $C\ne0$ force $r_c=0$ on both edge
rays, making them both balanced. The other labeling is identical.
Thus §2 gives two marks, the strictly intermediate corner gives
four, and the remaining edge gives at least one.

The [one-pole argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively)
now gives effective finiteness. Choose one geometric point of the
given orientation per mark. Distinct marks on the same ray differ
by a sign on a ratio with value in $\mu_4$, so a rational center
prime can see at most one of the chosen points. With at most six
such primes a point is missed, giving a bounded one-pole function
and an effective finite list of fibers. Clearing denominators and
removing the common gcd recovers the primitive scale.
