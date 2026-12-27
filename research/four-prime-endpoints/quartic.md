# Quartic matching with primes congruent to five modulo eight

**Proposed theorem, 2026-12-27.** AI-generated research, unrefereed.
The center is ordinary throughout, meaning all Gaussian rows are
full. We extend [Long's quartic matching, §1][moving] by keeping
the Gaussian orientations at primes $5\bmod8$. The matching theorem
is independent of the elliptic calculations used in the finite lists.

## 1. Consequences for four full directions

Suppose four directions of one parity occur and no others. Each can
carry a nonempty product of prime powers. Put the signs of the roots
in the convention of §2. For each direction take the Gaussian
integer $\beta$ formed from its prime powers with the orientations
of that direction and rotate it to have odd real part.

**Theorem.** The imaginary part of each $\beta$ is divisible by eight.
Also $e\equiv1\bmod16$, and all the integral offsets are multiples
of 64.

In particular, for a direction occupied by a single prime power
$p^k$, its Gaussian quartic symbol satisfies $[2/\pi_p]_4^k=1$.
This has two immediate consequences.

* If $p\equiv5\bmod8$, then $4\mid k$.
* If $p\equiv1\bmod8$ and $k$ is odd, then 2 is a fourth power
  modulo $p$.

For **exactly four distinct prime divisors** this extends the
[exponent-one computation](signed.md#6-the-squarefree-comparison)
to arbitrary exponents in the following sense. The only possible
**prime powers $p^k\parallel e$ below 10000** in this case are
~~~
1217 1249 2113 2593 3089 4001 4657 4993 5569 5689 6089 7529 9377 9697
~~~
Indeed for $p\equiv1\bmod8$ a higher power in the range would
require $p\in\{17,41,73,89,97\}$. None admits $t,1+t,1-t$
all nonzero fourth powers, by direct enumeration in the
[local filter][projection]. For $p\equiv5\bmod8$ the only
possibility left by the exponent bound is $5^4$, and 5 fails
even the corresponding nonzero square test. These are bounds on
the entire prime power. They do not exclude the base prime in all
higher powers.

With **any number of primes in the same four directions**, a block
product below 10000 must be one of the fourteen primes above or one
of the five composite numbers
$$
 3737,\quad5809,\quad6649,\quad6697,\quad8473 .
$$
See §6 for the finite calculation.

## 2. Notation and general statement

Use **integral** offsets $(a,b,c,d)=(a,b,a+b,a-b)$, first with
the larger positive corner offset first, then with the axes exchanged.
Write $E=e^2$. Choose each signed root to be $1\bmod4$. Put
$$
 R_j=x_j y_j,\qquad x_j^2=E+j,\qquad y_j^2=E-j,\qquad
 W_j=(R_j+\mathrm i j)/E.
$$
Thus $W_{-j}=W_j^{-1}$. Ordinary Gaussian factorization gives
$R_j+\mathrm i j=\alpha_j^4$ with $\mathrm N(\alpha_j)=e$ and
$W_j=\rho(\alpha_j)^2$, where $\rho(z)=z/\bar z$. Indeed
$(x_j+y_j+\mathrm i(x_j-y_j))/2$ has odd real part, square norm
and coprime coordinates, hence is a Gaussian square up to sign.

At each $p^k\parallel e$ choose $\pi_p$ so that the signs
$s_j=\operatorname{ord}_{\pi_p} W_j/(2k)$ have $s_a=+1$.
The resulting convention is important when $p\equiv5\bmod8$.
Use the four classes of $(s_c,s_d)$ below and call their rational
block products $N_i$, including the value 1 for an empty class.

| $i$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| $(\epsilon_i,\delta_i)$ | $(+,+)$ | $(-,+)$ | $(+,-)$ | $(-,-)$ |
| $m_i$ | 1 | 2 | 2 | 4 |

For a product $N$ of whole prime powers of $e$ define
$$
 J_N(z)=\prod_{p^k\parallel N}[z/\pi_p]_4^k,\qquad
 \chi_2(N)=\left(\frac2N\right).
$$
Here $[z/\pi_p]_4$ is the fourth root of unity congruent to
$z^{(p-1)/4}$ at $\pi_p$ for a local unit $z$. Let $B_{i,-}$
be the part of $N_i$ with $s_b=-1$ and put $K=B_{0,-}B_{3,-}$.

**Oriented matching.** For any ordinary center we have
$$
 \boxed{\quad J_{N_3}(2)=1,\qquad J_{N_0}(2)=\chi_2(K).\quad} \tag{1}
$$
In particular $N_0,N_3\equiv1\bmod8$, by squaring (1). Interchange
the axes for the other two matched pairs. There is also the rule
$$
 e\equiv1\pmod8,\qquad
 (-1)^{(e-1)/8}=\chi_2\left(\prod_{s_b=-1}p^{k_p}\right). \tag{2}
$$
In the product on the right, the orientation is $s_a=+1$ at every
prime. When all primes are $1\bmod8$ the signs on the right in
(1) and (2) are automatically positive.

## 3. The sign calculation

We use [Long's axial factorization, equation (4)][blocks]. With
$L$ the product of the two outer root gcds for step $b$ and
$\xi=\operatorname{sgn} R_a$, it gives positive $f_i$ with
$$
 F_i=2R_a-\epsilon_i R_c-\delta_i R_d
    =\xi m_i L N_i^4 f_i^2,\qquad
 b=L^2\prod_i f_i. \tag{3}
$$
All $f_i$ and $L$ are coprime to $e$, and $f_1,f_2,f_3,L$ are odd.
We will use the argument of [Long, §4][blocks] for the factors away
from $e$. At the center we give the signed table explicitly.

Reduce at $\pi_p$ in class $i$, and put $I=-\mathrm i$ in that
residue field. We have $R_a=I a$, $R_c=I\epsilon_i c$,
$R_d=I\delta_i d$. Each of $2R_a,2R_c,2R_d$ is a nonzero fourth
power, since exactly one of the conjugate fourth powers survives.
Flipping the $c$ sign in $F_i$ gives $2Ic$, whose fourth-power
class is $\epsilon_i$. Flipping the $d$ sign gives class
$\delta_i$, and flipping both gives class 2. This yields the
following classes of $F_j/m_j$ for $j\ne i$.

| $i$ | $j=0$ | $j=1$ | $j=2$ | $j=3$ |
|---|---|---|---|---|
| 0 | — | $1/2$ | $1/2$ | $1/2$ |
| 1 | $-1$ | — | $1$ | $1/4$ |
| 2 | $-1$ | $1$ | — | $1/4$ |
| 3 | $2$ | $-1/2$ | $-1/2$ | — |

The minus signs matter here. For example, the $c$ flip changes
the aligned form by $2\epsilon_iR_c$, which is $2Ic$.
Discarding its sign is valid at $1\bmod8$ primes. The signed
table gives the same two quadratic character products as in
[the axial argument, (8)][blocks].

Write $u=[2/\pi_p]_4$, $v=[\xi L/\pi_p]_4$ and let $\chi_p$
be the quadratic character modulo $p$. Then $u^2=\chi_p(2)$
and $[-1/\pi_p]_4=u^2$. Applying the quartic symbol to (3) gives
$v\chi_p(f_j)$ for each nonblank entry. Also
$\prod_j\chi_p(f_j)=1$ since $b$ is a square unit modulo $p$.
Consequently
$$
 \chi_p(f_2)=
 \begin{cases}
 vu&i=0,\\
 v&i=1,2,\\
 vu^{-1}&i=3,
 \end{cases}
 \qquad
 \chi_p(f_3)=\chi_p(f_2)\chi_p(2)^{[i\in\{1,2\}]}. \tag{4}
$$
For instance in class 2 the entries in columns $0,1,3$ have
quartic values $u^2,1,u^2$ respectively, giving $v$ for the
missing character. In class 3 the first three quartic values are
all $u$, so $\chi_p(f_2)=u/v=v/u$.

## 4. Reciprocity

Set $D=N_1N_3$. For $N=D,e$, let $\beta_N$ denote the product
of $\pi_p^{k_p}$ in $N$, with the convention of §2. Write
$\beta_a=\beta_e$ and let $\beta_b$ use conjugates of the
factors in $e$ where $s_b=-1$. We have
$$
 W_a/W_c=\rho(\beta_D)^4,\qquad
 W_a=\rho(\beta_a)^2,\qquad W_b=\rho(\beta_b)^2 .
$$

Here are the needed facts at primes away from $e$. Write
$n_q=q-\chi_q(-1)$ for an odd prime $q$ and
$\eta(q)=(-1)^{n_q/8}$ when $8\mid n_q$. Work modulo $q$ in
the norm-one group, of order $n_q$. For an invertible Gaussian
integer $z$ one has
$\rho(z)^{n_q/2}=\chi_q(\mathrm N z)$, by the two split coordinates
or by Frobenius in the inert case.

For $q\mid f_2 f_3 L$ we have $8\mid n_q$. Indeed the offsets
$a,c,d$ agree modulo $q$. If $q\nmid L$, division into the four
forms in (3) gives the signs of $R_c,R_d$ relative to $R_a$.
More explicitly their squares agree and are nonzero, and the zero
form must have the aligned signs. A disagreement at slot $j$
therefore gives $W_a W_j=-1$. This product is a fourth power
in the norm-one group, forcing $8\mid n_q$. If $q\mid L$, one
has $R_a=R_c=R_d=0$ modulo $q$, giving both $W_a/W_c=1$ and
$W_aW_c=-1$. In all these cases $W_b=\pm1$, hence
$\chi_q(e)=1$.

At $q\mid f_2$ the equality $W_a/W_c=1$ gives $\chi_q(D)=1$
by raising to $n_q/8$. At $q\mid f_3$ use $W_aW_c=-1$ and
the Gaussian parameter of norm $e/D$ for this fourth power to
get $\chi_q(D)=\eta(q)$. At $q\mid L$ both tests apply, so
$16\mid n_q$. This also covers a prime of $L$ not occurring in
any $f_i$. By quadratic reciprocity,
$$
 \left(\frac{f_2}{D}\right)=
 \left(\frac{f_2}{e}\right)=1,\qquad
 \left(\frac{f_3}{D}\right)=\eta(f_3), \tag{5}
$$
where $\eta$ is extended multiplicatively. Applying (4) to the
first two products gives
$$
 J_D(\xi L)J_{N_3}(2)^{-1}=1,\qquad
 J_e(\xi L)J_{N_0}(2)J_{N_3}(2)^{-1}=1. \tag{6}
$$

The rational integer $\xi L$ is $1\bmod4$ by (3) for $F_3$,
since the real numerators are $E\bmod32$. Thus $\xi L$ is primary.
Rotate each Gaussian denominator $\beta$ to be primary, preserving
its relevant powers of $\rho$. By [biquadratic reciprocity,
Ireland and Rosen, Chapter 9][reciprocity],
$$
 [\xi L/\beta]_4=[\beta/\xi L]_4 .
$$
The reciprocity sign is positive since $L^2\equiv1\bmod8$.
For $q\mid L$ take its primary rational associate $q^*=\pm q$.
For split $q$ the two symbols in $[\beta/q^*]_4$ combine to
$\rho(\beta)^{(q-1)/4}$ on reducing at one prime over $q$,
since conjugation inverts fourth roots of unity. For inert $q$
the evaluation is $\rho(\beta)^{-(q+1)/4}$ by Frobenius.
Hence this symbol is 1 for both $\beta_D$ and $\beta_b$, since
$\rho(\beta)^4=1$ and $16\mid n_q$. For $\beta_a$ the fourth
power is $-1$, giving $(-1)^{n_q/16}$.

In particular $J_D(\xi L)=1$. To compare $J_e(\xi L)$ with
$[\xi L/\beta_b]_4=1$, conjugating a denominator prime inverts
its symbol and thus changes it by its square. By (4) this square
$v^2$ is $\chi_p(2)$ in classes 0 and 3 and is 1 elsewhere.
The product of all changes is $\chi_2(K)$. Substitution in (6)
proves (1). The evaluation at $\beta_a$ also gives
$$
 J_e(\xi L)=\chi_2(K)=
 \prod_{q\mid L}(-1)^{v_q(L)n_q/16}. \tag{7}
$$

## 5. The center and the Gaussian imaginary coordinates

Every two phases have quotient a fourth power of $\rho$ and thus
agree modulo 16. Indeed for an odd norm parameter, rotate to odd
real part and even imaginary part, and expand its fourth power
of $\rho$. The addition equations then give $16\mid a,b$.
Thus $R_j\equiv E\bmod128$ by squaring and using $R_j\equiv E\bmod4$.
Also $e\equiv1\bmod8$ since
$\Im\rho(x+\mathrm i y)^2=4xy(x^2-y^2)/e^2$ for norm $e$,
so the even coordinate $y$ is divisible by four.

Equations (4) and (5) give $\eta(f_3)=\chi_2(N_1)$, so
$f_3^2\equiv N_1^4\bmod32$. Now $N_3^4\equiv1\bmod32$ by
(1). Reducing (3) for $F_3/4$ gives
$\xi L\equiv E N_1^4\bmod32$. By (7), the residue of $\xi L$
modulo 32 is 1 or 17 according as $\chi_2(K)$ is $+1$ or $-1$.
Hence
$$
 (-1)^{(e-1)/8}=\chi_2(K)\chi_2(N_1).
$$
On exchanging axes, the new class 3 consists of the part of old
class 1 with $s_b=+1$ and the part of old class 2 with $s_b=-1$.
Its product is $1\bmod8$ by (1), so
$\chi_2(N_1)=\chi_2(B_{1,-}B_{2,-})$. This proves (2).

In the same-parity case each matched class 0 or 3 contains at
most one direction, so the part with $s_b=-1$ is empty or the
entire class. By (1) these two classes have $\chi_2=1$ and now
both have quartic symbol 1. Exchanging axes covers every direction
because the sign of the difference slot reverses. This proves
the quartic assertion of §1 as well as $e\equiv1\bmod16$ by (2).

Finally write $N=\mathrm N\beta$ for any such block and
$\beta=x+\mathrm i y$ with odd $x$. We have $4\mid y$ because
$N\equiv1\bmod8$. The identity $(1+\mathrm i)^2=2\mathrm i$
gives
$$
 [2/\beta]_4=
 \left(\frac{y-x}{N}\right)\left(\frac{y}{N}\right)
 (-1)^{(N-1)/8}=(-1)^{y/4}.
$$
For the first equality reduce $\mathrm i=-x/y$ at each factor
of $\beta$ and use $[\mathrm i/\beta]_4=\mathrm i^{(N-1)/4}$
by multiplicativity. For the second, quadratic reciprocity and
coprimality give $(y/N)=1$ and
$((y-x)/N)=(2/|y-x|)$ in Jacobi notation. The exponents of $-1$
then agree modulo two since
$((y-x)^2-1+N-1)/8=(N-1)/4-xy/4$.
Thus $8\mid y$. Quotients of slot phases are products of fourth
powers of such $\rho(\beta)$ up to inversion. Each is
$1\bmod64$ componentwise. The addition equations now imply
$64\mid a,b$.

There is a further dyadic check within the four directions.
The parities of $y/8$ agree on the two directions with $s_c=s_d$
and agree on the two with $s_c\ne s_d$. In fact, for block $i$
write $z_i=\Im\rho(\beta_i)^2/32$, a 2-adic integer congruent to
$y_i/8$ modulo two. Since each real coordinate of these squares
is $1\bmod4$, the offsets divided by $32E$ have residues
$\sum_i s_{ij}z_i\bmod4$. The relation $c+d=2a$ shows the sum
of $z_i$ over $s_c\ne s_d$ is even, and $64\mid a$ gives the
same parity for the complementary pair.

The formulas in (1) and (2) keep track of the sign lost by
restricting the quartic character to square inputs. For all center
primes $1\bmod8$ the matching and center assertions reduce to
[Long's statements][moving]. This comparison uses commit
`01c62e5f24f399e4736a58a921f142bb3e7bd4d3`.

## 6. Several primes per direction

The [initial local filter][projection] leaves no prime below 29.
Indeed for $p\mid e$, ordinary slots require a residue $t=b/a$
with $t,1+t,1-t$ nonzero squares, and fourth powers if
$p\equiv1\bmod8$. For the latter assertion use the nonzero
fourth powers $2R_j$ at the chosen prime, since the sign
$s_j$ is a fourth power there. Thus below 10000 we need consider
at most two prime factors with multiplicity. For two distinct
primes the product is $1\bmod8$, and the least eligible prime
$1\bmod8$ is 113. Both primes must therefore be $5\bmod8$.
The following enumeration gives 37 possibilities before using
the elliptic curves.

~~~python
from math import isqrt

def passes(p):
    if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
        return False
    squares = {x*x % p for x in range(1, p)}
    return any((1+t) % p in squares and (1-t) % p in squares
               for t in squares)

primes = [p for p in range(5, 10000 // 29 + 1, 8) if passes(p)]
print(sorted(p*q for p in primes for q in primes if p < q and p*q < 10000))
~~~

For $p<q$ in this list there are two choices of Gaussian orientation
up to simultaneous conjugation. Each of the two prime symbols of 2
is $\pm\mathrm i$. Conjugating one of the primes reverses its
symbol. Thus exactly one orientation survives (1) in the Hadamard
case, and §5 identifies it by $8\mid\Im\beta$. The proof scripts
give the two prime factors and the two coordinates of $\beta$,
checking the norm and this divisibility. They use
$G=\beta^8/(pq)^4$ and reduce at $p$.

The [rank-two script](verify.gp) excludes nine products and the
[signed-coordinate script](signed.gp) excludes another 23. Their
proofs are in [the main note](README.md#6-finite-verification) and
[the signed-coordinate note](signed.md#5-arithmetic-verification).
The five remaining products are listed in §1. The computation
imposes no size conditions on the other three blocks.

[moving]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/moving-primes.md#1-a-quartic-obstruction-at-every-height
[blocks]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/block-factors.md
[projection]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/coprime-projection.md#1-group-the-prime-powers
[reciprocity]: https://gaetan.chenevier.perso.math.cnrs.fr/GT/ireland_rosen.pdf#page=141
