# Exact exclusions on a rational half-angle cover

**AI-generated working proof, 2026-12-27.** The proof is computer
assisted and unrefereed. This is a calculation with bounded integers
on a cover. It does not use a height cutoff, exceptional curve or
conjectural input.

Assume the hypotheses of [the two-direction calculation](two-full.md)
and assume that both midpoints omit edges. We use its matrix
normalization, including the independent exchanges of the two corners
and the two edges. Superscripts of phases below are literal powers.
Write $x_j^2=1+D_j$, $y_j^2=1-D_j$ where
$D=(a,b,a+b,a-b)$, and choose the eight roots congruent to one
modulo four. Index the slots by $a,b,c,d$ in this order.

## 1. The lift and a congruence

Write $z_j=((1+\mathrm i)x_j+(1-\mathrm i)y_j)/2$ so that
$z_j^2=x_jy_j+\mathrm iD_j$. We use the [half-angle cover](half-angle.md)
for the two corners. Both are ordinary at every center prime. In fact
in this case
$$
       a,b\in16\mathbf Z_2,\qquad
       P_0^2=z_a z_b^s,\qquad P_0\equiv1\pmod4,\qquad s=\pm1,
$$
where $P_0$ is in $\mathbf Q(\mathrm i)$ and has norm one.

To see this, $x_j+y_j$ has valuation one and $D_j\in8\mathbf Z_2$,
so $x_j-y_j$ is divisible by eight and $z_j\equiv1\pmod4$.
Every ratio $\beta=\pi/\bar\pi$ from a center prime, with odd real
part for $\pi$, is also $1\bmod4$. Thus $z_j$ is a product of the
ratios to their indicated signed exponents, with no unit ambiguity.
The corner product has all exponents even. Halving them gives the
stated $P_0$. An edge exception forces the prime to be $1\bmod8$,
so the imaginary part of $\pi$ is divisible by four and
$\beta\equiv1\bmod8$. For every other prime the four exponents agree
up to signs and $\beta^{-1}\equiv\beta\bmod8$. It follows that
all four $z_j$ agree modulo eight. Squaring shows the $D_j$ all
agree modulo sixteen. Since $D_c=D_a+D_b$, all vanish modulo sixteen.

## 2. Selecting one local sign at each midpoint

Apply a fixed switch of column $b$ to the canonical matrix and call
the new row signs $r_j$. The physical signs are $r_js_j$ where
$(s_a,s_b,s_c,s_d)=(1,s,v,w)$ ranges over eight choices. Make the
root changes
$$
 x'_j=u_j x_j,\qquad y'_j=u_js_j y_j,\qquad
 u=(1,(-1)^z,1,1),\qquad z\in\{0,1\}.
$$
Form $\ell_j$ from $x'_j,y'_j$ by the same formula as $z_j$.
For $m=[s=-1]$ one has
$$
           P^2=\mathrm i^{-m}\ell_a\ell_b,
       \qquad P=\eta\,\mathrm i^zP_0,\qquad \eta=\pm1 .
$$
This holds because negating $y_b$ alone replaces $z_b$ by
$\mathrm i/z_b$.

For an edge midpoint use the [signed-root expansions](one-full.md#3-integral-functions-from-specified-signed-roots)
with $T^{-2}=a$, $h=D_o$, $D_j=L_j/T^2+E_j$ and omitted slot $o$.
The two corner multipliers are $1,\pm1$. Take the leading sign
$b_a=1$ by choosing $T$, and absorb the leading sign of the ordinary
edge in the choice of $\sqrt2$. This leaves just $b_b=\pm1$.
Define
$$
 Q_j=\frac12\left[
   (1+(E_j+1)T^2/L_j)^{1/2}+(1+(E_j-1)T^2/L_j)^{1/2}
 \right],\qquad j=a,b.
$$
Since $\ell_j^{-r_j}=T^{-1}(1-\mathrm i r_j)b_j\sqrt{L_j}Q_j$,
one obtains, for $q=(r_a+r_b)/2$,
$$
 \begin{aligned}
 P^{-1}&=\xi (\sqrt2)^q\zeta_8^{\,\nu}
        T^{-q} Q_a^{r_a/2}Q_b^{r_b/2},\\
 \zeta_8&=(1+\mathrm i)/\sqrt2,\qquad
 \nu=m-1+2[b_b=-1]+\sum_{j=a,b\, :\, L_j<0} r_j .
 \end{aligned} \tag{1}
$$
Indeed squaring gives $\mathrm i^m/(\ell_a\ell_b)$, including
the factor $-1$ for each negative leading sign. The square roots of
unit series have constant term one, so only $\xi=\pm1$ is undetermined.
Changing the choice of $\sqrt2$ can be absorbed into the sign $\xi$
in (1).

Choose $z$ so that the first midpoint has $b_b=-1$ and choose $\eta$
so that it has $\xi=1$. The second midpoint can independently have
either sign for $b_b$ and either sign $\epsilon$ for $\xi$. Thus
there are $2^3$ choices for $(m,b_b\text{ at the second point},\epsilon)$.
For each, there are $2^4$ choices of $(z,v,w,\eta)$ when returning
to the physical roots and the lift at two. This explains the 128
branches per pattern.

## 3. Integer-valued sections

The [section calculation](half_sections.py) constructs
$$
 F=G+C H+S K,\qquad C=P+P^{-1},\qquad S=\mathrm i(P^{-1}-P).
$$
Here $G,H,K$ are integral polynomials in the changed roots and
$a,b$, in the squarefree basis of [the one-direction calculation](one-full.md#3-integral-functions-from-specified-signed-roots).
The code uses the degree as an upper bound and also records even and
odd parts separately. $G$ omits its constant monomial. At a full
row, $P$ has order $q$ in units of $v_p(T)$ since the orders of
$\ell_a,\ell_b$ in these units are $r_a,r_b$. Require nonnegative
order for $G$ and order at least $|q|$ for each of $H,K$.
This needs expansion only through $T^0$, and also suffices at the
conjugate orientation.

At each midpoint impose cancellation of all strictly negative powers
of $T$ in $F$ itself, using (1) with the selected sign and its inverse.
As in the original calculation separate the four masks in the omitted
roots $x'_o,y'_o$ and the four scalars $1,\mathrm i,\sqrt2,\mathrm i\sqrt2$.
The multiplication by $P^{\pm1}$ shifts order by at most one.
Consequently expansion of the ordinary monomials through order zero
is sufficient. The factors $2^{24},2^{32}$ clearing denominators
in the two stages are checked for exactness.

For any degree $d\le15$ used, clearing denominators in the full
constraints by $\prod_j L_j^{\lfloor d/2\rfloor}$ leaves degree
at most $4\lfloor d/2\rfloor$ in the slope $h$. There are $2d+4$
distinct samples, none at a zero of a multiplier. At a midpoint
each power $T^{2k}$ in a unit factor or the offset powers contributes
degree at most $k$ in $h$. This holds for the half powers as well by
differentiating $f=u^\alpha$, which gives
$$
 n f_n=\sum_{k=1}^n((\alpha+1)k-n)u_k f_{n-k}
$$
for $u_0=f_0=1$. After allowing the order shift of one, the largest
total $k$ used in a negative power is $\lfloor d/2\rfloor\le7$.
Thus the eight samples $0,\ldots,7$ suffice.

The two-stage kernel computation first imposes the full-row conditions,
then the midpoint conditions in that basis. Modular pivots may discard
redundant phase columns. Discarded coordinates are set to zero.
[Integer multiplication](sections.py) verifies the resulting vectors
against all supplied equations. Only integral combinations are used
afterwards. These sections evaluate to rational integers. At each
center prime the chosen expansion has no pole, at two the new phase
is a unit, and away from these primes the Gaussian factorization
introduces no denominators. Rationality follows since $C,S$ are
twice the real and imaginary parts of $P$.

## 4. Dyadic certificate and repeated diagonals

Set $a=16U,b=16V$. Expand the roots and $P_0$ with constant one.
The degree-$n$ piece of a root has coefficients divisible by
$2^{2n+1}$ for $n\ge1$, by the binomial formula in
[the original lifting argument](one-full.md#4-small-integer-values-and-two-variable-lifting).
In $z_a,z_b$ the even-degree pieces come from $x_a,x_b$ unchanged,
and the odd ones are multiplied by $\mathrm i$. Thus the degree-$n$
piece of $z_a z_b^s$ has the same divisibility for positive $n$.
Compute the square root recursively. For $n\ge1$ its coefficient is
half the degree-$n$ piece of this product minus half the sum of
products of two positive-degree pieces of the square root.
Induction gives divisibility by $2^{n+1}$ since $2n+1\ge n+2$.
The resulting series converges to the unique root congruent to
one modulo four.

[The lifting code](half_lift.py) computes these series modulo $2^{40}$
through degree 40. It recovers the constant of each initial section
exactly using the checked bound $2\sum|F_m|<2^{39}$ on its absolute
value. The weights in the original lifting proof are multiplied by
two for the terms of $H$ and $K$ since $|C|,|S|\le2$. The remaining
steps are the same. Take integral combinations, check divisibility of
the nonconstant coefficients by $2^{16}$, and bound
$(F-F(0,0))/2^{16}$ by an explicit integer using the triangle inequality.
All higher-degree terms disappear modulo $2^{24}$ after division.
The code only uses lattice reduction to choose integer matrices.
It recomputes the bounds, coefficients and divisibility after applying
each chosen matrix. The enumeration of residue pairs and the
two-by-two minor test use [the original lifting code](dyadic_sections.py).

For a singular branch the program can first verify exact factors
$(U-V)^i(U+V)^j$ of a normalized section. Here is the
[multiplicity check](half_diagonals.py). For $d=\pm1$ substitute
$$
      a=t,\quad b=dt+4\Delta u,\qquad
      \Delta=(1-t^2)(1-4t^2).
$$
The order in $u$ equals the multiplicity at $b=da$ in characteristic
zero since $4\Delta$ has nonzero constant term. At $u=0$ the only
nonconstant radicals are $\sqrt{1+ct}$ for $c=\pm1,\pm2$.
Ordinary root expansions relative to their leading radicals have
coefficients $\binom{1/2}{k}(4\Delta l/(1+ct))^k$ where $l$ is the
coefficient of $b$ in the radicand. The same formula with $-1/2$
gives the reciprocal expansions.

Write $C_0=2\Re P_0,S_0=2\Im P_0$. On $b=da$ one has
$P_0=z_a$ if $s=d$ and $P_0=1$ otherwise, by the chosen constant
term. Differentiating $P_0^2=z_a z_b^s$ and using
$\partial_b z_b/z_b=\mathrm i/(2x_by_b)$ gives
$$
             \partial_u(C_0,S_0)=s\frac{\Delta}{x_by_b}(-S_0,C_0).
$$
The prefactor without $s$ starts at
$\sqrt{1-t^2}(1-4t^2)$. These formulas determine the coefficients
at $u=0$ with integer polynomial arithmetic by keeping $n!$ times
each degree-$n$ phase coefficient. Use $(C,S)=\eta(C_0,S_0)$
for $z=0$ and $\eta(-S_0,C_0)$ for $z=1$. At each order through
four the program reduces pairs of equal radicals and checks every
squarefree mask exactly. It claims a factor only through the
consecutive orders that vanish. Each verified linear factor can
be divided out of the dyadic series by monic division, preserving
integrality and convergence, exactly as in the
[two-direction argument](two-full.md#an-extra-local-uniqueness-check).
At a proper grid neither diagonal factor vanishes. The quotient must
therefore vanish whenever the original bounded integer is forced to
be zero.

## 5. Completed exclusions

The following three patterns cannot occur under the stated hypotheses.
The degree column gives the maximum in $G$. For the first row $H,K$
have the same bound, and for the last two they have bound one less.

| Canonical matrix | Degree | Signed branches |
| --- | ---: | ---: |
| `----/--0+/--+0/-+-+` | 10 | 128 |
| `----/--++/-+-0/-+0-` | 12 | 128 |
| `----/--++/-+-0/-++0` | 12 | 128 |

The [driver](two_edges.py) gave 4 empty residue sets and 380 branches
with an isolated origin. The maximum depth was 23. Both conclusions
exclude a proper grid. Run the following in this directory with
Python 3.14.4, python-flint 0.9.0 and NumPy 2.3.5 to reproduce the
calculation. A successful certificate requires all branches to finish.

```sh
python3 two_edges.py
```
