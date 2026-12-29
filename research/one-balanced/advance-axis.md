# Completing the nonsquare obstruction for an edge index

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** Continue [the outer product argument](advance-outer.md)
with a balanced corner, $m=1$ and $z$ an edge. Take the omission
$b$ and $z=c$ as there, and write the balanced row as
$(1,0,\epsilon,\delta)$ in order $a,b,c,d$.

**Theorem.** Suppose each of $Q_c,Q_d$ consists of one prime
power. There is no restriction on the number of primes in $Q_a$.
At every height,
$$
 \boxed{\quad
   \epsilon=\delta\ \Longrightarrow\ L_a\text{ is nonsquare},
   \qquad
   \epsilon\ne\delta\ \Longrightarrow\ L_b\text{ is nonsquare}.
   \quad}
$$
In the second case the signs required at $P$ and $Q_c$ need
not agree. More generally the theorem needs only a common sign
within $Q_c$ and within $Q_d$, separately, on the indicated axis
as in [the sign condition](advance-outer.md#1-which-center-primes-impose-a-sign).
Together with [the case $z=a$](advance-outer.md#4-the-balanced-row-restricts-the-direction-indexed-by-a),
this supplies a specific nonsquare outer product in **every**
$m=1$ corner case with four prime divisors.

We use the [earlier calculation](advance-outer.md#5-alignment-indexed-by-an-edge)
when $\epsilon=\delta=1$. In the three remaining cases
$p\equiv1\bmod8$, since one of the ordinary phase ratios requires
$-1$ to be a fourth power at $p$. In particular $P\ge17$.

## 1. The square assumption

Set
$$
 Q=Q_c,\qquad B=Q_d,\qquad S=Q_a,
 \qquad q=\log Q,\quad b_1=\log B,\quad s=\log S,
 \quad g=\log P,\quad l=\log5,\quad h_2=\log2 .
$$
Let $j$ be 0 for equal signs and 1 for opposite signs. Suppose
the indicated product is square. Then
$$
                        s>q+b_1-jg-h_2.                          \tag{1}
$$
Indeed $Q,B$ are the two full blocks with opposite edge signs
on the selected axis, with distinct sign pairs. Take the signs of
the two axial square roots so $(QB)^2\mid eT$ in
[the axial construction](advance-outer.md#1-which-center-primes-impose-a-sign).
For equal signs use the exchanged middle. Then $P$ also divides
$eT$, as both integer square roots and $eA$ are divisible by
$P$ by the exchanged factorization. For opposite signs use the
ordinary middle and impose no divisibility at $P$. Now $T<2$
and $e=PQBS$ give (1).

We shall also use the [comparison of $z=c$ with $a$](bounds.md#1-indexing-the-comparisons)
$$
             B>P^2/\sqrt2,\qquad
             B>P^4/2\quad\text{if }\epsilon=1.                  \tag{2}
$$

## 2. Two projections

Let $\eta$ be the completing sign at $b$ of the full row
$s_c=(1,\eta,\epsilon,\delta)$. The missing row is
$s_*=(-1,\eta,\epsilon,-\delta)$, and
$s_d=(1,\eta,-\epsilon,-\delta)$. For an orientation $r'$
form $w_i=r'_i W_i^{r'_i}$, using the physical phases and
numbering the slots from 0 in the indicated order. Take the
[Vieta variables](advance-vieta.md#1-orientation)
$$
        t^2=w_0 w_3/(w_1 w_2),\quad
        U=t w_1/w_0,\quad V=t w_2/w_0 .
$$
We take two arrangements.

| Projection | Order | $r'$ | $h(U)$ | $h(V)$ | Variable replaced first |
|---|---|---|---|---|---|
| I | $(c,b,d,a)$ | $s_d$ | $3g+4q$ | $g+4s$ | $V$ |
| II | $(c,d,a,b)$ | $-s_c$ | $g+4s$ | $g+4b_1$ | $U$ |

Here $h$ is the logarithm of the norm of the reduced Gaussian
denominator. In both cases $t,U,V$ belong to the rational Gaussian
circle and $h(t)=g$. Indeed the exponent signs for $t^2,U^2,V^2$
in the ordered $w_i$ are $+--+,-+-+,--++$, giving the missing
vertex and the vertices indexed by $c,a$ or $a,d$, respectively,
up to inversion and torsion. This proves the heights by
orthogonality. At the place $\pi$ above $p$ of the original
ordinary poles, $t$ has a pole of order $k$. The orders of $U,V$
are $-3k,-k$ in I and $-k,-k$ in II. In II,
$$
                     U/t,V/t\equiv1\pmod{\pi^{2k}},
$$
because the three ordinary offsets differ by integral quantities
and their phases with orientation $-s_c$ all have zeros there.

The projected polynomials are as follows. They are obtained by
multiplying the [projection](advance-vieta.md#2-two-replacements)
by $UVt$, with the minors in the given slot orders. The factors
$r'_i$ in $w_i$ preserve the imaginary parts.
$$
 \begin{aligned}
 F_1={}&U^2(-t^2V+tV^2-t-V)+U(-2t^2V^2+t^2-V^2+2)
                    +t^2V+tV^2-t+V,\\
 F_2={}&V^2(-t^2U-tU^2-t+U)+V(2t^2U^2+t^2-U^2-2)
                    -t^2U+tU^2+t+U .
 \end{aligned}
$$
In each projection take three alternating replacements, using
subscripts for the replacement number. They exist on the rational
Gaussian circle by [the second-root argument](../near-full/vieta.md#2-the-second-root-always-exists).

## 3. Residues after three steps

All congruences in this section are modulo $\pi^{2k}$.

**I.** We have
$$
                  tV_1\equiv-1,\qquad tU_2\equiv2,\qquad
                  V_3/t\equiv1/3 .
$$
In the quadratic in $V$ the leading and constant coefficients
have order $-7k$ from $tU^2,-tU^2$, hence $V_1$ has order $k$.
In $F_1(U,v/t)/(U^2t)$ the leading expression is $-v-1$.
At $V_1$ the linear and constant coefficients of the quadratic
in $U$ have orders $-2k,-k$, so $U_2$ has order $k$ by the
reciprocal sum of the roots and the order of $U$. In
$F_1(u/t,v/t)/t$ the leading expression is $u+v-1$.
Finally at $U_2$ the leading and constant coefficients in $V$,
divided by $t$, reduce to $-3$ and 1, giving the last congruence
by the product of roots.

Thus $V_3/t$ has no denominator at $p$ and differs from $1/3$
by absolute value. Write it as $a_0/\bar a_0$ with $a_0$ of
norm equal to the reduced denominator norm, up to a unit factor
on the numerator. The corresponding nonzero numerator of
$3V_3/t-1$ has absolute value at most $4|a_0|$ and is divisible
by $\pi^{2k}$. Hence
$$
                    h(V_3)\ge3g-4h_2 .                            \tag{3}
$$

**II.** We have $\operatorname{ord}_\pi U_1\ge3k$ and
$$
                    tV_2\equiv-1,\qquad U_3/t\equiv-1 .
$$
Indeed the extreme coefficients of $F_2$ in $U$ are
$2t^2V-tV^2+t-V$ and $t^2V-tV^2+t-2V$. At $V/t\equiv1$ the
first has order $-3k$ and the second has order at least $-k$.
Use the product of the roots. In the quadratic in $V$ at $U_1$
the extreme coefficients divided by $t$ reduce to $-1,1$.
At $V_2$ the leading and linear coefficients in $U$ divided
by $t,t^2$ respectively both reduce to $-1$, giving the last
congruence by the sum of roots.

We must rule out equality $U_3=-t$. In fact
$$
   F_2(-t,V)=2(t^3-V)(tV+1),\qquad
   F_2(U,-1/t)=-(t+U)(t^3 U-1)/t^2.
$$
Equality would give $V_2=-1/t$ and then $U_1=1/t^3$ by the
orders. The other root in $V$ at $U_1$ gives
$$
              V/t=(t^6-t^4+t^2+1)/(t^6+t^4-t^2+1).
$$
The denominator is nonzero by the pole of $t$. Clearing the
sixth power of its Gaussian denominator gives
$4b_1=h(V/t)\le6g+4h_2$, contradicting (2) and $P\ge17$.
Thus the [height bound at a unit residue](advance-vieta.md#3-recovering-a-power-of-the-missing-vertex)
gives
$$
                           h(U_3)\ge5g-h_2.                        \tag{4}
$$

## 4. Bounding the blocks and the balanced prime

At the first and third replacements use the
[usual recurrence](../near-full/vieta.md#3-bounded-second-differences)
with additive term $2g+2l$. At the second replacement the
additive term can be taken to be $2g+h_2$. In fact both
quadratics displayed in §2 are written in that second variable.
The leading coefficient has absolute value at most $2\sqrt2$,
as division by $tV$ or $tU$ gives a sum of a real and a purely
imaginary quantity of magnitudes at most two. All three
coefficients vanish modulo 2, since norm-one Gaussian rationals
are units at two and their squares are $1\bmod2$.
Thus the finite maximum in the product-formula argument gains
$2\log2$ at $1+\mathrm i$, leaving
$2\log(2\sqrt2)-2\log2=h_2$.

The height after three steps is bounded above by four times
the height of the initially fixed variable minus three times
that of the initially replaced variable, plus
$12g+8l+2h_2$. Using (3) and (4) gives
$$
     s\le\tfrac43 q+\tfrac32g+\tfrac23 l+\tfrac12 h_2,\qquad
     s\le\tfrac43 b_1+\tfrac23g+\tfrac23 l+\tfrac14 h_2 .
$$
By (1),
$$
 \begin{aligned}
       s&<(13/4+2j)g+2l+25h_2/8,\\
       b_1&<(31/16+3j/2)g+l+69h_2/32 .
 \end{aligned}                                                    \tag{5}
$$
In particular $B<23 P^{55/16}$.

For $j=0$ we have $e<2 P S^2<2^{29/4}5^4 P^{15/2}$.
The 'equal' row of [the corner certificate](advance-corner.md#6-reproduction)
at alignment 1 and order 22 gives $e>2^{-22}P^{12}$. Hence
$P<512$.

For $j=1$ use two extra rows of the same certificate. In alignment
1 the full exponents are $(-u-v',v',4l')$ in the order $B,S,Q$,
where $l'$ denotes the monomial exponent of $w$.
Impose respective magnitude bounds $4,2,4$, with $H_0=8$
and $L=24$. Run [the weighted calculation](advance_weighted.py)
with the same requirements as the corner certificate.
~~~sh
python3 -B advance_weighted.py
~~~
The columns are pattern, matrix dimensions, number of retained
vectors, residue tuples, tuples needing a second expansion and
bit bound $I$.
~~~
mixed 592 587 38 80 0 98
reverse 592 689 38 80 0 80
~~~
Here the denominator clearing uses $B^4 S^2 Q^4$, so
$$
       P^{48}< 2^I B^4 S^2 Q^4
              < 2^{I+91/4} 5^{12} P^{71/2}
$$
by (1) and (5). Thus $P<4096$ for 'mixed' ($\epsilon=-1$)
and $P<2048$ for 'reverse' ($\epsilon=1$).

## 5. Final finite certificate

Use [the mixed determinant of the missing vertex and the vertex indexed by $d$](advance-outer.md#5-alignment-indexed-by-an-edge).
Write $\alpha_P=x+\mathrm i y$, $\alpha_B=u+\mathrm i v$,
rotating and conjugating so each pair of coordinates is positive
with the first odd. Allow both relative orientations. Both pairs
are coprime. We have $4\mid y$ by $P\equiv1\bmod8$, and
$u,v<5P^{7/4}$ by (5).

If $\epsilon=-1$, the comparison at $a,c$ gives
$$
        P^2\mid u^2-v^2\pm 2uv .
$$
Indeed $X_a$ is the phase for $B$, and its fourth power is
$-1$ modulo $\pi^{2k}$, as in
[the negative sign calculation](advance.md#3-an-edge-and-a-gaussian-integer-quotient).
Here $u$ is a unit at $p$. Thus $v/u$ modulo $P^2$ is
$w\pm1$ with $w^2\equiv2$. For $\epsilon=1$ the same comparison
gives fourth power 1, so $P^2$ divides one of $u,v,u+v,u-v$.

The [C++ certificate](advance_axis.cpp) enumerates these
progressions. Its first parameter loop uses integer prime powers
$P<4096$ of primes $1\bmod8$, with the additional bound $P<2048$
for the positive sign. For each coordinate pair consider
$$
    D=P^2 B^4,\qquad X=P^2\Re(\alpha_B^8),\qquad
    Y=\Re(\alpha_B^8\alpha_P^4)
$$
and also the conjugated choice of $\alpha_P$. For a fixed choice
of signs $i,j'\in\{1,-1\}$,
$$
        (D+iX-j'Y)^2+4(D+iX)(D-j'Y)
$$
must be an integer square. This follows by clearing $D^2$ in
the rational square. Therefore the same sign and conjugation
choice must pass reduction at every prime from 11 through 251,
including any dividing $D$. Precompute masks for the eight choices
as functions of $(u,v)$ modulo each prime. Their intersection is
empty for every eligible pair. The radius calculation uses 128-bit
integers. All products involving unreduced large coordinates use
at least 64 bits, and the modular table calculations use signed
integers with each prime at most 251.

Run in this directory with a C++17 compiler supporting
`__int128`, using a scratch path for the executable.
~~~sh
g++ -std=c++17 -O3 advance_axis.cpp -o "$scratch/axis"
"$scratch/axis"
~~~
The output counts coordinate pairs with repetitions and before
removing nonprimitive pairs.
~~~
135 balanced parameters, 357880941 coordinate pairs excluded
~~~
This finishes the contradiction to the square assumption.
