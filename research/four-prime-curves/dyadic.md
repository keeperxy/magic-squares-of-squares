# Two signs at a strictly intermediate ray

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [signed surface and ordinary multiplier table](nonfull.md#1-statement),
with $Z_j^2-Z_j^{-2}=2\mathrm i D_j$ and $(D_a,D_b,D_c,D_d)=(a,b,a+b,a-b)$.
Let $X$ be a fixed geometrically irreducible curve on this surface
over a number field. Assume the offsets are nonzero and distinct
up to sign, and that $Z^h=\kappa$ identically, with nonnegative
integral $h$ and $\kappa$ a unit at a chosen place over 2.

Take a geometric ray $r$ omitting slot $o$ with $h_o>0$.
Orient it at a point on the normalization where its pole vector
is a positive multiple of
$$
          k r,\qquad r_j=s_j\in\{1,-1\}\ (j\ne o),\qquad
          r_o=m/k,\quad 0<|m|<k,\quad \gcd(k,m)=1 .
$$
Write $n=k-|m|$. A mark records the ratio of the two ordinary
corner roots at an edge omission, or both ordinary edge roots
relative to the ordinary corner at a corner omission, raising
each root to its own $s_j$.

**Lemma.** At a corner omission at least two marks occur, differing
in both signs simultaneously. At an edge omission at least two
marks occur unless **all** the following conditions hold, with $e$
denoting the other edge slot and $A=h_a,B=h_b$:
$$
 \begin{gathered}
 n=2,\qquad k=1+2^d\text{ for some integer }d\ge1,\\
 r_o=-s_e h_e/(2h_o),\qquad h_e=2|s_a A+s_b B|.
 \end{gathered}                                                    \tag{1}
$$
In particular odd $n$ always gives at least two marks.

The place over 2 is used only to study the curve. The two
different signs are obtained in characteristic zero and can then
be counted at the odd primes of a primitive center.

## 1. Following the ray inward

Work over algebraically closed constants $K=\overline{\mathbf Q}$,
with $v(2)=1$. Choose an ordinary corner $l$ and put
$$
 z=Z_l^{-s_l},\quad u=v(z),\quad x_j=z Z_j^{s_j}\quad(j\ne o).
$$
For each ordinary $j\ne l$ put $D_j=p_jD_l+q_j D_o$. The
coefficients $q_j$ are signs. We have $|p_j|=1$ except for the
other edge $e$ at an edge omission, where $|p_e|=2$. Thus
$$
 x_j^2-z^4/x_j^2
  =s_js_l p_j(1-z^4)+s_j q_j z^2(Z_o^2-Z_o^{-2}).              \tag{2}
$$
Take $\alpha_j^2=s_js_l p_j$ and set $b_j=v(\alpha_j)$,
including $b_l=0$. Define
$$
 w(u)=r_o u+\sum_{j\ne o}s_j h_j b_j/h_o,\qquad
 g(u)=u-|w(u)|.
$$
The sum is zero at a corner omission and $s_eh_e/(2h_o)$ at
an edge omission. The function $g$ increases strictly to infinity
on $u\ge0$. There is a unique $u_*\ge1$ with $g(u_*)=1$.

For every Gauss weight $u\ge u_*$ of $z$ an extension to $K(X)$
exists with
$$
             v(x_j)=b_j\quad(j\ne o),\qquad -v(Z_o)=w(u).      \tag{3}
$$
Indeed use [continuity of the lists of values](local.md#1-following-a-valuation-on-a-finite-cover).
As $u\to\infty$ the lists divided by $u$, with repetitions, tend
to the lists for the ordinary order at $z=0$ on the geometric
curve. This is the Newton polygon argument of part 3 there, taking
a separating product for the different tuples. In particular
the chosen geometric point gives extensions with $v(x_j)=o(u)$
and $-v(Z_o)=r_o u+o(u)$. For large $u$ equation (2) forces
$v(x_j)=b_j$ by the strictly higher values of all correction
terms. The character and $h\cdot r=0$ give the last equality
of (3). The weights with (3) form a closed subset. They also
form a relatively open subset. At any such weight $4u-2b_j>2b_j$
and $2g(u)>2b_j$. These strict inequalities for the corrections
in (2) persist locally on a continuing list member. Therefore
(2) and the character still force (3). Connectedness gives the
claim.

## 2. The residue at the first weight

For a slot with $j\ne l,o$ and $b_j=0$, put $U_j=x_j/\alpha_j$.
There are two such slots at a corner omission and one at an edge
omission. Equation (2) gives
$$
 (U_j^2-1)(1+z^4/U_j^2)
      =(s_jq_j/\alpha_j^2)z^2(Z_o^2-Z_o^{-2}).                \tag{4}
$$
In particular $v(U_j^2-1)\ge 2g(u)$. At $u=u_*$ this implies
$v(U_j-1),v(U_j+1)\ge1$ since the factors differ by 2.
Let $H_j$ denote the residue of $(U_j-1)/2$.

Choose constants $\lambda,\nu$ of values $u_*,-w(u_*)$
respectively and put $T=\overline{z/\lambda}$,
$Y=\overline{Z_o/\nu}$, with bars denoting reduction.
Then $T$ is transcendental by the Gauss valuation.
All $x_j/\alpha_j$ have residue one by (2), also when $b_j=1/2$.
The character gives
$$
                   Y^{h_o}=c\, T^{-r_o h_o}
$$
for some nonzero residue constant $c$. Over the algebraically
closed residue constants $F$, this gives $F(T,Y)=F(t)$ with
$T=t^k$, $Y=c' t^{-m}$. Indeed $k\mid h_o$, so $Y^k T^m$ is
constant, and one can rescale $Y$ and use Bézout's identity.

Divide (4) by 4 and reduce. The $H_j$ all satisfy the **same**
equation
$$
       H_j^2+H_j=P(t)=c_+ t^{2(k-m)}+c_- t^{2(k+m)}.             \tag{5}
$$
The coefficients on the right arise from $z^2 Z_o^{\pm2}/4$
and all signs reduce to one. The first is nonzero exactly when
$w(u_*)\ge0$, the second exactly when $w(u_*)\le0$.
Both exponents are positive.

Unless (1) holds, (5) is irreducible over $F(t)$. To see this,
a rational solution must be polynomial by poles. Modulo $H^2+H$
one reduces any positive even exponent to its half, taking the
square root of the coefficient. A nonzero sum of terms with
distinct positive odd exponents cannot be $H^2+H$, by its degree.
The only possible cancellation therefore requires $w(u_*)=0$
and $k-|m|,k+|m|$ with the same odd part. The former equality
requires an edge omission, $u_*=1$ and the stated value of $r_o$.
Orthogonality gives $h_e=2|s_a A+s_b B|$. The two integers
$k\pm m$ have gcd at most two and equal parity. If odd, they
are distinct odd numbers. If even, the smaller must be two and
the larger a higher power of two, as claimed.

## 3. Returning to the geometric boundary

Assume (5) irreducible. At $t=0$ there are two places of
$F(t,H_j)$, with $H_j$ specializing to 0 and 1, by the simple
roots of $H^2+H$ there. When two $H_j$ occur they differ by
0 or 1, so changing this place toggles both. Extend each place
to the residue field of $K(X)$ and scale the orders to give
$T$ order one. Apply part 2 of [the valuation lemma](local.md#1-following-a-valuation-on-a-finite-cover)
to $z/\lambda$, including $U_j-1$ and $U_j+1$ in the list.
Neither difference vanishes identically since that would make
two offsets equal up to sign. On extensions for $u$ just above
$u_*$, one of these differences has value greater than one,
the other value one, according to the chosen specialization.
The values (3) persist by (2).

Each of the resulting sign patterns persists for all $u>u_*$.
Indeed the strict inequalities defining the choice are open, and
(4) makes the larger value at least $2g(u)-1>1$, so they are
also relatively closed. This lower bound grows linearly with
positive slope for large $u$. Dividing by $u$ and passing to
the geometric boundary as in §1 gives points of the original
orientation with $U_j=1$ or $-1$ as prescribed. Thus the two
patterns give different marks on the same ray.

## 4. Four or more nonfull rays

Suppose now $\kappa\in\mu_4$, all rays are nonfull and $h_o>0$
at every omission. Suppose at least four rays occur, at least
two of them strictly intermediate. **There are at least six
marks.** Otherwise at most one ray has multiple marks and at
least three have only one. Some strictly intermediate ray has
only one mark, so by the lemma its primitive gap $n$ is even.

This ray omits an edge, since all strictly intermediate corner
omissions split. The [rotation of that branch](nonfull.md#2-rotations-at-an-individual-branch)
acts on the whole curve by $Z_j\mapsto\mathrm i^{u_j} Z_j$
with $u_j=\pm1$. A ray omitting an edge with a single mark
must agree with $u$ up to overall reversal on the corner pair.
There are at most two such rays. Fix the two corner signs and
intersect the remaining square with the equation of $h$. Each
possible edge omission is an endpoint, by $h_o>0$.

Thus some corner omission has only one mark. It must be
balanced by the lemma. Its primitive gap is one, so its
rotation flips exactly that corner up to simultaneous sign.
This contradicts the single mark on the edge ray.

The argument works with zero weights as long as all omitted
weights are positive. The branch calculation used for the rotation
only requires that positivity at the branch under consideration.
