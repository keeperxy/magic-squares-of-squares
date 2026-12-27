# Forcing every residue in one row

This is a computer-assisted argument for cases 1 and 4 through 7 of
the [angular reduction](README.md), independent of the Prym and
quartic descents. We use the idea of eliminating a
common phase in [Long's projected equations][long], and local
cancellation and nonvanishing as in the
[rank-three calculations](../rank-three/proof.md#4-local-square-roots).
Here we permit **every** prime in every row to make its own residue
choice. We show that omitting even one specified choice from one row
is impossible, with no restriction on the other rows.

The numbering below is the order of the eight entries in the table
of $(l,m,n,k)$ in the angular reduction, reading across each row
and starting at zero. Cases 0, 2 and 3 are excluded there.

## 1. Statement

Denote by $W_F,W_G,W_P,W_Q$ the products of the normalized base
phases of the corresponding rows in (2), with empty product 1.
More explicitly, a prime contributes $(\pi/\bar\pi)^{2g_p}$ with
$g_p$ the gcd of the Gaussian indices, half the gcd of the phase
valuations. Choose $\pi$ so the valuation at $\pi$ has the
displayed sign. Before sign changes in Section 2 of the angular
reduction there are no unit factors by normalization at 2. Thus
$$
 X=W_P/W_Q,\qquad Y=(W_G W_P W_Q)^{-1},\qquad
 U=\sigma X^2,\qquad V=\tau Y,\qquad \sigma,\tau\in\{1,-1\}.
$$
Take $L^2=X$, $M^2=Y$ on the rational circle, with real parts
$1\bmod8$ and imaginary parts $0\bmod4$. These roots exist by
construction. For example $\pi/\bar\pi$ has imaginary part a multiple
of four since the two coordinates of $\pi$ have opposite parity.
Its sign can be chosen to give real part $1\bmod8$.

At each prime in $P,G,Q$ take the Gaussian place at which $Y$ has a
pole. The ratio of valuations $v(X)/v(Y)$ equals $w=-1,0,1$
respectively. The element $\delta=L/M^w$ is a unit there.

**Claim.** Each entry below requires primes of its row realizing
*all* the specified residues. A dash makes no such assertion.

| Case | Corners | $\epsilon$ | $\sigma$ | $P$ | $G$ | $Q$ |
|---:|---|---:|---:|---|---|---|
| 1 | $A,B$ | $-$ | either | – | $\delta^4=\pm i$ | – |
| 4,5 | $A,C$ | either | $+$ | $\delta\in\mu_4$ | – | – |
| 4,5 | $A,C$ | either | $-$ | $\delta^2=\pm i$ | – | – |
| 6 | $A,D$ | $+$ | $+$ | $\delta\in\mu_4$ | $\delta\in\mu_4$ | $\delta\in\mu_4$ |
| 7 | $A,D$ | $-$ | $+$ | $\delta\in\mu_4$ | $\delta^4=\pm i$ | $\delta^2=\pm i$ |
| 7 | $A,D$ | $-$ | $-$ | $\delta^2=\pm i$ | $\delta^4=\pm i$ | $\delta\in\mu_4$ |

Here $\mu_4=\{1,i,-1,-i\}$. A single prime contributes just one
residue since the place is fixed. Each $\pm$ requires both values.
In particular those rows require at least two primes and each
$\mu_4$ requires at least four. A prime with $\delta^4=\pm i$
satisfies $p\equiv1\pmod {16}$, and $\delta^2=\pm i$ implies
$p\equiv1\pmod8$, by the order in $\mathbb F_p^\times$.

For case 6 equation (3) becomes
$$
                   (x+1)(2r-s)=r y(4y+3).
$$
If $\sigma=-1$, then $(x+1)/r=r/(1-x)$ has positive valuation at
2 and $y(4y+3)$ is a unit, impossible. This explains the missing sign.

## 2. The equation and its edges

Write $[Z]=Z-Z^{-1}$. On substitution of $U=\sigma X^2,V=\tau Y$,
four times $i$ times equation (3) is
$$
 2[U^2]+(n-l)[UV^2]+(k-m)[UV]-(k+m)[U/V]
       -(n+l)[U/V^2]+(lk-mn)[V]=0.
$$
Remove the integer content. In case 6 also divide out $X+1/X$,
nonzero since $U\ne-1$. Write $H=\sum h_{ab}X^aY^b$ for the
resulting Laurent polynomial. Its coefficients are antisymmetric
under inversion. At each $w$ the maximum $N$ of $wa+b$ is attained
at two terms, of $X$-exponents $a_0<a_1$ and coefficients $h_0,h_1$.
Set $d=2(a_1-a_0)$ and $c=-h_0/h_1$. Since $X=\delta^2Y^w$,
we obtain $\delta^d=c$ in the residue field.

| Case | $(d,c)$ at $P$ | at $G$ | at $Q$ |
|---:|---|---|---|
| 1 | $(4,2\sigma)$ | $(8,-1)$ | $(4,-\sigma/2)$ |
| 4 | $(4,\sigma)$ | $(8,1/2)$ | $(4,2\sigma)$ |
| 5 | $(4,\sigma)$ | $(8,-1/2)$ | $(4,-2\sigma)$ |
| 6 | $(4,1)$ | $(4,1)$ | $(4,1)$ |
| 7 | $(4,\sigma)$ | $(8,-1)$ | $(4,-\sigma)$ |

When $c=-1$ the two possibilities are $\delta^{d/2}=\pm i$.
When $c=1$ the four possibilities are $\delta=i^e$. The goal in
each calculation is a contradiction assuming one of those possibilities
never occurs at the specified row.

## 3. Integral expressions

Let $[a,b,k,v]$ denote the term
$$
 v\big(\Re(i^{-k} L^a M^b)+k-1\big),\quad k\in\{0,1\},
 \quad v\in\mathbb Z .
$$
Thus the two types are real part minus one, and imaginary part.
Write $P_0$ for the sum of the terms. The records in
[branches.jsonl](branches.jsonl) have the form
$$
 [\ [I,\sigma,\tau,w_*,j,e],\ \text{terms},\
          \text{divisor primes},\ \text{sieve primes}\ ] .
$$
Here $I$ is the case number. We assume no prime of the row $w_*$
has $\delta^j=i^e$ in its residue field. For $j=1$ we normalize
$e=0,\tau=1$ as explained in Section 4.

We check $P_0\in\mathbb Z$ by computing its principal parts. The
only possible denominator primes are in the three rows $P,G,Q$.
At such a prime fix $w$ as above. Write $T=1/M$, $t=T^2=1/Y$,
and use the ring $R=\mathbb Q[z]/(z^d-c)$. In $R[[t]]$ take
$Z(0)=z$ and solve
$$
 Z^d=c+\sum_{wa+b<N}\frac{c h_{ab}}{h_0}
                Z^{2(a-a_0)}t^{N-wa-b}.                    \tag{1}
$$
This is exactly $H=0$ after dividing by its lower edge monomial
and a constant. Each coefficient of $Z$ is determined successively
by division by $d z^{d-1}$. Only powers of two enter denominators
since $d$, $c$ and $h_0$ are signed powers of two. At an actual
prime choose the lift of $\delta\bmod\pi$ to a root of $z^d=c$
by Hensel's lemma and evaluate at that lift. Truncation below
degree $m$ then gives $\delta$ modulo $t^m$ since the derivative
of (1) is a unit there. This works also for negative powers of $Z$.

For clarity, the recurrence in [poles.py](poles.py) writes
$C(a,m)=[t^m]Z^a$ and $Z_j=[t^j]Z$. Differentiation gives
$$
 C(a,m)=a z^{a-1} Z_m +
 \sum_{j=1}^{m-1}\frac{(a+1)j-m}{m} z^{-1} Z_j C(a,m-j)
 \quad (m>0).
$$
For $a=d$ equation (1) supplies the left side in terms of earlier
coefficients, so the recurrence computes $Z_m$ and then all needed
$C(a,m)$. The apparent extra denominators from differentiating
cancel by the direct construction of (1).

In $2P_0$ a monomial of weight $q=wa+b>0$ contributes
$v i^{-k}Z^a T^{-q}$ to the possible poles. If $q<0$ take
$(-a,-b)$ and $i^k$ instead. For each negative power of $T$, add
the coefficients in $R[i]$. At the single selected ray multiply
them by $z^j-i^e$. Require all these values to vanish, reducing
$z^d=c$ and $i^2=-1$ formally. At any actual prime of the selected
ray the multiplier is a unit by the missing-residue assumption.
Consequently all poles cancel at every prime in all three rows.
This proves the claimed integrality, without requiring the same
residue at different primes.

## 4. Rotating a linear factor

For $c=1$, suppose the actual sign of $V$ is $\tau=(-1)^v$ with
$v=0$ or $1$ and the missing root is $i^e$. Apply Section 3 with
$$
                   L'=i^{wv-e}L,\qquad M'=i^vM
$$
using $w=w_*$. Then $U=\sigma(L')^4$, $V=(M')^2$ and the
missing root for $L'/(M')^w$ is 1. The rotations leave the
valuations unchanged. For the check at 2, expand the expression
in the original $L,M$. The verifier checks that its constant at
$L=M=1$ is zero for each of the eight rotations. The real bound
and the odd-prime checks use $L',M'$ directly and are common to
all eight. No rotation is needed for $c=-1$.

## 5. Nonzero and divisible at 2

Use the [finite expansion at 2](../laurent-certificates/proof.md#5-a-finite-expansion-for-the-other-systems)
and its [half-phase version](../rank-three/proof.md#nonvanishing-of-a-mixed-sum).
Here there is only one equation in two angles. Take the unrotated
sum, as expanded in Section 4 if necessary. If every exponent pair
is even, halve them and use $X,Y$ as generators, setting $a_*=3$.
Otherwise use $L,M$ with $a_*=2$. For the imaginary parts $y_j$ of
these generators set
$$
 m=\min_j v_2(y_j),\qquad \theta_j=y_j+y_j^3/6.
$$
Then $a_*\le m<\infty$ since $U^2\ne1$. Write $O_k$ for a term
of valuation at least $k$. For an exponent vector $b$ the sine is
$b\cdot\theta+O_{3m-1}$, the cosine minus one is
$-(b\cdot\theta)^2/2+O_{4m-3}$. Half the sine at the doubled angle
is $b\cdot\theta+O_{3m+1}$ by the cubic expansion.

For the original signs put
$$
       h=\tfrac12\sum h_{ab}(a,b),\quad
       g=\gcd(h_1,h_2),\quad k=v_2(g),\quad
       D_0=(h_2,-h_1)/g .
$$
Using the single or doubled sine as appropriate gives
$h\cdot\theta=O_{m+5}$. The checker requires $k<5$. Since one
coordinate of $h/g$ is a unit there is a scalar $n$ such that
$\theta=nD_0+O_{m+5-k}$ and $v_2(n)=m$.

Sum $v(b\cdot D_0)$ over sine terms to get $\ell$ and
$v(b\cdot D_0)^2$ over real terms to get $q$, where $v$ is
the signed integer coefficient. Use $v_2(0)=+\infty$.

* If $v_2(\ell)<\min(5-k,2a_*-1,a_*-1+v_2(q))$, then
  $v_2(P_0)=m+v_2(\ell)$. The linear term dominates, since the
  quadratic approximation has error $O_{2m+5-k}+O_{4m-3}$.
* For a pure real sum with $v_2(q)<\min(6-k,2a_*-2)$ the quadratic
  term dominates, giving $v_2(P_0)=2m-1+v_2(q)$.

In both cases $P_0\ne0$ and using $a_*$ in place of $m$ gives a
power of two dividing $P_0$. For a rotated witness take the smallest
of the eight powers after checking nonvanishing each time.

## 6. Odd primes and final check

For each listed prime $p\equiv3\pmod4$ enumerate the norm-one group
in $\mathbb F_p[i]$ using a generator of order $p+1$. Try all $L,M$
in the group and all squares $D$. Compute $U=\sigma L^4$,
$V=\tau M^2$, $A=DVU$, $B=DV/U$, $C=D/V$ and require both linear
offset equations. This is necessary even after multiplying a phase
by $-1$ since $-1$ is a square in this group. The implementation
first applies twice (3) to keep all coefficients integral and
enumerates each $U,V$ just once before taking
all lifts. In case 6 if $x=-1$ in the residue field we can additionally
require $y(4y+3)=0$. Indeed divide the equation in Section 1 by
$X+1/X$ over the rationals. Since $U=X^2$, the two ratios
$(x+1)/(X+1/X)$ and $r/(X+1/X)$ equal $\Re X$ and $\Im X$.
The first vanishes and the second is a unit at this residue.

At each divisor prime require the only possible $P_0$ residue to
be zero. Multiply these distinct primes and the power of two from
Section 5 to obtain $B$. The possible integers $j=P_0/B$ satisfy
$$
      0<|j|\le
      \left\lfloor\frac{\sum |v|+|\sum_{\rm real} v|}{B}\right\rfloor.
$$
At each sieve prime keep the residues of $j$ for which $Bj$ is
attained by $P_0$. Combining these congruences leaves no such integer.

The [checker](verify.py) reconstructs the list of cases from the
binomial edges and verifies all entries of the file. From the
repository root run

```sh
python3 -B research/doubled-character/verify.py
```

It verifies 32 witnesses for individual missing binomial factors
and seven witnesses covering eight rotations each, for 88 exclusions.

### How the witnesses were found

The search used the integer kernel of the principal-part matrix on
bounded sets of Laurent monomials. For a single missing fourth root
the coefficients can be large. We intersected the kernel lattice
successively with the sublattices on which *all* values at a chosen
inert prime vanish modulo that prime. If a lattice of dimension $n$
requires only $r<n$ independent conditions mod $p$, its index grows
by $p^r$ while the guaranteed divisor grows by $p$. This favors
shorter expressions relative to the divisor. We used PARI/GP for
integer kernels and fpylll to reduce successive bases. For the seven
rotated cases we also imposed exact vanishing at fourth roots of
unity. Only the resulting integers are needed for the proof.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
