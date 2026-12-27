# Six center primes from the signs of individual square roots

**Proposed computer-assisted theorem, 2026-12-27.** This is unrefereed
AI-generated mathematics. The [data](roots.jsonl) and the [exact
checker](roots.py) cover four placements and seven intervals. The
calculation has no height or width cutoff.

**Theorem.** For proportional columns of coprime indices $n>m$ with
$n\ge3$ and $m/n\le 4/5$, at least **six distinct primes** divide
the center root. In fact there are at least three on each side of a
particular partition by relative sign.

The [four-orientation theorem](orientations.md) uses the signs of
cosines at the primes of the center. Here we retain the signs of the
individual square roots of $1\pm w$ for an offset $w$. They carry
more information, since their product gives the cosine up to sign.

## 1. The phases and their signs

Use the [main note](README.md) with $e=h^n$. Take rational circle
points $\xi=t^n$ and $\eta=t^m$ or $i t^m$, and put $x=\Im(\xi^2)$
and $y=\Im(\eta^2)$. The choice of $\eta$ supplies either sign as
needed. We may choose signs of the remaining two offsets $w,v$ to
use the following table.

| Case | Larger index | Smaller index | $w$ | $v$ |
|---|---|---|---|---|
| 0 | Corner | Corner | $x+y$ | $x-y$ |
| 1 | Edge | Corner | $x+y$ | $x+2y$ |
| 2 | Corner | Edge | $x+y$ | $2x+y$ |
| 3 | Edge | Edge | $(x+y)/2$ | $(x-y)/2$ |

Write $w=a(x+y)$ and $v=cx+fy$. Let $W,V$ be the full phases
with imaginary parts $w,v$. At each $p\mid h$ take the place over
$p$ at which $t$ has positive valuation. Measure valuations in units
of $v_p(h)$. Thus $\xi,\eta$ have orders $n,m$ and $W,V$ have orders
$2\sigma n,2\tau n$, respectively, for signs $\sigma,\tau$.
For their real parts we have
$$
          2\xi^2\Re W\equiv\sigma a,\qquad
          2\xi^2\Re V\equiv\tau c                              \tag{1}
$$
in the residue field. This follows by comparing the dominant terms of
$W-W^{-1}$ and $V-V^{-1}$ with the expressions for $2iw,2iv$.

All four sign patterns $(\sigma,\tau)$ occur. The
[orders at the center primes](prime-orders.md#1-the-two-sides-of-an-equal-coefficient-pair)
therefore give
$$
 h\ge h_0=\begin{cases}
 5\cdot17\cdot41\cdot73 & \text{in cases 0 and 1},\\
 73^4 & \text{in cases 2 and 3}.
 \end{cases}                                                   \tag{2}
$$

### Two choices of sign

Fix $\mu=1$ or $-1$. Put $\rho=1$ or $i$ respectively and
$\zeta=(1+i)/\sqrt2$. Work with
$$
 X=\rho\zeta^{-1}\xi,\qquad Y=\rho\zeta^{-1}\eta .
$$
Then $2\mu x=X^2+X^{-2}$ and $2\mu y=Y^2+Y^{-2}$. The valuations
of $X,Y$ are $n,m$. Extend the chosen place to include $\zeta$.
The signs used below will be independent of this extension.

For cases 0, 1, 2 choose global signs of the rational square roots
in
$$
          P=\sqrt2\sqrt{1+\mu w},\qquad S=2i\sqrt{1-v^2}.
$$
Define $\lambda,\nu$ by
$$
                       XP\equiv\lambda,\qquad X^2S\equiv c\nu .
$$
For case 3 take instead
$$
    P=2\sqrt{1+\mu w},\quad Q=2\sqrt{1+\mu v},\quad
    R=2i\sqrt{1-\mu v}.
$$
Define the signs by
$$
                   X^2 P Q\equiv\lambda,\qquad X^2 Q R\equiv\nu .
$$
Indeed $XP,XQ,XR$ each reduce to a sign in case 3, by squaring.
The sign definitions in all four cases use elements of $\mathbb Q(i)$.

In both constructions, (1) gives $\nu=\pm\tau$ with one fixed sign
independent of $p$. Also, writing $\lambda_+,\lambda_-$ for the two
choices of $\mu$,
$$
             \lambda_+\lambda_-=
             \begin{cases}
                \pm\sigma & \text{in cases 0, 1, 2},\\
                \pm\sigma\tau & \text{in case 3},
             \end{cases}                                     \tag{3}
$$
again with fixed global signs. To see this use $X_+X_-=\xi^2$ and
$\sqrt{1+w}\sqrt{1-w}=\pm\Re W$, and likewise for $v$.

We prove below that **all four pairs $(\lambda,\nu)$ occur for each
choice of $\mu$**. For fixed $\tau$, each of $\lambda_+,\lambda_-$
therefore takes both signs. Their product takes both signs by (3)
and the four-orientation theorem. This requires at least three primes.
Applying it to both sides of the $\tau$ partition proves the theorem.

## 2. A missing pair and three approximations

The real variable $r=m/n$ lies between two consecutive entries of
$$
                0,\quad 1/4,\quad 1/3,\quad 1/2,\quad
                3/5,\quad 2/3,\quad 3/4,\quad 4/5 .
$$
Endpoints and the mediants of adjacent entries are already excluded
by the [finite theorem](README.md#5-combining-the-exclusions), since
their denominators are at most 9. Write the adjacent fractions as
$A/B<C/D$, so $BC-AD=1$. The integers
$$
                        L=Cn-Dm,\qquad M=Bm-An
$$
are positive and distinct. In fact $L=M$ would give the mediant.

Use $Z=X^2,T=Y^2$, and write
$$
                b=1+Z^2,\qquad g=Z(T+T^{-1}).
$$
All power series below are in $Z$ with Laurent polynomial coefficients
in $T$. Choose square roots with positive constant coefficient. At
degree $j$ the powers of $T$ are between $-j$ and $j$, by the
coefficient recurrence. Only powers of 2 occur in denominators.
Thus they converge at each selected place since $n>m$.

### Cases 0, 1, 2

Define
$$
 P_0=X^{-1}\sqrt{b+g+2Z},\qquad
 S_0=X^{-2}\sqrt{(cb+fg)^2-4Z^2} .
$$
Their squares are $P^2,S^2$, so $P=\lambda P_0$, $S=\nu S_0$ locally.
Suppose one sign pair is missing and choose global signs to make
it $(-,-)$. For Laurent polynomials $U_0,U_1,U_2,F$ consider
$$
                        J=U_0-U_1 P-U_2 S+F P S .
$$
Define the three errors
$$
  E_0=U_0-FP_0S_0,\quad E_1=U_1-FS_0,\quad E_2=U_2-FP_0 .
$$
On every present pair the main terms cancel by
$(1-\lambda)(1-\nu)=0$. Hence
$$
                    J=E_0-\lambda P_0 E_1-\nu S_0 E_2 .       \tag{4}
$$
At a prime with $\nu=-1$, which exists by (1), we must have
$\lambda=1$.

### Case 3

Use
$$
 P_0=X^{-1}\sqrt{b+g+4Z},\qquad
 Q_0=X^{-1}\sqrt{b-g+4Z},\qquad
 R_0=X^{-1}\sqrt{b-g-4Z}.
$$
Again their squares are $P^2,Q^2,R^2$. Locally $P Q=\lambda P_0Q_0$,
$P R=\lambda\nu P_0R_0$, $Q R=\nu Q_0R_0$.
Choose global signs to make the missing pair $(+,+)$, and put
$$
 \begin{aligned}
 J&=U_0+U_1 P Q+U_2 P R+F Q R,\\
 E_0&=U_0-FQ_0R_0,\quad
 E_1=U_1-FR_0/P_0,\quad E_2=U_2-FQ_0/P_0.
 \end{aligned}
$$
Now $(1+\lambda)(1+\nu)=0$ gives
$$
                  J=E_0+\lambda P_0 Q_0 E_1
                           +\lambda\nu P_0 R_0 E_2 .           \tag{5}
$$
At a prime with $\nu=1$ we must have $\lambda=-1$.

## 3. Exact certificate

The [checker](roots.py) uses the Python standard library. Run it from
the repository root with

~~~sh
python3 -B research/proportional-columns/roots.py
~~~

There are 28 lines in the [data file](roots.jsonl), one for each case
and open interval. Each gives the case number, the two endpoints, a
positive integer $t_0$ and one or two polynomials $F$. For each $F$
the sign $s$ precedes triples $[i,j,c_{ij}]$ for its terms
$c_{ij}X^iY^j$. Complete by reflection of the indices with multiplier
$s$, counting each exponent just once. The same reflection rule with
signs $-s,-s,s$ applies to $U_0,U_1,U_2$, respectively.

For each of (4), (5) let $k_j$ be the pole order in $X$ of the
multiplier of $E_j$. Thus $(k_0,k_1,k_2)=(0,1,2)$ in (4) and
$(0,2,2)$ in (5). To reconstruct $U_j$, take the series being
subtracted from it in the definition of $E_j$. Copy each term
$X^iY^l$ with its coefficient whenever $i+rl\le k_j$ for some
$r$ in the open interval. Complete by reflection. The checker verifies
consistency and integrality. The seed polynomials were found by
solving linear equations for these reflections and the vanishing
conditions below. Only their verification is required.

### The three checks

1. **Small size.** Write $\|U\|$ for the coefficient one-norm.
   The weighted sum of the norms of $U_0,U_1,U_2,F$ with weights
   $(1,2,2,4)$ for (4) or $(1,8,8,8)$ for (5) is less than
   $h_0^{2t_0}$. These weights bound the corresponding absolute
   values in $J$ as all circle points have modulus one.

2. **Divisibility.** For each nonzero term $X^iY^l$ of $E_j$, the
   numbers
   $$
         u=\tfrac12(B(i-k_j)+Al),\qquad
         v'=\tfrac12(D(i-k_j)+Cl)
   $$
   are nonnegative integers with $u+v'\ge t_0$. Indeed the checker
   verifies these three inequalities and integrality. The equality
   $BC-AD=1$ gives
   $$
           n(i-k_j)+ml=2u L+2v'M\ge2t_0\min(L,M).
   $$
   The multipliers in (4), (5) have leading terms of the indicated
   orders and all further terms have strictly higher valuation.

3. **A nonzero lowest term.** At the specified sign pair at the end of
   each case in §2, the leading coefficients of the three multipliers
   are $(1,-1,c)$ for (4) or $(1,-1,-1)$ for (5). The only possible
   contribution at order $2t_0\min(L,M)$ comes from $(u,v')=(t_0,0)$
   if $L<M$, or $(0,t_0)$ otherwise. For each alternative combine the
   three corresponding error coefficients using those multiplier
   coefficients. These terms have the same monomial after the shifts
   by $-k_j$. For instance for $L<M$ this monomial is
   $X^{2Ct_0}Y^{-2Dt_0}$. Across the certificates on the same line,
   the gcd of the numerators is nonzero and has no prime divisor
   $1\bmod4$. Thus at the specified prime at least one certificate
   has a unit as its combined coefficient.

All three checks are finite. If $W_0$ bounds $|i+rl|$ on the support
of $F$, at both endpoints, take a cutoff $N$ with
$$
             2(N+1)(1-C/D)>W_0+3+2t_0 .
$$
The series being multiplied by $F$ are $X^{-a}$ times square roots
of quotients of polynomials, with $a+k_j\le3$. Hence omitted terms
have $i+rl-k_j>2t_0$ throughout the closed interval. In the retained
products terms with both endpoint values of $2u,2v'$ greater than
$2t_0$ may also be discarded. They cannot change the reflection,
the inequalities or the two lowest coefficients. The checker solves
the square equation coefficient by coefficient after substituting
$16Z$ for $Z$, verifying exact division and undoing the substitution.

### Conclusion

Conjugation on $X,Y$ is inversion. The reflection signs therefore
give $\bar J=-sJ$ in both cases. Also $J\in\mathbb Z[i,1/h]$.
In (5) the exponents of $X,Y$ are both even. In (4) those of $Y$
are even, and an odd exponent of $X$ occurs precisely in the two
terms multiplied by $P$. There the factor $\sqrt2$ changes the odd
power of $\zeta$ into a Gaussian integer. The original rational
square roots are integral away from $h$.

Use $J$ or $J/i$ to get a rational number. Check 2 makes it divisible
by $h^{2t_0}$ as a rational integer. Check 1 therefore forces it to
vanish. But check 3 gives at least one nonzero value. This contradiction
proves that the supposed missing sign pair cannot occur, completing
the proof by (3).
