# A fifth power at a balanced edge

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** Continue [the three-slot calculation](advance.md)
for an omitted edge. There is no bound on the number of primes in
any full block.

**Theorem.** With $P=p^k$ the balanced prime power, at every height
$$
              \boxed{e>2^{-27}P^5,\qquad
                     e>2^{-16}P^8\quad\text{if }m=1.}
$$
Keep also the independent $e>P^4/3$ and the
[stronger elementary bound when $m=1$](advance-vieta.md).
This proof uses a Laurent polynomial with equal vanishing orders
at the two primes over $p$. We construct the polynomial by exact
linear algebra. Nonvanishing follows from reduction modulo 11,
including a sixth-order calculation at eight exceptional residues.
The [separate counting result](advance-count.md) requires no
part of this calculation.

## 1. Five cases and two phase equations

Use $d=a-b$ as omitted slot. Keep $r,V_i,X_i,B_i$ of the
[three-slot proof](advance.md#1-putting-the-ordinary-triple-in-one-form).
Let $\pi$ be the place of the ordinary poles and $R=\bar\pi^k/\pi^k$
with a generator of odd real part. Use
$$
 Z=1\quad(m=3),\qquad Z=\alpha/\bar\alpha,\quad
 N(\alpha)=Q_z\quad(m=1),
$$
where in the second case the block at $z$ is oriented to give
three negative signs after multiplying the ordinary columns by
$r_i$. Thus $X_z=1$ for $m=1$. Put
$$
 T=X_a X_b X_c,\quad x=(X_b/X_a)^2,\quad
 U=X_c^2/(X_a X_b),\quad v=X_c^4,\quad \sigma=r_a r_b .
$$
Let $\epsilon$ be the fourth sign completing $r$ in the given
parity and $V_d=\epsilon W_d^\epsilon$. Each row contributing
to an $X_i$ has two ordinary disagreements with $r$, hence sign
$\epsilon$ at $d$. The row contributing to $Z$ has sign
$-\epsilon$ there. Consequently
$$
\begin{aligned}
 V_a&=r_a R^2/(Z^2 X_c^2 x),& V_b&=r_b R^2 x/(Z^2 X_c^2),\\
 V_c&=r_c R^2 U^2/(Z^2 X_c^2),& V_d&=\epsilon T^2/Z^2
                         =\epsilon X_c^6/(U^2 Z^2).
\end{aligned}
$$
The three actual full phases are the three $X_i$ for $m=3$,
or the two remaining $X_i$ and $Z$ for $m=1$.

For $m=3$ and $\sigma=1$ the result follows from
$e>P^{21/4}/4$ in [the earlier bound](bounds.md).

The remaining cases are the following. In the corner-index case
we may take $z=a$ by exchanging the two corners and reversing $d$.
The name 'corner' here refers to $z$ and the omitted slot is
still an edge.

| Case in script | $m$ | $z$ | $\sigma$ |
|---|---|---|---|
| three | 3 | — | $-1$ |
| corner | 1 | $a$ | $-1$ |
| edge | 1 | $c$ | $-1$ |
| positive | 1 | $c$ | $+1$ |
| both | 1 | $a$ | $+1$ |

Set $A=V_aV_b=\sigma R^4/(Z^4v)$. From the offset relations,
$$
 V_a+V_b=\frac A{A-1}(V_c-V_c^{-1}),\qquad
 V_a-V_b=\frac A{A+1}(V_d-V_d^{-1}).
$$
The denominators are nonzero by their orders at $\pi$.

## 2. A local branch with no choice of residue parameter

At $\pi$, $V_b/V_a\equiv1$ and $V_c/V_a\equiv2$ from the
leading offset multipliers. Thus $x$ reduces to a fourth root
of unity $\chi$ with $\chi^2=\sigma$, and $U^2$ reduces to
$2r_a r_c/\chi$. Take
$$
   \gamma^2=2r_a r_c/\chi,\quad D=U/\gamma,\quad B=D^2,\quad
   Y=x/\chi,\quad t_0=\epsilon r_c R^{-2},\quad \mu=-\sigma .
$$
Choose $\gamma$ so $D$ reduces to 1. For $\sigma=-1$ we have
$\gamma\in(1+\mathrm i)\mu_4$ in the Gaussian field. For
$\sigma=1$ only $B$ is used globally, and we take a rational
Gaussian square root $C$ of $Y$ reducing to 1 since $\chi=\pm1$.
Otherwise take $C=Y$.

Inserting §1 gives
$$
\begin{aligned}
  (Y+Y^{-1})(1+\mu t_0^2 Z^4 v)&=2B+\mu t_0^2 Z^4 v/(2B),\\
  (Y-Y^{-1})(1-\mu t_0^2 Z^4 v)&=t_0(2Z^4 B/v+\mu v^2/(2B)).
\end{aligned}                                                    \tag{1}
$$
For each case use the following variables $t,w$. The variable
$t$ has order $2k$ and $w$ is a unit at $\pi$.

* **three:** $t=t_0$, $w=v$. Equations (1) read
  $$
  (Y+Y^{-1})(1+t^2 w)=2B+t^2 w/(2B),\qquad
  (Y-Y^{-1})(1-t^2 w)=t(2B/w+w^2/(2B)).
  $$
* **edge, positive:** $t=\mu t_0$, $w=\mu Z^4$. The first
  equation is the same. The second right side becomes
  $t(2wB+1/(2B))$ since $v=1$.
* **corner, both:** $t=\mu t_0$, $w=\mu r_a r_c Z^4$. Since $X_a=1$ we have
  $v=2r_a r_c B Y$. Use (1) in the form
  $$
  \begin{aligned}
     2B(1-t^2 w(Y^2+1))&=Y+Y^{-1}-t^2 w Y,\\
     Y^2-1&=t(2B Y^3+w)+2t^2 w B(Y^3-Y).
  \end{aligned}
  $$

These pairs of equations uniquely determine the power series for
$Y,B$ with constant terms 1 as functions of $t$ with coefficients
in $\mathbf Z[1/2,w,w^{-1}]$. Indeed the second equation gives
the next coefficient of $Y$ with multiplier two, and then the first
gives that of $B$ with multiplier two. For $Y+Y^{-1}$ the terms
involving that next coefficient cancel. The same uniqueness applies
to square roots reducing to 1. Consequently the series give the
actual values in the completion at $\pi$: induct on powers of
$\pi$ using that two is invertible. No further condition on $w$
is required.

## 3. Exponents, heights and integral series

For integers $n,j,l,h$ put
$$
     M=C^n D^j w^l t^h,\qquad
     F_{njlh}=2^{\max(j,0)}(M+\bar M).
$$
Use only even $j$ in cases 'positive' and 'both'. All four variables are
on the unit circle except $D$, which has magnitude $1/\sqrt2$.
In particular the conjugate term replaces $D$ by $1/(2D)$.
The exponent restrictions in the table ensure that each actual
full phase has exponent of magnitude at most $N$ in $M$.

| Case | Restrictions besides $\lvert h\rvert\le H_0$ |
|---|---|
| three | $2\lvert n\rvert+\lvert j\rvert\le N$, $\lvert4l+2j\rvert\le N$, $l+h\equiv0\bmod3$ |
| corner | $\lvert2n-j\rvert,\lvert2j\rvert,\lvert4l\rvert\le N$ |
| edge | $2\lvert n\rvert+\lvert j\rvert\le N$, $\lvert4l\rvert\le N$ |
| positive | $\lvert n\rvert+\lvert j\rvert\le N$, $\lvert4l\rvert\le N$, $2\mid j$ |
| both | $\lvert n-j\rvert,\lvert2j\rvert,\lvert4l\rvert\le N$, $2\mid j$ |

For example in case 'three' the exponents are $-2n-j,2n-j,4l+2j$.
The congruence in this case just reduces the matrix size.
Keep the lexicographically nonnegative tuples, also imposing
$0\le n\le N$, $|j|,|l|\le N$ in every case. We have
$$
        |F_{njlh}|\le 2^{1+\lceil |j|/2\rceil},\qquad
        (e/P)^N F_{njlh}\in\mathbf Z[1/p].                       \tag{2}
$$
Indeed $2^{\max(j,0)}$ clears the powers of $\gamma$ and each
Gaussian ratio of norm parameter $Q$ is integral after multiplication
by $Q$. The expressions are rational by conjugation.

Use $t=16q$. Form the matrix whose columns are the expansions
of $16^{H_0} F_{njlh}$ with rows the coefficients of $q^a w^b$ for
$a<L$. The leading $q$ exponent is at least $-H_0$, so the
series in §2 are needed through degree $H_0+L-1$.
For case 'three', the coefficient of $q^i$ in each of $D,C$
and their inverses is stored multiplied by $w^i$. This keeps
exponents nonnegative. For example $t/w$ becomes $16q$ and
$t^2w$ becomes $256q^2 w^3$ after this shift. The other cases
need no shift. All integer divisions by two in the series are
checked exactly. Multiplication by $16^{H_0}$ clears negative
powers of 16. The two summands in a column use the original
exponents and their negatives with respective scalings
$2^{4(H_0\pm h)+\max(0,\pm j)}$ in the $q$ expansion.

## 4. Checking a nonzero value modulo 11

Work in $\mathbf F_{11}[\mathrm i]$ with $\mathrm i^2=-1$.
All Gaussian phases with absolute value one are units at this
inert prime and reduce into the norm-one group of order 12.
The value $t$ is a square in this group. If $\sigma=-1$ then
$Y$ is a nonsquare because $\chi=\pm\mathrm i$ and $x$ is a square.
For $\sigma=1$ it is a square and both roots $C$ are allowed.
The values $w$ are squares, subject to the following extra
fourth-power tests directly from their definitions:
$$
 \begin{array}{c|c}
  \text{case}&\text{fourth power}\\ \hline
   \text{three, edge}& w\\
   \text{positive}&-w\\
   \text{corner}&2BYw=vZ^4 \\
   \text{both}&-2BYw=vZ^4 .
 \end{array}
$$
For $\sigma=-1$ enumerate $D$ of norm $1/2$. For $\sigma=1$
choose a square root of $\gamma^2=\pm2$ in the residue field.
Both choices have norm $-2$ since $(\pm2)^6=-2\bmod11$.
Thus enumerate $D$ of norm $-1/2$, using only even powers as
before. Keep the tuples satisfying both equations in §2 in
cleared form. The residue of $F_{njlh}$ is twice the real
coordinate of the scaled $M$ even when only even powers of $D$ occur.

For each matrix the [shared code](advance_jets.py) uses modular
pivots to select a square submatrix. It reduces the residue rows
modulo the rows of the jet matrix over $\mathbf F_{11}$ and
retains pivot columns of the residual evaluations as extra columns.
On the chosen rows it solves for the extra columns in terms of
the square submatrix over the rationals. It clears denominators,
uses Hermite normal form to obtain integer coordinates in a basis
for the row lattice of the resulting kernel matrix, and uses LLL
to seek short relations.

**The verification is independent of rank and lattice claims.**
Keep only integer vectors $c$ annihilated over $\mathbf Z$ by
the **entire** jet matrix, whose weighted sum satisfies
$$
          \sum |c_{njlh}| 2^{1+\lceil |j|/2\rceil}<2^I.          \tag{3}
$$
For each residue tuple check that at least one of these relations
has $\sum c_{njlh}F_{njlh}\ne0\bmod11$. Different residues may
use different relations. There are eight exceptions to this
last check, all in 'both'. We treat them next.

## 5. Dividing by a sixth power at the eight residues

In 'both' put $b_0=2B$, $x=C$, $Y=x^2$ and $u=x-1$.
At the eight residues the script verifies
$$
                  x=1,\quad b_0^2=t^2=1,\quad w=-b_0
                          \qquad\text{modulo }11 .
$$
But $u$ cannot be zero as a Gaussian number, since $x$ is
a fourth root of unity times $X_b$ and $X_b$ is nontorsion.
Set
$$
 \begin{aligned}
    J&=b_0(Y^2+1)-Y, & K&=Y^2+1-b_0Y,\\
    E&=b_0Y^4 J, & G&=Y(Y^2-1)(J+b_0 K).
 \end{aligned}
$$
The equations in §2 give $w=-K/(YJt^2)$ and $Et^2=Gt+K$.
Here $K,J,E$ are units at all eight residues.

For a retained relation let $M,Q,S,D_0$ be the maxima of
$|n|,|j|/2,|l|,|h|$ on the selected columns. In its trace sum
the factor $2^{\max(j,0)}D^j$ is
$2^{|j|/2}b_0^{j/2}$. The conjugate uses the negative tuple.
Substitute for $w$ and multiply by
$$
              x^M b_0^Q(-K)^S(YJ)^S t^{D_0+2S}.
$$
The result is a polynomial in $t$ of degree at most $2D_0+4S$.
Multiply by $E^{2D_0+4S}$ and reduce to $p_0+p_1t$ by the
quadratic. Explicitly at each Horner step with next coefficient
$a$ and running multiplier $r$, replace
$$
      (p_0,p_1,r)\longmapsto
           (rEa+Kp_1,Ep_0+Gp_1,rE)
$$
starting with the top coefficient, zero, one.

The script computes in $\mathbf Z[b_0,u]/(u^7)$ and checks for
one retained relation that both $p_0,p_1$ vanish modulo $u^6$,
and that the coefficient of $u^6$ in $p_0+p_1t$ is nonzero
modulo 11 for all $b_0,t\in\{1,-1\}$. Thus the reduced expression
is $u^6$ times a unit at the actual point. This proves nonvanishing
of the original sum also in this case.

## 6. Reproduction and conclusion

With python-flint 0.9.0 and assertions enabled, run the
[edge certificate](advance_edge.py) from this directory.
~~~sh
python3 -B advance_edge.py
~~~
The columns give case, matrix rows and columns, number of retained
vectors, residue tuples, tuples needing §5 and bit bound $I$.
~~~
three 1210 7018 5 96 0 324
corner 250 449 32 80 0 64
edge 250 410 18 80 0 64
positive 250 410 17 160 0 64
both 250 449 40 160 8 64
~~~
The choices $(N,H_0,L)$ are $(12,20,24)$ for 'three' and
$(4,6,14)$ for the others.

By (2) and the two checks, $(e/P)^N\sum c_{njlh} F_{njlh}$
is a nonzero rational integer divisible by $P^{2L}$. Indeed the
series vanishes through order $L-1$ and all subsequent coefficients
are integral at $\pi$. The valuation there is the rational
$p$-adic valuation on this integer. Hence by (3)
$$
                 P^{2L}< (e/P)^N 2^I.
$$
This gives $e>2^{-27}P^5$ in the first case and $e>2^{-16}P^8$
in the last four. The elementary case in §1 completes the proof.
