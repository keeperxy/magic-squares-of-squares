# Excluding a signed product of denominator 17

**Proposed computer-assisted proof, 2026-12-29. AI-generated,
unrefereed.** The general existence question remains open.

**Theorem.** In a magic square of nine distinct positive rational
squares normalize the center root to 1. Use opposite roots
$x_j^2=1+j,\ y_j^2=1-j$ for $j=a,b,c,d$, with $c=a+b,\ d=a-b$.
For any choices of root signs set
$$
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2,\qquad
 U=\prod_{j=a,b,c,d} Z_j^{s_j},\qquad s_j\in\{1,-1\}.
$$
The least positive denominator of $U$ cannot be 17.

The argument has no restriction on the factorization of the center.
It combines the [axial square class](../free-support/full-labels.md#2-a-product-identity)
with a real quadratic factor as in [Christian's proof at 13][thirteen].
Christian suggested using a square on the circle to get an elliptic
curve from a single quartic, as in [his proof at 29][twentynine].
Here the field is $\mathbf Q(\sqrt{2405})$. The two twists each
have one rational point of order two and a second independent
class modulo doubling. We use both classes at the unique place over 2.

A [second proof](mixed.md) pairs a corner with an edge. It uses
a reciprocity equation to distinguish two sign choices in a
second descent and has its own [PARI/GP certificate](mixed.gp).

## 1. The exceptional slot and the two axes

Clear denominators and divide the integral roots by their joint gcd.
Let $e$ be the resulting positive center root. Use the
[phase normalization and common divisor theorem](../hadamard/common-parts.md).
Root sign changes replace a phase by itself or its inverse times a
Gaussian unit. We may thus take $x_j,y_j\equiv1\bmod4$ in
$\mathbf Z_2$, changing $s$ accordingly. Write
$W_j=Z_j^2=R_j+\mathrm i j$.

Suppose that $U$ has denominator 17. Since $U\equiv1\bmod4$,
reversing all signs in $s$ if needed gives
$$
 U=(-15+8\mathrm i)/17,\qquad K_s=15^2-8^2=161=7\cdot23.
$$
Write $L$ for the product of the four gcds of integer roots on the
outer lines of the coefficient grid $e^2(1+ma+nb)$, $m,n=-1,0,1$.
Then $7\mid L\mid161$ by the common divisor theorem. In fact
$L=161$. The denominator implies $17\mid e$, so
$2(-1)^{(L-1)/2}L$ must be a [square modulo 17](../aligned-curve/areas.md#1-removing-the-denominators).
This rules out $L=7$.

At any $p^j\parallel e$ at least three Gaussian orders of the
phases above $p$ have absolute value $j$, the maximum possible.
Call these slots full. The signed sum has magnitude zero away
from 17, forcing every slot there to be full. At 17 the sum has
magnitude one, so exactly one slot has magnitude $j-1$. Its
integral offset is zero modulo 17 and those of the others are units.

At a fixed place above 17 choose $n_r=\pm1$ so $Z_r^{n_r}$ has
a pole, for each full slot $r$. The quotient of any two such phases
is a square on the rational circle. Indeed both slots are full at
every center prime, so each exponent difference in the normalized
phase factorization is even. By
$Z_r^{2n_r}-Z_r^{-2n_r}=2\mathrm i n_r r$, the ratio
$n_r r/(n_t t)$ of two such signed offsets reduces to a fourth
power modulo 17. If the exceptional slot were $c$ or $d$, the
other edge would reduce, after multiplying all offsets by $e^2$,
to twice a corner up to sign. This is impossible since the fourth
powers in $\mathbf F_{17}^\times$ are $1,4,13,16$.

Exchange $a,b$ and invert the phase at $d$ if necessary to make
$b$ exceptional. Swapping $s_a,s_b$ and negating $s_d$ then
preserves $U$. In particular
$$
                   v_{17}(b/a)>0.                              \tag{1}
$$
Now $c/a$ and $d/a$ both reduce to 1, so $R_c/R_a,R_d/R_a$
each reduce to $1$ or $-1$ by the same pole computation. Write
$G$ for the product of the two outer gcds at $1\pm a$. The
[axial identity](../free-support/full-labels.md#2-a-product-identity)
gives both $R_a\pm(R_c-R_d)/2$ the class of $G$ over
$\mathbf Q(\mathrm i)$, since their product is a nonzero square.
Dividing by $R_a$, at least one of the two values reduces to 1 or 2.
Also $R_a/Z_a^{2n_a}$ reduces to $1/2$. As 2 is a square modulo
17, $G$ is a square there. Both 7 and 23 are nonsquares, so
$G=1$ or $161$. **The two primes occur on the same axis.**

## 2. A quartic and two classes

Let $V$ be the product with the signs of $c,d$ reversed, and set
$$
 C+\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}=
 \left(\frac{m+\mathrm i l}{N}\right)^2,\quad
 m^2+l^2=N^2,\quad (m,l)=1,\quad m\text{ odd},\quad4\mid l.
$$
As in §1 the product is a circle square. The square root obtained
by halving the exponents is $1\bmod4$. Neither $C$ nor $D$ is
zero since $V/U=\pm1$ would force $c^2=d^2$.

For $q=7,23$, the outer line with gcd divisible by $q$ gives
either $a=\pm1,b=0$ or $a=0,b=\pm1$ in the residue field.
The choice between these alternatives is the same at both primes.
There $W_c=\mathrm i c,\ W_d=\mathrm i d$, so
$(C+\mathrm iD)^2=-s_cs_d cd$ has the same sign at both primes.
Neither prime divides $N$ since both are $3\bmod4$.
Consequently
$$
      7\mid ml\ \Longleftrightarrow\ 23\mid ml .
$$
Denote this common indicator by $\epsilon$, and put
$\nu=1$ if $17\mid m-4l$, $\nu=0$ otherwise.

Put $J=161,\ h=769$. Since $UV=U^2(C+\mathrm iD)^2$,
one [aligned class](../aligned-curve/areas.md#1-removing-the-denominators)
gives
$$
 \Re(UV)-\tfrac12\Im(U/V)=\frac{J(C^2-D^2)+hCD}{289}
                     \in J\mathbf Q^{\times2}.
$$
Multiply by $289JN^4$ to get the square
$$
 J^2(m^2-l^2)^2+2Jhml(m^2-l^2)-4J^2m^2l^2.
$$
This is the norm of
$$
 A=J(m^2-l^2)+(h+17w)ml,\qquad
 w=\sqrt{2405},\quad F=\mathbf Q(w),\quad
 \alpha=(h+17w)/(2J),
$$
since $h^2+4J^2=17^2\cdot2405$. We determine $[JA]$ in
$F^\times/F^{\times2}$.

As its norm is a square, $JA$ has the class of a rational number.
Indeed if $N_{F/\mathbf Q}(JA)=u^2$, write $JA/u=v/\bar v$
by Hilbert 90 and take $u/N_{F/\mathbf Q}(v)$ as representative.
Use a signed squarefree integer $k$ for this class.

* Away from $2,5,7,13,17,23,37$ the conjugate factors are coprime
  since their difference is $34wml$. Thus all orders there are even.
  At two $JA\equiv1\bmod4$. The prime is inert, so $k$ is odd
  and $k\equiv1\bmod4$, since a unit square reducing to one
  modulo two is one modulo four.
* For $q=7,23$ the prime splits and $h+17w$ has orders two and
  zero, by its norm $-4J^2$ and trace $2h$. If $q\mid ml$,
  $A$ has order one at the first prime. Otherwise $A$ is a
  unit at the second. Its two orders have equal parity, so
  $v_q(k)=1-\epsilon$.
* At 17 the prime splits and $A\equiv J(m-4l)^2\bmod17$.
  If $\nu=1$, the derivative in $m/l$ vanishes modulo 17 at 4
  and $15J+4h=19\cdot17^2$. Thus
  $A/l^2\equiv4\cdot17w\bmod17^2$.
  Here $w\equiv\pm5\bmod17$, both nonsquares. It follows that
  $v_{17}(k)=\nu$ and the Legendre symbol of $k/17^\nu$ at 17
  is $(-1)^\nu$.
* At a ramified prime over $q=5,13,37$, $JA$ reduces to
  $(Jm+hl/2)^2$. If this vanishes, $ml$ is a unit.
  The rational part of $A$ has order at least two, while
  $17wml$ has order one. This contradicts the square norm,
  since the residue degree is one. Hence $JA$ is a unit with
  square residue. In the representative $k$ remove a possible
  factor $q$ by multiplying by $2405/q^2$, a square in $F$.

Up to multiplying by $2405$ and a rational square we can omit 37.
All possible representatives are now positive by reduction modulo
four, so write $k=161^{1-\epsilon}17^\nu R$, $R=1,5,13,65$.
The table gives the unique $R$ with square unit parts at 5 and 13
and the sign at 17 after dividing by $17^\nu$. Explicitly, with
$R=5^u13^v$, the square condition at 5 gives $v=\nu$ and the
one at 13 gives $u=1-\epsilon$.

| $\epsilon$ | $\nu$ | $R$ | Sign at 17 |
|---:|---:|---:|:---:|
| 1 | 0 | 1 | $+$ |
| 1 | 1 | 13 | $+$ |
| 0 | 0 | 5 | $-$ |
| 0 | 1 | 65 | $-$ |

Only the first and fourth rows remain. Since
$C+\alpha D=A/(JN^2)$, this proves
$$
             q^2=k(C+\alpha D),\qquad q\in F^\times,
             \qquad k\in\{1,177905\}.                           \tag{2}
$$

## 3. The two elliptic curves

Write $t=l/m$, so $C=(1-t^2)/(1+t^2)$ and $D=2t/(1+t^2)$.
With $M=1+\alpha^2$, put
$$
 E_k:\ y^2=x^3-k^2Mx,\qquad
 P(t)=(-q^2,kq(\alpha C-D)).
$$
Equation (2) gives $P(t)\in E_k(F)$ by
$(C+\alpha D)^2+(\alpha C-D)^2=M$. Use the following reference
points $P_0=P(t_0)$.

| $k$ | $t_0$ | $q_0$ |
|---:|---:|---:|
| $1$ | $0$ | $1$ |
| $177905$ | $8/15$ | $325+12w$ |

Let $r^2=M$ and $K=F(r)$. Let $v$ be the only dyadic place of
$F$. It has local degree two, and there is only one place over
it in $K$, with ramification degree two. We prove that
$$
 \begin{split}
 E_k(F)/2E_k(F)&\longrightarrow E_k(F_v)/2E_k(F_v)
                       \text{ is injective},\\
 [1-4kr]&\text{ is outside its image in the coordinates below}.
 \end{split}                                                     \tag{3}
$$

The [certificate](verify.gp) uses only PARI/GP. From the repository
root with version 2.17.3 or later run

```sh
gp -fq -s 256M research/vertex-seventeen/verify.gp
```

Here are details of the computation. The script uses $z=161r$,
with irreducible polynomial $z^4-289\cdot2405z^2+289\cdot2405\cdot161^2$,
and verifies the embedding $w=(2z^2-289\cdot2405)/(17\cdot769)$.
Use the [square class dimension bound](../vertex-five/README.md#3-separating-a-factor-over-a-quartic-field)
with $S$ all places over $2,5,7,13,17,23,37$. Write $A(B,S)$
for classes in $B^\times/B^{\times2}$ with even orders away from
$S$, using finite places only. Starting with $-1$ and the seven
primes over $\mathbf Q$, the matrices of local Hilbert symbols
for the extensions by $w$ and by $r$ give the following bounds.

| Field | Places in $S$ | Dimension | Hilbert rank for next extension |
|---|---:|---:|---:|
| $\mathbf Q$ | 7 | 8 | 3 |
| $F$ | 10 | $2\cdot8-1-3=12$ | 5 |
| $K$ | 14 | $2\cdot12-1-5=18$ | |

The [shared verifier](../prime-vertices/descent.gp) certifies the
integral bases with `nfcertify` and uses `bnfunits` only to propose
candidates attaining the bounds. After reducing exponents modulo two,
it checks every outside valuation for evenness by ideal factorization.
For each basis it checks independence in the direct
sum of the local square class groups. These use valuation parity
and unit classes modulo the $(2v_{\mathfrak p}(2)+1)$-st power
of the prime ideal, with normalized integral valuations.

Use the [Kummer injection](../vertex-five/README.md#4-the-elliptic-curves-and-first-descent)
for roots $b=kr,-b,0$, with coordinate $\delta(P)=[x(P)-b]$ in
$K^\times/K^{\times2}$. The conjugate supplies the coordinate at
$-b$, and the product supplies the third. The class at infinity
is trivial. At a zero of a factor take the product of the other
two factors. The image is in $A(K,S)$ since all root differences
are $S$-units. We impose these linear conditions over $\mathbf F_2$.

* At each real embedding with $b<0$, $x-b$ must be positive
  away from its zero because $b$ is the smallest root. The
  replacement at that root is also positive. The script checks
  the two signs by rational bisection and Sturm counts.
* At every odd nonsplit place over $S$ the local image has
  dimension one by the local group structure and the single
  nonzero local point of order two. Its class $[-b]$ is nonzero
  by the certificate.
* At an odd split place take the two coordinates at $b,-b$
  in one completion. If $b$ has even order, scaling by a square
  makes all three root differences units. The two classes then
  have even order. Otherwise take the images of the two torsion
  points at $b,-b$, namely $([2b^2],[2b])$ and
  $([-2b],[2b^2])$. These are independent by valuation parity.
  In either case the space has dimension two, the full local
  dimension.
* At $v$ the local dimension is $[F_v:\mathbf Q_2]+1=3$.
  Take $[-b],\delta(P_0),[1-4b]$. The last is realized at
  $x=1/4$, since $1-16k^2M$ is a square in $F_v$ by Hensel's
  lemma. The three are independent.

Let $B$ be the kernel of all these constraints, $D$ its image at
$v$. The two twists give identical output.

| $\dim B$ | $\dim D$ | With $[-b],\delta(P_0)$ added to $D$ | With $[1-4b]$ added to $D$ |
|---:|---:|---:|---:|
| 2 | 2 | 2 | 3 |

In particular the global image, contained in $B$, injects into
the dyadic space and misses $[1-4b]$. This proves (3).
A separate computation with another quartic polynomial and
Hilbert pairings gave constraint ranks 15 before the dyadic
condition and 16 afterwards for both twists.

## 4. The dyadic disk

In $F_v$, $\alpha$ is a unit with trace $769/161$ and norm $-1$.
Both $t,t_0$ belong to $4\mathbf Z_2$, hence $C\equiv1$,
$D\equiv0\bmod8$. Each $k$ is $1\bmod8$, so (2) has a root
$q\equiv1\bmod4$ by Hensel's lemma. Choose the global sign of
$q$ giving this root. Both references have $q_0\equiv1\bmod4$.

Suppose $t\ne t_0$ and let $n=v_2(t-t_0)\ge2$. Then
$$
 x(t)-x(t_0)=
 \frac{-2k(t-t_0)(\alpha(1-tt_0)-t-t_0)}{(1+t^2)(1+t_0^2)}.
$$
Since $(y(t)+y(t_0))/2\equiv\alpha\bmod2$, the chord slope
$\lambda$ for $P(t)-P_0$ satisfies $2^n\lambda\equiv1\bmod2$.
The input coordinates are integral. The addition formula therefore
gives formal parameter $z=-x/y\equiv2^n\bmod 2^{n+1}$ for their
difference.

On $z\in2^j\mathcal O_v$, $j\ge1$, the integral doubling series
$2z+O(z^3)$ is bijective onto $2^{j+1}\mathcal O_v$ and preserves
the leading residue after shifting one digit. Indeed after division
by 2 the error is a strict contraction, since the inverse in this
parameter is $-z$. Whenever the depth is at least two, (3) makes
the local divisibility global. A global half and the desired formal
half differ by local two-torsion. Here that is just $O,(0,0)$,
both global. Thus after $n-1$ halvings we have a global point with
$z\equiv2\bmod4$. For this point $v(x)=-2$, so
$$
 z^2(x-kr)=\frac{1-kr/x}{1-k^2M/x^2}\equiv1-4kr\bmod8.
$$
By Hensel’s lemma every element of $1+8\mathcal O_{K_v}$ is a
square, also in this ramified extension. This gives the forbidden
class in (3). Hence $t=t_0$.

## 5. Returning to the grid

The value $t=0$ gives $D=0$, already excluded. At $t=8/15$,
$C+\mathrm iD=(161+240\mathrm i)/289=\bar U^2$, so $V=U^{-3}$.
Put $H=161/289$, giving $X=\Re(UV)=H$ and $Y=\Re(U/V)=2H^2-1$.
With $\rho=s_a s_b b/a$, the
[two offset identities](../hadamard/common-parts.md#2-denominators-and-a-norm-identity)
give
$$
 a^2(1+2H\rho+\rho^2)=1-H^2,\qquad
 2a^2((1+s_c s_dY)+(1-s_c s_dY)\rho^2)=1-Y^2 .
$$
For $s_c=s_d$, elimination using $\rho\ne0$ gives
$1/\rho=(1-2H^2)/(2H^3)$, of order two at 17, contrary to (1).
For $s_c=-s_d$ we get $\rho=(1-2H^2)/(2H^3)$ and
$$
 a^2=\frac{4012709599863014400}{19930082479842228481}.
$$
The order at 53 is $-1$, impossible for a rational square.
This completes the proof.

[thirteen]: https://github.com/keeperxy/magic-squares-of-squares/blob/6f63c1277e3b3cdf9917f9c01e614dafd30f2851/research/hadamard/thirteen-dyadic.md
[twentynine]: https://github.com/keeperxy/magic-squares-of-squares/blob/ad71f71909f6268cb274cec9b45c3787aefcbe88/research/hadamard/twenty-nine.md
