# Six directions with a common comparison mark

**AI-generated working proof, 2026-12-27.** This strengthens
[the five-prime exclusion](five.md). The argument is unrefereed
and uses exact arithmetic. Neither rank nor height is assumed.

**Theorem.** Suppose every prime of the primitive center root is
balanced, with all omissions at corners or all at edges. At least
six distinct labels are necessary, with each label consisting of

* the projective Gaussian row, including its omitted slot, and
* the relative leading sign at the two slots ordinary with unit
  multipliers at **every** prime.

Thus one needs at least six marked midpoint orbits. At corners
the sign of the third leading radical is unnecessary. In both
cases any number of primes can have one label. This proves the
prime-count bound in [the earlier calculation](five.md) even with
arbitrary products per label and no extra choice of a fourth root
on the half power.

## 1. Enumerating five labels

Use the [common comparison](orbit-support.md#2-a-comparison-seen-at-every-prime)
of $a,b$ for edge omissions and $c=a+b,d=a-b$ for corner omissions.
The label in the theorem determines both $\sigma$, the product of
the signs in the common pair, and $t$, the comparison fourth-root
exponent. By the grouped theorem at least five distinct
$(\sigma,t)$ occur, each sign with at least two values. With five
labels in total they are therefore distinct. In particular every
prime in a fixed coarse comparison has the same projective row.

Write $H,J$ for the products of the primes with multiplicity
in the two groups of size two and three respectively. Normalize
$\sigma_H=1$ by negating $b$ if necessary for edge omissions and
by exchanging $a,b$ if necessary for corner omissions. This also
exchanges omitted slots of the same kind when the change is used.
Orient the first common coordinate negatively, so the two signs
in order are $-1,-\sigma$. Call the remaining ordinary sign $h$.
Let $l=(-1)^t$ be the comparison sign. The [multiplier table](midpoint.md#1-signs-and-prime-powers)
shows that $\sigma l=1$ means omission of the second slot of the
specified kind, and $-1$ the first. For example, among edge omissions
$\sigma l=-1$ gives $(-1,-\sigma,0,h)$.

There are at most two labels for any $(\sigma,l)$. If two occur,
order them by relative leading sign $+1,-1$. Indeed the comparison
is determined by these signs once the ordinary signs and multipliers
of the common pair are fixed. The same argument appears in
[the prime-power enumeration](five.md#2-marked-matrices). With
just one label either relative sign is possible.

Write $A,B$ for the numbers of positive labels in $H,J$.
Use $A=0,1,2$ and $B=1,2$. This gives $1+4+1$ choices of
arrangement and leading signs in $H$ and $2+2$ in $J$, followed
by $2^5$ choices for the five signs $h$. There are 768 configurations.
For corner omissions discard those with $A\ne1$ and the same
$h$ at both members of $H$. Here both members have the same
projective row, so the [corner bound](midpoint.md#a-corner-bound)
gives $H^6<2J^2$. The [product of the common linear factors](orbit-support.md#2-a-comparison-seen-at-every-prime)
gives $J^2\le H^4/4$, a contradiction. This leaves 640 configurations.

## 2. Simultaneous regularity

Use [the signed-root sections](one-full.md#3-integral-functions-from-specified-signed-roots)
in the physical coordinates, with no column switches. For an edge
impose the selected common pair of leading signs at each row.
For a corner impose the pair and **both** possible signs relative
to the third ordinary slot. The common signs may be taken to be
$1,z$ since changing the sign of the local parameter negates all
ordinary leading signs. This gives five rows of conditions at edges
and ten at corners, valid on the entire corresponding groups of
primes.

The [driver](five_support.py) computes the first 24 reduced basis
rows, or all if fewer. Use the [dyadic argument](mixed.md#integral-functions)
at $a=8U$, $b=8V$ with shift 16 and depth limit 24, including
[division by verified linear factors](three-full.md#3-multiplicities-on-both-axes).
Try degree four first and degree six if necessary. A search at
the respective degree stops without a conclusion above 2,000 or
4,000 surviving residue pairs. Only completed exclusions or an
explicit identity as in §3 count towards the total.

| Kind | Degree 4 empty | Degree 4 isolated | Degree 6 isolated | Identity |
| --- | ---: | ---: | ---: | ---: |
| Edges | 84 | 608 | 68 | 8 |
| Corners | 352 | 274 | 14 | 0 |

## 3. The last eight configurations

For all eight the rows satisfy one of the two identities
$$
      r_b=\pm(r_c+r_d),\qquad r_a=\pm(r_c-r_d)
$$
with a common choice throughout the matrix. Hence the same relation
holds multiplicatively on the phases, by the unit normalization.
This is one of the short relations in [the endpoint argument](../endpoints/README.md#5-the-three-active-angles).

Indeed let the angles of $W_c,W_d$ be $X+Y,X-Y$, choosing halves
using $z_c,z_d$ with $z_j^2=W_j$. The sines and cosines of $X,Y$
are rational. We have $a=\sin X\cos Y$, $b=\cos X\sin Y$.
The alternatives give $b=\pm\sin(2X)$ or $a=\pm\sin(2Y)$.
Thus one of $\sin X,\sin Y$ is twice the other up to sign, and
none of the four trigonometric factors vanishes. For the smaller
absolute sine $s$, both $1-s^2,1-4s^2$ are rational squares.
Taking $x=4s^2$ gives a point with nonzero ordinate on
$y^2=x(x-1)(x-4)$, contradicting [the explicit two-isogeny
calculation for $(-5,4)$](../endpoints/descent.md#curves-with-rational-two-torsion).
Only this short elliptic calculation is needed from the separate
endpoint proof.

This completes the proof. To reproduce the finite part in the
[same arithmetic environment](two-edges.md#5-completed-exclusions)
run `python3 five_support.py`.
