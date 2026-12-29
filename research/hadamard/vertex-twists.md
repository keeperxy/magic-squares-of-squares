# A uniform rank test over the real quadratic field

**2026-12-29. Proposed proof, AI-generated and unrefereed.**

The [calculation for denominator five](vertex-five.md) uses a
rank-one curve over $F=\mathbb Q(\sqrt2)$. The local argument
works on an entire family of twists. This gives another test when
a number of vertices have the same square class. It does not give
an upper bound on the ranks of the twists.

## 1. Uniqueness in one residue disk

Write $\lambda=\sqrt2$. Take any $c\in F$ that is a unit at the
inert prime 3, and put
$$
 E_c:\quad Y^2=(X^2-2c^2)(X-c).
$$
Consider rational numbers $v$ divisible by 3 in $\mathbb Z_3$
with
$$
     1-v^2\in\mathbb Q^{\times2},\qquad
     (1+\lambda v)/c\in F^{\times2}.                          \tag{1}
$$
**One such number requires rank at least one over $F$.
Two distinct such numbers require rank at least two.**
In particular each rank-one twist allows at most one $v$ in (1).

Indeed $X=-\lambda c v$ gives a point $P$ since
$$
         (X^2-2c^2)(X-c)=2c^3(1-v^2)(1+\lambda v).
$$
The cubic $f(X)$ has distinct roots modulo 3 and $Y(P)$ is a
unit. The duplication formula reads
$$
 X(2P)=c-2X+\frac{f'(X)^2}{4f(X)}
       =\frac{3c}{2}-\frac X2+O(X^2)
       \quad\text{at }X=0.
$$
This series is integral at 3. Thus
$X(2P)-X(P)\equiv3c/2\bmod9$. The reduction of $2P$ is
$-P$ since they have the same reduced abscissa and the reduction
of $P$ is finite. With $t=-X/Y$ at infinity we obtain
$$
 t(3P)\equiv-\frac{3c}{4Y(P)}\pmod9.                          \tag{2}
$$
Here we expanded $X(-P+S)=X(P)-2Y(P)t(S)+O(t(S)^2)$ at $S=O$.
The expansion follows from the chord law and is integral at 3.

For a nonidentity point $S$ in the reduction kernel take the line
in $\mathbf F_9$ over $\mathbf F_3$ spanned by the leading residue
of $t(S)$. Multiplication by any nonzero integer preserves the line.
Indeed the formal group has integral coefficients, and inversion
negates $t$, so $t([j]S)=j t(S)+O(t(S)^3)$. This preserves the
line for $3\nmid j$ and also for $j=3$, when the valuation increases
by exactly one. This proves torsion-freeness of the kernel as well.
Hence (2) gives a point of infinite order.

If $v'$ is a second solution, choose the sign of the ordinate of
$P'$ so that it reduces to $P$. Then $S=P'-P$ is in the kernel.
If the rank is one and $v'\ne v$, some nonzero multiples of $S$
and $3P$ agree, after clearing torsion. Their leading residues
therefore span the same line. But
$$
       v'-v=-\frac{2Y(P)}{\lambda c}t(S)+O(t(S)^2).
$$
By (2) its leading residue lies on the line spanned by
$1/(2\lambda)$, which intersects $\mathbf F_3$ only in zero.
This contradicts rationality of $v'-v$ and proves the test.

## 2. A finite list for a common square class

Consider any primitive circle triples $a^2+b^2=n^2$ with $n>0$
and $ab\ne0$. Fix two positive squarefree integers $d,D$ and
require $n=d r^2$, $|a^2-b^2|=D s^2$ for integers $r,s$.
Choose $m$ among $a,b$ divisible by 3, unique since $3\nmid n$
and a sum of two unit squares is not a square modulo 3.
Then $v=m/n$ satisfies
$$
               n^2-2m^2=\epsilon D s^2,\qquad
               \epsilon D\equiv1\pmod3,\quad \epsilon=\pm1.
$$
In particular the sign is determined by $D$. Both $n$ and $D$
are odd. As in the [factorization for five](vertex-five.md#2-a-curve-over-the-real-quadratic-field),
the factors $n\pm\lambda m$ are coprime in the norm Euclidean
ring $\mathbb Z[\lambda]$. Every prime dividing $D$ splits.
For each such prime choose one prime above it, with generator
$\pi$ of positive norm, possible since $1+\lambda$ has norm $-1$.
There are at most the following twists to consider, up to changing
the sign of $m$.
$$
 c=
 \begin{cases}
     d\prod\pi & \epsilon=+1,\\
     \pm d(1+\lambda)\prod\pi & \epsilon=-1.
 \end{cases}
$$
In the first case choose totally positive generators.
Indeed the product supplies exactly the odd valuations in
$n+\lambda m$. The quotient after removing the square factors is
a unit, and every totally positive unit is a square. The factor
$d$ accounts for division by $n$. These choices give (1) and
$c$ is a unit at 3. Conjugate choices represent the same
test with $v$ negated. Replacing $c$ by $c$ times a square gives
an isomorphic curve by scaling $X,Y$ by a square and a cube.

For $D>1$ this gives at most $2^{\omega(D)-1}$ choices for
$\epsilon=+1$ and at most $2^{\omega(D)}$ for $\epsilon=-1$,
where $\omega$ counts distinct prime factors. If all the twists
have rank at most one, the number of distinct unordered pairs
$\{|a|/n,|b|/n\}$ is bounded by the same count. Each allowed
$v$ determines one pair.

For a grid, use the common $d=d_0$ and take $D$ to be the
squarefree part of the outer product $L$. This tests exactly
the vertices with $|K|/L$ square in the
[rank argument](vertex-ranks.md). Their unordered absolute pairs
are all distinct. More generally one may apply the test separately
to every square class of $|K|$.

## 3. Using both other residues

The [formal logarithm argument](prime-twists.md#2-uniqueness-on-the-other-two-residue-disks)
proves the same uniqueness result when $v\equiv\pm1\bmod3$,
with the two residues taken together. The norm of $c$ modulo
three distinguishes this case from §1. We can therefore always
take $m$ to be the smaller leg in absolute value, so that
$n^2-2m^2>0$. This gives the improved count
$2^{\omega(D)-1}$ for every $D>1$ if all the corresponding
positive-norm twists have rank at most one.

For $D$ prime and $7\bmod8$, the
[prime twist theorem](prime-twists.md) supplies the required rank
bound under a matrix condition on $d$. In particular the condition
is automatic if $d$ has no prime divisor that is $1\bmod8$.
