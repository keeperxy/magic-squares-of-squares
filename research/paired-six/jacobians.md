# Jacobian division for rows 12, 13 and 16

**AI-generated, unrefereed proof, 2026-12-27.** Use the [determinant
table and common inputs](README.md). We follow the
[paired-weight-four descent](../paired-characters/README.md#2-the-finite-descent-computation)
and the formal group method of [Stoll, §3][chabauty]. Row 16 needs
an additional division. A trace calculation below gives the required
precision modulo local torsion.

## 1. Models and square classes

Put $s=h(\epsilon)$, $U=sX$, $\alpha=-st$ and
$$
 H(U)=\frac{(U+s)^d}{s}\,h\bigl(r(U)\bigr),\qquad
 r(U)=
 \begin{cases}
 U/(U+s)&\text{row 13},\\
 \epsilon(U-s)/(U+s)&\text{rows 12 and 16}.
 \end{cases}
$$
In row 13, $s=4$. In row 12, $s=1$, and in row 16 it is 1 or 25.
The [script](verify.gp) checks that $H$ is the monic integral minimal
polynomial of $\alpha$. Its degree $d=2g$ gives $g=3,3,5$ in rows
12, 13, 16 respectively. We obtain a rational point on
$$
 Y^2=f(U)=UH(U)
$$
since $U$ is square and $h(r)$ is required to be square. In every
case $v_2(U)\le-4$.

Let $J$ be the Jacobian. We use the odd-degree Kummer embedding of
[Schaefer][schaefer] and [Stoll, §4][descent]. Over $\mathbb Q$ or
a completion $F$, the group $J(F)/2J(F)$ embeds into the square
classes of $F[U]/(f)$ with square norm. We keep only the component
$K\otimes F$ belonging to $H$. Its norm determines the omitted
component. A point minus infinity gives $[U-\alpha]$ in the retained
component. Closed points use products over the conjugates. At a root
replace the vanishing coordinate by the derivative of $f$. In
particular $T_0=[(0,0)-\infty]$ has class $[-\alpha]$.

At a finite prime $p$ the dimension of $J(\mathbb Q_p)[2]$ is the
number $r_p$ of primes of $K$ over $p$, by the description by branch
subsets. Thus the local Kummer image has dimension $r_p$ at odd $p$
and $r_p+g$ at 2, using an open subgroup isomorphic to
$\mathbb Z_p^g$. The torsion subgroup alone has image of dimension
$r_p$ also at 2, since a half of a torsion point is torsion.

### Allowed global classes

Use $V_S$ from the main note, with all primes above 2, adding those
above 3 for row 13 or 5 for row 16. The script checks that the
polynomial order has index supported on these rational primes by
computing $\operatorname{disc}(f)/\operatorname{disc}(K)$.

For clarity, outside this set the local order is maximal, so distinct
irreducible factors have coprime reductions and each root generates
the full local integer ring of its factor. Thus all Kummer coordinates
have even order. To see this, move a divisor away from the branch
points and infinity. For a point over a finite local extension $M$
with abscissa $b$ of negative order, that order is even by the monic
odd-degree equation. The factors $1-\alpha/b$ are units. For integral
$b$ at most one local factor $h_i$ can have positive order at $b$,
necessarily even. In this case the residue degree $d_i$ of the
root field divides the residue degree $d_M$ of $M$ since reduction
of $b$ generates the same residue subfield as the root. Taking norms
to $\mathbb Q_p$ in the two orders shows that the corresponding
Kummer coordinate has order $d_M v_M(h_i(b))/d_i$, with $v_M$ an
integer order. This proves the assertion even at ramified primes.

For real roots of $f$ in increasing order the first sign must be
positive and the signs at positions $2j,2j+1$ equal. These restrictions
follow from $f(b)\ge0$ and persist under products, with positive
contributions from nonreal conjugate pairs. Apply them after recovering
the sign of the coordinate at 0 by the norm.

For row 13 impose membership in the local image at 3. The abscissas
$0,-21$ give two independent classes, the full dimension. For row 16
at 5 the branch classes already span. In all three rows, branch
classes also span the torsion image at 2.

### Branch calculations

For $f=hk$ over a completion with monic factors and $\deg h$ even,
the sum of branch points above $h$, minus $\deg(h)\infty$, has class
$[h(\alpha)-k(\alpha)]$. At a root of $k$ use $h(\alpha)$, and
at a root of $h$ the derivative rule gives $-k(\alpha)$ modulo squares.
The script includes $T_0$ and uses factors of $H$, adjoining the
factor $U$ to an odd-degree factor.

The approximations are checked by a multivariate Hensel argument.
For the equations $hk=f$ the determinant in the nonleading
coefficients is up to sign $\operatorname{Res}(h,k)$. With
$n=160$ and determinant order $l$ the code requires residuals
zero modulo $p^n$ and $n>2l$. The solution then lifts with the
same coefficients modulo $p^{n-l}$. Indeed the first Newton correction
has order at least $n-l$ by the adjugate, the new residual has order
at least $2(n-l)$, and the determinant order is unchanged. For each
retained value $b$ and prime over $p$ of ramification index $e$, the
script checks $v_P(b)+2e<(n-l)e$, so the square class is stable.
It needs no irreducibility assertion for the proposed local factors.

## 2. Passing from local to global division

Let $C$ be the subspace of $V_S$ satisfying the real and indicated
odd local restrictions. Write $W$ for its localization at 2 and $T$
for the local torsion image. For each allowed $\epsilon$ we obtain

| Row | $\dim V_S$ | $\dim C=\dim W$ | $\dim T$ | $\dim(W+T)$ | With final target |
|---:|---:|---:|---:|---:|---:|
| 12 | 6 | 5 | 2 | 6 | 7 |
| 13 | 11 | 6 | 3 | 8 | 9 |
| 16 | 11 | 6 | 1 | 6 | 7 |

The class of $T_0$ is nonzero at 2 in every row. Thus localization
is injective on $C$ and $W\cap T$ is exactly the line of $T_0$.

Let $\mathcal L=\log J(\mathbb Q_2)$ in integral formal coordinates.
The logarithm has torsion kernel. If a global point has logarithm in
$2\mathcal L$, its local Kummer class comes from torsion. By the
intersection and injectivity just proved, subtracting either zero or
$T_0$ makes the point twice a global point. Repeating gives the
following implication for all $a\ge1$.
$$
 P\in J(\mathbb Q),\quad \log P\in 2^a\mathcal L
 \quad\Longrightarrow\quad
 2^{-a}\log P\in\log J(\mathbb Q).
$$
In particular, if this quotient is congruent to $\log Q$ modulo
$2\mathcal L$, the local Kummer class of $Q$ must belong to $W+T$.

## 3. A trace at infinity

Use the chart $r=1/U,\ w=Y/U^{g+1}$ and $B(r)=r^{2g}H(1/r)$.
It has equation $w^2=rB(r)$ and is smooth at $(0,0)$ since $B(0)=1$.
Take parameter $z_0=w/B(r)=U^g/Y$. Then $r=z_0^2 B(r)$, with an
integral power series solution in $z_0^2$. The required point has
$z_0=2^b u$ for $b\ge2$ and odd $u$.

Write $I(z_0)$ for the point minus infinity. On the smooth open
neighborhood of $(0,0)$ in this chart, the map to the Néron model
extends by the mapping property. Choose invariant differentials
dual at the identity to integral formal coordinates. As in
[Stoll, §3][chabauty], $\mathcal L$ contains $4\mathbb Z_2^g$ and is a
closed $\mathbb Z_2$-module. Locally,
$$
 \log I(z_0)=A_1 z_0+A_3 z_0^3+A_5 z_0^5+\cdots,\qquad
 A_j\in\mathbb Z_2^g.
$$
In fact the pulled back differentials are integral with even series
because the involution negates $z_0$ and $I$. Integration divides only
by odd integers. The series gives the formal logarithm also for
parameters of positive valuation in finite extensions, by convergence
of the formal group logarithm on the first kernel.

The useful extra precision is
$$
                  2A_3\in\mathcal L.
$$
Take $\pi^3=2$ and sum the three conjugate points $I(\pi)$ in the
Jacobian. The sum lies in $J(\mathbb Q_2)$. Its logarithm is the sum
of their logarithms. Only odd powers divisible by three survive, giving
$6A_3+24A_9+\cdots$. Since $4\mathbb Z_2^g\subset\mathcal L$ this
proves the assertion.

Fix any $t_*=2v$ with $v$ odd. Then
$$
 \log I(2^b u)\equiv
 2^{b-1}(u/v)\log I(t_*)\pmod{2^{b+1}\mathcal L}.             \tag{1}
$$
The linear terms cancel. The cubic coefficient of the difference
is divisible by $2^{b+2}$, so its contribution lies in
$2^{b+1}\mathcal L$ by the trace. Higher terms lie in
$2^{b+4}\mathbb Z_2^g$. This argument works also at bad reduction.

For any $t_*$ of valuation one, $U=t_*^{-2}+\operatorname{Tr}\alpha
+O(t_*^2)$. Consequently $I(t_*)$ has Kummer class
$$
 \lambda=[1+4(\operatorname{Tr}\alpha-\alpha)]
$$
by multiplying $U-\alpha$ by $t_*^2$ and reducing modulo 8.
In rows 12 and 13 this is the target of the last column of the table.
For a rational point, dividing (1) by $2^{b-1}$ would put this class
in $W+T$, since $u/v$ is odd. This is the required contradiction.

## 4. Row 16

Here $\lambda$ equals the class of $T_0$. Choose $t_*$ above
$U=1/4$. The certificate constructs $Q\in J(\mathbb Q_2)$ with
$$
              2Q=-I(t_*)-T_0.
$$
This time (1) can be divided by $2^b$. Modulo $2\mathcal L$ the
quotient is $\log Q$, since the sign and the odd multiplier do not
matter. The class of $Q$ is the final target and again lies outside
$W+T$.

Here are the details of the construction. Use monic quintics $c,u_0$
and a unit $\ell$ over $\mathbb Z_2$ satisfying
$$
 4U c^2-(4U-1)u_0^2=\ell H,\qquad
 \gcd(u_0,f(U)\cdot(4U-1))=1.
$$
At zero we have $\ell=u_0(0)^2/H(0)$, a square since
$H(0)=s^9 h(-\epsilon)$ is a nonzero square.
The norm of $\sqrt\ell\,Y-2U c$ is $U(4U-1)u_0^2$. The function
has its only pole at infinity of order 12. It has simple zeros at
$(0,0)$ and one point above $1/4$, and double the multiplicities of
$u_0$ above its roots. Only one sheet vanishes at each of those roots
by coprimality. Taking the divisor above $u_0$ with undoubled
multiplicities and subtracting $5\infty$ gives $Q$ with retained
class $[-u_0(\alpha)]$.

The lists `half1` and `half25` give approximations for $s=1$ and
$s=25$. Put $\ell=u_0(0)^2/H(0)$ initially. The eleven Jacobian columns
for the coefficient equations are the coefficients of
$$
 8Uc\,U^j,\quad -2(4U-1)u_0 U^j\quad(0\le j<5),\qquad -H.
$$
The verified equations hold modulo $2^{160}$ and the determinant
order is 60. The Hensel argument of Section 1 gives exact data
agreeing modulo $2^{100}$. The resultant order for the coprimality
condition is below 100 and the square-class precision is checked as
in Section 1. This completes the last row.

[schaefer]: https://doi.org/10.1006/jnth.1995.1044
[descent]: https://doi.org/10.4064/aa98-3-4
[chabauty]: https://arxiv.org/abs/1506.04286
