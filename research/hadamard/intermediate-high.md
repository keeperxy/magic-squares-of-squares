# Large positive indices on the second axis

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the hypotheses and notation of
[the second intermediate axis](intermediate-other.md).
Suppose $L_b$ square and choose the signs as there.
Write $B=k-m$ and $C=k+m$, with $m>0$. At the pole of $Z_a$
over $p$ let $h_\eta\sim\sigma Z_a$ with $\sigma\in\{1,-1\}$.

**Theorem.** For $\sigma=-1$, necessarily $C<4B$.
For $\sigma=+1$, necessarily $C<23B$. In particular $L_b$ is
nonsquare whenever $11k/12\le m<k$.

## 1. Local coordinates

Use the [axial functions and signs](../axial-integers/#2-coordinates-and-certificate).
Write $p_+=h_+$, $p_-=h_-$ for the two axial roots of the
second-axis notation, so that
$$
     A=\Re Z_a,\quad V=(p_++p_-)/2,\quad U=(p_+-p_-)/2,
     \quad x=A^2,\quad h=x-V^2,\quad r=1-2h=p_+p_- .
$$
Here $h$ denotes an axial coordinate. Also set
$$
   J=h(1-h),\quad w=(R_c+R_d)/2,\quad
   \rho=AV,\quad s=\rho(1-x)/h,\quad
   q=\epsilon R_b U w/(A r),\quad W=a^2+w^2.
$$
Use the same eight basis entries
$$
 (1,x,\rho,s,hq,xq,\rho q,x\rho q)
$$
over $\mathbf Z[h,W]$ and write $f$ for the resulting function.
The full rows $X,Y_1,Y_2$ in our table are respectively of
nonmatching, matching and matching types, since the common
parity is $\epsilon$. The verifier checks the same two orders
at the full rows using $t=(A+V)/(A-V)$, $z=16t^2Jq$.
The same proof gives integrality away from the center.

Use the Gaussian place over $p$ with a pole of $Z_a$. From
[the local identities](intermediate-other.md#1-the-sign-at-the-exceptional-prime),
$$
      p_\eta\sim\sigma Z_a,\qquad v(p_{-\eta})=-m,
      \qquad \sigma\in\{1,-1\}.
$$
Hence $V\sim\sigma A$, $U\sim\sigma\eta A$, while $r,h$
both have order $-C$. Also $a\sim b$, $R_b\sim\mathrm i\epsilon b$,
$w\sim\mathrm i\eta b$. This gives
$$
     q\sim-\sigma b^2/r\sim 4\sigma x^2/r.
$$
For $\sigma=+1$ reflect $(V,U)$ to $(-V,-U)$ locally,
replacing $(\rho,s,q)$ by $(-\rho,-s,-q)$ and $t$ by $1/t$.
The same function is then represented by negating the
coefficient arrays for $\rho,s,hq,xq$. For $\sigma=-1$ keep
the original coordinates and arrays. In the chosen coordinates
we now have in either case
$$
    V\sim-A,\quad q\sim -4x^2/r,\quad
    t=h/(A-V)^2,\quad v(t)=B,\quad z\sim-2h^3.
$$
Indeed $x=h(1+t)^2/(4t)$ and $J\sim-h^2$, $r\sim-2h$.

## 2. Interpolating toward the full direction

Use the polynomial quotient $f=(P+Qz)/M$ and $z^2=F$ of
[the axial proof](../axial-integers/#3-integrality-at-center-primes).
Set $H=1/h$. The power series expansion of $H^3z$ in $H,t$
with leading term $-2$ is unique over $\mathbf Z[1/2]$
and specializes to the chosen root by §1. The denominator
$M$ is a monomial times a unit over this ring after inverting $H$.
Thus $f$ has a Laurent expansion with exponents bounded below
separately. At $H=0$, the leading root is
$2(t^2-1)(t^2+6t+1)$. This is precisely the leading term
required at a nonmatching prime. The verifier checks order zero
there also for the reflected arrays when used, so each
nonzero Laurent term $H^i t^j$ has $i\ge0$.

For a positive integer $u$ the weighted order at $H,t$ of
weights $u,1$ is computed as in the axial proof. In particular
the verifier checks that the leading forms satisfy
$$
       \operatorname{in} F=4h^6,\qquad
       \operatorname{in} P=2h^3\operatorname{in} Q .
$$
Thus the order equals
$$
        \operatorname{ord}(P^2-FQ^2)-\operatorname{ord}(P)
                               -\operatorname{ord}(M).
$$
A checked lower bound $g$ on this order ensures $ui+j\ge g$
for every term. Whenever $C\ge uB$, we obtain
$$
              Ci+Bj=(C-uB)i+B(ui+j)\ge Bg .
$$
This gives $p^{Bg}\mid f$ for each such certificate.

## 3. Two certificates

Each [coefficient array](intermediate_high.json) has eight entries
in the basis order of §1, each a square matrix of size $n+1$ indexed
from zero. The rows correspond to ascending powers of $W$, the
columns to ascending powers of $h$. Use the formulas of the axial
proof with $n$ in place of 20.

| $\sigma$ | $n$ | $u$ | $g$ | Upper bound $T$ |
|---|---:|---:|---:|---:|
| $-$ | 23 | 4 | 8 | $73^{16}$ |
| $+$ | 26 | 23 | 8 | $2^{122}$ |

The [verifier](intermediate_high.py) checks $|f|<T$ by
[the same real estimate](../axial-integers/#5-real-estimate-and-conclusion)
with degree $n$ and upper bound $T$. It also verifies that $f$
is nonzero modulo three for all four pairs of local signs as in the
[intermediate edge proof](steep-edge.md#3-local-calculations-at-two-and-three).
Indeed $A,W,R_a,R_b,R_c,R_d$ are all one modulo three after possibly
negating $A,V,U$ together. The sign $\epsilon$ can be absorbed in
$U$ there. Thus for $C\ge uB$ we have a nonzero integer $f$ with
$$
                     p^{8B}\le |f|<T.
$$

By the [base-prime tests](intermediate-edge.md#4-two-bounds-on-the-base-prime)
we have $p\ge73$. For $B=1$ the [odd-gap bound](oddgap.md)
gives $p\ge108649$. Since $108649^8>2^{122}>73^{16}$, the
negative branch is impossible throughout $C\ge4B$. In the positive
branch we must have $B=2$ and $p<200$. From $p\equiv1\pmod8$
and $2^{(p-1)/4}\equiv1\pmod p$, this leaves $73,89,113$.

In the reflected coordinates at weights $23,1$ on $H,t$, write
$N=P^2-FQ^2$ and $D=(P-Qz)M$, so that $Df=N$. The verifier
checks the following two facts.

* The initial parts of $P$ and $M$ are monomials with coefficients
  prime to $73\cdot89\cdot113$. Hence the initial part of $D$ is
  also such a monomial, by §2.
* The coefficients of the initial part of $N$ are all divisible by
  $73^4\cdot89^3\cdot113^2$. Those one weight higher are all
  divisible by $73^2\cdot89$.

Equating the first two weights in $Df=N$ shows that the same
two divisibilities hold in the weight-eight and weight-nine parts
of $f$, respectively. Indeed the first part is obtained by dividing
by the initial monomial of $D$. For the second part one first
subtracts the product of the first part of $f$ and the next part
of $D$, which only has powers of two in its denominators. These
operations are on formal coefficients before specialization.

As $B=2$, each term of weight $d$ specializes to order at least
$2d$ plus the order of its coefficient by §2. Thus $f$ is divisible
by $73^{20},89^{19},113^{18}$ respectively. All three
lower bounds exceed $2^{122}$, as required.

## 4. Reproduction

Run from the repository root with python-flint 0.9.0 and assertions
enabled.

~~~sh
python3 -B research/hadamard/intermediate_high.py
~~~

Each line gives $n,u$, the orders at the two full types and at the
exceptional weights, and the residues at three. The second line
includes the extra full nonmatching check after reflection just
before the exceptional order.

~~~
23 4 [0, 0, 8] [1, 2, 2, 1]
26 23 [0, 0, 0, 8] [2, 1, 2, 1]
~~~

The search solved linear systems for vanishing at the two full
types and at the exceptional weights. In the positive case it
also imposed congruences on two weights of the Laurent expansion.
Lattice reduction with a norm from real samples gave the displayed
bounds after exact verification. Only the supplied coefficients
and the exact checks enter the proof.
