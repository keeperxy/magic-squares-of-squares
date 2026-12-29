# Exact Néron–Severi ranks of the generic slope Jacobian

**2026-12-27. Proposed proof with an exact finite calculation,
unrefereed.** [Long][L] proves the lower bound 382 over $\mathbb Q$
at every nondegenerate rational slope. Here we show it is generically
exact, determine the geometric rank and give a class of rational
slopes certified to have both ranks. We use no input on the Picard
number of the surface or on finiteness of rational squares.

## Theorem

For the genus-321 slope Jacobian $J_s$ of
[the rank calculation](README.md), at $s$ transcendental we have
$$
 \boxed{\quad \rho_{\mathbb Q(s)}(J_s)=382,\qquad
  \rho_{\overline{\mathbb Q(s)}}(J_s)=419 .\quad}
$$
All geometric classes up to rational multiples are defined over
$\mathbb Q(i)(s)$, with $i^2=-1$. The same conclusions hold with
base $\mathbb Q$ for **every rational slope outside a thin set**.
Here $\rho_K$ denotes rank of the Néron–Severi group over the
indicated field. It is also the dimension of the rational geometric
classes fixed by its Galois group, by descent of a multiple.

A concrete sufficient condition, independent of the unspecified
thin set, is that $s$ reduce to the following residues at all
fourteen primes. The Chinese remainder theorem gives infinitely
many such rational slopes.

| $p$ | 19 | 23 | 29 | 31 | 37 | 41 | 43 | 47 | 53 | 59 | 61 | 67 | 71 | 73 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $s\bmod p$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |

At all these slopes the full-Jacobian numerical hypothesis of
[Balakrishnan–Dogra, Lemma 3.2][BD] is exactly $r<702$, where
$r=\operatorname{rank}J_s(\mathbb Q)$. Thus it is incompatible with
the bound of 727 in [the height-specialization result](height-specialization.md)
where that bound applies. In particular for any fixed $\eta>0$,
outside the thin set of slopes and a proper closed subset of the
root surface, a sufficiently large primitive square with
$h([A:B])\ge\eta h([E:A:B])$ would exceed this criterion.
By [the sign-pattern estimate](step-signs.md) the height ratio
hypothesis can also be replaced by omission of any common-step
sign pattern, for example $\omega(\gcd(A,B))\le254$. The
height-specialization cutoff and the proper closed subset are
not explicit. This is a limitation of that particular sufficient
criterion. It does not show infinitude of a local locus or exclude
a quotient argument, refined Selmer conditions or higher depths.

## 1. Factors and the endomorphism test

Use the [lists of factors](height-specialization.md#1-lists-of-points).
Group subsets of four, six or eight grid points by translation,
central reflection and common scaling. Split each symmetric sextet
and the central octic into two quotients by $z=X^2$ after centering.
This gives 110 representatives $B_j$ with multiplicities $m_j$.
They have dimensions 1, 2 or 3. They are defined over the base
field and their powers give $J_s$ up to isogeny. Here a symmetric
quartet is kept unsplit. The 110 representatives are indexed
from zero as in [the exact calculation](ns_rank.py).

The following criterion will certify
$\operatorname{End}^0_{\rm geom}(B_j)=\mathbb Q$ separately for
each $j$. For an abelian variety in characteristic zero take two
Galois elements on its rational $\ell$-adic Tate module, with
characteristic polynomials $F_1,F_2$. Suppose

* the eigenvalues of each element remain distinct after taking
  any common positive power,
* $F_1$ is irreducible modulo $\ell$, and
* $F_2$ has a simple root modulo $\ell$.

Every geometric endomorphism is defined over some finite extension,
so commutes with some positive power of each element. By distinctness
of all powers their centralizers are unchanged by powering. In
particular the geometric endomorphism algebra tensored with
$\mathbb Q_\ell$ embeds into both commutants, by injectivity
of the Tate module representation on endomorphisms. Each commutant
is $\mathbb Q_\ell[X]/(F_j)$ since the spectrum is simple.
The first is a field, so the common finite-dimensional subalgebra
is a field. The second admits a homomorphism to $\mathbb Q_\ell$
by Hensel's lemma, so its restriction to the common subfield is
injective. Thus the subfield is just $\mathbb Q_\ell$, proving
the assertion. These facts use the injection on homomorphisms,
not surjectivity in the Tate isogeny theorem. For the standard
abelian-variety facts see [Milne, Chapter I, §§10 and 14][M].

Each $B_j$ is consequently absolutely simple. Two of the same
dimension can be geometrically isogenous only if their traces
agree up to sign on every Galois element. In fact their geometric
homomorphism space up to isogeny would have dimension one over
$\mathbb Q$. Its Galois action would be a finite character with
values in $\mathbb Q^\times$, hence a sign. A nonzero homomorphism
would identify the representations up to that sign character.
For an isogeny over the ground field the traces must agree without
the sign.

## 2. Frobenius witnesses

First take any rational slope satisfying the table. The primes are
good since the original nine labels are distinct modulo each prime
and all centered changes of variables use only units. For the
monic curves $y^2=f(x)$ of each representative use the exact
[Weil polynomial point-count formula][W]. In dimension $g$ compute
the power sums of Frobenius eigenvalues for $1\le k\le g$ by
$$
 p^k+1-\#C(\mathbb F_{p^k})
 =-\mathbf1_{2\mid\deg f}-\sum_{x\in\mathbb F_{p^k}}\chi(f(x))
$$
with $\chi(0)=0$. Newton identities and reciprocal symmetry give
the full characteristic polynomial $F$ of degree $2g$. This is
the Tate module polynomial for arithmetic Frobenius away from $p$.

The calculation [ns_rank.py](ns_rank.py) uses only standard Python
integer arithmetic. It enumerates the sign subsets lexicographically
and normalizes both a shape and its negative by subtracting the two
coordinate minima and dividing out the common gcd. It uses the
first occurrence of each normalized class, in increasing order of
subset size. For a split shape it doubles the centered labels before
squaring to avoid fractions, giving one monic polynomial from the
distinct squared labels and one with the additional label zero.

For clarity, evaluation of $\chi$ in the extension fields uses
the character of the norm in $\mathbb F_p$. In degree two take
a root of $u^2-d$ with $d$ a nonsquare. In degree three take a
root of $u^3+u+d$ with no ground-field root. The norm is
$$
 N(a+bu+cu^2)=
 a^3-2ca^2+(b^2+3bcd+c^2)a-d(b^3+bc^2-c^3d)
$$
by the multiplication matrix. The row of characters as $a$ varies
can be shifted by each label of the polynomial.

To certify the power condition, if two different eigenvalues
have ratio of order $k$, then $\varphi(k)\le 2g(2g-1)\le30$
by considering ordered pairs of roots. Since
$\varphi(k)^2\ge k/2$ by its prime-power formula, it suffices to
use the exponent
$$
 N_*=\operatorname{lcm}\{k\le1800:\varphi(k)\le30\}
     =144403552893600 .
$$
For each polynomial used as a witness, the code checks separability
modulo 1000000007 and that $X^{N_*}$ generates the entire algebra
modulo $F$ at that prime. It uses the rank of the first $2g$
powers starting at exponent zero. Consequently the powers of the
roots with exponent $N_*$ are distinct already on reduction, hence
also in characteristic zero. In particular $F$ itself is separable.

The outputs are as follows.

* All 110 representatives pass §1. For 90 of them the witnesses
  use $\ell=3$ and for the remaining 20 they use $\ell=5$, trying
  3 first independently on each representative.
* The 110 lists of signed traces, recording dimension as well,
  are distinct.
* Taking absolute values leaves exactly the eleven matching pairs
  in §3, all elliptic. The other representatives cannot have
  any geometric homomorphisms between them.

The same witnesses apply over $\mathbb Q(s)$ since the arithmetic
Galois image of any smooth specialization on all these Tate modules
is contained, up to conjugacy, in the generic arithmetic image.
This follows by specializing the finite étale torsion covers over
the smooth open and passing to the inverse limit.

## 3. Eleven quadratic twists

The matching pairs do become isogenous over the extension by $i$.
The formulas here apply to **every** nondegenerate slope, including
those not covered by the upper-bound argument. They also show that
in each pair the first factor is isogenous over the base field to
the twist of the second by $-1$.

Five pairs come from quartets with labels
$\{\pm(a+b),\pm(a-b)\}$ and $\{\pm a,\pm b\}$, up to translation and
nonzero scaling. The first is the [box model](five-boxes.md)
$y^2=x(x+a^2)(x+b^2)$. The second has the same model with parameters
$a+b,a-b$ after doubling its labels. Its twist by $-1$ has a
two-isogeny to the first, given in
[§2 of the box proof](five-boxes.md#2-a-parity-character-from-the-two-isogeny).

| First | Second | $(a,b)$ | Multiplicities |
| ---: | ---: | --- | --- |
| 6 | 50 | $(s,1)$ | 5, 1 |
| 11 | 38 | $(s+1,1)$ | 2, 1 |
| 34 | 20 | $(s+1,s)$ | 2, 1 |
| 42 | 53 | $(s-1,1)$ | 2, 1 |
| 48 | 47 | $(s-1,s)$ | 2, 1 |

The next four pairs are a quartet $\{-b,0,b,a\}$ and the cubic
quotient of a sextet with centered labels
$\pm a/2,\pm(a/2+b),\pm(a/2-b)$. With branch origin 0 the
quartet is $y^2=x(x+b(b+a))(x+b(b-a))$ by
[the cubic formula](near-progression.md#1-a-local-condition-on-a-rank-one-quartet).
In the other quotient translate the three squared labels by
$-a^2/4$ to get the opposite signs on the two nonzero roots.

| First | Second | $(a,b)$ | Multiplicities |
| ---: | ---: | --- | --- |
| 1 | 54 | $(s,1)$ | 4, 2 |
| 4 | 74 | $(2s,1)$ | 2, 1 |
| 33 | 79 | $(1,s)$ | 4, 2 |
| 36 | 95 | $(2,s)$ | 2, 1 |

Finally for pairs $(40,85)$ and $(51,102)$ the ordered quartet
labels are respectively
$$
 (0,s+1,s+2,2s+1),\qquad (1,s+1,s+2,2s).
$$
The cubic model using the first branch as origin has roots
$0,1-s^2,1-(s\pm1)^2$, respectively with the plus and minus
choices. The other quotient is the cubic with roots
$1,s^2,(s\pm1)^2$. These again agree up to a translation and
the twist by $-1$. Both pairs have multiplicities 2 and 1.

## 4. Counting and specialization

Use the identification of Néron–Severi classes up to rational
multiples with Rosati-symmetric endomorphisms, and invariance
under isogeny, as in [Milne][M]. For a product of $m$ copies of
an absolutely simple factor with scalar geometric endomorphisms
this gives $m(m+1)/2$ classes using a product polarization.
Distinct nonisogenous factors contribute separately. By §§1–3
the arithmetic count is therefore
$$
 \sum_j m_j(m_j+1)/2=382 ,
$$
exactly [Long's lower bound][L]. Over the extension by $i$,
merging the pairs adds the products of their multiplicities,
$13+20+4=37$. This exhausts the geometric count. At arbitrary
slopes these same 419 classes are still independent over the
extension by $i$, since one may first combine the isogenous
powers using §3 and then take the product classes, regardless
of any further isogenies.

To justify the thin-set assertion, the test in §1 is open in the
$\ell$-adic matrices. For the all-powers condition, only finitely
many roots of unity of bounded degree over $\mathbb Q_\ell$ are
possible. Indeed the prime-to-$\ell$ order divides $\ell^f-1$ for
some bounded residue degree $f$ and the $\ell$-power order is
bounded by the cyclotomic ramification degrees. The ratio of two
roots of a degree-$d$ polynomial has degree at most $d(d-1)$ for
distinct roots. Thus noncollision for all powers is locally given
by nonvanishing of finitely many discriminants. The exact integer
$N_*$ above was used only at the original rational Frobenius
polynomials. The two polynomial tests modulo $\ell$ are open as
well. Distinct signed or squared traces on a given pair of
representations are also detected at finite precision, using
$\ell=3$ throughout for the trace comparisons.

Consequently it suffices to retain the generic simultaneous image
on all the factors at some finite levels of the 3- and 5-power
torsion. This is a finite étale Galois cover on the smooth open.
By [Serre, Proposition 3.3.1][Se] the image is retained outside
a thin set of rational slopes. This proves the theorem, without
an effective description of the entire exceptional thin set.

## 5. Another all-height rank consequence

For a proper rational square of **any** slope the same pairs give
$$
 \operatorname{rank}J_s(\mathbb Q(i))\ge
 \operatorname{rank}J_s(\mathbb Q)+49 \ge433 .
$$
Indeed a twist pair of multiplicities $m,n$ and individual
rational ranks $r,t$ gains $mt+nr$ over $\mathbb Q(i)$ by the
two character spaces. Both ranks are positive. For a quartet
this follows from [the rational-point logarithm](slope-rank.md),
and for the split sextets there are two independent logarithms
in total, forcing both elliptic factors to have positive rank.
The sum of $m+n$ across the eleven pairs is
$18+18+6=42$. The five-copy box has rank at least two by
[the box theorem](five-boxes.md), adding one more.

Use now [the all-height proof](all-heights.md). Both T factors
1 and 33 have rank at least two with partners of multiplicity
two, adding four. At least two of the shears 11, 34, 42, 48
have rank at least two whenever $E\nmid AB$. Indeed if
$\Delta>1$ all four increase, and otherwise some diagonal
shares a prime with the center. This adds at least two since
the partners have multiplicity one. If $E\mid AB$ at least
one T quotient has rank at least three, also adding two.
Hence the increment is at least $42+1+4+2=49$.

For [three distinct center primes](intermediate-pairs.md)
the increment is at least **69**, giving rank at least **553**
over $\mathbb Q(i)$. In this case the two T quotients have
rank at least four and all shears increase. Also factors 4 and
36 (represented by $0127,0356$) have rank at least two in
both rows of the noncentral table. Factors 40 and 51
($0457,1456$) have rank at least two by the central test and
at least one of them has rank at least three by the infinity
argument. Each of these last four factors has a partner of
multiplicity two. This gives $43+12+4+4+6=69$.

These counts use distinct sign factors even if a specialization
has further isomorphisms. They do not need the Frobenius upper
bound.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/nonabelian-slope-descent.md
[M]: https://www.jmilne.org/math/CourseNotes/AV.pdf#page=66
[W]: https://math.mit.edu/~drew/Definitions.html
[BD]: https://arxiv.org/pdf/1601.00388#page=12
[Se]: https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf#page=40
