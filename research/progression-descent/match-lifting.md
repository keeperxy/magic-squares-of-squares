# At most one coefficient corner can have a match

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** There is no restriction on the support of the center.

Call two incident edges a match if their progressions at the common
corner belong to the same Pell orbit, allowing conjugation. See the
[definition and the triangle restriction](common-edge.md).

**Theorem.** In a primitive proper grid at least three of the four
coefficient corners have their three incident progressions in three
different Pell orbits. This includes both larger corners. Equivalently,
among the four physical side midpoints there is at most one with a
match.

The larger corners are covered by the [one-step theorem](one-step.md).
For the two smaller corners we rule out both
[remaining patterns](simultaneous.md). The argument has three steps.

1. Polynomial approximations for very unequal indices give
   [one bound for two side matches](separated.md) and
   [two bounds for a mixed match](mixed-match.md).
2. In the remaining range we approximate **one integer** by sums
   of powers of $\lambda=1+\sqrt2$. Adding conjugates changes this
   approximation by a bounded amount. The error after this operation
   is a rational number with a bounded denominator. This gives an
   exact Laurent polynomial for the integer at the solution.
   Substituting it into a quartic forces an identity along a whole
   line of indices if the indices are large.
3. The [finite certificate](match-certificate.md) rules out the
   lines, then all the indices left over. It uses no global
   finiteness theorem or external search bound.

## 1. Two monic quartics

Use the positive roots $x,a,b,c,y,e$ of [the reduction](simultaneous.md).
Put $q=\lambda^2$ and $q^i=U_i+\sqrt2 V_i$. Write
$$
          U=U_m,\quad V=V_m,\quad R=U_n,\quad W=V_n.
$$
For real indices use $U_i=(q^i+q^{-i})/2$ and
$V_i=(q^i-q^{-i})/(2\sqrt2)$. These are Laurent polynomials
in $\lambda^i$. Both patterns require $m,n\ge2$.

### Two side matches (pattern 1)

Order the indices so that $m\ge n$. Let
$$
 X=\delta x/y,\quad A=\epsilon a/y,\quad B=b/y,\quad C=c/y.
$$
Then
$$
 X^2+A^2=2,\qquad B=UA+2V,\qquad C=RX+2W,
 \qquad X^2+C^2=A^2+B^2.
$$
For $m=n$ the last equality gives
$(X-A)((1+U^2)(X+A)+4UV)=0$. This is impossible since
$x\ne a$, $|X+A|\le2$ and $2UV>1+U^2$ for $m\ge2$.
Hence by [the first estimate](separated.md),
$$
                              n<m<53n.
$$
Put $D=U^2+R^2+2$ and $Z=DX$. Substituting for $A^2$ gives
$DX^2+4RWX+2R^2-4U^2-2=4UV A$. Thus
$$
 Q_1(Z)=(Z^2+4RWZ+(2R^2-4U^2-2)D)^2
                  -16U^2V^2(2D^2-Z^2)=0.                  \tag{1}
$$

### A mixed match (pattern 2)

Put $h=\delta x/c$, $w=\sqrt2 e/c$, $B=b/c$,
$v=\sqrt2 V$ and $G=R^2-1$. Then
$$
 w^2=1+h^2,\qquad B=vw-U,\qquad
 B^2=1+2h^2-(1-Rh)^2/G .
$$
Indeed $1-Rh=2W y/c$ and $a^2=2y^2-x^2$.
[The two mixed estimates](mixed-match.md) give
$$
                     m<18n+25,\qquad 2n<15m+12 .
$$
Set $D=(U^2-2)G+1$ and $Z=Dh$. Expanding gives
$Dh^2-2Rh+2v^2G+1=2UvG w$. Consequently
$$
 Q_2(Z)=(Z^2-2RZ+(2v^2G+1)D)^2
                    -4U^2v^2G^2(D^2+Z^2)=0.               \tag{2}
$$

In both patterns $Z$ is rational and the quartic is monic with
integer coefficients since $v^2=U^2-1$. Hence **$Z$ is an integer**.
Only this direction is needed. A root of the quartic alone need
not give a grid.

## 2. Turning an approximation into an identity

The finite part will include the following ranges.

| Pattern | Included |
|---|---|
| 1 | $n\le524288$ |
| 2 | $n\le524288$ or $m\le786432$ |

Suppose we are outside the corresponding range. In particular
$m,n\ge2000$. In pattern 2 we have $m\le20n$ and $n\le8m$.
Write $M=\lambda^m$, $N=\lambda^n$, $K=\mathbb Q(\sqrt2)$,
$\sigma(\sqrt2)=-\sqrt2$. For a Laurent polynomial over $K$ take
the sum over its coefficients of the larger of the two absolute
values at the real embeddings. Denote this submultiplicative norm
by $\|\cdot\|$.

By the [expansion lemma](match-expansions.md), for $s=4,8$
respectively there is a Laurent polynomial $L$ in $M,N$ with
$$
 \|L\|\le 2^{880},\qquad 2^{256}L\in\mathbb Z[\sqrt2][M^{\pm1},N^{\pm1}],
 \qquad |sZ-L(M,N)|\le 2^{880}.
$$
Every exponent pair $(i,l)$ has
$im+ln\ge0$. In pattern 1 and in pattern 2 for $m\ge2n$ we
have $|i|\le3$. In pattern 2 for $m<2n$ we have $|l|\le6$.

For these fixed parities of $m,n$, replace each term
$\alpha M^i N^l$ of $L$ by
$\sigma(\alpha)(-1)^{im+ln} M^{-i}N^{-l}$ to define $L^*$.
Its value is the conjugate because $\sigma(\lambda)=-1/\lambda$.
Its absolute value is at most $2^{880}$ by the exponent condition.
Thus
$$
        a=2^{256}(sZ-L(M,N)-L^*(M,N))\in\mathbb Z,
        \qquad |a|\le2^{1137}.
$$
Indeed the two Laurent values, scaled by $2^{256}$ and added, are
the trace of an algebraic integer. We do not need to predict $a$.
Set
$$
       \mathcal Z=\frac{L+L^*+2^{-256}a}{s}.
$$
This takes the value $Z$ at our indices and is rational at every
integer pair with the same parities. It retains the absolute
exponent bounds. Also $2^{260}\mathcal Z$ has coefficients in
$\mathbb Z[\sqrt2]$ and $\|\mathcal Z\|\le2^{940}$.

### Separation of exponents

Substitute $\mathcal Z$ into the corresponding quartic and set
$F=2^{1100}Q_i(\mathcal Z)$, where $i=1,2$ specifies the pattern.
This is a Laurent polynomial in $M,N$ with coefficients in
$\mathbb Z[\sqrt2]$ and $\|F\|<2^{5000}$. Indeed after replacing
$v^2$ by $U^2-1$, the quartics have degree at most four in $Z$,
degree at most sixteen in the remaining letters $U,V,R,W$, and
sum of absolute coefficients below $2^{24}$ by (1) and (2).
Each of those four letters has norm at most one and denominator
dividing four. Thus $4\cdot260+16\cdot2\le1100$ and
$1100+24+4\cdot940<5000$ suffice. Inspecting the exponents in
(1) and (2) also gives the following bounds for $F$.

| Condition | Bound on exponents of $M^iN^l$ |
|---|---|
| Pattern 1 or pattern 2 with $m\ge2n$ | $|i|\le16$ |
| Pattern 2 with $m<2n$ | $|l|\le24$ |

For example in the first row the exponents of $M$ in $D$ are
bounded by four in absolute value, those in the first squared
bracket by eight before squaring. In the second row those of $N$
in the first bracket are bounded by twelve.

Order the terms by the integer $E=im+ln$ and cut at every gap
of at least $8192$. **Each resulting group sums to zero** at
$(M,N)$. Indeed at any cut let $e$ be the smallest exponent of
the upper part. A nonzero sum of that part is an algebraic integer
of absolute norm at least one. Its conjugate has absolute value at
most $2^{5000}\lambda^{-e}$. Hence the sum has absolute value at
least $2^{-5000}\lambda^e$, greater than the upper bound
$2^{5000}\lambda^{e-8192}$ for the lower part since $\lambda^4>32$.
This contradicts $F(M,N)=0$. Taking differences of the vanishing
partial sums proves the claim.

The differences $(u,v')$ between consecutive exponent pairs
within groups satisfy $|um+v'n|<8192$. In the first row
$|u|\le32$, so for any two such differences their determinant
times $n$ has absolute value less than $64\cdot8192=524288$.
In the second row $|v'|\le48$, and the analogous bound for the
determinant times $m$ is $96\cdot8192=786432$. Thus all the
differences are collinear. Any nonzero one has opposite nonzero
signs in its two coordinates, since both indices exceed $8192$.

Choose relatively prime positive integers $j,k$ perpendicular to
these differences, so that $uj+v'k=0$. If there are no nonzero
differences take $j=k=1$. The first row gives $k\le32$ and
the second gives $j\le48$. Each vanishing group scales by just
one power of $\lambda^t$ along
$$
                 (m',n')=(m+jt,n+kt).
$$
Hence $Q_i(\mathcal Z)=0$ holds along this line for **every real
$t$**, with the coefficients of $\mathcal Z$ fixed. The same
conclusion holds if $F$ is the zero polynomial.

## 3. Only a short list of lines is possible

Let $\beta=m-(j/k)n$. We claim $|\beta|<2$. Specialize the
identity at $n'=0$, so $m'=\beta$. Superscripts are suppressed
in this argument.

In (1), $R=1$, $W=0$ and $D>0$. If $|\beta|\ge2$, then
$UV\ne0$ and the real numbers $X=\mathcal Z/D$ and
$A=(DX^2+2R^2-4U^2-2)/(4UV)$ satisfy $X^2+A^2=2$,
$2X^2=A^2+(UA+2V)^2$. Thus $|A|\le2/\sqrt3$ and
$|UA+2V|\le2$. But $U\ge17$ and $2|V|/U\ge24/17$
would give $|UA+2V|\ge24-34/\sqrt3>2$.

In (2), $G=0$, $D=1$ and the quartic becomes $(Z-1)^4$.
Consequently $h=\mathcal Z/D\to1$ as $n'\to0$. If
$|\beta|\ge2$, then near that point with $n'\ne0$ both $Uv$
and $G$ are nonzero. Put
$$
          w=(Dh^2-2Rh+2v^2G+1)/(2UvG).
$$
The identity gives $w^2=1+h^2$ and
$(vw-U)^2=1+2h^2-(1-Rh)^2/G\le1+2h^2$ since $G>0$.
In the limit $|w|\to\sqrt2$, so $2|V|-U\le\sqrt3$ at
$m'=\beta$, contradicting $2|V|-U\ge7$. This proves the claim
even though the displayed formula for $w$ has a denominator
vanishing at the specialization.

Writing $d=km-jn$, we have $|d|<2k$. The size restrictions
from §2 give the following enclosing list.

| Pattern | Directions $j,k$ |
|---|---|
| 1 | $k\le32$, $k\le j\le54k$, with $d>0$ if $j=k$ |
| 2, $m\ge2n$ | $k\le32$, $2k\le j\le21k$ |
| 2, $m<2n$ | $j\le48$, $j\le2k$, $k\le9j$ |

Indeed $|m-(j/k)n|<2$ rules out crossing the integer slope
boundary in either of the first two rows, since $n>2k$ there.
In the third row $j>2k$ would imply $k<24$, again impossible.
The other bounds follow from $m<53n$ or $m\le20n$ and $n\le8m$,
using $n>144$.

At all integer points of this line differing from the original by
a multiple of $(2j,2k)$, $\mathcal Z$ is rational by §2 and
integral by monicity. Thus one such point with no quartic root
modulo an odd prime suffices to exclude a whole parity class.
We record a refinement for lines with an identically present
root before applying this test.

## 4. Removing a known root

* In (1) on $m=n+1$ we have a root $Z_0=D$. Take $X=1,A=-1$,
  so that $-U+2V=R+2W$.
* In (2) on $m=2n+\eta$ with $\eta=\pm1$ set
  $T=R+2\eta W$. We have a root $Z_0=D/T$. To see this,
  $$U+1=4(R+\eta W)^2,\quad V=2\eta T(R+\eta W),
    \quad T^2+1=2(R+\eta W)^2.$$
  Take $h=1/T$, $w=\eta\sqrt2(R+\eta W)/T$, giving $B=1$.
  Indeed $(1-Rh)^2/G=2h^2$. Using $U=2T^2+1$ and $1-G=T(R-2\eta W)$ also yields
  the expression
  $$
           Z_0=R-2\eta W+4T(T^2+1)G,
  $$
  which needs no division.

These identities hold by the addition laws, initially away from
zero denominators. In either case equality with the known root at
our original grid would force $x=y$ by the formulas for $X$ or for
$h$ and $1-Rh$. Hence at that point the monic **quotient cubic**
must vanish. For a line identity the same cubic must vanish along
the entire line. Indeed the ring of real Laurent polynomials in
$\lambda^t$ is a domain and the linear factor is nonzero at the
original point. The polynomial formula for $Z_0$ also works at
primes dividing $T$.

The [certificate](match-certificate.md) excludes every parity
class of lines in §3, using these cubics when applicable. It also
excludes every pair in the finite part of §2 subject to §1. This
proves the theorem.
