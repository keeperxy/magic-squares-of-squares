# Five balanced exceptions, all of one kind

**AI-generated working proof, 2026-12-27.** The calculations use
exact arithmetic and are unrefereed. The assumptions concern the
primitive center root $e$ and the kinds of its exceptional slots.
There is no rank hypothesis or height cutoff. The later
[six-label theorem](five-support.md) removes the extra marking
in §4. The present argument gives the additional arithmetic
distribution in §§1–2 and a smaller independent verification for
the five-prime case.

Assume that every center prime is balanced and all omitted slots are
corners, or all are edges. We use [the common comparison and its
labels](orbit-support.md#2-a-comparison-seen-at-every-prime).
Use physical signs throughout. The proof with four or fewer primes
is in [the grouped argument](orbit-support.md). Here assume there
are exactly five prime powers $p^k\parallel e$. The five labels
$(\sigma,t)$ must be distinct. Each sign $\sigma$ occurs at least
twice. Let $H$ be the product for the sign occurring twice and $J$
the product for the sign occurring three times.

## 1. The distribution of positive comparisons

Call a label positive when $\lambda=(-1)^t=+1$. Let $a,b$ count
the positive labels in $H,J$ respectively, with $a\in\{0,1,2\}$
and $b\in\{1,2\}$. At a member $B=p^k$ of $H$ we use
$\gamma=w^2=x+\mathrm i y$, where $w=u+\mathrm i v$ and
$N(w)=J$. For $t=0$ we have $B^2\mid 2uv$. Since $B$ is a power
of an odd prime, $B^2$ divides $u$ or $v$ and $B^4<J$. For $t=2$,
$B^2\mid (u-v)(u+v)$ gives $B^4<2J$. The strict bounds follow
from coprimality with the conjugate, so no coordinate or sum or
difference vanishes. For a negative label $B^4<2J^2$ and $p$ is
$1\bmod 8$, since $(w/\bar w)^4$ reduces to $-1$ there. When
both negative labels occur, the square of their product divides
$x^2-y^2$ and is strictly smaller than $J^2$. The same bounds hold
with $H,J$ exchanged. Thus
$$
\begin{array}{c|c@{\qquad}c|c}
 a&H^4\text{ below}&b&J^4\text{ below}\\ \hline
 0&J^4&1&2H^5\\
 1&4J^3&2&4H^4\\
 2&2J^2&&
\end{array}
$$

* For $a=2$, $H^8<4J^4<8H^5$, impossible.
* For $b=2$ and $a=1$, $H^4<4J^3<4(\sqrt2 H)^3$, which gives
  $H<12$.
* For $b=2$ and $a=0$, the product of the two odd negative-label
  quotients in $H$ is less than $J^2/H^2<2$. Thus both are one.
  This makes $x-y,x+y$ positive squares by reduction modulo four.
  The [right-triangle argument](orbit-support.md#2-a-comparison-seen-at-every-prime)
  rules this out.
* For $a=b=1$, $H^{16}<4^4J^{12}<2^{11}H^{15}$ gives $H<2048$
  and $J<16384$. The positive member of $J$ has fourth power
  below $2H<4096$, so it is 5. The positive member of $H$ has
  fourth power below 32768, so it must be 13 by coprimality
  and splitting. Hence $J>13^4/2>14280$ and $H>1834$ by
  $14280^4>2\cdot1834^5$. The negative member of $H$ is
  $1\bmod8$ and lies strictly between $1834/13$ and $2048/13$.
  The only candidates 145 and 153 both fail to be powers of a
  single split prime.

Consequently $a=0,b=1$. Write $J=QR$ where $Q$ is the positive
member. We have
$$
               H<J,\qquad Q^4<2H . \tag{1}
$$

## 2. Marked matrices

Write $c=a+b,d=a-b$ again for the two edge slots, using $a,b$ as
offsets from now on. In the multiplier table the two omitted slots
of one kind give opposite products of the common comparison
multipliers. Thus the two members of $H$ and $Q$ all omit the
same slot. The two members of $R$ omit the other one.
Using the exchange symmetries we may take the former slot to be
$c$ in the edge case or $a$ in the corner case. This gives
$\sigma_H=+1$, $\sigma_J=-1$. Orient the first of the two
common slots negatively. The physical matrices in order
$H_1,H_2,Q,R_1,R_2$ are
$$
  \begin{pmatrix}
  -1&-1&0&h\\ -1&-1&0&g\\ -1&1&0&q\\
  -1&1&j&0\\ -1&1&k&0
  \end{pmatrix},\qquad
  \begin{pmatrix}
  0&h&-1&-1\\ 0&g&-1&-1\\ 0&q&-1&1\\
  j&0&-1&1\\ k&0&-1&1
  \end{pmatrix}.
$$
Every variable in the matrices is a sign.

For corners one has $h\ne g$ and $j\ne k$. If $h=g$, the
[corner bound](midpoint.md#a-corner-bound) uses the same
second difference at both primes and gives $H^6<2J^2$.
Squaring and using $J^4<2H^5$ is impossible. If $j=k$, similarly
$R^6<2(HQ)^2$. By (1), $H^4<2Q^8<8H^2$, impossible again.

Order the two members of $H$ so that the product of the two
common leading signs is $+1,-1$ respectively. This is possible
because the labels $t$ in the two rows are distinct and the
leading ratio from [the grouping proof](orbit-support.md#1-grouping-primes)
depends only on those two signs once the ordinary Gaussian signs
and multipliers of the common pair are fixed. Apply the same rule
to $R$. No leading sign is prescribed at $Q$.

There are therefore 32 edge matrices with two markings each and
eight corner matrices with $2\cdot 2^5=64$ markings each.
The extra factor $2^5$ comes from the third unit-magnitude slot at
every corner. The enumeration does not quotient by any further
column switches.

## 3. Finite exclusion

Use the [signed-root construction](one-full.md#3-integral-functions-from-specified-signed-roots)
with all five marked rows. These are physical matrices, so all four
column switches are fixed at $+1$. The simultaneous sign changes of
both roots in a slot serve only to share a basis between equivalent
sets of markings. The [driver](five.py) keeps precisely those markings
meeting the ordering conditions in §2 and uses the first 24 reduced
integer rows. It applies the [mixed lifting algorithm](mixed.md#integral-functions)
with $a=8U$, $b=8V$, shift 16 and depth limit 24. The series are
computed through degree 40. Only the first seven lifting levels are
needed.

| Omissions | Degree | Empty | Isolated origin | Maximum depth |
| --- | ---: | ---: | ---: | ---: |
| Edges | 6 | 0 | 64 | 7 |
| Corners | 4 | 64 | 448 | 1 |

Every marking thus contradicts properness. Together with the grouped
argument this proves the following.

**Theorem.** If every center prime is balanced and all omitted slots
are of one kind, the primitive center root has at least **six distinct
prime divisors**.

The step from five to six counts primes. Its proof uses the prime
power property in §1. The earlier conclusion that at least five
distinct labels are needed applies to arbitrary blocks.

Use the [same arithmetic environment](two-edges.md#5-completed-exclusions)
and run `python3 five.py` in this directory.

## 4. A version for composite blocks

There is also a support statement with slightly more marking.
Keep the full marked midpoint orbit as in [the grouped theorem](orbit-support.md).
When the common comparison is positive, also retain the fourth root
of unity given by $w/\bar w$ at the chosen prime, as in
[the first refinement](coherent.md). Here the common comparison has
only even exponent differences on the direction rows. The
refinement asks for no extra sign at a negative comparison. At least
six distinct labels of this refined kind are necessary.

Indeed, with at most five labels, the grouped theorem requires five
different coarse comparisons $(\sigma,t)$. Thus each coarse label
determines a full marked orbit and, when positive, one choice of
the fourth root on the half power. Take $B$ to be the product of all
prime powers in its label. For $t=0$ the additional choice puts
$B^2$ into a single factor $u$ or $v$ and for $t=2$ into one of
$u-v,u+v$. This follows by lifting the four distinct roots of
unity at odd primes. The bounds in §1 therefore still hold.
In the small range for $a=b=1$ the first two blocks must still
be 5 and 13, since products of split primes with multiplicities
are at least 25 if composite. The candidates 145 and 153 for the
negative block either contain 5 again or have an inert factor.
The corner bounds multiply as in the grouped theorem. All the
remaining sign and section calculations use only the shared
marked orbit of each block, so they give the same contradiction.
