# Comparing gap powers with a transported Wronskian

**Proposed proof, 2026-12-29. AI-generated and unrefereed.** Use the
[three-group hypotheses](README.md) and write
$$
      g_P=n\log_2 P,\qquad g_Q=r\log_2 Q,\qquad g=g_P+g_Q .
$$
Choose either intermediate group as $Q$. Partition the slots into
the two pairs with equal $P$ signs after orienting by the full row.
This is the pairing for the two products with large $Q$ component
in [the paired determinant](../near-full/README.md#2-a-square-root-with-a-specified-expansion)
after switching individual slots. Call it aligned when the corners
form one pair and the edges the other, and mixed otherwise.

**Theorem.** With absolute effective constants,
$$
  g_Q\le
  \begin{cases}
     2g_P+O(\sqrt g)&\text{aligned},\\
     3g_P+O(1)&\text{mixed}.
  \end{cases}
$$
In particular the ratio bound 16 from the
[gap comparison](../near-full/) can be reduced asymptotically
on any sequence with unbounded gap heights. We also obtain
an explicit inequality below independent of the large constants
in [the quadratic bound](slopes.md). The mixed estimate follows
from the previously constructed four approximants. For the aligned
estimate we transport **one** short row and prove its Wronskian
cannot have high multiplicity at the gap phase.

## 1. Aligned input

Use [Section 2 of the gap comparison](../near-full/README.md#2-a-square-root-with-a-specified-expansion)
with the large group $Q$. In the notation there $q=\ell/r$,
$t_0=s^2$ with $s=\pm X^{\pm n}Y^{-r}$ and
$\Xi=\pm X^a Y^{2\ell}$ with $a\in\{0,n,-n\}$.
In particular $\Xi^{\pm1}$ cost at most one unit of pole
order over $P$ in the units below. Here $s$ denotes a phase, independently
of the slope notation in the preceding note. There is a rational
$W$ with $|W|\le4$, integral outside $P,Q$, of pole order at
most one in units of $|\operatorname{ord} t_0|$ over $P$.
At the poles of $Y$ over $Q$ use the same units, so $t_0$ has
order one and $\Xi$ has order $-q$. Then
$$
  W=\Xi F(t_0)+O_Q(q),\qquad f(t)=F(t)^2=1+4t
                                      \ \text{or}\ 4+t,
$$
with positive constant term for $F$. The error notation gives
a lower bound on order. At the other places over $Q$ we have
the conjugate expansion with $\Xi^{-1}$ and $F(1/t_0)$.
In particular $W\ne0$. At an actual $t_0$ both $f(t_0)$ and
$f(1/t_0)$ are nonzero by complex absolute values.

Take any real $\epsilon$ satisfying
$$
       0<\epsilon\le1/16,\qquad
       \epsilon q\ge 20,\qquad \epsilon^2 g\ge 2^{20}.
$$
We will show
$$
                    g_Q\le 2g_P+100\epsilon g.               \tag{1}
$$

## 2. Simultaneous approximations

Put $L=\lfloor 2q/3\rfloor$, $K=\lfloor q/3-\epsilon q\rfloor$,
$J=\lfloor\epsilon q\rfloor$. Seek Laurent polynomials $A,B,C$
of support in $[-L,L]$ with
$$
       AF-B=O(t^{q+K})\quad(t\to0),\qquad
       A(t)F(1/t)-C=O(t^{-q-K})\quad(t\to\infty)
$$
where all fractional order thresholds are rounded up. There are $6L+3$ unknowns against at most
$2(L+q+K+1)$ equations, leaving dimension at least $\epsilon q$.
All three entries in a nonzero solution are nonzero. Indeed
$A=0$ forces $B=C=0$, while $B=0$ would force $A$ to start
above $L$, and similarly for $C$.

There is a nonzero integer solution with
$$
        \log_2(\|A\|_1+\|B\|_1+\|C\|_1)\le 256q/\epsilon.     \tag{2}
$$
For details, through degree $3q$ the binomial series has a
common dyadic denominator at most $2^{12q}$ and absolute
coefficients at most $2^{7q}$, since the binomials of exponent
$1/2$ have denominators dividing $4^j$ at index $j$.
The cleared entries are at most $2^{20q}$. Use the
[box argument](slopes.md#2-first-integral-expression) over the
integers with at most $5q$ columns and $c=\epsilon/5$.

## 3. Transport and nonvanishing

Write $U=(A,B,C)$ and $V=(1,F(t),F(1/t))$, and put
$f_*=f(1/t)$. As in
[the aligned transport](../one-wide-row/aligned.md), let
$$
 U_{i,j}=(4ff_*)^j[z^j]\,
         U_i(t(1+z))\,\frac{V_i(t)}{V_i(t(1+z))},
 \qquad 0\le j\le J.
$$
These are integral Laurent polynomials supported on $[-L-j,L+j]$.
Indeed the two nontrivial ratios expand as
$(1+c t z/f)^{-1/2}$ and
$(1-c t^{-1} z/((1+z) f_*))^{-1/2}$ for $c=4$ or $1$.
The half-integral binomial denominators divide $4^j$ through
index $j$. For each row the sum of coefficient norms has base-two
logarithm at most $512q/\epsilon$. For example, each input
monomial contributes a sum over $0\le m\le j$ with factor
$(4ff_*)^j(ct^{\pm1}/f_{\bullet})^m$ of coefficient norm at
most $100^j$, where $f_{\bullet}=f$ or $f_*$. The half-integral
binomial has magnitude at most one and the remaining coefficient
of $(1+z)^{l}$ has magnitude at most $2^{L+2j}$, by $|l|\le L+j$.
Use (2).

Some value
$$
       E_j=W U_{1,j}(t_0)-\Xi U_{2,j}(t_0)
                             -\Xi^{-1}U_{3,j}(t_0)
$$
is nonzero. To see this take the determinant $D(t)$ of the rows
$j=0,1,2$. It is a nonzero Laurent polynomial. Up to nonzero factors
it is the Wronskian of $A,B/F,C/F(1/t)$. These three functions are
linearly independent over the constants because the two square
roots can be negated independently. The radicands have distinct
simple nonzero roots, so neither nor their product is a square
in $\mathbf C(t)$. For the Wronskian criterion one can take
analytic germs at an ordinary point and choose a constant basis
with distinct vanishing orders. The leading determinant is then
a nonzero Vandermonde times the leading coefficients.

If all $E_j$ vanished, the analytic germ
$$
  W A(t)-\Xi F(t_0) B(t)/F(t)
        -\Xi^{-1} F(1/t_0) C(t)/F(1/t)
$$
would vanish to order at least $J+1$ at $t_0$, by the definition
of transport. Choose either local square root consistently.
Use this germ in place of $A$ in the Wronskian. This multiplies
it by the nonzero constant $W$. Therefore $D(t)$ has order at
least $J-1$ there, since at most two derivatives occur and all
scaling factors are units at $t_0$.

The primitive minimal polynomial of $t_0$ has leading coefficient
$(P^n Q^r)^4$. Indeed $t_0$ is nonreal by its nonzero valuations
and $t_0+t_0^{-1}$ has denominator exactly $(P^n Q^r)^4$.
Clearing a monomial in $D$, Gauss's lemma thus implies
$$
       4g(J-1)\le\log_2\|D\|_1\le 2048 q/\epsilon .
$$
This contradicts $J-1\ge\epsilon q/2$ and $\epsilon^2g\ge2^{20}$.

## 4. Using the nonzero value

At zero the transported error is the coefficient of $z^j$ in
$$
 (4ff_*)^j(AF-B)(t(1+z))\,F(t)/F(t(1+z)).
$$
Thus the order of approximation drops by at most $j$. The same
holds at infinity. Substituting the expansions of Section 1 shows
that $E_j$ has order at least $K-j$ at both places over each
prime of $Q$, since $q-L\ge K$. Above $P$ its pole order in the
respective units is at most $L+j+1$. Elsewhere it is integral.
Taking norms or clearing the $P$ denominators gives
$$
       4(K-J)g_Q\le 4(L+J+1)g_P+513q/\epsilon .
$$
Using $K-J\ge q/3-2\epsilon q-1$ and
$L+J+1\le 2q/3+\epsilon q+1$, this yields (1) by the assumptions
on $\epsilon$.

Take $\epsilon=\max(20/q,2^{10}/\sqrt g)$. When this exceeds
$1/16$ either $q$ or $g$ is bounded, so $g$ is effectively bounded
by [the quadratic estimate](slopes.md#7-tracking-one-explicit-constant).
Otherwise (1) gives $g_Q\le2g_P+O(g/q+\sqrt g)$, with $g/q$
also effectively bounded by that estimate.

## 5. Mixed pairs

Here put $q=2\ell/r$. For $q\ge100$ use
[the mixed approximants](../one-wide-row/mixed.md) with $H=q$ and
the extra denominator over $P$ as in
[the comparison at large slopes](../near-full/README.md#4-larger-slopes).
With $j=\lfloor q/2\rfloor+1$,
$K=\lfloor(j-3)/2\rfloor$ and $b=K+j+1$, one of the four values
is nonzero and the proofs there give
$$
      (2K-2)g_Q\le (2b+2)g_P+(2K-2)\log_2 625.
$$
Since $j\le 2K+4$, $(b+1)/(K-1)\le3+9/(K-1)$.
Thus $g_Q\le3g_P+O(1+g/q)$. As before $g/q$ is bounded, and
$q<100$ gives bounded $g$. This completes the proof.
