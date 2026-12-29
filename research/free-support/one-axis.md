# Four arbitrary center primes and one square axial product

**2026-12-29. Proposed AI-generated proof, unrefereed.** This uses
the [graph section calculation](intermediate.md) and the same
inputs as there. The result on computable curves is independent
of a low-genus classification. Finiteness on those curves uses
Carlson and Faltings and is ineffective.

## 1. Statement

Consider primitive proper grids whose center root $e$ has at most
four distinct prime factors. Suppose the root gcds on the two
outer progressions with midpoints $1\pm a$ are squares, using
$a,b$ interchangeably with reversal of the difference slot.
Call directions with opposite signs in $c,d$ matching. Use the
nearest directions and lifted signs from
[the graph construction](intermediate.md#2-a-lifted-graph-and-its-local-orders),
now using the single axial cover for $a$. All central indices
and prime exponents are allowed.

**Theorem.** In any sequence with $e\to\infty$, eventually there
are exactly four primes and each normalized absolute index tends
to one. The nearest directions must eventually have one of the
following two patterns. Write $w_p=k\log p/\log e$ for
$p^k\parallel e$. The weights approach the indicated values.

* The four different nonmatching directions, each of weight $1/4$.
* Three directions of the same parity. Both nonmatching ones
  occur, each with a single prime of weight $1/3$. The third
  is matching and has two primes of weight $1/6$ each with
  opposite axial signs.

For any fixed positive rational tolerance, violations lie on a
computable finite list of proper curves and points. In particular
there are only finitely many primitive grids under these hypotheses
if the nearest directions have rank four. Indeed the four nonmatching
directions all satisfy $n_c=n_d$. The conclusion also applies if
a nearest direction is ambiguous because of a zero index, since
that already violates the convergence for any tolerance below one.
The [interpolation argument](singleton-interpolation.md) then
reduces both limiting patterns to fixed proper curves and points.

## 2. Costs on one axial cover

Use the [section inequality](intermediate.md#3-section-inequality)
on the single cover. Both its proof and the orbit size bound of
four are unchanged, since the argument for the integral charts
is separate on each axis. Formal copies of a nonmatching direction
always have equal weight and are marked together. Let $M_0$ be
the full matrix of [the one-axis rule](axial-boundary.md#4-a-criterion-for-arbitrary-sets-of-full-directions),
before removing any labels. For endpoint weights $x,y$ and
linear interpolation the normalized square is
$$
     Q/8=-\|x\|^2-\|y\|^2+\tfrac12x^{\mathsf T} M_0 y .
$$
Choose one nearest endpoint per mark, either one for a midpoint.
The cost of forcing a zero on the interval at distance $1-t$
from an endpoint of weight $X$ and distance $1+t$ from the
other of weight $Y$ is at most
$$
                   (X+RY)^2/(4R),\qquad R=(1-t)/(1+t).
$$
This is [the same energy calculation](intermediate.md#4-a-cost-per-chosen-point)
after normalizing the divisor square by eight.
At $R=0$ require $X=0$ with no additional cost. Each mark on an
interval is charged once, even if its nearest label has two formal
copies.

## 3. Separating all other patterns

Write $u\ge v$ for the numbers of distinct nearest labels on
the two sides, counting formal copies. Thus $u+v\le8$ and
$u\le6$ since there are only two nonmatching directions per
parity and at most four marks. Start with zero weight on the
nearest labels. As in [the two-axis proof](intermediate.md#5-all-patterns-except-three-doubled-directions)
we aim for positive square after imposing zeros on all marks.

**If $u=6$**, all four marks lie on the first side. Two are
nonmatching and the other two select distinct matching labels.
Use weight two on the missing labels and half the sum of their
rows on the second side. This gives normalized square one if
the missing labels are in different directions and zero if
they are in the same direction. Assign weight $R$ to each
nearest label, including both copies for a nonmatching mark.
Per mark the gain is at least $7R/2-R^2$, since the opposite
weights sum to eight and are between $1/2$ and $3/2$. The
cost is at most $25R/16$. This gives strict positivity except
for the second pattern of §1 with all marks exactly at vertices.

**If $u=5$**, use $3/2$ on the three available first-side
labels and one on the $8-v$ others. For $v=0$ the starting
value is $13/4$ and the costs sum to at most one. Otherwise
exactly three marks are on the first side, two nonmatching
and one matching. The single other mark gives $v=1$ or $2$.
The sum of available matrix entries is at least 20 for $v=1$
and equals 18 for $v=2$ since the latter removes a nonmatching
direction. Thus the starting value is at least $3/4$. Give
each first-side marked label weight $R$. The gain per mark is
at least $5R/2-R^2$ since the available second-side row sum is
at least five. Its cost is at most $R$. The one other mark
costs at most $9/16$, so the square is positive.

**If $u\le4$**, give weight one to each available label.
For $u+v\le5$ the starting value is at least two by
$$
             -(8-u)-(8-v)+\big((8-u)(8-v)-v\big)/2 .
$$
For $(u,v)=(4,2),(3,3)$ this lower bound is one. For $(4,3)$
the first side consists of two nonmatching marks, so the sum
of available entries is 20 and the value is one. In all these
cases an unchanged mark costs at most $1/4$. When the starting
value is one, some mark is unique in its nearest label, since
if all were repeated there would be at most four nearest labels.
Give that mark weight $R/2$ on its nearest label or both copies.
The gain is at least $3R/4-R^2/4$ from at least three available
entries counted with multiplicity in its row or column.
Its cost is at most $9R/16$. Thus the net loss from that mark
is at most $1/16$, and the result is strictly positive.

For $(4,4)$ all four marks are nonmatching, one in each
nonmatching direction. The initial weights give zero square.
Put $R/2$ at both copies per mark. The gain per mark is at
least $2(R-R^2/4)$, since each copy sees four available
labels and the cross terms of the increases are nonnegative.
The cost is at most $9R/16$. This gives positivity except
for the first pattern of §1 with all marks exactly at vertices.

## 4. Weights at equality

In each remaining pattern the linear variation of the normalized
square with the four marked weights has strictly positive
coefficients. In the first pattern these are four on each mark,
counting the two copies. In the second they are eight on each
nonmatching mark and four on each matching mark. Thus unless
the mass vector is proportional to the indicated coefficient
vector, a small perturbation gives positive square and negative
integral against the measure, as in
[the weight argument](intermediate.md#6-the-limiting-weights).
The same compactness and rational section argument proves §1.
