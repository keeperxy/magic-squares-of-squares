# Comparing the two-isogeny bounds for aligned twists

**Proposed proof, 2026-12-29. AI-generated research, unrefereed.**

At a vertex with $|K|/L$ square, the
[one-square rank condition](one-aligned.md) involves an unknown
twist over a real quadratic field. We give bounds on the number of
twists, and show that the same Selmer calculation often works for
all of them. For one square axis we give a rank-one exclusion which
does not require enumerating the possible classes of the quartic.

## 1. The setup and the conclusions

Fix the vertex $U=(A+\mathrm iB)/n$, oriented as in
[the support theorem](aligned-support.md). Thus
$A+\mathrm iB=(M+\mathrm i N)^2$, with $M$ odd and $N$ even.
For either sign $\epsilon$ fix
$$
 J=B^2-A^2,\quad h=-4AB+\epsilon n^2,\quad d=5n^2-8\epsilon AB,
 \quad F=\mathbf Q(\sqrt d),\quad
 \alpha=(h+n\sqrt d)/2,\quad G=J^2+\alpha^2=n\sqrt d\,\alpha.
$$
The norm of $\alpha$ is $-J^2$. The norm of $G$ is $J^2n^2d$,
a nonsquare since $d\equiv5\bmod8$. Use the normalized edge
parameter $(m,l)$ and classes
$$
 H=J(m^2-l^2)+2\alpha ml,\quad
       j=[JH],\quad \ell=[H/(m^2+l^2)]\quad\text{over }F.
$$
Both classes have rational representatives. Put
$Z=\operatorname{sf}(m^2+l^2)=G_cG_d$ as in
[the edge denominator](edge-denominator.md). Write $T$ for the
set of primes of odd order in $J$, and $S\subseteq T$ for those
in the selected axis product $\Lambda$ of the support theorem.
Thus for $p\in T$ we have $p\nmid ml$ exactly when $p\in S$.
The letters $S,T$ here are sets of rational primes.

The two [reference parameters](uniform-aligned.md#4-two-explicit-classes-with-reference-points)
give the following data.
$$
\begin{array}{c|c|c|c}
 (m,l)& S & Z & \ell\\ \hline
 (1,0)&\varnothing&1&[J]\\
 (A,B)&T&1&[-n((M-2\epsilon N)^2+N^2)] .
\end{array}                                                     \tag{1}
$$
Neither reference can be a grid parameter.

For $a\in F^\times$ let $\mathcal I(a)$ be the space of global
square classes locally in the abscissa image of $y^2=x^3+a x$
at every place of $F$. Assign class $[a]$ at $(0,0)$ and $1$
at infinity. For a rational representative of $\ell$ put
$$
   I_\ell=\mathcal I(-\ell^2 G),\qquad
   I'_\ell=\mathcal I(4\ell^2 G),\qquad
   b_\ell=\dim I_\ell+\dim I'_\ell-2 .
$$
These are the two-isogeny Selmer spaces, and $b_\ell$ bounds
the rank of $y^2=x^3-\ell^2Gx$ over $F$ by
[the two-isogeny formula](twenty-nine.md#2-two-curves-of-rank-at-most-one).

**Theorem.** Hold $U$ and $\epsilon$ fixed.

1. For any two grid or reference parameters with the same $S$,
   the quotient of their classes $j$ belongs to $I_\ell$ for
   **either** parameter. Fixing one of the parameters, the number
   of possible classes $j$ at this $S$ is therefore at most
   $2^{\dim I_\ell-2}\le 2^{b_\ell-1}$.
2. The two Selmer spaces depend only on $S$ and the characters
   $(Z/p)$ for the following set $W$ of rational primes.
   Take $p\mid nd$ splitting in $F$ for which $G$ is locally
   square and has order two modulo four above $p$.
   This means $v_p(n)\equiv2\bmod4$ or
   $v_p(d)\equiv4\bmod8$, respectively, in addition to the
   splitting and local square tests. Both places above $p$
   give the same test.
3. Complementing $S$ in $T$ and multiplying the characters
   on $W$ by $(2/p)$ conjugates the pair of Selmer spaces
   under the nonidentity automorphism of $F$. This compares
   any two parameters having the indicated data.

**One square axis.** Here $S$ is empty or all of $T$, since
$|K|/L$ is square and the outer gcds are pairwise coprime.
If $Z=1$ and the bound $b_\ell$ at the corresponding reference
in (1) is one, no such vertex is possible. Indeed part 1 gives
the same $j$, hence the same $\ell$ as $Z=1$. Then the two
distinct parameters force rank at least two by
[the rank condition](one-aligned.md). If $W$ is empty, the
two reference bounds are equal by part 3, so a single
calculation suffices for both assignments. This applies in
particular when $n$ is squarefree and $d$ is fourth-power-free.
The condition $Z=1$ is automatic when the squarefree part
of $n$ has no prime one modulo eight. More generally use
[the edge tests](edge-denominator.md).

Even if $Z$ remains undetermined, in this one-axis setting
at most $2^r$ pairs of spaces up to conjugation are needed.
Here $r$ is the binary rank of the matrix with rows $p\in W$,
columns the primes $q\equiv1\bmod8$ of odd order in $n$,
entries the bits of $(q/p)$, and one extra column for $(2/p)$.
This follows from parts 2 and 3. If the bound at a reference
is one, part 1 still forces the reference $j$ for its assignment,
so the [two-quartic rank condition](uniform-aligned.md) applies
to a specified twist even when $Z\ne1$.

## 2. Local images

We give details including repeated prime factors.
At an odd finite place take $k=v(a)$ and $s=v(x)$.
If $2s<k$ the abscissa has class $1$, and if $2s>k$ it has
class $[a]$. This gives three cases.

* For odd $k$ the image is $\{1,[a]\}$.
* For $k\equiv0\bmod4$ it is the full unit-class subgroup.
* For $k\equiv2\bmod4$ it is generated by $[a]$ and, if $-a$
  is square, by $[\sqrt{-a}]$. Indeed a tie has odd $s$, so
  cancellation forces the leading coefficient to be one of
  the two roots. Both classes occur at points of order two,
  and their ratio is $[-1]=[a]$ in this case.

For the second assertion, a tie has even order, and the same
holds for the isogenous coefficient $-4a$. The two local
abscissa image dimensions sum to two at odd places and to
four at the unique dyadic place. Indeed, writing $E$ for the
first curve, the product of the image sizes is
$4\,|E(F_v)/2E(F_v)|/|E(F_v)[2]|$ by the two isogenies.
On a sufficiently deep formal subgroup the index of doubling
is one at odd places and $2^{[F_v:\mathbf Q_2]}$ at two.
Passing to the whole group adds the kernel factor $|E(F_v)[2]|$.
This also justifies the dimension rule with extra local two-torsion.

At either real embedding $G=J^2+\alpha^2>0$. The first curve
therefore allows both abscissa signs, and the second only the
positive class.
At two, $\ell$ is locally $[J]$ and $j$ locally square, since
$4\mid l$ and $2\alpha ml$ is divisible by eight. After scaling
by $J$ the two coefficients are $-g,4g$ with $u=\alpha/J$,
$g=1+u^2$. The residue of $u$ satisfies $u^2+u+1=0$ in
$\mathbf F_4$. Both local images are exactly
$$
                     \langle[-1],[G]\rangle .
$$
On the first curve use $(-1,u)$ and $(0,0)$.
On the second use $(0,0)$ and $x=1+4u$, since
$x(x^2+4g)\equiv1\bmod8$. Here $[1+4u]=[-g]$.
In fact $-g/(1+u)^2\equiv1\bmod4$ and the norm of $g$
has class $[5]$ over $\mathbf Q_2$. The units one modulo four
have exactly two square classes, distinguished by the residue
trace of $(x-1)/4$ by Hensel's lemma. Here $u$ has residue trace one.
The displayed two classes are independent by the norm and
$-1$ nonsquare in this unramified field. The local dimension
rule proves equality. Conjugation preserves this space since
$\overline G/G=J^2/\alpha^2$.

Away from $2nJd$, both $j$ and $\ell$ have even orders because
of the [support calculation](aligned-support.md#1-support),
so both local images are the unit classes.

## 3. Primes of the vertex denominator and discriminant

At a place over $p\mid nd$ the numbers $J,\alpha$ are units.
Write $s=v(G)>0$. For $p\mid n$ the prime splits and
$s=v_p(n)$. Indeed $A/B$ is a square root of $-1$ modulo $p$
and has the same character as two, so $d\equiv-8\epsilon AB$
is a nonzero square there. For $p\mid d$ of odd order the place ramifies
and $s=v_p(d)$. For $p\mid d$ of even order it is unramified
or split and $s=v_p(d)/2$. In all cases $p\equiv1\bmod4$.
Use
$$
 4JH=(2Jm+hl)^2-n^2d l^2+4Jn\sqrt d\,ml .                     \tag{2}
$$
Choose $\mathrm i^2=-1$ in $\mathbf Q_p$ with
$h\equiv 2\mathrm i J\bmod p$. Then $v(h-2\mathrm i J)=2s$
and $\alpha\equiv\mathrm i J$ in the residue field.

If the first square has order below $s$, then $j$ is locally
trivial. If it has order above $s$, then $ml$ is a unit with
$m\equiv-\mathrm i l$, so $j=[-G]$ locally by the last term.
This handles all odd $s$. Both local images are then independent
of $\ell$, and $j$ lies in the first.

For even $s$ the place is unramified or split. The order of
$j$ is even also at a tie. Indeed in at least one choice of
the sign of the last term of (2) there is no cancellation,
and the two conjugate factors give the same rational class.
Moreover $v_p(m^2+l^2)$ is even, since $Z$ divides the
squarefree part of $n$ and $v_p(n)$ is even. Thus the order
of $\ell$ is even. If $s\equiv0\bmod4$ or $G$ is nonsquare,
both local images are the unit classes by §2.

Suppose now $s\equiv2\bmod4$ and $G$ is square. The place
must split. In the inert case the residue norm of the unit
part of $G$ is nonsquare since the order-free part of $d$
is nonsquare, using $\mathrm N G=J^2n^2d$.
A tie in (2) is impossible. It would require
$v_p(2Jm+hl)=s/2$ odd, hence $v_p(m+\mathrm i l)=s/2$
by the congruence for $h$. Then $m-\mathrm i l$ is a unit,
contradicting the even order of $m^2+l^2$.
Consequently $j$ is locally trivial since $-G$ is square.
The local class of $\ell/J$ is $[Z]$.

These are precisely the primes in $W$. Their two local images
coincide, each generated by $[\ell\sqrt G]$, because $2\mathrm i$
is square. Conjugation multiplies the chosen square root by
$\pm J/\alpha$ up to the change of embedding. This multiplier
has character $(2/p)$ since $\alpha\equiv\mathrm i J$.
This proves the asserted dependence on $W$, with the stated
change upon conjugation. In every case the quotient of two
$j$ classes lies in the first local image.

## 4. Primes of $J$

Let $p^k\parallel J$. It splits in $F$. The two orders of
$\alpha$ are $0,2k$, and the corresponding orders of $G$
are $0,2k$ as well. If $k$ is even then $j,\ell$ have even
orders by the support theorem, and the local images are unit
classes. Suppose $k$ is odd. The prime is away from $e$ since
it divides $L$. In particular $m^2+l^2$ is a unit. Also
$(2/p)=1$ since $p\mid A^2-B^2$.

For $p\notin S$ we have $p\mid ml$. The order of $\ell$
is odd. To compare the images with the reference $\ell=[J]$,
observe that at the place with $\alpha$ of positive order one has
$H/J\equiv m^2-l^2\bmod p$, so $\ell/J$ is locally square if
$p\equiv1\bmod4$. At $p\in S$ we have $p\nmid ml$ and
$m^2\equiv l^2\bmod p$. Now $\ell$ has even order and at the
place with $\alpha$ a unit
$$
           H/(m^2+l^2)\equiv\pm h\bmod p .
$$
Here and in the preceding case transfer the character to
the other place using the rational representative.

For clarity, $G$ is locally square at both places by reducing
$J^2+\alpha^2$ at the dominant term. At $p\equiv1\bmod4$,
the only image with an odd-order generator for $\ell=[J]$
is at the place with $\alpha$ a unit. On both curves this
generator has the class of $Jh$, as the square root of $G$
is $\pm h$ modulo $p$. At $p\in S$ this role passes to the
other place, with the same class since there $\sqrt G/J$
reduces to $\pm1$. At $p\equiv3\bmod4$ the order-two-modulo-four
case in §2 gives every class for the first curve and only the
trivial class for the second. Its place similarly switches
exactly for $p\in S$. Thus complementing $S$ exchanges the
two local spaces between conjugate places. Two parameters
with the same $S$ give a quotient of $j$ classes of even
order. It is locally square at $p\equiv1\bmod4$ by the
displayed residues and $(2/p)=1$, so always belongs to
the first image.

## 5. Counting

The local comparisons prove parts 2 and 3, and put the
quotients of $j$ in part 1 in the specified global space.
The latter space contains $[-1]$ by the point of abscissa
$-\ell H/(m^2+l^2)$ in [the one-square construction](one-aligned.md),
and $[-G]$ by the two-torsion point. The quotients are rational
classes and locally square at two. In the first condition
$[-G]$ fails by its nonsquare norm, and $[-1]$ satisfies it
but fails the second. Thus the two conditions together give
codimension at least two. The dual space contains $[G]$ by
two-torsion. This proves the claimed count.
