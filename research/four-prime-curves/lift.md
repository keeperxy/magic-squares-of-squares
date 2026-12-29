# Two dyadic thresholds on a corner half-angle cover

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [signed surface and ray conventions](dyadic.md), taking
nonnegative integral weights with $Z^h=\kappa$ on a fixed proper
geometrically irreducible curve $X$ and $\kappa$ a unit at the
chosen place over 2. At an edge omission $o$ with $h_o>0$ denote
the remaining edge by $e'$. We study a component of the cover
$$
                     V^2=\gamma Z_b/Z_a,\qquad\gamma\in\mu_4 .
$$
Take any geometric component dominating $X$. Neither geometric
connectedness of the cover nor a nonzero weight at every slot is
needed. The rays are unchanged since pole orders pull back with the
same ramification index in all slots.

**Lemma.** Restrict to edge omissions with $h_o>0$. On this
component every strictly intermediate edge ray has at least two
marks. It has at least four unless one of
$$
                 r_o=-\frac{s_{e'} h_{e'}}{2g h_o},
                    \qquad g\in\{1,5/4,3/2\}                 \tag{1}
$$
holds. Every balanced edge ray with $h_{e'}\ne0$ has at least four.
Here we count values of functions over $\mathbf Q(\mathrm i)$
which are themselves nonzero Gaussian rationals at the boundary,
so each mark still requires a different rational prime in the
[one-pole argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively)
outside an effectively finite set of Gaussian rational lifts of
primitive grids.

## 1. Normalizing the other edge

Fix one orientation, $r_a=s_a,r_b=s_b,r_{e'}=s_{e'}$ with
these entries signs. Put
$$
      z=Z_a^{-s_a},\quad
      U=z Z_b^{s_b}/\alpha,\quad F=z Z_{e'}^{s_{e'}}/\beta,
      \qquad \alpha^2=p s_a s_b,\quad \beta^2=2s_a s_{e'} ,
$$
where $D_b=p(D_a-D_o)$ with $p=\pm1$ and $D_{e'}=2D_a-D_o$.
For $E=-s_a z^2(Z_o^2-Z_o^{-2})$ the equations are
$$
 \begin{aligned}
           (U^2-1)(1+z^4/U^2)&=E,\\
           F^2-z^4/(4F^2)&=1-z^4+E/2 .                     \tag{2}
 \end{aligned}
$$
At the geometric boundary $U,F\to\pm1$.
Use $u=v(z)$, $v(2)=1$ and
$$
             w=r_o u+\frac{s_{e'}h_{e'}}{2h_o},\qquad
             g=u-|w|.
$$
Follow the branch from a chosen geometric point at infinity to
any weight with $g>1$, using [the Gauss valuation argument](dyadic.md#1-following-the-ray-inward)
on the lifted curve. Thus $v(U)=v(F)=0$, $-v(Z_o)=w$,
$v(E)\ge2g$ and $u\ge g$. Fix the sign $\epsilon$ of $U$
at the geometric point. Throughout this range
$v(U-\epsilon)\ge2g-1>1$ by (2). In detail the geometric
branch gives this sign at large $u$, and the larger of the two
values $v(U\pm1)$ stays strictly above one, so the choice
persists by continuity in the list of simultaneous values.

At any fixed $g>1$ with $w\ne0$, one has $v(E)=2g$.
Write $r_o=m/k$ in lowest terms, taking $m=0,k=1$ for a
balanced omission. The [scaled residue calculation](dyadic.md#2-the-residue-at-the-first-weight)
gives a parameter $t$ with the scaled residues of $z,Z_o$
equal to $t^k,c t^{-m}$ for a nonzero constant $c$. The
residue of $E$ divided by a constant of value $2g$ is a
nonzero monomial in $t$ of degree $2(k\pm m)>0$. For $m=0$
the scaled residue of $Z_o$ is constant and $w\ne0$ still
picks just one term. These assertions are unchanged on a finite
cover because the residue field may simply be extended.

## 2. The two possible Gaussian signs

Multiplying $V$ by integer powers of $Z_a,Z_b$ provides a
Gaussian rational function $V_s$ with
$$
                    V_s^2=\gamma z Z_b^{s_b}=\gamma\alpha U.
$$
Choose $\lambda^2=\gamma\alpha\epsilon$ and put $J=V_s/\lambda$,
so $J^2=\epsilon U$. The sign of $U$ is always distinguished
by the Gaussian ratio $\alpha U$. To distinguish a second sign
we need to treat both fields of definition of $\lambda$.

* If $\lambda\in\mathbf Q(\mathrm i)$, take $L=J$.
  Then $v(L^2-1)\ge2g-1$, with equality for $w\ne0$.
  At $g=3/2$, provided $w\ne0$, the residue of $(L^2-1)/4$
  is a nonzero monomial in $t$ of positive degree since
  $U+\epsilon$ divided by 2 has constant nonzero residue.
  The two limiting values of $V_s$ are $\pm\lambda$.
* Otherwise $\lambda^2=\pm\mathrm i$. Now take $L=F/J$.
  Its limiting signs are distinguished by $z Z_{e'}^{s_{e'}}/V_s$,
  whose two limiting values are $\pm\beta/\lambda\in\mathbf Q(\mathrm i)$.
  The two leading errors in (2) cancel to first order. Indeed
  $$
           L^2-1=\frac{(\epsilon U-1)^2}{2\epsilon U}
              +\frac{z^4}{\epsilon U}
                \left(-1+\frac1{4F^2}+\frac{U^2-1}{2U^2}\right).
                                                                  \tag{3}
  $$
  The second term has value at least $4u-2>4g-3$.
  Thus $v(L^2-1)\ge4g-3$, with equality for $w\ne0$.
  At $g=5/4$ with $w\ne0$, the residue of $(L^2-1)/4$
  is again a nonzero monomial of positive degree, this time
  from the square of the leading term of $U-\epsilon$.

In each case use its indicated threshold $g_0$ when $w\ne0$
there. Then $H=\overline{(L-1)/2}$ satisfies
$$
                       H^2+H=c' t^j,\qquad c'\ne0,\quad j>0.
$$
This is irreducible over the rational residue function field
by reducing the exponent to odd degree. At $t=0$ the two
places give $H=0$ and 1. Extend both to the residue field of
the cover. The [continuation back to infinity](dyadic.md#3-returning-to-the-geometric-boundary)
gives both signs on the original geometric component. In fact
$v(U-\epsilon)>1$ is retained at the threshold. For $g>g_0$
the larger value of $v(L\pm1)$ is bounded below by
$2g-2$ or $4g-4$, respectively, strictly above one and growing
linearly as $u\to\infty$. This proves persistence of each choice
throughout that interval. None of the tested differences is
identically zero when used for splitting, by the nonzero
residue on the right of the displayed equation.

## 3. Counting

For a strictly intermediate ray, $w$ can vanish at at most one
of the three thresholds. The ordinary sign argument at $g=1$
in [the dyadic lemma](dyadic.md) gives both $\epsilon$ whenever
$w\ne0$ there. If that first threshold fails, either sign which
occurs still splits by §2. If only one of the later thresholds
fails we already have both ordinary signs. When none fails the
two ordinary signs both split. A zero of $w$ implies $u=g$,
giving exactly (1). For a balanced edge with the other edge
active $w$ never vanishes and the [balanced sign lemma](three-six.md#2-two-marks-at-a-balanced-edge-with-the-other-edge-active)
starts the same argument. This proves the claimed counts.

## 4. Lifting a grid

If the corner coordinates are ordinary at every center prime
then $Z_b/Z_a$ has even orders at all finite places. In fact
this holds whenever the product of the two corner gcds is a
square. Gaussian factorization and norm one give a $\gamma\in\mu_4$
for which $\gamma Z_b/Z_a$ has a Gaussian rational square root
of modulus one. Allowing all four twists accounts also for the
column switches. This is the [half-angle construction](../global-gaussian/half-angle.md#2-a-rational-cover-and-its-restrictions-to-the-conics).

Pass to each of the finitely many geometric components for each
twist. The one-pole estimate applies on the lift, since $V$ and
its inverse are units on the affine cover and are bounded at
the archimedean place of the points of interest. For fixed
orientation distinct signs at a split differ on a ratio defined
over the Gaussian field, with distinct Gaussian values. For
two such values take thresholds larger than the local valuation
of their difference at the finitely many places where necessary.
This makes the sets of rational primes seeing the two signs
disjoint. No choice of a square root of two at a rational prime
is being counted as an extra prime.
