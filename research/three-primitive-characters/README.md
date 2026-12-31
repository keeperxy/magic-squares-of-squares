# Characters at a corner with three primitive lines and three sign patterns

**2026-12-31. Proposed elementary argument, AI-generated and unrefereed.**
There are no bounds on the sizes or multiplicities of the prime divisors.
The results are necessary conditions. They leave the general case open.

The [general character of 3](all-gcds.md) gives
$x/(G_1G_2)\equiv\pm1\bmod24$ at **every** corner of a full
grid, where $G_1,G_2$ are its two side gcds. The two diagonal
gcds are congruent modulo 24. See also the
[characters at 5, 7 and 17](small-primes.md) for arbitrary gcds.

The [primitive version](three.md) applies to **every** corner with three
primitive lines, with any number of local sign patterns. For just
seven roots it forces $x\gcd(z_1,z_2)$ and $z_1z_2z_3$ both to
be $\pm1\bmod24$. The results below concern three sign patterns.

* A pair of fourth powers at each prime gives exclusions and prescribes
  Legendre symbols between the three blocks of primes (§2). For example,
  if the corner in a nine-root grid has exactly three distinct prime divisors, including
  both 113 and 137, then the exponent of 113 must be even.
* Three explicit rational residues are fourth powers modulo the **square**
  of the whole corner root (§3).
* For blocks supported on primes $1\bmod 8$, the three diagonal octic
  symbols and all three products of transposed symbols are prescribed
  by the blocks and dyadic data alone (§4). If all blocks have this
  support, at most eight binary matrices of nine symbols remain for
  fixed data.

The [five remaining progression gcds](gcd.md) admit exact formulas
and further block character restrictions. In particular, if both
$(x/17)$ and $(x/73)$ are negative, neither $P$ nor $Q$ can be a
square in a nine-root grid.

The algebraic identities and reciprocity arguments below use seven
roots. The extra midpoint conditions in §2 and the example at the
end of §5 use all nine.

## 1. Normalization

Use the [corner notation](../progression-extension/README.md). Take odd
positive roots with
$$
 x^2+z_i^2=2y_i^2,\qquad (x,z_i)=1\quad(1\le i\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2.
$$
Write $Z_i=\pm z_i$, $w_i=(Z_i+\sqrt2 y_i)/x$ and
$\lambda=1+\sqrt2$. Each $w_i$ is positive and has norm $-1$.
For each $\ell^k\parallel x$ the prime splits, so $\ell\equiv\pm1\bmod8$.
The orders of $w_i$ at the two places over $\ell$ are $k,-k$ in
some order, since $Z_i+\sqrt2 y_i$ and its conjugate have product
$-x^2$ and cannot both vanish there. All other finite orders are zero.

Assume there are exactly three different sign rows up to simultaneous
negation. Inverting individual columns (changing signs of the $Z_i$)
makes the missing row the all-equal one. Choose the place over each
prime so the rows of orders, divided by $k$, are
$$
 \begin{array}{c|rrr}
       &w_1&w_2&w_3\\\hline
 P&-1&1&1\\
 Q&1&-1&1\\
 R&1&1&-1
 \end{array}
$$
where $P,Q,R>1$ are the pairwise coprime products of the corresponding
full prime powers, $x=PQR$. Denote the local image of $\sqrt2$ at the
chosen place by $s=s_\ell$. Put
$$
 A=w_2w_3,\qquad B=w_1w_3,\qquad C=w_1w_2.
$$
Each product is positive of norm one. Its only nonzero orders are
$2k,-2k$ at the primes in the corresponding block $P,Q,R$ respectively.

For $S=P,Q,R$, write $a_S=a,b,c$ respectively for the positive
square roots of $A,B,C$. In fact
$$
 S a_S=U_S+V_S\sqrt2=\lambda^{j_S}\alpha_S^2,
 \qquad N\alpha_S=S,\qquad 0\le j_S<4,                \tag{1}
$$
where $U_S,V_S\in\mathbb Z$ and $\alpha_S\in\mathbb Z[\sqrt2]$.
To see this, choose a generator $\pi$ of the product of the chosen
prime ideals to their exponents in $S$. The ring is norm Euclidean,
and multiplication by $\lambda$ allows $N\pi=S$. Dividing the original
product by $\pi^4/S^2$ leaves a positive norm-one unit
$\lambda^{2J}$. Take the positive square root and absorb powers
$\lambda^{4m}$ into $\alpha_S^2$ using $\alpha_S=\lambda^{2m}\pi$.

Put $e_S=j_S\bmod2$ and $\nu_S=(-1)^{e_S}$. Then
$$
 U_S^2-2V_S^2=\nu_S S^2,\qquad e_P+e_Q+e_R\equiv1\pmod2.
$$
Indeed $abc=w_1w_2w_3$ has norm $-1$. All $j_S$ can be read without
choosing generators. For $\alpha_S=m+n\sqrt2$ we have $m$ odd,
$n$ even for $S\equiv1\bmod8$ and odd for $S\equiv7\bmod8$.
Thus modulo 4 the square $\alpha_S^2$ is respectively $1$ or
$3+2\sqrt2=\lambda^2$. Since $\lambda$ has order four modulo 4,
this recovers $j_S$ uniquely from (1).

Define
$$
 F_S=U_S^2+2V_S^2,\qquad G_S=U_SV_S,\qquad
 S^2a_S^2=F_S+2\sqrt2 G_S.
$$
One can even read $e_P$ from $Z_2,Z_3$. Each $Z_i$ is $\pm1\bmod8$
since its odd prime divisors see 2 as a square. Each $y_i$ is
$1\bmod4$ since its prime divisors see $-1$ as a square. Thus
$$
 F_P/P^2=(Z_2Z_3+2y_2y_3)/x^2\equiv Z_2Z_3+2\pmod8.
$$
On the other hand $F_P=\nu_PP^2+4V_P^2$ is $1$ or $3\bmod8$
according as $e_P=0$ or $1$, by the norm equation. Hence $e_P=1$
precisely for $Z_2\equiv Z_3\bmod8$, and likewise for each other pair.

## 2. A restriction on the prime blocks alone

At $\ell\mid x$ form $d_i=z_i^2/z_3^2$ for $i=1,2$. Modulo
$\ell^{2k}$ we have $d_1+d_2=1$ and
$$
 \begin{array}{c|cc}
       &d_1&d_2\\\hline
 P&B^2&B^2/C^2\\
 Q&A^2/C^2&A^2\\
 R&B^{-2}&A^{-2}
 \end{array}                                                    \tag{2}
$$
by $2Z_i=x(w_i-w_i^{-1})$. Only the term of order $-k$ in the
parenthesis contributes. In particular both residues are fourth
powers of units. For nine roots the other midpoints
$2r_i^2=z_i^2+z_3^2$ also require $1+d_1,1+d_2$ to be squares
(possibly zero), since 2 is a square.

For $\ell\equiv1\bmod8$ let $\chi_\ell$ be the Legendre symbol and set
$$
 \delta_\ell=\chi_\ell(s),\qquad \tau_\ell=\chi_\ell(1+s).
$$
Both are independent of the choice of $s$ since $-1$ is a square and
$(1+s)(1-s)=-1$. For a fourth power unit $d$, put
$[d/\ell]_8=\chi_\ell(\sqrt[4]d)$, well defined since all fourth
roots of unity are squares. For any block $T$ prime to $\ell$, write
$$
 h_\ell(T)=\tau_\ell^{e_T}(T/\ell)=\chi_\ell(a_T)
$$
by (1), using the chosen place. Setting $D_i=[d_i/\ell]_8$, (2) gives
$$
 \begin{array}{c|ccc}
       &h_\ell(P)&h_\ell(Q)&h_\ell(R)\\\hline
 P&-&D_1&D_1D_2\\
 Q&D_2&-&D_1D_2\\
 R&D_2&D_1&-
 \end{array}                                                    \tag{3}
$$
Thus restricting $d_i$ modulo a single prime can prescribe the
Legendre symbols of both other blocks.

Here are small examples for nine roots. The entries are polynomial
identities over $\mathbb F_\ell$. Put $n=(\ell-1)/\gcd(4,\ell-1)$,
$m=(\ell-1)/2$. The middle column gives the monic gcd
$$
 H_\ell=\gcd\bigl(Y^n-1,(1-Y)^n-1,
   (1+Y)((1+Y)^m-1),(2-Y)((2-Y)^m-1)\bigr).
$$
The last column is the reduction of $Y^{(\ell-1)/8}$ modulo
$H_\ell$ when used. All computations can be checked by polynomial
division. The roots of $H_\ell$ give exactly the possibilities for
$d_1$ in this residue test.
$$
 \begin{array}{c|c|c}
 \ell&H_\ell&D_1\\\hline
 7,17,31,41,89,97&1&-\\
 23,47&Y-1/2&-\\
 113&(Y-15)(Y-99)&-1\\
 137&(Y-16)(Y-122)&1
 \end{array}
$$
Already the first two polynomials suffice to exclude 17 and 41 with seven
roots. The linear rows force $z_1^2\equiv z_2^2\pmod\ell$.
For both 113 and 137 we have $\tau_\ell=1$ (use $s=51,31$
respectively), and $D_2=D_1$ by symmetry. Hence at 113 in $P$,
$Q$ must be a nonresidue and $R$ a residue. Exchange $P,Q$ if
113 is in $Q$. At 113 in $R$, both other blocks must be nonresidues.
At 137 both other blocks must always be residues. If $x$ has exactly
three distinct prime divisors including 113 and 137, they are in
different blocks, so $(113/137)=-1$ forces $v_{113}(x)$ even.

## 3. Three fourth powers modulo the whole square

The corner identity is equivalent to
$$
 A^2+B^2-C^2+B^2C^2+A^2C^2-A^2B^2-6ABC=0,                  \tag{4}
$$
by expanding $4Z_i^2/x^2=w_i^2+w_i^{-2}-2$. Write
$T=abc=w_1w_2w_3$. The integral element
$xT=Z_0+\sqrt2 y_0$ has norm $-x^2$ and gives a primitive
progression, as $T$ has order $k$ at every chosen place and $-k$
at its conjugate. Equivalently (4) says
$$
 (1-A^2)(1-B^2)(1+C^2)=T^4-6T^2+1.
$$
Divide by $T^2=ABC$ to get
$(A-A^{-1})(B-B^{-1})(C+C^{-1})=T^2+T^{-2}-6$, whence
$$
 Z_0^2-x^2=16G_PG_QF_R.                                      \tag{5}
$$
In particular $G_PG_QF_R$ is prime to $x$. The 2-adic order
of (5) is four precisely if all three $e_S$ equal one.

Define the rational residue $t=Z_3/y_3\pmod{x^2}$, so $t^2=2$.
By the orders of $w_3$, locally $t=-s$ on $P,Q$ and $t=s$ on $R$.
Then **all three residues**
$$
 \Xi_P=\frac{tG_P}{(1+t)^{2j_P}},\qquad
 \Xi_Q=\frac{tG_Q}{(1+t)^{2j_Q}},\qquad
 \Xi_R=\frac{2F_R}{(1+t)^{2j_R}}                             \tag{6}
$$
**are fourth powers of units modulo $x^2$.**

Indeed let $L=1+s$, so $1-s=-1/L$. The following table gives
fourth roots modulo $\ell^{2k}$ evaluated at the chosen place.
Bars mean conjugation before evaluation.
$$
 \begin{array}{c|ccc}
  &\Xi_P&\Xi_Q&\Xi_R\\\hline
 P&\bar\alpha_P/s&\alpha_Q L^{j_Q}/(s c)&\alpha_R L^{j_R}/b\\
 Q&\alpha_P L^{j_P}/(s c)&\bar\alpha_Q/s&\alpha_R L^{j_R}/a\\
 R&\alpha_P/(s b)&\alpha_Q/(s a)&\bar\alpha_R/L^{j_R}
 \end{array}                                                    \tag{7}
$$
On its own block $U_S+sV_S=0$ and
$2U_S=(1-s)^{j_S}\bar\alpha_S^2$. Thus $-sG_S=U_S^2$ and
$2F_S=4U_S^2$, giving the diagonal. On $P$, (2) gives
$B^{-2}-C^{-2}=1$, hence
$$
 -4sG_Q=Q^2(B^{-1}-B)=(Qb)^2/C^2,\qquad
 2F_R=R^2(C+C^{-1})=(Rc)^2/B^2.
$$
Exchange $P,Q$ for the second row. On $R$ we have
$A^{-2}+B^{-2}=1$, giving
$4sG_P=(Pa)^2/B^2$ and $4sG_Q=(Qb)^2/A^2$.
These prove (7) by (1). The Chinese remainder theorem gives (6).

In particular, at **every** $\ell\mid x$,
$$
 \chi_\ell(G_P)=\chi_\ell(G_Q)=\chi_\ell(t),\qquad
 \chi_\ell(F_R)=1.
$$
For $\ell\equiv1\bmod8$ the characters of square roots of
$tG_P,tG_Q,2F_R$ are respectively
$\tau_\ell^{e_P},\tau_\ell^{e_Q},\tau_\ell^{e_R}$.
Consequently all primes with $\tau_\ell=-1$ see the **same**
triple of quartic signs, with product $-1$.

## 4. Reciprocity for eighth powers

For a block $S$ supported on primes $1\bmod8$, extend
$\delta,\tau,[\cdot/\ell]_8$ by multiplication with multiplicities,
and put
$$
 M_{S,T}=[\Xi_T/S]_8,\qquad
 \chi_S(\beta)=\prod_{\ell^k\parallel S}\chi_\ell(\beta(s_\ell))^k
$$
for elements $\beta$ that are units at the chosen places.
For each available row the diagonal law is
$$
 M_{P,P}=M_{Q,Q}=1,\qquad M_{R,R}=\delta(R)\tau(R)^{e_R}.   \tag{8}
$$
For each available pair of rows we have
$$
 \begin{aligned}
 M_{P,Q}M_{Q,P}
   &=\delta(P)\delta(Q)\tau(P)^{e_Q+e_R}\tau(Q)^{e_P+e_R}(R/PQ),\\
 M_{P,R}M_{R,P}
   &=\delta(R)\tau(P)^{e_Q+e_R}\tau(R)^{e_Q}(Q/PR),\\
 M_{Q,R}M_{R,Q}
   &=\delta(R)\tau(Q)^{e_P+e_R}\tau(R)^{e_P}(P/QR).
 \end{aligned}                                                  \tag{9}
$$
Here the final factors are ordinary Jacobi symbols. The third block
may contain primes $7\bmod8$.

For the proof, first note
$$
 \chi_S(\bar\alpha_S)=\delta(S),\qquad
 \chi_S(\alpha_T)\chi_T(\alpha_S)=1\quad(S\ne T)               \tag{10}
$$
for available rows. Write $\alpha_S=m+n\sqrt2$ as in §1.
The integers $m,n$ are coprime since the ideal of $\alpha_S$
contains only one prime from each conjugate pair. Thus $(n,S)=1$
and $s\equiv-m/n\pmod\ell$ at each prime of $S$. We have $(n/S)=1$:
remove the sign and powers of 2, then apply rational quadratic
reciprocity to the odd part $n'$ of $|n|$ to get
$(S/n')=(m^2/n')=1$. Hence $\chi_S(\bar\alpha_S)=(2m/S)=\delta(S)$.

Write $\alpha_T=u+v\sqrt2$, $H=nu-mv$. Evaluation gives
$\chi_S(\alpha_T)=(H/S)$ and $\chi_T(\alpha_S)=(-H/T)$.
Here $(H,ST)=1$ because each element is a unit over the other
block. As
$$
 ST=(mu-2nv)^2-2H^2,
$$
reciprocity applied to the odd part of $|H|$ gives $(H/ST)=1$
in the same way. This proves (10).

Finally take characters of (7), using
$\chi_S(a_T)=\tau(S)^{e_T}(T/S)$ for $S\ne T$.
The diagonal gives (8) by (10). For instance the two entries
in the first transposed pair are
$$
 \delta(P)\chi_P(\alpha_Q)\tau(P)^{e_Q+e_R}(R/P),\qquad
 \delta(Q)\chi_Q(\alpha_P)\tau(Q)^{e_P+e_R}(R/Q).
$$
Their product cancels the generators by (10). The remaining pairs
give (9) by the same multiplication. Thus once the blocks and $e_S$
are fixed, each unordered pair leaves at most one free binary sign.

## 5. A symmetric test using just endpoint ratios and dyadic data

There is a second use of (10) which removes $U_S,V_S$ entirely.
Label $P,Q,R$ by $1,2,3$ respectively and for distinct blocks
$S,T$ let $i$ be the label of $S$ and $h$ the label of the remaining
block. Set
$$
 \rho_{S,T}=-Z_i/Z_h.
$$
The signed version of (2) gives $\rho_{S,T}=a_T^2\pmod{\ell^{2k}}$
at each $\ell^k\parallel S$. Indeed $w_i$ has a pole and $w_h$
has a zero, so the signed ratio with the minus sign is $w_iw_h$.
For each $S$ supported on primes $1\bmod8$, define
$$
 E_{S,T}=\prod_{\ell^k\parallel S}
 \left(
 \rho_{S,T}^{(\ell-1)/8}
 \left(\frac{T}{(1+s_\ell)^{j_T}}\right)^{(\ell-1)/4}
 \right)^k.                                                    \tag{11}
$$
Each parenthesis is evaluated modulo $\ell$ and read as a sign.
In fact by (1) it equals
$\alpha_T^{(\ell-1)/2}=\chi_\ell(\alpha_T)$ at the chosen place.
Thus whenever both rows are available,
$$
                           E_{S,T}=E_{T,S}
$$
by (10). The inputs to (11) need only the corner and the signed
endpoint and midpoint data. The local $s_\ell$ is $Z_i/y_i$
on the pole line. To recover $j_T$, let $\iota_T=0,2$ for
$T\equiv1,7\bmod8$ respectively. The computation following (1) gives
$\alpha_T^4\equiv\lambda^{2\iota_T}\bmod8$, hence
$$
 a_T^2=w_iw_h\equiv(\lambda^2)^{j_T+\iota_T}\pmod8.
$$
The element $\lambda^2$ has order four modulo 8. When
$\ell\equiv1\bmod16$, one may replace the first factor of (11) by
$(\rho_{S,T}^2)^{(\ell-1)/16}$, using only the squared ratios in (2).

A useful special case at **any** prime $\ell\equiv1\bmod8$
of $S$ is that the parenthesis in (11) is $+1$ whenever $T$ is
a square, even if the primes in $T$ are $7\bmod8$. Indeed the
ideal of $\alpha_T$ is then a square, and choosing the generator
of its square root to have norm $+\sqrt T$ leaves a unit of norm
one. Such a unit is $\pm\lambda^{2m}$, a square at $\ell$.

For example take nine roots, $113\mid PQ$, $R=W^2$.
Here $\rho_{S,R}^2$ is $d_1/d_2$ or $d_2/d_1$ at 113. By §2
its seventh power is $-1$, since $15^7=-15$ and $99^7=15$
in $\mathbb F_{113}$. Also $(1+s)^{28}=-1$ for either $s$.
Consequently (11) at this prime requires
$$
                         (W/113)=-(-1)^{e_R}.
$$
In particular if $R$ is a fourth power then $e_R=1$, or equivalently
$Z_1\equiv Z_2\pmod8$.
