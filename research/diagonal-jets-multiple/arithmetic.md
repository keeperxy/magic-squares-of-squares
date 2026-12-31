# Arithmetic of the two midpoint signs

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the hypotheses, notation and numbered formulas of the
[geometric argument](README.md). Put $H=\log_2 G$.
The calculation follows the
[two-prime product bound](../diagonal-jets/arithmetic.md)
with a degree-eight parameter curve, more classes, and the
same local frame at every prime.

## 1. The coefficient algebra and local equations

Write $a_*=GX$, $b_*=G$. The first is integral since the
only poles of $X$ have orders $g_p$ above $p\in\Pi$. Use the
algebra
$$
 \begin{aligned}
  \mathcal A=K[\beta_1,\beta_2,\beta_3]/\big(&
          \beta_1^2-(a_*^2+b_*^2),\\
      &\beta_2^2-(b_*^2-2a_*^2)(b_*^2-a_*^2),\\
      &\beta_3^2-(2b_*^2-a_*^2)(b_*^2-a_*^2)\big).
 \end{aligned}
$$
It has dimension eight over $K$. Each factor splits into two
distinct roots over the algebraic closure. Thus the algebra
after extension of scalars to $\mathbf C$ over $K$ is the
product of the eight lifts $P$ over $X$, with
$$
         \beta_1=G E(P),\qquad
         \beta_2=G^2 F(P),\qquad
         \beta_3=G^2 J(P).
$$
This requires no independence of the specialized square classes.
Use the eight squarefree monomials $\beta_I$ and their multiples
by $\sqrt2$ as a rational basis.

At either place over $p\in\Pi$ and any lift $P$ to a local
algebraic closure, choose the branch of (7) whose leading values
agree in reduction with the corresponding radical values at
$P$. At infinity first divide by $X,X^2,X^2$ respectively.
The leading values are $\pm1$ or $\pm\sqrt2$, distinct in odd
residue characteristic. Thus for class $C$ of $p$ the table
of [§3](README.md#3-the-fixed-curve-and-its-marked-points)
includes the actual reductions. In particular, each product
$\delta_j$ times its matching scaled radical reduces to one.
The other two choices in the table, the sign of $R_1$ and
the ratio $R_2/R_1$, are resolved by the actual reductions
of $W_1,W_2$ or their scaled values. These choices may vary
over extensions of a place.

Divide orders by $g_p$. In (5) put $m_0=X$ at zero or $1/X$
at infinity, of scaled order one. With $t=s$ or $1/s$ the
framed roots satisfy
$$
 R_i^2=r_i' m_0^2+s_i'+c_i't+
                   (r_i'/m_0^2+s_i')t^2 ,
 \qquad
 (r_i',s_i',c_i')=(1,-1,8),(1,-1,4),(1,1,-4),(2,-1,2).
                                                                    \tag{1}
$$
Substituting $t=m_0t'$ gives integral coefficients and unit
constant terms. The square root expansions with the selected
values are integral in $t'$ since $p$ is odd. All other powers
of $t$ in the framed basis are nonnegative by (6). Thus if
$U=D$ or $1/D$ at the respective places, one of the two
lists $J_j$ for this branch and class satisfies
$$
              U^L c=\sum_{j\ge0}J_jU^j,\qquad
          \operatorname{ord}_{\mathfrak p\text{ or }\bar{\mathfrak p}}
                      J_j/g_p\ge-j .                             \tag{2}
$$
Convergence to the actual point follows from
$\operatorname{ord}U/g_p=\omega_p>1$ and uniqueness of the
square root with the prescribed reduction.

## 2. Bounds for the fixed rows

For $j$ of positive weight we have $j<NS\le972.8$. We show
that through $J_0=973$ the linear equations from the two rows
at each index can be imposed using integral coefficients in
$\mathcal A$. This also controls their size.

Write $(a,b)=(a_*,b_*)$ at zero and interchange them at
infinity, so $m_0=a/b$. Put
$$
      B_i=r_i'a^2+s_i' b^2,\qquad C_i=r_i'b^2+s_i' a^2,
      \qquad \gamma^2=B_1=B_2 .
$$
All $B_i$ are nonzero. Up to the signs in the table the four
initial values are
$$
         \gamma/b,\quad \gamma/b,\quad \beta_1/b,\quad
                \beta_*\gamma/(b B_1),
$$
where $\beta_*=\beta_2$ at zero and $\beta_3$ at infinity.
Indeed $\beta_*^2=B_1B_4$. Multiply each initial value by the
truncated series
$$
        \sum_{j=0}^{J_0}\binom{1/2}{j}
                \left(\frac{c_i' b^2}{B_i}t
                        +\frac{C_i b^2}{a^2 B_i}t^2\right)^j .
$$
Use the common multiplier
$$
              R=4^{J_0} b B_1 (a^2 B_1 B_3 B_4)^{J_0}.
$$
It clears every series since $4^j\binom{1/2}{j}$ is integral.
Give $a,b,\gamma,\beta_1$ degree one and $\beta_2,\beta_3$
degree two. Each numerator and $R$ itself have degree at most
$3+8J_0$ and sum of absolute coefficients below $2^{10000}$.
Indeed $a^2 B_1 B_3 B_4$ has coefficient sum at most 12 and
its product with either parenthesis of the indicated form has
coefficient sum at most $8\cdot6+3\cdot6<128$. This suffices by
$2\cdot4^{J_0}(J_0+1)128^{J_0}<2^{10000}$.

Now use the common multiplier $R^4$ for each framed row.
The resulting polynomials have degree below 32000. Reduce
$\gamma^2=B_1$ and separate the parts independent of and
multiplying $\gamma$. They span exactly the same row space as
the two signs of $\gamma$, since $R\gamma\ne0$. Thus these
equations hold over $\mathcal A$, including at every conjugate
of the local lifts. Multiplying by one of the 16 basis elements
of $\mathcal A$ and reducing its radical squares still leaves
degree below 32000 and coefficient sums below $2^{41000}$,
allowing a factor two for $\sqrt2^2$. Indeed each original
product uses at most three factors $\gamma$ and at most one of
each $\beta_i$. The polynomial substitutions for their squares
have coefficient sums at most six. Since $|a|,|b|<16\cdot2^H$
at both embeddings, the integer coordinates after substitution
are bounded by $2^{41000}(16\cdot2^H)^{32000}$ up to a factor
two from the rational basis of $K$.

## 3. Coefficients on the parameter curve

For each subset $I$ of the three radicals $E,F,J$ take
$Q_I$ to be their indicated product, divided by $1-M^2$ if
both $F,J$ occur. Then $\Delta_I=Q_I^2$ is a squarefree
polynomial for nonempty $I$. Let
$$
      \Delta=(1+M^2)(1-2M^2)(1-M^2)(2-M^2).
$$
All $\Delta_I$ divide $\Delta$ over $\mathbf Z$.
Put $d_I=\deg\Delta_I/2\le3$.
A basis of the functions with pole bound $T Z_\infty$ is
$$
                 M^j Q_I,\qquad 0\le j\le T-d_I .
$$
The radical characters separate these independent functions.
They have no finite poles since their squares are polynomials.
The count $8T-8$ follows from $\sum_I d_I=16$, agreeing with
Riemann–Roch.

For each $Q_I$ the extreme coefficients of $\Delta_I$ are
one or two, and its coefficient sum is at most 36. At zero
or infinity, after extracting its initial power, expand the
square root after dividing by the initial coefficient.
Through order $N$ the common denominator divides $2^{3N}$
and the absolute coefficient sums are below $2^{7N}$, using
the two embeddings of $K$. This follows by summing the
binomial expansion through index $N$, with denominator $4^j$
for $\binom{1/2}{j}$ and cost at most $2^j$ for the initial
coefficient divisor. Multiplication by $M^j$ and the
regularization at infinity only shift the expansion.

Form the vector $f$ of [§4](README.md#4-pairing-the-branches-and-interpolation)
in this basis with coefficients in $\mathcal A$. Restrict the
cleared equations to $\mathbf Q$. The integer matrix has
$$
       n=16d(8T-8)<2^{19}N
$$
columns and maximum absolute entry bounded by
$A_0=2^{16N+10^6(H+1)}$, using §2 and the preceding expansion.
Each matrix entry uses one scalar Taylor coefficient for a
fixed column and local order.

Over $\mathbf C$ there are 16 systems for the two embeddings
and eight lifts. In the kernel the vanishing of the first
$r$ coefficients of $cf$ in all systems has codimension $16r$
by §4 of the geometric argument. Apply the
[integer-fiber count](../diagonal-jets/arithmetic.md#3-a-small-solution-with-a-nonzero-scalar-jet)
with $n$ columns and codimension $16r$. Thus there exists
an integral solution with at least one nonzero scalar jet
and with coordinates at most
$$
  Z=\left\lceil(4n A_0)^{n/(16r)}\right\rceil+1,\qquad
                 \log_2 Z\le2^{28}N+2^{44}H .                  \tag{3}
$$
Indeed $r\ge N/129$ and $n/(16r)<2^{23}$.

## 4. The nonzero value

Choose a summand with a nonzero scalar jet and work in its
field of values. For some $0\le k<r$ we have
$$
        I'=2^{2k}\Delta(X)^k c\,(\partial_k f)(P)\ne0,
                 \qquad \partial_k f=[h^k]f(M(1+h)).
$$
Here only $M$ varies on the curve, and all coefficient
values stay fixed. For a basis function $M^j Q_I$, the
binomial expansion of
$$
      (1+h)^j\left(1+
         \frac{\Delta_I(M(1+h))-\Delta_I(M)}{\Delta_I(M)}
                 \right)^{1/2}
$$
shows that the prefactor clears all denominators.
Every $Q_I(P)$ is integral outside $\Pi$ by its square.
Thus $I'$ is integral there as well. At every archimedean place
$$
                  \log_2 |I'|\le2^{29}N+2^{45}H .              \tag{4}
$$
For instance the coefficient sum of
$\Delta_I(M(1+h))-\Delta_I(M)$ is below $2^{14}$.
The sums for $\Delta$ and $\Delta/\Delta_I$ are at most 36.
After clearing and factoring out $Q_I$ the resulting polynomial
in $M$ has degree at most $T+8k$ and coefficient sum at most
$(k+1)2^{T+24k}$. Use $|X|<16$, $|Q_I(P)|<2^{20}$,
$|\beta_I|<2^{5H+30}$, $|c_j|<2^{2000}$, (3) and $n$ terms.

At each place over $p\in\Pi$ use (2). In the expansion at the
selected branch of (7), the operator $\partial_k$ preserves
every order condition, since it multiplies the Laurent coefficient
of $M^a$ by $\binom{a}{k}$ for every integer $a$. The regularized
coefficients are integral at these odd primes. For an index $j$
with $a_{Cj}>0$ the corresponding contraction with the frozen
row, multiplied by $U^j$, has order divided by $g_p$ at least
$$
             a_{Cj}-j+j\omega_p\ge N-j .
$$
The tail starts at $j_0=\lceil N/\omega_C\rceil\le973$ and
has the same lower bound with $j=j_0$, since
$j\omega_p-j$ is increasing. Undoing the frame and at infinity
also the regularization costs $L\omega_p$ at both places and
$T$ more at infinity. The factor $\Delta(X)^k$ costs at most
$8k$ at infinity. Consequently at every extension of each
indicated place we have
$$
 \begin{aligned}
       \operatorname{ord}_{\mathfrak p} I'/g_p
                         &\ge N-973-L\omega_p,\\
       \operatorname{ord}_{\bar{\mathfrak p}} I'/g_p
                         &\ge N-973-L\omega_p-T-8k .
 \end{aligned}
$$
The product formula with (4), using the weights $1/2$ of the
two split places, gives
$$
          (2N-T-8r-1946-2L\bar\omega)H
                            \le2^{30}N+2^{46}H .
$$
By (3) of the [theorem](README.md#1-statement) we have
$2L\bar\omega\le8.08L/S<1.064(N+1)$.
The left side exceeds $0.08NH$. As $N>10^{16}$, this proves
$H<10^{11}$ as claimed.
