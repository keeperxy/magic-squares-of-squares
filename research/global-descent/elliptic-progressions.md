# At most 24 parameters on any elliptic progression

**2026-12-27. Proposed theorem, unrefereed.** This is a uniform
quantitative obstruction to a class of amplifications in the
Robertson elliptic-curve model. It uses no global finiteness
theorem. The points can even be defined over $\mathbb Q_2$.

## Theorem

Fix $a\ne0$ in $\mathbb Q_2$ and points $P_i,Q_i$ on
$E_a:y^2=x^3-a^2x$ for $i=1,2,3$. Suppose some $Q_i$ is
nontorsion. Write
$$
 x_i(n)=x(P_i+[n]Q_i),\qquad n\in\mathbb Z .
$$
For each choice of a middle index, there are **at most eight**
integers $n$ such that

* all $x_i(n)$ are finite and form a nonconstant arithmetic
  progression in that order, and
* all nine $x_i(n),x_i(n)\pm a$ are nonzero squares.

Thus even allowing arbitrary rearrangement of the entries there
are **at most 24 parameters** giving a proper square. If all $Q_i$
are torsion, all admissible parameters give the same ordered triple.
Common rescaling does not evade the bound for nine rational squares
already obtained this way.

The three increments need not agree or be multiples of the
starting points. In particular this covers simultaneous affine
integer powers $[b_i+n c_i]R_i$ and repeated translations by an
arbitrary fixed triple. For pure common translation the stronger
bound is [one per middle](common-translations.md). For simultaneous
integer multiplication of the three points of an existing square,
[Long][L] already proves that only $m=\pm1$ can work. There is
no claim here about unions of many progressions, independent
multi-parameter changes or changes of the curve.

## Proof

Use [the additive disk and rescaling](common-translations.md#1-an-additive-coordinate)
to put $v_2(a)=k\in\{3,4\}$. Every admissible point belongs to
the subgroup parametrized additively by $u\in\mathbb Z_2$.
The set of integers $n$ for which all three points belong to
that subgroup is empty or a coset of a subgroup of $\mathbb Z$.
A singleton needs no argument. Otherwise write $n=n_0+jm$ with
fixed $m>0$. Each $[m]Q_i$ now lies in the disk. If all are
torsion, they are all zero by injectivity of the additive
parameter. Otherwise the three disk coordinates are affine
functions of $j$, with at least one nonzero slope. Absorb the
largest common power of two of those slopes into the variable,
writing $t=2^b j$. It suffices to count solutions in
$t\in\mathbb Z_2$ for three integral linear polynomials $u_i(t)$
at least one of which has unit slope.

An identically zero $u_i$ gives no admissible triple. Otherwise put
$W_i=u_i^2$, $P=W_1W_2W_3$. The expansion in the disk is
$$
 X(u)=u^{-2}+c_1u^2+\sum_{j\ge2} c_j u^{4j-2},
 \qquad c_1=a^2/5,\quad v_2(c_j)\ge(2k-2)j .
$$
Indeed the integral giving the parameter starts with
$Z+a^2 Z^5/10$, and the same coefficient comparison as in the
disk calculation gives the displayed higher divisibilities.
In particular $c_j/c_1$ is even for $j\ge2$ and tends to zero.

Take $\lambda=(1,1,-2)$, after choosing the third point as the
middle. Write
$$
 A=\sum_i\lambda_i\prod_{l\ne i} W_l,\qquad
 B=\sum_i\lambda_i W_i,\qquad U_m=\sum_i\lambda_i W_i^m.
$$
After clearing denominators the required equation is
$$
 G(t)= A+c_1 P B+P\sum_{j\ge2}c_j U_{2j-1}=0 . \tag{1}
$$
This is a restricted series, that is, a series whose coefficients
tend to zero 2-adically. Extra roots where a denominator vanishes
can only increase the count.

Let $\|\cdot\|$ denote the Gauss norm, the largest absolute value
of a coefficient. It is multiplicative by reduction modulo 2 after
scaling the factors to norm one. The elementary symmetric
polynomials $e_i$ in the $W_l$ have norm at most one. Since
$U_0=0$, $U_1=B$, $U_2=A+e_1 B$, the cubic recurrence
$$
 U_{m+3}=e_1 U_{m+2}-e_2 U_{m+1}+e_3 U_m
$$
gives $\|U_m\|\le\max(\|A\|,\|B\|)$. Therefore the tail of (1)
has norm strictly less than
$$
 M=\max(\|A\|, |c_1|_2\|P\|\|B\|)
$$
whenever $M>0$. If $M=0$ then $A=B=0$, which implies
$W_1=W_2=W_3$ by substitution. The three abscissas are then
identical and there are no proper triples.

The two initial polynomials in (1) have degrees at most 4 and 8.
If their norms differ, a coefficient of degree at most eight
attains norm $M$. The subtle case is **equal norms**, because
cancellation could otherwise defeat an absolute bound.

Write $u_i=2^{r_i}v_i$ with $v_i$ a norm-one integral linear
polynomial, and homogenize the linear forms in two variables.
At the primitive vector annihilating $v_i$, the homogenization of
$A$ to degree four evaluates to
$$
 \lambda_i\prod_{l\ne i}2^{2r_l}\det(v_l,v_i)^2
$$
where the determinants use the two coefficient vectors. Its
absolute value is at most $\|A\|$. In the equal-norm case,
$\|A\|\le 2^{-6}\prod_l 2^{-2r_l}$, so for each $i$ at least one
of the other two forms has even determinant with it. Their
reductions are nonzero proportional vectors over $\mathbb F_2$.
With three vectors and no singleton class, all are proportional
modulo 2. At least one has unit slope by construction, so all
three normalized forms do.

Consequently $P$ divided by its content has degree **six**
on reduction modulo 2. After normalization the nonzero product
$PB$ thus has reduction of degree at least six. Its term of
largest such degree cannot cancel against $A$ of degree at most
four. This proves $\|G\|=M$ also in this case, and the last
coefficient of maximal norm has index at most eight.
[Strassmann's theorem][St] proves the stated bound.

The argument allowing arbitrary rearrangement is recalled in
[the translation note](common-translations.md). It uses the
symmetry of the nine entries about their mean.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/multiplication-obstruction.tex
[St]: https://kconrad.math.uconn.edu/math5020f11/evertsepadicnotes.pdf#page=13

## Through the origin there is only one output up to sign

The simultaneous-multiplication obstruction of [Long][L] extends
to **rational proportionality modulo torsion**. Suppose two
admissible triples on the same $E_a$ satisfy
$$
 [m]P_i=[n]P'_i+T_i,\qquad i=1,2,3 ,
$$
for nonzero integers $m,n$ and torsion points $T_i$. Then
$m=\pm n$ and the triples are equal up to simultaneous negation.
One may first permute and individually negate the points to put
the relation in this form. In particular along a progression
$[n]Q_i$ with some nontorsion increment there are at most two
admissible parameters, negatives of each other and giving the same
abscissas. Neither successful parameter needs to divide the other
in the argument.

Indeed both triples are in the common additive disk of §1 of
[the translation note](common-translations.md), so every $T_i$
is zero. Exchange the triples if necessary so $\lambda=m/n$
lies in $\mathbb Z_2$. Their parameters satisfy $u'_i=\lambda u_i$.
Rescale both triples and $a$ by the same powers of two to give
the first three abscissas valuation zero. This divides the original
abscissas by an even power of two, since they are squares, and
gives $k=v_2(a)\ge3$. The scaled first parameters are units and
the second are integral. The relation between them is unchanged by
the scaling of the invariant differential. The disk formulas and
coefficient bounds hold for every $k\ge3$ on these integral inputs.

Write $x=X(u)$ for an abscissa in the first triple. The expansion
in the proof above gives
$$
 G_\lambda(x)=\lambda^2X(\lambda u)
 =x+(\lambda^4-1)\left(\frac{a^2}{5x}
                     +\sum_{j\ge2} h_j x^{1-2j}\right),
 \qquad v_2(h_j)\ge(2k-2)j .
$$
For details, subtract $X(u)$ from the series to obtain terms
$c_j(\lambda^{4j}-1)u^{4j-2}$. The factor
$(\lambda^{4j}-1)/(\lambda^4-1)$ is integral when the denominator
is nonzero. Substitute the integral series
$u=Z(1+\sum_{l\ge1}b_l Z^{4l})$ with
$Z^2=1/x$, $v_2(b_l)\ge(2k-2)l$. This gives exactly the
displayed bounds, including the leading coefficient $a^2/5$.

If $\lambda^4\ne1$, the error valuation for the middle is now
the same as in Long's integer calculation. For the input
$c-b,c,c+b$, where $v_2(b)\ge3$, the map $G_\lambda$
preserves valuations of pairwise differences on unit inputs.
Thus only $G_\lambda(c)$ can be the new middle. The second
difference of $x^{-1}$ is $2b^2/(c(c^2-b^2))$ and those of
the other negative powers lie in $2b^2\mathbb Z_2$ by the
binomial expansion. Since $(2k-2)j>2k$ for $j\ge2$, the second
difference of $G_\lambda$ has exact valuation
$$
 1+2v_2(b)+2k+v_2(\lambda^4-1) .
$$
This contradicts admissibility of the second triple even after
the common factor $\lambda^2$. Therefore $\lambda=\pm1$,
which proves the assertion by injectivity of the disk.
