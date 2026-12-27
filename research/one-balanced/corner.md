# Matching at a balanced corner

**AI-generated proposed proof, 2026-12-27. Unrefereed.** There is
no height bound on any prime in this note. We use the notation,
sign conventions and [character calculations for an edge](edge.md),
but the two axes now behave differently.

## 1. Statement

The omitted slot is $b$. Write the balanced row as $(1,0,\epsilon,\delta)$
at $P=p^k$, put $G=e/P$, and index the three same-parity full blocks
$N_i$ as in [the edge table](edge.md#1-statement), with the unused
block set to 1. Put $r=[\epsilon=\delta]$. Then
$$
 \boxed{\quad N_0\equiv N_3\equiv1\pmod8,\qquad G\equiv1\pmod8,
 \qquad \chi_{N_1}(2)=\chi_{N_2}(2)=\eta(G).\quad}                 \tag{1}
$$
In particular if one of $N_1,N_2$ is missing, every full block is
$1\bmod8$ and $G\equiv1\bmod16$. This conclusion also holds
whenever at most one full block is $5\bmod8$.

With $U_i=J_{N_i}(2)$ in the original orientation, we have
$$
 U_1/U_2=
 \begin{cases}
 \chi_{N_1N_2}(P) & r=1,\\
 \eta(P)J_P(2) & r=0 .
 \end{cases}                                                       \tag{2}
$$
For $r=1$ the first sign equals 1 if $P\equiv1\bmod8$.
For $r=0$ we necessarily have $p\equiv1\bmod8$. For any
$P\equiv1\bmod8$, the omitted step obeys
$$
                   (-1)^{b/16}=\eta(P)^{1-r}.                     \tag{3}
$$
These assertions concern the physical signs, including the choices
of $a,b$ determining $c,d$. The two axes in the proof use
$\lambda_b=\operatorname{sgn}(R_a)L_b$ and
$\lambda_a=\operatorname{sgn}(R_b)L_a$.

## 2. The axis with three ordinary slots

All $W_a,W_c,W_d$ are supported at all center primes. If $p\equiv5\bmod8$,
their pairwise comparisons at $p$ force $\epsilon=\delta=1$. Indeed
orient the local poles and divide, as in [the signed-root
comparison](../global-gaussian/three-full.md#2-dyadic-restrictions).
The ordinary offsets agree modulo $p$ and a negative ratio would be
a fourth power there.

Let $h$ denote the index with $(\epsilon_h,\delta_h)=(\epsilon,\delta)$,
and put $Y_i=N_i P^{[i=h]}$. The four forms from [Long, (4)][blocks]
are
$$
        F_i=2R_a-\epsilon_i R_c-\delta_i R_d
           =m_i\lambda_b Y_i^4 f_i^2,\qquad |b|=L_b^2\prod f_i .
$$
Here $p$ can divide $f_h$. Since $W_c/W_a$ is a fourth power of
$\rho$ we have $16\mid b$. Thus $W_b$ has imaginary part divisible
by 16 in $\mathbf Z_2$, so its parameter of norm $G$ has imaginary
part divisible by four, giving $G\equiv1\bmod8$. The ratio
$W_c/W_d$ is a fourth power of $\rho$ for a parameter of norm
$Y_1Y_2$. Its imaginary part is divisible by 32 because $c-d=2b$
and $R_c\equiv R_d\equiv E\bmod32$. The [fourth-power
expansion](../four-prime-endpoints/quartic.md#5-the-center-and-the-gaussian-imaginary-coordinates)
then gives $Y_1Y_2\equiv1\bmod8$, hence $N_1N_2\equiv1\bmod8$.
Indeed $P$ enters that product only when $r=0$.

For $D=Y_1Y_3$, all $q\mid L_b$ satisfy $8\mid n_q$ and
$\rho(\alpha_D)^4=W_a/W_c=1\bmod q$. Thus $\chi_D(\lambda_b)=1$
by quadratic reciprocity. At each center prime in class $i$, any
nonaligned form gives $\chi_q(\lambda_b)=\chi_q(2)$ for $i=0,3$
and 1 otherwise by [the signed table](../four-prime-endpoints/quartic.md#3-the-sign-calculation).
This includes $p$ since the three slots are ordinary. Consequently
$\chi_{Y_3}(2)=1$, so $N_3\equiv1\bmod8$. It follows that
$N_0\equiv1\bmod8$ as well.

## 3. The axis with exceptional middle

Use primes on symbols to denote the exchanged axes, so the triple
is $b,c,-d$. At full primes the new labels are
$(\epsilon'_i,\delta'_i)=(\psi\delta_i,-\psi\epsilon_i)$ for
the old class $i$. Use $N'_j$ for the block now in class $j$,
oriented positively on $b$. Thus
$N'_1N'_2=N_0N_3$, $N'_0N'_3=N_1N_2$.
Put $r_j=r$ for $j=1,2$ and $r_j=1-r$ for $j=0,3$. These
indicate the two completions at $P$ in the new triple. We have
$$
 F'_j=2R_b-\epsilon_jR_c-\delta_jR_d
       =m_j\lambda_a (N'_j)^4 P^{2r_j}(f'_j)^2,
 \qquad |a|=L_a^2\prod f'_j .                                    \tag{4}
$$
All $f'_j$ are now coprime to $e$. In particular $f'_1,f'_2$ and
$L_a$ are odd, and $\lambda_a\equiv1\bmod4$ by $F'_3/4$.

For $l\mid f'_1 f'_2 L_a$, one has
$$
 8\mid n_l,\quad \chi_l(e)=\chi_l(P)=1,
 \quad \chi_l(N'_1N'_2)=\eta(l).
                                                                    \tag{5}
$$
Indeed $W_c W_{-d}=-1$ is a fourth power because these two slots
are ordinary. Also $W_a=\pm1$, and $W_b/W_c=1$ or $W_bW_c=-1$.
These give the first three assertions by the norm-one group rule
in [the edge calculation](edge.md#2-two-axes-and-their-outer-gcds).
For the last use the fourth powers for the two comparisons of
$c,-d$, with opposite-sign product $N'_1N'_2 P^r$ and its
complement in $e$. At $l\mid L_a$ both comparisons apply, so
$16\mid n_l$.

At any full prime $q$ of new class $i$ let
$u=[2/\pi_q]_4$, $v=[\lambda_a/\pi_q]_4$, $\theta=\chi_q(P)$
in the new orientation. The [signed table](../four-prime-endpoints/quartic.md#3-the-sign-calculation)
still gives $v^2=\chi_q(2)$ in classes $0,3$ and 1 otherwise.
This time the extra factor $P^2$ comes only on flipping **both**
signs, through $4R_b$. On dividing by the indicated factors in
(4), the additional character in $\chi_q(f'_j)$ is
$\theta^{r_j+[\text{both flipped}]}$ for a nonblank entry.
At the blank it is $\theta^{r_i+1}$ since the four characters
multiply to 1. The exponent in every column is $1-r_i$ modulo two.
In particular
$$
 \chi_q(f'_1)=\theta^{1-r_i}
 \begin{cases}
 vu&i=0,\\ v&i=1,2,\\v/u&i=3 .
 \end{cases}                                                       \tag{6}
$$

At $p$, orient positively on $c$. If $r=1$, the normalized
$F'_1/(2P^2)$ reduces to $(R_b\pm\mathrm i b)/P^2$ since
$R_c-R_d\equiv\pm2\mathrm i b\bmod\pi_p^{4k}$.
This is a nonzero fourth power. If $r=0$, $F'_1/2$ reduces to
$R_c$, in the class of $1/2$ modulo fourth powers. By (5) and
quadratic reciprocity $\chi_P(f'_1)=1$. Thus
$$
        J_P(\lambda_a)=V,\qquad V=
        \begin{cases}1&r=1,\\J_P(2)&r=0.\end{cases}                 \tag{7}
$$
The individual symbol of $\lambda_a$ at $p$ is real in either
case since $p\equiv1\bmod8$ when $r=0$.

## 4. Reciprocity and comparison at two

Use the [quartic reciprocity
evaluations](../four-prime-endpoints/quartic.md#4-reciprocity)
at the primes of $L_a$, all $\pm1\bmod16$. The three parameters
for $W_a$, $W_c/W_{-d}$ and $W_c$ have respective fourth powers
of $\rho$ equal to $1,1,-1$ there. Their quartic symbols against
$\lambda_a$ are therefore $1,1,(-1)^{(\lambda_a-1)/16}$.

To express these in terms of (6), orient the full primes on $b$.
Reorientation to $a$ reverses at most a union of whole pairs
$\{0,3\}$ and $\{1,2\}$ in the new numbering. Since
$\chi_{N'_0N'_3}(2)=1$, it preserves the product of symbols of
$\lambda_a$. For $W_c/W_{-d}$ only classes $1,2$ enter with $P^r$,
so there is no orientation effect. For $W_c$ itself the reversal
changes the product by $\chi_{N'_3}(2)=\chi_{N_1}(2)$.
Using (7) gives
$$
 J_G(\lambda_a)=V,\quad J_{N'_1 N'_2}(\lambda_a)=1,\quad
                  (-1)^{(\lambda_a-1)/16}=\chi_{N_1}(2).           \tag{8}
$$

Now multiply (6) on $N'_1N'_2$, then on $G$. Write
$T=\chi_{N'_1N'_2}(P)$ if $r=0$, $T=\chi_{N'_0N'_3}(P)$
otherwise. By (5) and (8) the results are
$$
           \eta(f'_1)=T^{1-r},\qquad
           J_{N'_0}(2)/J_{N'_3}(2)=VT.                             \tag{9}
$$
Indeed $\chi_G(f'_1)=1$ by (5). The ratio on the left equals
$U_1/U_2$, since both blocks undergo the same change of orientation
and the ratio is a sign. For $r=0$, $W_cW_d$ is the fourth power
of $\rho$ for a parameter of norm $N_0N_3$ and reduces to $-1$
at $p$ after cancelling poles or zeros. Hence $T=\eta(P)$.
For $r=1$ use $W_c/W_d$ with norm $N_1N_2$ and reduction 1.
This gives $T=1$ if $p\equiv1\bmod8$, and the same follows
immediately if $k$ is even. This proves (2).

To finish (1), $F'_1/2\equiv E\bmod32$ since $16\mid b$ and
$R_c^2-R_d^2=-4ab$. Thus
$$
                  E\equiv\lambda_a P^{2r}(f'_1)^2\pmod {32}.
$$
If $r=0$ then $(f'_1)^2\equiv P^2\bmod32$ by (9), while for
$r=1$ it is 1. In either case $G^2\equiv\lambda_a\bmod32$.
Use (8).

For (3) let $z_i=\operatorname{Im}\rho(\alpha_{N_i})^2/8$ and
$z=\operatorname{Im}\rho(\alpha_P)^2/8$. The relation $2b=c-d$
gives $b/8\equiv z_2-z_1+(\epsilon-\delta)z/2\bmod4$ by the
[dyadic expansion](edge.md#5-the-dyadic-comparison-and-the-eighth-power).
Now $U_1/U_2=(-1)^{(z_1-z_2)/2}$ by applying the supplementary
formula to $\alpha_{N_1}\bar\alpha_{N_2}$ of norm $1\bmod8$.
Indeed for $x+\mathrm i y$ of odd real part the corresponding
$z_i\equiv xy/2\bmod4$ by expansion. Multiplying $z_1-z_2$ by
the odd product $x_1x_2$ gives $(x_2y_1-x_1y_2)/2\bmod4$,
and $z_1-z_2$ is even. For $P\equiv1\bmod8$ likewise
$J_P(2)=(-1)^{z/2}$. Substitute in (2) to get (3).

[blocks]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/block-factors.md#2-the-four-factor-identity
