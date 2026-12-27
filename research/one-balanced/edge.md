# Quartic matching with one balanced edge

**AI-generated proposed proof, 2026-12-27. Unrefereed.** This is an
all-height necessary condition. It uses [Long's factorization for
nonordinary centers][blocks] and the [oriented quartic calculation for
ordinary centers](../four-prime-endpoints/quartic.md). In the latter
calculation the exceptional slot has no analogue. Its contribution
here depends on which sign was flipped.

## 1. Statement

Use integral offsets $a,b,c=a+b,d=a-b$ from $E=e^2$. The grid is
primitive and proper. Suppose $P=p^k$ is the only balanced prime
power and omits the edge $d$. Every other row is full, and exactly
three full directions occur, all of parity $\psi$. Directions can
contain arbitrarily many prime powers.

Fix the [physical signs](../global-gaussian/two-edges.md#1-the-lift-and-a-congruence).
In particular, choose both signed roots $x_j,y_j$ of $E\pm j$ to
be $1\bmod 4$. Set
$$
 R_j=x_jy_j,\qquad W_j=(R_j+\mathrm i j)/E.
$$
Choose one Gaussian prime above every center prime with the row
oriented positively on $a$. Denote the balanced row by
$(1,\sigma,\epsilon,0)$. Write $N_i$ for the four full block products
indexed as follows. One product equals 1.

| $i$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| $(\epsilon_i,\delta_i)=(s_c,s_d)$ | $++$ | $-+$ | $+-$ | $--$ |
| $s_b=\psi\epsilon_i\delta_i$ | $\psi$ | $-\psi$ | $-\psi$ | $\psi$ |
| $m_i$ | 1 | 2 | 2 | 4 |

For a product $D$ of whole prime powers choose the Gaussian integer
$\alpha_D=\prod_{q^v\parallel D}\pi_q^v$ of norm $D$ with odd real part.
Use $\rho(z)=z/\bar z$, $\chi_D(t)=(t/D)$ and
$$
 J_D(t)=\prod_{q^v\parallel D}[t/\pi_q]_4^v,
 \qquad \eta(D)=(-1)^{(D-1)/8}\quad(D\equiv1\bmod8).
$$
Here $[t/\pi_q]_4\in\mu_4$ reduces to $t^{(q-1)/4}$.
All Jacobi symbols below have positive odd denominators.

**Theorem.** All four $N_i$ are $1\bmod8$. For a singleton block
at a prime $5\bmod8$, the exponent is therefore even. Also
$p\equiv1\bmod8$ and $2$ is a fourth power at $p$.
Write $\alpha_P=x+\mathrm i y$. We have $8\mid y$ and
$32\mid a,b$. If $P\equiv9\bmod16$, then
$$
                       \sigma=1,\qquad \epsilon=-1.
$$
Put $h=\eta(e/P)$ and $j=(-1)^{y/8}$. Among the two full blocks
with $s_c=s_d$, the block with $s_c=\epsilon$ has $J_{N_i}(2)=h$
and the other has $J_{N_i}(2)=hj$. For the other two, use the same
rule after interchanging $a,b$ and negating $d$. In particular

* if $16\mid y$, **all** $J_{N_i}(2)=1$, $e/P\equiv1\bmod16$
  and $64\mid a,b$,
* otherwise exactly two of the three occupied directions have
  $J_{N_i}(2)=-1$, one in each pair.

Indeed in the first case the empty block forces $h=1$. For any
of the full blocks $J_{N_i}(2)=(-1)^{\operatorname{Im}\alpha_{N_i}/4}$
by [the supplementary calculation](../four-prime-endpoints/quartic.md#5-the-center-and-the-gaussian-imaginary-coordinates).
For an **odd** exponent at a singleton full block, this is the
ordinary test for 2 to be a fourth power at that prime.

## 2. Two axes and their outer gcds

Let $L_b$ be the product of the root gcds on the two outer
progressions of step $b$, centered at $E+a,E-a$. Put
$\lambda_b=\operatorname{sgn}(R_a)L_b$ and
$r_i=[\epsilon_i=\epsilon]$, where brackets denote indicators.
[Long, (4)][blocks] gives positive $f_i$ with
$$
 F_i=2R_a-\epsilon_i R_c-\delta_i R_d
     =m_i\lambda_b N_i^4 P^{2r_i} f_i^2,
 \qquad |b|=L_b^2\prod_i f_i.                                      \tag{1}
$$
In the projection to $a,c,d$ the balanced prime splits equally
between the two signs at $d$. The absolute value of the step
allows either orientation of the axes. All $f_i,L_b$ are coprime
to $e$, and $L_b,f_1,f_2,f_3$ are odd. Use the same definitions
with $a,b$ exchanged, so $d$ changes sign, for $L_a,\lambda_a$.

The signed phase at $j$ is a product of the
$\rho(\pi_q)^{2v s_j}$, where $q^v\parallel e$. The slot gcds
$g_j=\gcd(x_j,y_j)$ are $1,1,1,P$. In particular $E W_j$ is
$g_j^2$ times a Gaussian fourth power. See [the
normalization](../global-gaussian/one-full.md#1-normalization).
At $p$, the ordinary multipliers $1,1,2$ show that 2 is a
quadratic residue, and comparison of $a,c$ using only fourth
powers in the other rows shows it is a fourth power, exactly as
in [the edge comparison](../global-gaussian/hard-edges.md#1-a-congruence-when-the-same-slot-is-omitted).
Thus $p\equiv1\bmod8$, $8\mid y$ and $16\mid a,b$. In particular
$R_j\equiv E\bmod128$ for every slot and $\lambda_b\equiv1\bmod4$
by (1) at $i=3$.

Write $n_l=l-\chi_l(-1)$ for an odd prime $l$ and
$\eta(l)=(-1)^{n_l/8}$ if $8\mid n_l$. Extend the latter symbol by
multiplication on this support. It is $+1$ precisely on the classes
$\pm1\bmod16$. In the norm-one group modulo $l$, of order $n_l$,
we use $\rho(z)^{n_l/2}=\chi_l(z\bar z)$ for every invertible $z$.

For $l\mid f_1 f_3 L_b$ we have
$$
 8\mid n_l,\qquad \chi_l(e)=\chi_l(P)=1,
 \qquad \chi_l(N_1N_3)=\eta(l).                                    \tag{2}
$$
Indeed $a,c,d$ agree modulo $l$. If $l\nmid L_b$, their real
numerators are nonzero and the vanishing form in (1) has the
aligned signs, so $W_a W_c=-1$. If $l\mid L_b$ all three real
numerators vanish, giving the same product. The phases at $a,c$
come from the same support, so their product is a fourth power
and $8\mid n_l$. As $W_b=\pm1$, raising it to $n_l/4$ gives
$\chi_l(e)=1$. At $d$ either $W_a/W_d=1$ or $W_aW_d=-1$.
Raising to $n_l/4$ gives $\chi_l(P)=1$ since only $d$ omits $P$.
Now put $D=N_1N_3P^{[\epsilon=-1]}$. We have
$$
 W_a/W_c=\rho(\alpha_D)^4,\qquad
 W_a W_c=\rho(\alpha_{e/D})^4 .
$$
Raising the second equality to $n_l/8$ proves (2). For $l\mid L_b$
the first also gives $\chi_l(D)=1$. Thus
$$
                         l\equiv\pm1\pmod {16}\quad(l\mid L_b).
                                                                    \tag{3}
$$

## 3. Characters at center primes

At a full prime $q$ of block $i$ set
$u=[2/\pi_q]_4$, $v=[\lambda_b/\pi_q]_4$ and
$\theta=\chi_q(P)$. Write $I=-\mathrm i$ in its residue field.
Then $R_a=Ia,R_c=I\epsilon_i c,R_d=I\delta_i d$ there. Exactly
one conjugate fourth power survives in $2R_j/g_j^2$. In particular
$$
 v^2=\begin{cases}\chi_q(2)&i=0,3,\\1&i=1,2.\end{cases}             \tag{4}
$$
This follows by taking quadratic characters of any nonvanishing
$F_j/m_j$ in [the signed table](../four-prime-endpoints/quartic.md#3-the-sign-calculation).
The only change to that table modulo fourth powers is a factor
$P^2$ when **only** the $d$ sign is flipped. A double flip gives
$4R_a$ with no such factor.

At $p$, $v=[\lambda_b/\pi_p]_4$ satisfies
$\chi_p(f_j)=v^{-1}$ for every $j$. For $r_j=0$ the form reduces
to $4R_a$, a fourth power up to powers of 2. For $r_j=1$ use
$R_a\equiv I a$ and $R_c\equiv I\epsilon c\bmod\pi_p^{4k}$ from
the integral phase products. Therefore
$$
 F_j/P^2\equiv -\delta_j(R_d-\delta_j I d)/P^2\pmod{\pi_p}.
$$
This is again a nonzero fourth power since $-1$ is a fourth power
and the slot $d$ omits exactly $P$. By (2) and quadratic reciprocity,
$\chi_P(f_1)=1$, giving
$$
                      v^2=1,\qquad J_P(\lambda_b)=1.               \tag{5}
$$

By (3) and [Gaussian quartic reciprocity](../four-prime-endpoints/quartic.md#4-reciprocity)
we have $J_D(\lambda_b)=1$. In fact $\lambda_b$ is primary and
at each $l\mid L_b$ the fourth power of $\rho(\alpha_D)$ is 1.
The same reasoning applies to the product over $e$ oriented with
$s_b=1$, since $W_b^2=1$ modulo these primes. Taking squares
removes orientation. By (4) and (5) this proves
$\chi_{N_3}(2)=\chi_{N_0N_3}(2)=1$. On exchanging axes the new
full labels are
$$
 (\epsilon'_i,\delta'_i)=(\psi\delta_i,-\psi\epsilon_i).
$$
Thus the two conclusions apply to the other two blocks as well.
This proves $N_i\equiv1\bmod8$ for every $i$.

Conjugating all factors of any single full block now preserves its
product of the $v$ by (4). Since each block has a fixed $s_b$,
(5) and the two reciprocity evaluations give
$$
                   J_{N_1N_3}(\lambda_b)=J_e(\lambda_b)=1.          \tag{6}
$$
Using the orientation on $a$ for $J_e$, the fourth power at $l\mid L_b$
is $W_a^2=-1$ instead. The last evaluation in
[the oriented calculation](../four-prime-endpoints/quartic.md#4-reciprocity)
gives $\prod_{l\mid L_b}(-1)^{v_l(L_b)n_l/16}=1$, or
$$
                          \lambda_b\equiv1\pmod {32}.                \tag{7}
$$
This also holds for $\lambda_a$.

## 4. The quartic signs

The full-prime calculation of $\chi_q(f_1)$ is
$$
 \chi_q(f_1)=
 \theta^{[\epsilon_i\ne\epsilon]}
 \begin{cases}
 vu&i=0,\\
 v&i=1,2,\\
 v/u&i=3 .
 \end{cases}                                                       \tag{8}
$$
Indeed in the table for $F_j/m_j$ the extra character is
$\theta^{[\text{only }d\text{ flipped}]+r_j}$, using (1).
The missing entry follows by $\prod_j\chi_q(f_j)=1$ since
$b$ is a square unit at $q$. For that entry the exponent is
$1+r_i$ modulo two. For both types of entry the exponent reduces
to $[\epsilon_i\ne\epsilon]$. The remaining terms are the signed
table with the first two single-flip columns exchanged.

Let $T=\prod_{\epsilon_i\ne\epsilon}\chi_{N_i}(P)$ and
$U_i=J_{N_i}(2)\in\{1,-1\}$. Multiplying (8) over the full blocks,
then just over blocks 1 and 3, gives by (2), (5), (6) and
quadratic reciprocity
$$
        U_0U_3=T,\qquad
        \eta(f_1)=U_3 T^{[\epsilon=1]}.                             \tag{9}
$$
Reduce (1) for $F_1/2$ modulo 32. Its left side is $E$ there,
$N_1^4\equiv1$ and (7) applies. As $f_1^2$ is 1 or 17 according
to $\eta(f_1)$, this gives
$$
         \eta(f_1)=\eta(e)\eta(P)^{[\epsilon=-1]} .                \tag{10}
$$
Thus the block of $0,3$ with $s_c=\epsilon$ has symbol
$\eta(e)\eta(P)^{[\epsilon=-1]}$.

## 5. The dyadic comparison and the eighth power

All block parameters now have imaginary part divisible by four,
and the balanced parameter by eight. The full factors in any two
$W_j$ agree modulo 32, the balanced factors are 1 there, and the
addition equations give $32\mid a,b$. Put
$$
 z_i=\operatorname{Im}\rho(\alpha_{N_i})^2/16,\qquad
 z=\operatorname{Im}\rho(\alpha_P)^2/32 .
$$
They are 2-adic integers congruent to
$\operatorname{Im}\alpha_{N_i}/4$ and $y/8$ respectively modulo two.
The real parts are 1 modulo four. Thus the four offsets divided by
$16E$ have residues modulo four given by summing $z_i$ times their
row signs and $2z$ times the balanced signs. From $2a=c+d$ and
$2b=c-d$ we obtain
$$
            z_1+z_2\equiv z_0+z_3\equiv z\pmod2 .
$$
In particular $T=U_0U_3=(-1)^{y/8}=j$.

On the other hand, $W_a/W_c^\epsilon$ is the fourth power of
$\rho$ for a parameter of norm $\prod_{\epsilon_i\ne\epsilon}N_i$.
At $p$ it reduces, after cancelling poles or zeros, to $2\epsilon$
in one orientation and its inverse in the other. Hence
$$
           T=\big(2^{(p-1)/8}\big)^k\eta(P)^{[\epsilon=-1]} .      \tag{11}
$$
Here the parenthesis is the sign modulo $p$, since 2 is a fourth
power there. We give details of the supplementary identity
$$
                         \big(2^{(p-1)/8}\big)^k=\eta(P)j .         \tag{12}
$$
Negate $\alpha_P$ if necessary to have $x\equiv1\bmod4$.
The left side is $[(1+\mathrm i)/\alpha_P]_4\,\mathrm i^{-(P-1)/8}$
by $(1+\mathrm i)^2=2\mathrm i$ and $P-1\equiv k(p-1)\bmod32$.
In the quartic symbol $1+\mathrm i$ can be replaced by $(y-x)/y$.
All powers of 2 and signs in that fraction have trivial symbol.
For odd prime divisors $l$ of $y$ use $\rho(\alpha_P)=1\bmod l$.
At primes $l\mid x-y$ use $\rho(\alpha_P)=\mathrm i\bmod l$.
Quartic reciprocity with $l^*=\pm l\equiv1\bmod4$ gives the respective
symbols 1 and $\mathrm i^{(l^*-1)/4}$, by the split and inert
evaluations used in §3. These evaluations work also when
$8\nmid n_l$, since $4\mid n_l$ suffices for those exponents. Since $(z-1)/4\bmod4$ is additive on products
of numbers $1\bmod4$, the result is $\mathrm i^{(x-y-1)/4}$.
Subtracting $(P-1)/8$ from this exponent gives
$-((x-1)^2+2y+y^2)/8$, which proves (12).

It follows that $\eta(P)^{[\epsilon=1]}=1$. On exchanging axes
the same holds with $\epsilon$ replaced by $\sigma\epsilon$.
This proves the assertion when $P\equiv9\bmod16$ and changes
(10) into $\eta(e/P)$ in every case. Equations (9) now prove the
two matching rules. If $16\mid y$, the quartic symbols of all
blocks are 1. All ratios of slot phases are then 1 modulo 64
and the addition equations give $64\mid a,b$.

The argument leaves infinitely many local possibilities. For
example the two matched signs need not both be positive when
$y/8$ is odd. The [outer-gcd sieve](sieve.md) uses additional
information beyond these characters.

[blocks]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/block-factors.md#2-the-four-factor-identity
