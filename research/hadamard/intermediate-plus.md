# More integral functions on the second axis

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the hypotheses and notation of
[the second intermediate axis](intermediate-other.md).

**Theorem.** The product $L_b$ is nonsquare for
$k/2<m<4k/5$, equivalently $3B<C<9B$ for $B=k-m$ and $C=k+m$.

Suppose $L_b$ square. At the pole of $Z_a$ over $p$ let
$h_\eta\sim\sigma Z_a$. The
[negative sign is excluded](intermediate-middle.md), so $\sigma=+1$.

## 1. Additional basis entries

Use $x=\mathrm i a$, $y=\mathrm i b$, the four $A_j$ and
$K,L,H$ from [the signed root basis](intermediate-other.md#2-a-basis-of-signed-roots).
Here $H=h_\eta h_{-\eta}=\delta\Re(Z_cZ_d)$, with $\delta=\pm1$.
Set
$$
     E=\delta(Z_cZ_d)^\eta,\qquad
     E_1=\eta\delta(Z_c/Z_d)^\eta,\qquad
     J=\mathrm i\Im E,\quad H_1=\Re E_1,\quad J_1=\mathrm i\Im E_1.
$$
Write $K_0=2\mathrm i(\Im Z_a)h_\eta$ and
$L_0=2\mathrm i(\Im Z_a)h_{-\eta}$. The 13 entries
indexed from zero are
$$
    (1,K,L,H,K_0,L_0,J,H_1,J_1,JL,JK,JL_0,JK_0).
$$
They are integral outside the center by the signed and axial
root formulas. The entries at indices $4,5,6,8,9,10$ are purely
imaginary. Take monomials in one basis entry times
$A_1^{d_1}A_2^{d_2}A_3^{d_3}A_4^{d_4}x^u y^v$, with
$u+v$ odd just at those indices and even otherwise. These are
rational. Give entry zero degree zero, entries 1 through 8 degree
one and entries 9 through 12 degree two. Each $A_j,x,y$ has
degree one.

As in the lower interval bound the absolute value of each
monomial by $u^u v^v/(u+v)^{u+v}$ times 3 if it has a factor
$K,L,K_0,L_0$, times 1 otherwise. Use $0^0=1$, and write
$W$ for the resulting weighted sum of absolute coefficients.
To test nonvanishing at three use the same sixteen constant
substitutions as in that proof, with
$$
      K_0=L_0=J=J_1=0,\qquad H_1=\eta H.
$$
Indeed $R_a,R_b,R_c,R_d$ are all one modulo three, so the four
phases are $\pm1$ there and the displayed values hold. For the
congruence modulo nine, $K_0,L_0,J,J_1$ vanish modulo three,
and each term using one of them also has either a second such
factor or positive offset degree. For $H_1$ the same conclusion
follows from $H_1-\eta H=2\eta\delta\Im Z_c\Im Z_d$. The
remaining factors use the signed root argument. Thus the
constant substitutions give the polynomial modulo nine.

## 2. Boundary calculations

Put $D=(A_3-A_4)/2$. The new terms can be evaluated without
additional square roots by the identities
$$
 \frac{K_0}K=\frac{L_0}L=\frac{x}{1+A_1},\qquad
 \frac JH=\frac Dy,\qquad
 \frac{H_1}H=A_3-(x+y)\frac Dy,\qquad
 \frac{J_1}H=x+y-A_3\frac Dy .
$$
For the last three use $E_1=(A_3+x+y)/E$ and
$1/E_1=(A_4+x-y)/E$. Equate the two real parts first. One
also has $JL=K(A_1-D)D/y$ and $JK=L(A_1+D)D/y$.

As in the lower interval let $z=1/x$, $t=y/x$ and use a prime to
denote multiplication by $z$. In the verifier the thirteen sums
before multiplying by the basis entries use
$$
   z^{n-d-d_1-d_2-d_3-d_4-u-v} t^v
       (A'_1)^{d_1}(A'_2)^{d_2}(A'_3)^{d_3}(A'_4)^{d_4}
$$
where $n$ bounds the degree and $d$ is the degree of the entry.
The displayed identities, using $x/(1+A_1)=A'_1-z$, give the
decomposition
$$
            4t z^n F=f_0+K'f_1+L'f_2+(H'/z)f_3 .
$$
Here $4t$ is a unit at every center place. All four series have
nonnegative exponents in the chosen expansion variable.

At $X$ use the same signs as before and check orders at least
$n,n,n,n+1$ in $z$ for $f_0,f_1,f_2,f_3$, respectively. At
$Y_1$ set $I=2(z+A'_1)/K'$, with $K'$ expanded at $-2$, and use
$L'=IH'$. The two checked series are now
$$
                F_0=f_0+K'f_1,\qquad F_1=f_3+zIf_2 .
$$
The verifier requires both orders to be at least $n$.
This suffices since $H'/z$ is integral at this place. At $Y_2$ first interchange $A'_3,A'_4$ and
$f_1,f_2$ after computing the four $f_j$.

At $p$ use the same $q,T$ as in
[the intermediate place calculation](intermediate-other.md#4-the-intermediate-place)
and expand $K'$ at 2. Use $F_0,F_1$ as at $Y_1$.
Since $H'/z$ has order $-C$, each nonzero term $q^r T^j$ in
$F_l$ contributes at least
$$
                C(2r-j-n-l)+B(j-n)
$$
to the order of $F$. The convergence and degree argument is
unchanged. In particular $0\le j\le2r$ gives the lower bound
$2Br-(n+1)(B+C)$ when $B<C$. Hence each order check requires
only a finite truncation.

To shorten this check, expand in $qT^2$ and $1/T$.
These have positive orders $2B$ and $C-B$ respectively.
A term $q^r T^j$ becomes $(qT^2)^r (1/T)^v$ with $v=2r-j$.
The verifier therefore uses
$$
     z=32(qT^2)/T,\qquad t=1+16(T^{-2}-1)(qT^2),\qquad
     A'_4=16(T^{-2}+1)(qT^2)
$$
and checks $C(v-n-l)+B(2r-v-n)$ at each nonzero coefficient.
For a check $(C,B,g)$, every $v\ge n+1+\lceil(nB+g)/C\rceil$
already suffices since $v\le2r$. The calculations can take
coefficients modulo the indicated power of $1/T$, using the
largest cutoff from all checks. The seeds of the roots and inverse
at this place are units over $\mathbf Z[1/2]$, so higher powers
cannot affect the retained coefficients.

## 3. Interpolating the order checks

The [verifier](intermediate_plus.py) checks full-row integrality,
the sixteen nonzero residues modulo nine, the following triples
$(C,B,g)$ and real bounds for the
[coefficient arrays](intermediate_plus.json). As before a triple
requires order at least $g$ for each term at that pair $(C,B)$.
This gives lower bounds on the order at all nonnegative linear
combinations of the checked pairs. At the actual index the function
is therefore a nonzero integer whenever its resulting order is
nonnegative.

| Polynomial | Degree | Checks | Strict bound on $W$ |
|---|---:|---|---|
| P4 | 15 | $(3,1,0),(4,1,7),(5,1,0)$ | $73^{14}$ |
| P5 | 16 | $(4,1,0),(5,1,7),(6,1,0)$ | $\min(73^{14},108649^7)$ |
| P6 | 17 | $(5,1,0),(6,1,8),(7,1,0)$ | $73^{16}$ |
| P8 | 18 | $(7,1,7),(8,1,6),(9,1,0)$ | $\min(73^{12},108649^7)$ |

Use $p\ge73$ throughout, strengthened to $p\ge108649$
when $B$ is odd by [the odd-gap tests](oddgap.md).
For adjacent rays use
$$
      (C,B)=((a+1)B-C)(a,1)+(C-aB)(a+1,1),
      \qquad aB\le C\le (a+1)B .
$$
Recall that $B,C$ have the same parity.

* For $3B<C<5B$, P4 gives order at least
  $7\min(C-3B,5B-C)\ge14$ since both differences are
  positive and even.
* For $C=5B$ use P5, of order at least $7B$. For $B=1$
  the stronger base-prime bound applies.
* For $5B<C<7B$, P6 gives order at least
  $8\min(C-5B,7B-C)\ge16$.
* For $7B\le C\le8B$, P8 gives order at least
  $7(8B-C)+6(C-7B)\ge6B$. If $B=1$ the parity forces
  $C=7$ and the order is at least 7.
* For $8B<C<9B$, P8 gives order at least $6(9B-C)\ge12$.

In each case the indicated power of $p$ exceeds $W$ and divides
the nonzero integer, which is impossible.

## 4. Reproduction

Run from the repository root with python-flint 0.9.0 and assertions
enabled.

~~~sh
python3 -B research/hadamard/intermediate_plus.py
~~~

Each list gives the coefficients in the order of the verifier's
`indices` function. It uses lexicographic order on the basis index,
four binary exponents $d_j$, total offset degree $u+v$ and $v$.
The index ranges below avoid redundant monomials.

* At indices $1,2,4,5$, take $d_1=0$ and $d_3d_4=0$.
* At indices $3,6,7,8$, take $d_3=d_4=0$.
* At indices $9,10,11,12$, take $d_1=d_3=d_4=0$.

Each line gives the label, degree, number of coefficients,
the counts of constant substitutions nonzero modulo three or
only nonzero modulo nine, and $\lfloor W\rfloor+1$.

~~~
P4 15 3314 [13, 3] 757867097432983
P5 16 3790 [15, 1] 2414403302550996
P6 17 4298 [14, 2] 1749297346498117873
P8 18 4838 [12, 4] 507792884319547868
~~~

The search solved rational linear systems for cancellation at
the full and intermediate places, reduced the integer lattice
and selected short vectors passing the nonvanishing tests.
Only the supplied coefficients and the exact checks enter the proof.
