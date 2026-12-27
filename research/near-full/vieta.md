# Balancing the logarithms of the wide factors

**Proposed proof, 2026-12-27. AI-generated and unrefereed.**

Use the [notation of the gap comparison](README.md), with
$\alpha=k/n$, $\beta=\ell/r$, $D=P^n$, $C=Q^r$. Write
$x=k\log P$ and $y=\ell\log Q$. In every pattern with the four
sign pairs,

$$
 \boxed{\big(2(x-y)-\log(D/C)\big)^2\le2(x+y)\log(5DC).}       \tag{1}
$$

This argument needs only the projected equation. It applies also to
grouped bases. The [four-sign-pair reduction](../two-wide-full/)
makes it applicable to the full third row at unrestricted widths.

Together with the [gap comparison](README.md), (1) shows that if
either slope tends to infinity along a sequence, then $x/y\to1$.
Indeed both slopes then tend to infinity, so
$\log(5DC)/(x+y)\to0$. The gap powers themselves need not tend to
infinity for this implication.

## 1. Centering the four phases

Invert columns to orient the full row positive and index the other
two signs in order $--,+-,-+,++$. Denote the four unsigned monomials
by $w_0,w_1,w_2,w_3$. Put

$$
 t=\frac{w_0w_3}{w_1w_2},\qquad
 \tau^2=t,\qquad U=\tau w_1/w_0,\qquad V=\tau w_2/w_0 .
$$

All $w_j$ are squares in the rational Gaussian circle, so we can take
$\tau$ there too. The full row cancels. In fact
$t=X^{\pm n}Y^{\pm r}$ by the exceptional entries. In particular
$t$ is not a root of unity.

Let $h(z)$ be the logarithm of the norm of the reduced Gaussian
denominator of $z\in\mathbf Q(i)^\times$. Thus
$h(X)=2\log P$, $h(Y)=2\log Q$, and the disjoint supports give

$$
 \begin{split}
 h(\tau)&=\log(DC),\\
 h(U)&=(4k-n)\log P+r\log Q,\\
 h(V)&=(4\ell-r)\log Q+n\log P.
 \end{split}                                                    \tag{2}
$$

For example $U^2=w_1w_3/(w_0w_2)$ has exponents $4k-n,\pm r$.
The four monomials divided by $w_0$ are now

$$
             p_0=1,\qquad p_1=U/\tau,\qquad
             p_2=V/\tau,\qquad p_3=UV .
$$

As in [the projection](README.md#1-projecting-the-full-phase), let
$d_{ij}$ be the minors of the signed relation columns in this order.
The projected equation is

$$
                 \sum_{i\ne j}d_{ij} p_i/p_j=0.                \tag{3}
$$

## 2. The second root always exists

Fix $V$ on the rational Gaussian circle. Multiply (3) by $UV$,
obtaining $A U^2+L U+E=0$ with

$$
 A=d_{12}+d_{10}V/\tau+d_{32}\tau V+d_{30}V^2,
 \qquad E=-V^2\overline A .
$$

We show that $A$ never vanishes there. Write it as
$a+bz+t z(c+dz)$ with $z=V/\tau$. The determinant $ad-bc$ is
nonzero, since it is up to sign the product of two minors.
If $A=0$, taking absolute values gives

$$
 a^2+b^2-c^2-d^2+2(ab-cd)\Re z=0 .
$$

If one coefficient has magnitude two, this forces $\Re z$ to be
one of $\pm3/2,\pm1/2$. None occurs on the rational Gaussian circle.
Otherwise all four coefficients have magnitude one and $ab\ne cd$
by nonsingularity. Hence $z=\pm i$, and
$t=-(a+bz)/(z(c+dz))$ is a fourth root of unity, again impossible.

Consequently any root $U$ on that circle has a second root
$U'=E/(AU)$ on the same circle, counting multiplicity. Interchange
1 and 2 for the same conclusion with $V$ variable. We can therefore
iterate the two replacements in alternating order indefinitely.

## 3. Bounded second differences

For a Gaussian prime $\pi$, take
$|z|_\pi=N(\pi)^{-\operatorname{ord}_\pi z}$, counting one associate.
The factorization of the quadratic gives the exact equality

$$
 \max(1,|U|_\pi)\max(1,|U'|_\pi)=
 \frac{\max(|A|_\pi,|L|_\pi,|E|_\pi)}{|A|_\pi}.
$$

If exactly one root has a pole, the linear coefficient realizes the
maximum. In the other cases one of the extreme coefficients does.
Every term on the right before division has $V$ exponent between
zero and two and $\tau$ exponent between $-1$ and 1, by (3).
Thus the numerator is at most
$\max(1,|V|_\pi)^2\max(|\tau|_\pi,|\tau|_\pi^{-1})$.
Sum logarithms over finite primes. The last factor contributes
$2h(\tau)$ since $|\tau|=1$, and the denominator contributes
$2\log|A|\le2\log 5$ by the Gaussian product formula. Therefore

$$
             h(U)+h(U')\le2h(V)+2S,\qquad S=\log(5DC).
$$

The same bound holds in the reverse direction. Let $a_0$ be the
smaller and $a_1$ the larger initial height, and produce
$a_{-1},a_{-2},\ldots$ by replacing first the variable of height
$a_1$, then alternating. Write $\Delta=a_1-a_0$. Induction gives
for every integer $m\ge0$

$$
             0\le a_{-m}\le a_0-m\Delta+m(m+1)S.
$$

Put $u=m+1/2$ and $H=(a_0+a_1)/2$. The upper bound equals

$$
       H-\frac{\Delta^2}{4S}
          +S\left(u-\frac{\Delta}{2S}\right)^2-\frac S4.
$$

Choose the nearest positive half-integer $u$, at distance at most
$1/2$. This gives $\Delta^2\le4SH$. Now (2) gives $H=2(x+y)$
and $\Delta=2|2(x-y)-\log(D/C)|$, proving (1).

## 4. Consequences for slopes

Put $\rho=\log C/\log D$. Dividing (1) by $\log^2 D$ gives

$$
 \big(2\alpha-1-\rho(2\beta-1)\big)^2
 \le 2(\alpha+\rho\beta)(1+\rho+\log_D5).                    \tag{4}
$$

The gap comparison gives $\rho<16$. Taking a square root and using
$D\ge5$ yields $2\alpha-32\beta+15<6\sqrt{\alpha+16\beta}$.
Completing the square gives

$$
                \alpha <16\beta-3+3\sqrt{32\beta-21/4}.
$$

The same estimate holds after interchanging the two slopes. If
either slope tends to infinity, the limit superior of the larger
slope divided by the smaller one is at most 16.

**At $\beta=2$ one gets $\alpha<15$.** By the [six multipliers](README.md#5-a-second-slope-of-two),
$C^{2l}\le N D^{2h}$. With the notation of their table this gives

| Floor $D_0$ | Upper bound $u$ on $\rho$ | Upper bound $w$ on $\log_D 5$ |
| ---: | ---: | ---: |
| 5 | $407/100$ | 1 |
| 17 | $411/100$ | $3/5$ |

Indeed the first line uses $772^{50}<5^{207}$ and
$269388^{50}<5^{414}$. The second uses $513^{50}<17^{111}$
and $5^5<17^3$. For $\alpha\ge15$, (4) would give

$$
 (2\alpha-1-3u)^2\le2(\alpha+2u)(1+u+w).
$$

In both lines the left side already exceeds the right side at 15,
and its derivative is larger thereafter. This proves the claim.
