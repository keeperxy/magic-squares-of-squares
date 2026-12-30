# The cube reference and a rank test with fixed axis

**Proposed proof, 2026-12-30. AI-generated research, unrefereed.**

The [variable-denominator theorem](variable-denominators.md)
leaves ordinary and cube reference signatures. The cube signature
has its own reference parameter on the aligned curves. As in the
ordinary case, a parameter of a proper grid in the same class
forces **rank at least two**. This criterion applies to both
signs separately and to both the real quadratic and quartic fields
specified below.

**Finite consequence.** Of the 1,593 normalized primitive triples
$1<n\le10\,000$ in the [joint calculation](joint-aligned.md),
1,327 pass the sufficient test in §4, including every triple with
$1<n<137$. The count is by triple, with
$A\equiv1\bmod4$ and $B>0$, so a denominator may occur more
than once. If a proper primitive grid has any one of these
1,327 triples as a vertex, the signature and the selected axis
specify **one** reference parameter. For this reference, each
sign must satisfy both rank bounds of §1. The dimension test
uses only integer arithmetic. It does not compute the ranks.

## 1. Rank conditions without a square norm

Use $U=(A+\mathrm iB)/n$, $K=A^2-B^2$, $J=-K$,
$h_\epsilon=-4AB+\epsilon n^2$, $d_\epsilon=5n^2-8\epsilon AB$
as in [the affine calculation](affine-aligned.md). Take a fixed
signed squarefree $\lambda\equiv1\bmod8$. For normalized coprime
parameters $(m,l)$, $m$ odd and $4\mid l$, require for each sign
$$
 A_\epsilon=J(m^2-l^2)+(h_\epsilon+n\sqrt{d_\epsilon})ml,\qquad
 N(A_\epsilon)\in\lambda\mathbf Q^{\times2}.
$$
Write
$$
 j_\epsilon=JA_\epsilon,\qquad
 \xi_\epsilon=A_\epsilon/(m^2+l^2),\qquad
 t=-ml/(J(m^2-l^2)).
$$
The value $t$ distinguishes the normalized ratios $l/m$. For
$t\ne0$ the other root of the quadratic corresponds to a rotation.

For two distinct ratios, fix a sign.

* If the two $[j_\epsilon]$ agree over $F=\mathbf Q(\sqrt{d_\epsilon})$,
  then the curve $E_{\lambda j_\epsilon}$ of the
  [two-quartic criterion](uniform-aligned.md) has rank at least two
  over $F(\mathrm i)$.
* If the two $[\xi_\epsilon]$ agree over $F$, then over $F$
  the curve
  $$
           y^2=x^3-\xi_\epsilon^2(J^2+\alpha^2)x,\qquad
             \alpha=(h_\epsilon+n\sqrt{d_\epsilon})/2
  $$
  has rank at least two.

For the first assertion take the notation $p,q,q',b$ of the
two-quartic criterion. Fix the representative $j_\epsilon$ of
one parameter and use $\lambda j_\epsilon$ for the curve.
At **both** parameters
$j_\epsilon(1-pt)(1-bt)$ is square over $F(\mathrm i)$ by the
same identity as in that proof. Now $(1-qt)(1-q't)$ has class
$\lambda$, so multiplication by the extra $\lambda$ makes the
entire radicand square. The coefficient $\lambda j_\epsilon$ is
still one modulo eight. This gives exactly the points, four
independent local classes and formal-group comparison of
[§§1–3 there](uniform-aligned.md#1-the-points).

For the second assertion, use the
[one-quartic proof](one-aligned.md#proof) with $L_0$ equal to the
first value of $\xi_\epsilon$. The point formulas require only
that both ratios $\xi_\epsilon/L_0$ be square in $F$. The rest
of the argument uses $\xi_\epsilon\equiv J\bmod8$ and
$\rho\equiv\alpha\bmod8$ as before. In particular no rational
representative of $[\xi_\epsilon]$ is needed.

## 2. A third reference parameter

Take
$$
   U=w^3,\qquad w=(A_0+\mathrm iB_0)/n_0,\qquad
   K_0=A_0^2-B_0^2,\qquad n_0>1,
$$
with $w$ in lowest terms, of norm one, $A_0$ odd. This uses a
rational cube root $w$ without assuming it is another vertex. Then
$n=n_0^3$ and $K=K_0(4K_0^2-3n_0^4)$. Indeed at every prime
of $n_0$, the numerator of $w$ is a unit in one split
component, and $\Re(U^2)=\Re((w^2)^3)$.

Set $(m,l)=(A_0,B_0)$. Writing $C+\mathrm iD=(m+\mathrm il)/(m-\mathrm il)$
we have
$$
 C+\mathrm iD=w^2,\quad V=U/(C+\mathrm iD)^2=w^{-1},\quad
 X=\Re(UV)=K_0/n_0^2,\quad Y=\Re(U/V)=2X^2-1 .
$$
Thus $X-\epsilon CD=X(A_0-\epsilon B_0)^2/n_0^2$. By direct
substitution in the norm this gives
$$
             N(A_\epsilon)=K K_0 n^2(A_0-\epsilon B_0)^2 .
$$
This is the reference for $\lambda$ the signed squarefree
part of $K/K_0$.

No proper grid realizes this parameter. Indeed the
[reference exclusion](uniform-aligned.md#5-neither-reference-point-can-occur-in-a-proper-grid)
uses just $Y=2X^2-1$ and the fact that $1-X^2$ is a nonzero
square, here $(2A_0B_0/n_0^2)^2$. Substituting in the same two
conics therefore again gives either a zero offset or a solution
of $v^2+v=u^3-u^2$ with $u=1-X^2$ strictly between zero and one,
both impossible.

## 3. Comparing with the three small cube references

Use the [reference signatures (R)](variable-denominators.md).
In its last two rows take $w$ in §2 to be the inverse of the
base there. Both rows give $[\ell]=[K_0]$ for the signed outer
product. The selected axis $\Lambda$ carries the whole odd-order
support $S$ of $L$, so $y_q=1$ for every $q\in S$ in
[the affine calculation](affine-aligned.md#4-the-common-block).
Indeed in the row with signs $+--+$ the selected product is
$g_3g_4$, and in the row $++++$ it is $g_1g_2$. Equivalently
change the axes in the first case to $(-b,a)$.

For $1<n\le10\,000$ there are just three possible bases up to
conjugation, since $n_0\le21$. Take $B>0$. The table gives
the two lists of primes of odd order in $d_\epsilon$.

| $(A_0,B_0,n_0)$ | $(A,B,n)$ | $\lambda$ | $+$ | $-$ |
|:---|:---|---:|:---|:---|
| $(-3,4,5)$ | $(117,44,125)$ | $-1679$ | $17,41,53$ | $229,521$ |
| $(5,-12,13)$ | $(-2035,828,2197)$ | $-29039$ | $5,1801,4177$ | $5,109,113,173$ |
| $(-15,8,17)$ | $(-495,4888,4913)$ | $-146879$ | $941,5953$ | $5,29,137,5101$ |

We compare the actual classes with those of §2. At $p=n_0$
we have $v_p(n)=3$ and the reference has
$v_p(m+\mathrm i l)=2$ in the component in which $U$ is a zero.
This gives the high-order case of (4) in the affine calculation.
At $q\mid J$ the reference has $m^2-l^2=K_0$, and $q\nmid ml$
since $A_0 B_0$ is prime to $K$. Hence it gives the plus row
of (6) at $q\mid K_0$ and the minus row otherwise. Its common
block therefore has $y_q=1$ on $S$, the same as the grid.
The discriminant rules there apply to the reference directly by
its norm.

Subtract the equations for these two parameters. This cancels
all affine constants and the outer-support columns. There is
just one even-order discriminant prime, the factor $5^2$ of
$d_+$ at $n=4913$. It is inert, so its exponent cancels too.
Consequently the two class ratios are represented by
$$
          p^x\prod_{q\in B_\epsilon}q^{z_{\epsilon,q}},
$$
where $B_\epsilon$ are the respective lists above and $x$ is
a single common difference bit. The ratio representatives are
positive since all their possible prime factors are one modulo
four and the sign is fixed at two.

Only the discriminant and center equations are needed. For each
sign use the following rows with additive Legendre characters.
$$
 \begin{aligned}
  \chi_q(p)x+\chi_q((d_\epsilon)_{(q)})z_{\epsilon,q}
   +\sum_{r\in B_\epsilon,\ r\ne q}\chi_q(r)z_{\epsilon,r}&=0
                                    &&(q\in B_\epsilon),\\
  \chi_p(B+\epsilon A)x+
             \sum_{q\in B_\epsilon}\chi_p(q)z_{\epsilon,q}&=0 .
 \end{aligned}
$$
Here $n_{(p)}=1$. The [checker](cube_rank.py) gives nullity
two in every row of the table. The two independent vectors
toggling the whole list for either sign are in the kernel.
Indeed each list product is $d_\epsilon$ up to squares, and
$d_\epsilon$ is locally square at $p$. Hence both class ratios
are squares in their respective quadratic fields.

It remains to compare $\xi_\epsilon$. By (R) both central edge
classes are trivial. Thus the
[edge denominator calculation](edge-denominator.md)
gives $m^2+l^2$ square for the grid, as it is for the reference.
Since $j_\epsilon=J(m^2+l^2)\xi_\epsilon$, these classes agree too.
This proves both rank conditions in §1 for every cube row.

## 4. Fixing an axis in the ordinary signatures

In the first three rows of (R) we have $\lambda=1$ and
$y$ either all zero or all one. In the notation of the
[joint calculation](joint-aligned.md#4-projected-dimensions-and-a-finite-check),
the kernel projected onto the original columns has dimension
$r$, and the projection onto $y$ alone has dimension $a_0$.
Thus **if $r-a_0=2$**, the differences with fixed $y$
form precisely the span of the two discriminant toggles.
Use respectively $(m,l)=(1,0)$ and $(A,B)$ for the zero and
one choices of $y$. These are the
[ordinary references](uniform-aligned.md#4-two-explicit-classes-with-reference-points),
which satisfy the equations but cannot occur in a proper grid.
As in §3, (R) makes $m^2+l^2$ square, so the two $\xi_\epsilon$
classes also agree with the corresponding reference. This gives
the stated rank conditions over both fields for each sign.

The checker evaluates this **ordinary** dimension test for all
1,593 triples, including those with a nontrivial four-norm
kernel. Its application in this section is conditional on an
ordinary signature. The histogram for $r-a_0=2,3,4,5,6$ is
$1327,230,32,3,1$. All three triples in §3 lie in the first
bin. For their other possible signatures the proof in §3 gives
the same rank conclusions on the cube reference twists. This
proves the count in the opening statement. Conjugation of the
vertex just conjugates the edge parameter and interchanges
the roles of the two signs.

Run `python3 -B research/hadamard/cube_rank.py` from the repository root.
