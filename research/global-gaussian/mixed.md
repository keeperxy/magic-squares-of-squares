# A balanced corner and a balanced edge

**AI-generated working proof, 2026-12-27.** This is an exact,
computer-assisted calculation without a height bound. It has not
been independently reviewed. The input is the mixed column of
[the two-direction list](two-full.md#completed-finite-calculation).
All assumptions and the order of slots are as in that proof.

## Integral functions

For each matrix below, take the indicated degree in
[the two-stage section construction](two-full.md#computing-the-functions).
Both the full directions and both marked exceptional components are
imposed. Use the first indicated number of rows of the reduced integer
basis, or all rows if fewer are available. No assertion about a
maximal lattice is needed.

Write $a=8U$, $b=8V$. For the eight physical root switches $s$ and
the eight choices of relative leading signs at the two exceptions,
[the calculation](mixed.py) forms the dyadic series of each section.
The exceptional choices are grouped by simultaneous negation of
both roots in a slot as in [the one-direction proof](one-full.md#3-integral-functions-from-specified-signed-roots).
The code performs the group action on integer coefficients of the
series. For slots $j=2,3,4$ the two characters on a monomial are
the parity of the number of $y_j$ factors and the parity of the
total number of roots in that slot.

For a prescribed shift $S$ and depth $h$, keep all coefficients through
degree $N=S+h$ modulo $2^N$. To reuse the half-angle code, compute
the homogeneous parts of the product of the selected roots first
at $16U,16V$ using exact polynomial arithmetic. Divide the part of
degree $k$ by $2^k$ exactly, then multiply by the required powers
of $8U,8V$. The coefficient estimate in [the original lifting
argument](one-full.md#4-small-integer-values-and-two-variable-lifting)
makes every omitted coefficient zero modulo $2^N$.

Choose integral linear combinations $F$ with all nonconstant
coefficients divisible by $2^S$. As in that argument, the code checks
divisibility and uses integer bounds on $(F-F(0,0))/2^S$. It lifts
all possible residue pairs through depth at most $h$. Isolation of
the origin by a two-by-two minor and exact division on repeated-entry
lines are used with the same proofs.

## Additional dyadic information

For the last three matrices below, the corner omission is $b$.
The assertions here hold for products of center prime powers with
the same physical rows. Write $a=8U$, $b=8V$ and retain the
canonical column signs $(1,s_b,s_c,s_d)$. The phases $z_j$ are
as in [the half-angle note](two-edges.md#1-the-lift-and-a-congruence).
At each prime of the edge block the slots $a$ and the ordinary edge
are ordinary everywhere. Thus [the fourth-power calculation](hard-edges.md#1-a-congruence-when-the-same-slot-is-omitted)
gives $\beta_p\equiv1\pmod {16}$ there, with
$\beta_p=\pi_p/\overline{\pi_p}$, choosing $\pi_p$ with odd real part.

On Gaussian rationals $z$ of norm one that are $1\bmod4$ at two,
the quantity $\operatorname{Im}(z^2)/8$ is additive under multiplication
modulo four. Indeed $\operatorname{Re}(z^2)=1-2(\operatorname{Im} z)^2$
is $1\bmod32$. Thus modulo four,
$$
  (U,s_bV,s_c(U+V),s_d(U-V))
$$
is a linear combination of the two full rows and the corner row.
The edge terms vanish. Taking the rows modulo two shows $V$ is
even. When the rows are `----`, `-+-+`, `-0+-`, the vector
$(1,2,-1,-2)$ kills them, giving
$$
     V\equiv 2[s_c=+1] U\pmod4. \tag{1}
$$

There is one further restriction. If $U$ is odd, the physical signs
of $a,c,d$ must all agree on the corner row. Here is a proof.
Let $P$ be the product of the corner prime powers and $Q$ the product
of the edge prime powers. Writing $p=x^2+y^2$ with $x$ odd shows
that $\operatorname{Im}(\beta_p^2)/8\equiv y/2\bmod2$.
The full contributions agree modulo two in all slots and $V$ is
even. Thus odd $U$ means the weighted count
$\sum_{p\mid P,\ p\equiv5\bmod8} v_p(P)$ is odd.

At $q\mid Q$, compare the two corners by
[the linear comparison](midpoint.md#a-linear-factor-with-an-integer-quotient).
The fourth root of unity there is a square because $q\equiv1\bmod8$.
All exponents in the comparison are even except for the corner row,
where the coefficient is $\pm1$ before multiplication by the exponent
of the prime. The quadratic character of $\alpha/\bar\alpha$ in
a split residue field is the character of $N(\alpha)$. Consequently
$(P/q)=1$ at every such $q$, whence $(Q/P)=1$ by reciprocity.

Now compare $a$ with either edge at a prime $p\mid P$.
The coefficients in the exponent differences are even except
possibly on the edge row, where the difference is odd if the
compared edge is omitted. Therefore the product of the corresponding
quadratic characters over these $p$, weighted by $v_p(P)$, is either
$1$ or $(Q/P)=1$. On the other hand, the three multipliers at the
corner row are all $+1$. If the compared physical signs differ,
the comparison is an odd power of $\mathrm i$. Its weighted
character product is $-1$ by the odd count above. This contradiction
proves the restriction.

## Smaller residue classes

For $r\ge1$ use
$$
   U=u+2^r X,\qquad V=v+2^r Y
$$
in the required residue classes. The [translation](dyadic_charts.py)
uses binomial expansion on both indices of the jet. Every omitted
term still vanishes modulo $2^{S+h}$, also after the translation.
In the class at zero use the exact constant as above. Elsewhere,
after choosing the integral combinations, take $c$ to be a least
absolute residue of $F(u,v)$ modulo $2^S$. Thus $(F-c)/2^S$
has integral dyadic coefficients including the generally nonzero
constant. The same real bound applies with this $c$. The nonzero
classes must be eliminated by an empty residue set. The test for
an isolated origin is disabled there.

In a class with $v=0$ the repeated-entry line $b=0$ is still $Y=0$.
When the exact line test gives $F(a,0)=c_0$ identically, one may
subtract $c_0$ instead. Indeed $\delta=(c_0-c)/2^S$ is integral.
The bound may be increased by $|\delta|$, and division by $Y$
is then valid. This also applies if the original translation was
centered away from zero in $U$.

The first two matrices need no restrictions. For the third take
$V$ even. For the fourth take $V$ even and allow odd $U$ only if
$(s_c,s_d)=(1,-1)$. For the fifth use (1) and allow odd $U$ only
if $(s_c,s_d)=(-1,1)$. In particular $4\mid V$ throughout that
last case. The four physical choices of $(s_c,s_d)$ occur equally
often. For the fourth row this gives $64(4+4/4)=320$ charts.
For the fifth row it gives $64(8+8/4)=640$.

## Completed exclusions

Here $r=0$ denotes the whole dyadic domain. Empty and isolated
branches both contradict properness.

| Matrix | Degree | Rows used | $S$ | $h$ | $r$ | Empty | Isolated | Maximum depth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `----/--0+/-0-+/-++-` | 12 | 19 | 16 | 40 | 0 | 4 | 60 | 27 |
| `----/--0+/-0++/-+-+` | 16 | 40 | 16 | 24 | 0 | 4 | 60 | 23 |
| `----/--++/-0-+/-+-0` | 16 | 40 | 28 | 24 | 1 | 68 | 60 | 13 |
| `----/--++/-0-+/-+0-` | 16 | 41 | 36 | 24 | 2 | 260 | 60 | 15 |
| `----/--0+/-0+-/-+-+` | 16 | 41 | 36 | 24 | 3 | 580 | 60 | 17 |

This excludes all five mixed patterns. The counts are for the choices of short
vectors in this calculation. A different choice is usable if it
too certifies every branch.

Use [the same arithmetic environment](two-edges.md#5-completed-exclusions)
and run the following in this directory.

```sh
python3 mixed.py
```
