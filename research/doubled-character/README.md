# The Gaussian character with absolute coefficients 1, 1, 2, 4

**Research notes, 2026-12-27.** AI-generated and unrefereed.
The full exclusion remains open. Both signs are excluded when the
two unit coefficients occupy both corners or both edges. A
[quartic descent](quartic.md) excludes a further mixed case,
covering five of eight placements with signs, with no bound on
heights or prime support. For the remaining cases we give necessary conditions
on **each row separately**, allowing any number of primes in all
other rows.
In particular this character requires at least **thirteen distinct primes**
in the primitive center root and **total normalized width at least
twenty-one**. See [the results table](#6-what-remains).

Christopher D. Long's [short-relation argument][long] treats
$(1,1,1,1)$, $(0,1,1,1)$ and $(0,1,1,2)$ at the linked revision.
We use the same normalized rational phases. For $(1,1,2,4)$ the
two-variable determinant below leads to different curves. The
[existing four-row calculation](../rank-three/proof.md#6-multiplicative-relations-used-in-the-census)
chooses one local root on each selected width-two row in its last cases. The
[missing-residue calculation](branches.md) here does not make that
assumption.

## 1. Orientation and the four possible rows

Use the [signed phase construction](../three-term-characters/README.md#1-conventions-and-common-angle).
The four normalized offsets are $a,b,a+b,a-b$ with the first two called
corners. Each is the imaginary part of a square on the rational unit
circle, with real part $1\bmod 32$ and imaginary part $0\bmod 8$.
They are nonzero and distinct in absolute value. As in
[Long's reduction from valuations to angles][long], the normalization
implies that trivial Gaussian valuations give product one. Invert phases
as needed and put the character in the form
$$
                         ABC^2=D^4.                          \tag{1}
$$
Call $A,B$ the pair. The signs of the imaginary parts now have to be
accounted for in the two linear equations.

At any prime in a primitive center root the four valuations, divided
by their gcd, have a common maximum absolute value attained at least
three times by the [local index argument](../width-six/README.md#1-four-signed-phases).
In (1) **only $D$ can be exceptional**. Otherwise the three summands on
the left have total magnitude strictly below four times the maximum.
The full row is therefore constant up to sign. If $D$ is exceptional,
orient the row to make the $C$ entry positive. Adding the first three
weighted signs gives $0$ or $2$ in units of the maximum. Thus all rows
after division and orientation are among
$$
 \begin{array}{c|rrrr}
    & A&B&C&D\\\hline
 F&1&1&1&1\\
 G&-1&-1&1&0\\
 P&2&-2&2&1\\
 Q&-2&2&2&1
 \end{array}                                                 \tag{2}
$$
and each can occur with arbitrary multiplicity in this necessary
condition. In particular every placement has normalized widths contained
in $(2,2,1,1)$ after grouping rows. A proof for four **individual**
primes based on a choice of one residue root at each prime would need
a further argument to allow different choices in the same row.

## 2. A two-variable equation

Use physical symmetries and a choice of signs for the offsets to order
the slots as in the table. The first column describes the corners.
Multiply individual phases by $-1$ where necessary to give the indicated
offsets. If this reverses the sign of (1), multiply $B$ by $-1$ once
more. The displayed $B$ offset thus has a free sign $\epsilon$. The
modified phases still satisfy (1), are squares on the rational circle
and have real parts $\pm1\bmod32$. Their names will be unchanged.

| Corners | $\Im A$ | $\Im B$ | $\Im C$ | $\Im D$ |
|---|---|---|---|---|
| $A,B$ | $a$ | $\epsilon b$ | $a+b$ | $a-b$ |
| $C,D$ | $a+b$ | $\epsilon(a-b)$ | $a$ | $b$ |
| $A,C$ | $a$ | $\epsilon(a+b)$ | $b$ | $a-b$ |
| $A,D$ | $a$ | $\epsilon(a+b)$ | $a-b$ | $b$ |

In the mixed cases choose $A$ to be the corner of the pair. In every
case one can interchange edge roles by negating one corner offset. The
sign convention above allows precisely such changes.

Write $U=AC/D^2=x+ir$ and $V=D/C=y+is$. Then
$$
       A=EU,\qquad B=E/U,\qquad C=E/V^2,\qquad D=E/V,
       \qquad E=DV .
$$
Both $U,V$ are squares on the rational circle. Neither has a zero
coordinate, since $U^2=A/B$ and $V=D/C$, and their real parts are odd
at 2. In particular
$$
 u=\frac{1-x}{2},\quad 1-u=\frac{1+x}{2},\quad
 T=\frac{1-u}{u},\quad T+1=\frac1u
$$
are nonzero squares. One of $u,1-u$ is divisible by 16 and the other
is a unit at 2, giving $|v_2(T)|\ge4$.

Define $(l,m,n,k)$ by
$$
 \Im(A+B)=l\Im C+m\Im D,\qquad
 \Im(A-B)=n\Im C+k\Im D .
$$
Taking the determinant of the resulting homogeneous linear equations
in $\Im E,\Re E$ gives
$$
 r\{2x-l(2y^2-1)-my\}
 +s\{(2ny+k)x+(lk-mn)/2\}=0 .                          \tag{3}
$$
For example the first row of the linear system is
$(2x-l(2y^2-1)-my,(2ly+m)s)$ and the second is
$(-n(2y^2-1)-ky,2r+(2ny+k)s)$. Dividing the determinant by two gives
(3). The following table specifies all the equations.

| Corners | $\epsilon=+1$ | $\epsilon=-1$ |
|---|---|---|
| $A,B$ | $(1,0,0,1)$ | $(0,1,1,0)$ |
| $C,D$ | $(2,0,0,2)$ | $(0,2,2,0)$ |
| $A,C$ | $(3,2,-1,0)$ | $(-1,0,3,2)$ |
| $A,D$ | $(2,3,0,-1)$ | $(0,-1,2,3)$ |

## 3. Pair on corners, positive sign

For $l=k=1$, $m=n=0$, (3) becomes
$$
               2rs^2+(x+1/2)s+r(2x-1)=0 .
$$
Four times its discriminant is
$$
 64x^3-28x^2-60x+33
   =9-152u+656u^2-512u^3 .
$$
This must be a square. Multiplication by the square $(T+1)^3$ gives
$9T^3-125T^2+379T+1$ square, contrary to the
[cubic-field obstruction](cubic.md).

## 4. Pair on edges, positive sign

For $l=k=2$, $m=n=0$, (3) reduces to
$$
              2rs^2+(1+x)s+r(x-1)=0 .
$$
The discriminant is $(1+x)(8x^2-15x+9)=4(1-u)(16u^2-u+1)$.
Thus $16u^2-u+1$ is a square. Multiplying by $T(T+1)^2$ gives a
point with abscissa $T$ on
$$
                  Y^2=X(X^2+X+16).                         \tag{4}
$$
Here are details of the rank and torsion check.

Apply [2-isogeny descent][yu] as in the
[project's elliptic calculations](../three-term-characters/elliptic.md#1-curves-with-a-rational-point-of-order-two).
For coefficients $(A,B)$ in $Y^2=X(X^2+AX+B)$ the possible abscissa
classes are signed squarefree divisors $b$ of $B$ with
$N^2=bR^4+AR^2S^2+(B/b)S^4$ for coprime integers $R,S$.
The product of the image sizes for the curve and its dual equals
$4\cdot2^{\mathrm{rank}}$.

* On (4) only positive classes occur. For $b=2$ an odd $R$ gives
  $2,3$ or $6\bmod8$. For $R=2r$ and $S$ odd, divide by four.
  The result $8r^4+r^2S^2+2S^4$ again gives $2,3$ or $6\bmod8$.
* On the dual $(-2,-63)$ the class $-1$ requires
  $-R^4-2R^2S^2+63S^4$ square. This is $3\bmod4$ when one input
  is even, $12\bmod16$ when both are odd. Its exclusion leaves at
  most four classes since the image is a subgroup of the eight
  classes generated by $-1,3,7$.

Thus the rank is zero. Good reduction at 5 and 11 gives eight points
at each prime by direct enumeration. Rational torsion has order
dividing eight and there is only one nonidentity point of order two.
The point $(4,12)$ doubles to $(0,0)$. A half of either point with
abscissa 4 would require
$(X^2-16)^2=16X(X^2+X+16)$, so $X+16/X$ would be $20$ or $-4$.
Neither gives rational $X$. This leaves only the four points generated
by $(4,12)$. The only positive abscissa 4 violates $|v_2(T)|\ge4$.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#from-prime-valuations-to-angles
[yu]: https://www.math.kent.edu/~yu/research/comp.pdf#page=3

## 5. Pair on edges, negative sign

For $m=n=2$, $l=k=0$, (3) reads
$$
               r(x-y)+s(2xy-1)=0 .
$$
Put $t=r/(xs)$ and $p=s^2$. Then $t=2$ would give $2x^2=1$,
impossible. The identities
$$
 x^{-2}=1+t^2p,\qquad (2-t)xy=1-tx^2
$$
give, by squaring the second and using $y^2=1-p$,
$$
 (2t^4-4t^3+4t^2)p^2
 +(-t^4+2t^3-t^2-4t+4)p+2t-3=0.
$$
Its discriminant is $(t-2)^2(t^6+2t^4-4t^3+9t^2-4t+4)$.
Thus $t$ is an abscissa on the [genus-two curve](sextic.md).

At 7, $U$ is $\pm1$ in the residue field. Indeed in (2) the row
combination $A+C-2D$ is always even. Before multiplying phases by
signs the bases of these exponents are themselves squares on the
rational circle, so $U$ is a fourth power up to sign. Reduction at
the inert prime 7 gives the norm-one group of order eight. Also $V$
is a square and reduces to one of $\pm1,\pm i$. The equation excludes
$y=0\bmod7$, so $r,s$ both vanish modulo 7. Thus $x,y$ are
$\pm1\bmod49$ since their squares are $1\bmod49$.

If the signs agree then $1/t=x(x-y)/(1-2xy)$ has valuation at least
two at 7. If they differ, $t\equiv3/2\bmod7$. The
[genus-two lemma](sextic.md) leaves only $t=3/2$ itself. Substitution
gives $p(90p-41)=0$, which admits no nonzero rational square $p$.

## 6. What remains

The [principal-part calculation](branches.md), its
[extension retaining the phase $D$](cover.md), the
[four-root refinement](fourth.md) and the
[joint residue calculation](joint.md) force all four fourth roots
of unity to occur for specified expressions in each of $P,G,Q$.
The extra sign $\sigma$ is defined by
$U=\sigma(W_P/W_Q)^2$, where $W_P,W_Q$ are the group phases from
(2). Equivalently $x\equiv\sigma\pmod {32}$.

| Corners | $\epsilon$ | $\sigma$ | Result or minimum numbers of primes in $(F,G,P,Q)$ | Minimum distinct primes | Minimum sum of normalized widths |
|---|---:|---:|---|---:|---:|
| $A,B$ | $+$ | either | Excluded by the [cubic lemma](cubic.md) | | |
| $C,D$ | $+$ | either | Excluded by (4) | | |
| $C,D$ | $-$ | either | Excluded by the [genus-two lemma](sextic.md) | | |
| $A,B$ | $-$ | either | Excluded by the [Prym descent](prym.md) | | |
| $A,C$ | either | either | $(1,4,4,4)$ | 13 | 21 |
| $A,D$ | $+$ | either | Excluded by the [quartic descent](quartic.md) | | |
| $A,D$ | $-$ | either | $(2,4,4,4)$ | 14 | 22 |

The [calculation for the full row](full.md) forces at least one
prime in $F$. In the last case [a further factorization](split.md)
forces a second prime there. The table requires no separate
exclusions of systems with fewer than four rows. Each prime counts once
in the penultimate column and has weight $1,1,2,2$ respectively in
the last.

From the repository root, verify the lists of integer witnesses with
Python 3.11 or newer and its standard library.

```sh
python3 -B research/doubled-character/verify.py
python3 -B research/doubled-character/joint.py
python3 -B research/doubled-character/split.py
```

The [Prym descent](prym.md) for $A,B$ with $\epsilon=-1$ uses a
genus-six double cover of a genus-two curve. The [quartic descent](quartic.md)
for $A,D$ with $\epsilon=+1$ uses a genus-three curve with a rational
point of order two on its Jacobian. Their independent finite checks
require PARI/GP 2.19.0 or later.

```sh
gp -fq -s 64M research/doubled-character/prym-check.gp
gp -fq -s 128M research/doubled-character/quartic-check.gp
```

The [genus-two calculation at 7](sextic.md) can also be reproduced
with SymPy by running `python3 -B research/doubled-character/p7.py`.

Even without these two descents, the integer witnesses in the
first Python check give $(1,2,3,3)$ in the former case and
$(1,4,4,4)$ in the latter for $\sigma=+1$, with $\sigma=-1$
excluded at 2 in the latter. That check also gives $(1,2,4,2)$
or $(1,4,2,4)$ for $A,C$, and $(1,2,4,2)$ or $(1,2,2,4)$ for
$A,D$ with $\epsilon=-1$. Thus the weaker uniform bounds of
nine primes and width fifteen require neither descent nor the joint
calculation. The bounds of thirteen and twenty-one use the Prym
descent and the joint calculation. The three remaining mixed cases
with all forced residues present remain open.
