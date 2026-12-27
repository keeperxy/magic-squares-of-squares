# Compact Brauer conditions and failure of local lifts

**2026-12-27. Application of a standard thin-set argument.** This is
a limitation on a possible method of amplification. The argument is
the second-moment proof of the local estimate for thin sets in
[Serre, *Topics in Galois Theory*, §3.6][S]. It also applies when
the covers ramify along divisors. No novelty is claimed for the
general local estimate.

Write $V^\circ$ for the open part of the [signed root
surface](progression-cover.md) with all entries nonzero and
pairwise distinct. At a real point the entries are consequently
positive. Local points at other places are signed solutions over
the respective local fields. Use adelic points of the projective
surface with every coordinate in this open set.

## Finite lists without recent geometric inputs

Let $p_j:Z_j\dashrightarrow V$ be a finite list of generically
finite dominant maps of degree $d_j>1$ from geometrically integral
surfaces over $\mathbb Q$. In particular these may be the first
projections of irreducible multivalued transformations.
Starting from any adelic point as above, and keeping its coordinates
at any preassigned finite set of places, we can change finitely
many other coordinates so that **no one of the covers admits a
lift at every place**.

One may additionally preserve the values of any fixed finite
list of Brauer classes on a smooth projective resolution. In
fact **without assuming a proper rational square** one can start
with a tuple orthogonal to any prescribed finite list. This does
not claim orthogonality to an infinite Brauer group.

### Proof

Shrink to a common nonempty open $U\subset V^\circ$ on which
the maps are finite étale. More precisely use proper resolutions
of the graphs and delete the images of their exceptional and
nonfinite loci as well. This only serves to choose the **new**
local coordinates. Other local coordinates need not belong to $U$.

Take one cover $Z\to U$ of degree $d>1$. The ordered-pair cover
$$
 (Z\times_U Z)\setminus\Delta
$$
is nonempty and finite étale. Choose a number field over which
one of its geometric components is defined and geometrically
integral. Spread out these data and work at sufficiently large
rational primes splitting completely in a Galois closure of
that field. There are infinitely many such primes. Smoothness,
finiteness and geometric integrality of the relevant models hold
away from finitely many primes.

For $t\in U(\mathbb F_p)$ write $N_t$ for the number of rational
points over $t$. By Lang–Weil on $U$, $Z$ and the chosen component,
$$
 \#U(\mathbb F_p)=p^2+O(p^{3/2}),\quad
 \sum_t N_t=p^2+O(p^{3/2}),\quad
 \sum_t N_t(N_t-1)\ge p^2-O(p^{3/2}).
$$
Since $N_t\le d$, the last sum is at most
$d\sum_{N_t>0}(N_t-1)$. Consequently
$$
 \#\{t:N_t=0\}\ \ge\ p^2/d-O(p^{3/2}) .
$$
Choose one of these missing points and lift it to $U(\mathbb Z_p)$
by smoothness. A $\mathbb Q_p$-lift to the cover would be integral
by finiteness, contradicting the empty rational residue fiber.
Choose a different such prime for each cover, outside the prescribed
set. This proves the assertion.

For the Brauer refinement, enlarge the prescribed set by the
finitely many primes needed to spread out the smooth proper model
and the given classes. At all remaining primes evaluation factors
through $\operatorname{Br}(\mathbb Z_p)=0$, so no value changes.
One can also work with classes defined only on $U$ when both old
and new coordinates at the changed primes are integral on its
model, for example when starting at a rational point of $U$.

To construct an initial tuple, use the rational point with all
nine roots one. It is smooth, and the map to the entry plane is
étale there. Locally at each place use $E=1$, $A=4t$, $B=t$ with
$t$ sufficiently small and nonzero. All nine roots exist close
to one by the local inverse function theorem, and the entries
are distinct. At the finitely many bad places and at infinity
choose them close enough to preserve the evaluations at the
all-ones point, by local constancy of Brauer evaluation. Elsewhere
the classes extend as above. Global reciprocity at the all-ones
point supplies the desired orthogonality.

## Simultaneous avoidance of all nontrivial covers

The same estimate gives two stronger statements using
[Mynka, Theorems 4–5 and §12.2][M]. We take the preprint's
compact Brauer results as inputs. Here use restricted adeles on
the proper-entry open, integral there at all but finitely many
places, and the Brauer group of a smooth **projective** model.

1. There is a restricted adelic proper grid with positive real
   entries orthogonal to the entire compact Brauer group that
   fails to lift locally at infinitely many primes for **every**
   geometrically integral generically finite cover over $\mathbb Q$
   of degree greater than one.
2. One may instead work on the twist of the full progression
   cover split over the all-ones sign point. There is a restricted
   adelic proper grid lifting to this cover and surviving the
   compact Brauer conditions there and on all its intermediate
   covers, yet failing local lifting at infinitely many primes
   for **every geometrically Galois cover of the base whose
   normalization is branched in codimension one**. The same holds for any other cover whose
   pullback to the full cover is geometrically integral of degree
   greater than one. This includes every geometrically integral
   cover of odd degree greater than one by coprimality with 128.

For (1), start with the adele of Theorem 4. Finiteness of the
compact Brauer group modulo constants gives a single finite set
outside which its evaluation is constant class by class. The
covers over $\mathbb Q$ form a countable list up to isomorphism.
Repeat each infinitely often and apply the finite-field argument
at a fresh prime each time. At each step we can include any fixed
finite set of places among the excluded primes. Every changed
coordinate can be chosen integral on the original proper-entry
open, since we choose a smooth residue point in a smaller open.
Thus even the infinitely modified tuple is a restricted adele.
For each fixed Brauer class its evaluation agrees at every
place with that of the initial tuple.

For (2), start with Theorem 5 on the full cover. Its smooth
projective model has simultaneous constancy of all Brauer
evaluations away from a single finite set by §12.2 there,
using Bright–Newton. Apply the same construction **upstairs**.
The images still survive the compact Brauer conditions by
pullback. For a geometrically Galois cover of the base consider
the geometric components of its fiber product with the full
cover over a common étale open. They are permuted transitively
by the Galois group of the additional cover and are therefore
isomorphic over the full cover. None has degree one over it,
since that would put the additional function field inside the
full progression field, unramified in codimension one. Work at
large primes splitting completely in a field defining the
components and the isomorphisms. A missing fiber for one component
then misses every component at that same prime. Hence the
selected base point has no local lift at all to the additional
cover. The geometrically integral pullback case is immediate.

These are different tuples. The first avoids even the nontrivial
progression covers. The second deliberately keeps one full lift.
Neither argument applies to the Brauer group of the nonproper
open. The distinction is essential in Mynka's Theorem 4.

## What this rules out

A finite menu of transformations, each requiring a nontrivial
geometrically integral covering choice, cannot be justified solely
by a statement that every admissible local tuple lifts everywhere
to **some one fixed member of the menu**. The qualification on the
order of quantifiers matters. Different covers can succeed at
different places. The argument also allows the initial tuple to
be held fixed at the real place and at 2 and 3.

This leaves arithmetic choices depending on the rational point.
A rational point can certainly lift to a particular cover or to
a twist selected from an unbounded family. The construction above
does not produce a new rational point, and it does not contradict
the existence of the initial one.

[S]: https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf#page=48
[M]: https://aixiv.online/pdf/2612.04758#page=32
