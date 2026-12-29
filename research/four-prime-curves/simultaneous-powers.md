# Two common powers forced by a small repeated width

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

Use [the notation and small-character bounds](simultaneous.md#1-the-three-characters)
for either pinned repeated row of width $b$ in the two
[six-prime models](six.md#2-statement-for-moving-weights).
Write $P(b)$ for an effective polynomial bound, increasing
it as needed. Assume $H=\log e$ exceeds a sufficiently large
such bound.

With neither singleton full put
$$
       x_i=R\cdot M_i,\quad z_i=h\cdot M_i,\quad
       e_i=(D-a_i R)\cdot M_i,\qquad
       a_1=0,\quad a_2=1,\quad d=\gcd(x_1,x_2),
$$
using the actual integer singleton rows $M_i$ in the given
orientations. Thus $H/P(b)\le x_i\le 2H$ and $|z_i|,|e_i|\le P(b)$
by (2), (3) there. Both repeated groups drop out of $R$.
For the paired model and the three-weight model with fourth slot
an edge, $d$ is exactly the [ordinary corner-index gcd](arithmetic-powers.md).
With fourth slot a corner it uses slots two and three instead.

**Theorem.** With neither singleton full we have the following.

1. For equal repeated entries, or if a singleton omits the
   zero-weight slot of the model, $d\ge H/P(b)$.
2. Otherwise $z_1 z_2\ne0$. Set
   $$
        \Delta=z_2 e_1-z_1 e_2,\qquad
        d'=\gcd(z_2 x_1-\Delta,\ z_1 x_2-\Delta).
   $$
   Then
   $$
                    d d'\ge H/P(b).                           \tag{1}
   $$
   For $\Delta=0$ this gives $H\le P(b)d^2$.
   For $\Delta\ne0$ also $d d'\le H P(b)$ and
   $\gcd(d,d')\mid\Delta$.

The second power has a direct interpretation. Restrict a
Gaussian number of modulus one to its factors above the two
singleton primes, up to a unit. The restriction of
$$
                         (Z^R)^{z_1 z_2}/y^\Delta
$$
is a $d'$th power up to a unit. This follows by the two orders
$z_1(z_2 x_1-\Delta)$ and $z_2(z_1 x_2-\Delta)$. Thus even if
$d=1$ the corrected character then has a power of size
$\ge H/P(b)$ on the singleton part. The correction and the
removed repeated part both have logarithmic height at most $P(b)$.

With **one full singleton** $s_i$, the gcd of all integer
orders of $Z^{T_i}$ instead is $\ge H/P(b)$. In this case and
in the equal-entry case the whole indicated character is a
power of a Gaussian number of logarithmic height $\le P(b)$,
up to a unit.

## 1. Two rows killed exactly

If the entries are equal, $R$ and $h$ both kill $q_1,q_2$.
With one full singleton, $T_i$ and $h$ both kill $q_1,s_i$.
In either case these two rows are independent, and the actual
row space has dimension three. Consequently the restrictions
of the two characters' exponent forms to it are proportional.
Neither restriction is zero by (2) of the linked proof and
the large value of $R$ or $T_i$ on a singleton. That large
integer value is at least $H/P(b)$ since this singleton is
nonfull. Divide the integer list of orders of $y$ by its gcd.
The resulting primitive list has entries bounded by $P(b)$,
so the proportional integral list for the other character
has gcd at least $H/P(b)$. Its height is $O(H)$, proving the
claim on the power base by Gaussian factorization.

## 2. A determinant for different entries

Now assume different entries and no full singleton. Use one
actual integer row $M_3$ of $q_2$ and set $z_3=h\cdot M_3$,
$D_3=D\cdot M_3$. Thus $0<|z_3|\le P(b)$ and $|D_3|\le2H$.
The three forms $R,D,h$ all kill $q_1$. Their evaluation on
the actual row space has rank at most two, giving
$$
  \begin{vmatrix}
     x_1 & e_1     & z_1\\
     x_2 & x_2+e_2 & z_2\\
     0   & D_3     & z_3
  \end{vmatrix}=0.
$$
In particular
$$
       D_3 N=z_3(-x_1 x_2+e_1 x_2-e_2 x_1),\qquad
       N=z_1 x_2-z_2 x_1.                                    \tag{2}
$$
The quadratic term dominates, so $H/P(b)\le |N|\le H P(b)$.

If $z_i=0$, that singleton omits slot four of the three-weight
model, and $e_i\ne0$ since $D-a_i R$ has fourth coefficient
$-\sigma$. Equation (2) gives $x_i\mid z_3 e_i x_{3-i}$,
proving $d\ge H/P(b)$.

Otherwise reduce (2) modulo $N$ after multiplying by $z_1$.
It gives
$$
                      N\mid z_3 x_1(z_2 x_1-\Delta).
$$
But $\gcd(N,x_1)\le |z_1|d$ and
$\gcd(N,z_2 x_1-\Delta)=d'$. This proves (1). When
$\Delta=0$, $d'\le |z_1 z_2|d$ by removing the common
factor $d$ first. When $\Delta\ne0$ both $d,d'$ divide $N$
and their gcd divides $\Delta$, giving the other claims.

## 3. Consequences for the actual primes

For example, in the paired model with the two singletons
omitting different corners we always have $\Delta=0$.
Here $D=E_1+E_4$ and $D-R=E_2+E_4$. If the omissions
are slots one and two in this order, $e_i/z_i=1/m$ for
both. In the other order both numerators vanish.

Whenever $R$ is the ordinary corner ratio and part 1 or the
$\Delta=0$ case holds, the pinned width is bounded below by
a positive power of $H$ if $d=1$. In the example this applies
to both widths, since either row can be pinned.
For a small pin we get the alternative that
$d\ge \sqrt H/P(b)$. In that range one can require
$p\equiv1\bmod d$ for **all four repeated primes** by
[the quantitative corner-power theorem](moving-geometry-powers.md).
In detail the two gap fractions are $\ge1/(2b)$ as in
[the prime bound](simultaneous.md#3-either-repeated-row).
Taking $H$ above a sufficiently large polynomial in $b$
therefore meets the hypotheses of that theorem even near
the ends. The same theorem bounds the total number of prime
factors of $d$ with multiplicities by an absolute constant
there, since each prime divisor then exceeds a fixed positive
power of $H$ up to an effective factor and $d\le2H$.
