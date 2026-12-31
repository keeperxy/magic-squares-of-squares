# A free power with arbitrary additional prime factors

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Natural logarithms are used throughout.

In a primitive magic square of nine distinct positive integer
squares take either large [coefficient corner root](../progression-extension/)
$x=c,d$. Let
$$
          x=M p^k R,\qquad (M,pR)=(p,R)=1,\qquad
                              G=p^g,\quad 0<g<k .
$$
The prime $p$ is shared with one other corner root to exponent
$g$. Suppose $R$ is a power of a **free** prime, i.e. a prime
dividing no other corner root. We allow arbitrary sharing and
multiplicities at every prime of $M$.

**Theorem.** There are explicit bounds
$$
         \boxed{G\le(2M)^{131072},\qquad
                     \log x < (2M)^{2\cdot10^9}.}               \tag{1}
$$
They also hold for a product $R$ of free powers if the three
lines can be oriented to agree simultaneously at every prime
of $R$. Thus for fixed $M$ both variable primes and **all**
their exponents are bounded, with no bound on the center assumed.
The large constants serve to establish effectivity.

We extend the single-prime approximations by keeping the cost of
the additional finite denominators. Two short Taylor polynomials
also cover the small ratios which were previously removed by
the two-prime factorization.

## 1. Signs and the free factor

For the lines from $x$ write $w_i=(Z_i+\sqrt2\,y_i)/x$ with
$Z_i=\pm z_i$ and $2y_i^2=x^2+z_i^2$. Use indices 1,2 for
the sides and 3 for the diagonal. All $w_i$ are positive of norm
$-1$, and inverting one changes the endpoint sign. Orient the
three elements to have equal orders at the primes of $R$.
By the [aligned trace estimate](full-short.md#2-the-unshared-part-of-the-denominator)
applied to $R$,
$$
                            R<8M^2p^{2k}.                         \tag{2}
$$

At $p$ two lines are locally primitive. Their orders at one
place are $\pm k$, the third has order of magnitude $k-g$.
At a prime with multiplicity $d$ in $M$ each absolute order
is at most $d$. All finite orders elsewhere outside $pR$ and
$M$ are zero. These facts use the norm of the numerator after
dividing by the line gcd.

If the two primitive orders at $p$ agree, apply the
[quotient argument](full-short.md#3-the-other-two-lines) to
that pair. Their quotient has denominator dividing $M^2$.
The product or its inverse has a pole of order $2k$, while
the right side of the corner equation there has pole order
$2(k-g)$. The corresponding rational coordinate of the quotient
has order $2g$, so $G^2<3M^2$. This step needs no sign
assumption on the third line. If all three signs agree we
also have $x<14M^4$ by the aligned estimate for $N=p^kR$.
Otherwise continue to §4.

For the rest of §§2–3 the primitive orders are opposite. Write
$b$ for the shared line, $i$ for the primitive line whose order
has the sign of that on $b$, and $j$ for the remaining line.
Set $n=k/g>1$. At any denominator prime in $M$, say one of
multiplicity $d$, we say that an element costs $a$ if its
orders are at least $-ad$ at both places. We use the same
upper bound for all such primes.

## 2. A shared side

Take $b$ on a side. With the notation of the
[trace-zero identity](../single-side/README.md#1-a-trace-zero-square-root-supported-at-one-prime)
put
$$
 \epsilon=\begin{cases}1&i\text{ a side},\\-1&i\text{ the diagonal},\end{cases}
 \qquad t=w_i/w_b,\quad T=w_i/w_j,\quad s=\epsilon/t^2,\quad
 U=w_b^2+\epsilon(w_i^2-w_j^2)-3 .
$$
We may invert all three elements to have $t>1$, and work at
the place with $v(t)=-g$. There $v(T)=-2k$, $v(s)=2g$.
The identities use just the ratios and the corner equation,
so no square roots of $T$ or of $w_iw_j$ over the base field
are needed. In particular $\bar U=-U$ and
$$
             U^2=T^2(1+s)+6-s-s^{-1}+T^{-2}(1+s^{-1}).         \tag{3}
$$
The ratios are units over $R$ and (3) makes $U$ integral there.
The costs of $t,T,U$ are at most two, that of $s$ at most four,
also for reciprocals of the ratios. At both real embeddings
$|U|<33$. The [real ratio bounds](../single-side/README.md#1-a-trace-zero-square-root-supported-at-one-prime)
give $t+t^{-1},T+T^{-1}<8$ here too, since they use only
$z_1^2+z_2^2=x^2+z_3^2<2x^2$ and the midpoint equations.

Choose $\delta=\pm1$ so that $\delta U/T$ reduces to one.
At this place
$$
              \delta U=T\sqrt{1+s}
                         +T^{-1}(-1/(2s)+O(1)),                 \tag{4}
$$
where $O(1)$ is integral and the square root reduces to one.
Indeed $4k-2g>2g$, so $\delta U/T=1+O(s)$ in (3).
Subtract the first term in (4) by dividing the difference
of squares by the sum. This works throughout $n>1$.

### Ratios up to $9/4$

Take
$$
 F_1=8\big(\delta U-T(1+s/2)+T^{-1}(1+1/(2s))\big).
$$
It has trace zero, costs six and satisfies
$$
                 v(F_1+Ts^2)\ge\min(6g-2k,2k).
$$
In particular $v(F_1)=4g-2k$ since $k>g$. For $1<n<7/4$
the two conjugate orders are greater than $g/2$. At both real
places $|F_1|<2^{14}$, so $G^{1/2}<2^{14}M^6$ by the norm.

For $7/4\le n\le9/4$ use $F_1+Ts^2$. It is nonzero because
$Ts^2$ is totally positive. It costs ten, has order at least
$3g/2$ at the chosen place and at least $-g/2$ at the other
by the trace-zero property of $F_1$. Both real values have
magnitude below $2^{16}$. Hence $G\le2^{32}M^{20}$.

### All larger ratios

Use the [reciprocal determinant](../single-side/pade.md).
For its row $(d,a)$ the auxiliary number there has cost
at most $4d+6$, since $s$ has cost four and its Laurent
exponents have absolute value at most $d+1$. It is integral
elsewhere away from $p$. Thus for a nonzero row its estimate
(4) becomes
$$
                    G^{2h/g}\le M^{4d+6} H.                     \tag{5}
$$
All statements about leading orders, nonvanishing and real
sizes are unchanged. They use only (4), the actual orders at
$p$, $p\ge7$, $|s|<1$ in the positive real embedding and the
real bounds above.

For $9/4\le n\le6$ the following rows have $h/g\ge1/4$
with unequal arguments of the minimum, so each is nonzero
by the verified coefficient test in §2 of that note.

| Range | Row |
|---|---|
| $[9/4,15/4]$ except $3$ | $(1,1)$ |
| $[15/4,23/4]$ except $9/2$ | $(2,1)$ |
| $9/2$ | $(2,0)$ |
| $[23/4,6]$ | $(3,0)$ |

At $n=3$ take $J=1+s/2-s^2/8$ and
$F_2=16(\delta U-TJ(s)+T^{-1}J(1/s))$.
Then $v(F_2-Ts^3)\ge2g$ by (4). The element $F_2$ is integral
at both places over $p$ by its trace zero and $v(Ts^3)=0$.
The difference is nonzero by its trace, has cost fourteen,
and both absolute values are below $2^{22}$. Its norm yields
$G^2\le2^{44} M^{28}$.

For $6<n\le41/4$ take the rows of the same note, §2, with
$h/g\ge3/2$. All the single-row applications have $d\le6$
and $H<10^{36}$. For $d\ge7$ take the three-row determinants
of §§3–4 there. Their intervals cover $n\ge41/4$ and the
nonzero row satisfies $2h/g\ge d-5/2$ for $7\le d\le14$
or $2h/g\ge d-7/2$ thereafter. In both cases
$H<10^{12d}$. Thus (5) and the special cases all give
$$
                             G<(2M)^{300}.
$$

## 3. A shared diagonal

Use the [diagonal series](../diagonal-series/), taking the
place with $v(w_i)=-k$. The two local variables
$X=w_b/w_i,\ W=w_j/w_b$ have orders $g,2k-g$, and
$V=XW=w_j/w_i$ has order $2k$. They and their inverses each
cost at most two. Every coefficient identity and local
expansion in §§1–3 of the cited proof still applies. In
particular $p\equiv1\bmod8$ since the two other endpoints
give a square root of $-1$ there.

Here are the costs in the notation of that proof.
$$
 \begin{array}{c|rrrrrrrr}
    &A,B& U & L & e_i,e_j &Y_i,Y_j & Y_i',Y_j' & Z & LZ\\ \hline
 \text{cost}&4&2&4&1&6&8&12&16
 \end{array}
$$
These follow by multiplication, using $Z=Y_iY_j$. The columns
$1,L,Y_i,Y_i',Y_j,Y_j',Z,LZ$ remain integral over $R$ because
the cancellations there in §2 of that proof are local to each
aligned free prime. They are integral at all other places outside
$pM$ by their definitions.

For $1<n\le15$ use the
[seven rows of finite forms](../diagonal-series/README.md#4-the-finite-certificates)
at $\rho=2n-1$. At least one form is nonzero in each row by
the same reduction modulo 5, since all primes of $x$ split in
$\mathbf Q(\sqrt2)$ and in particular $5\nmid x$. All real
bounds remain unchanged. In the
[coefficient list](../diagonal-series/forms.json) the maximum
of $|a|+|b|$ for the representatives $X^a W^b f_t$ is 30,
and reflection adds at most 16. Thus every form costs at most
$2(30+16)+16=108$. With $N\ge4$ the order in that certificate,
$$
                       G^N< M^{108}\,201869^N .
$$

For $n>15$ take the forms $F$ of
[the diagonal height proof](../diagonal-series/height.md).
We give the denominator details for transferring those estimates.

* Write $z=X^2$. It costs four in either direction. In $H_-$
  after cancellation of $C=1+z$, the coefficients multiplying
  $V^{-3}Y,V^{-2}Y',Y',V^{-1}Y$ are respectively
  $2C^2/z,-4C/z,2C(5z+1)/z^2,-4(5z+1)/z$.
  Hence $H_-$ and its conjugate cost at most 22.
* In the term containing $P_* z^{-m}H_-$ we have
  $d+m\le n$, in the notation of that proof. Each other
  term after the shift has $z$-exponent of absolute value
  at most $3n+3$ and $V$-exponent at most three in absolute
  value. All coefficients after multiplying by $D_0$ are
  integral. Thus $F$ costs at most $32n$.
* The proofs of nonvanishing in §§3–4 there are at two, where
  $X,V$ are still units and all the columns are integral.
  The local orders at $p$ and the bounds at both embeddings
  in §5 are unchanged. Clearing the additional denominators
  in the norm inequality (6) therefore gives
  $$
  \begin{array}{ll}
     G^{1/4}<M^{32n}2^{32n} & (15<n<1024),\\
     G^{n/11}<M^{32n}2^{43n} & (n\ge1024).
  \end{array}
  $$
  These inequalities use the sum of the local denominator
  costs, so the exponents on $M$ need not be integral.

Together the three ranges prove the first bound in (1).

## 4. The whole grid from a short quotient

It remains to control $k$ without any restriction on $k/g$.
We have already disposed of the case of three agreeing signs.
If the two primitive orders agree, choose those two lines.
Otherwise choose the shared line and the primitive one with
the same sign of its order. Relabel the chosen pair as $b,i$
with $b$ on a side and let $j$ be the remaining line. Define
$t,T,\epsilon,U$ afresh as in §2. This relabeling is allowed
even if the shared line is the diagonal, since (3) is an identity
for **any** side $b$.

In lowest terms write
$$
              t=(u+v\sqrt2)/D,\qquad
              T^2/t=A+B\sqrt2,\qquad U=C\sqrt2 .
$$
Here $D\mid M^2G$, $D$ is odd and $D<u<4D$. In fact $t\ne1$
by distinctness and $t+t^{-1}<8$ by the real ratio estimates.
The rational coordinates $A,B,C$ are integral outside $pM$.
The absolute orders of $T^2/t=w_iw_b/w_j^2$ at $p$ are
$4k-2g$ for two primitive lines with equal orders, and
$4k-g$ otherwise. Hence each of $A,B$ has denominator divisible
by $p^{2k}$. From (2), with $\mathsf h$ the absolute logarithmic
height and $Z$ either such coordinate, we have
$$
             \log x<\log(8M^3)+\tfrac32\mathsf h(Z).             \tag{6}
$$

The [rational cubic projection](../single-side/height.md#a-rational-cubic-for-each-sign)
now gives the following equations directly from (3).
$$
 \begin{array}{ll}
 \epsilon=1: &(DBC)^2=(A^2-1)(Du A+2D^2-u^2),\\
 \epsilon=-1: &(DAC/2)^2=(2B^2+1)(Dv B+(D^2+u^2)/2).
 \end{array}
$$
The cubics have integral coefficients since $u,D$ are odd, and
three distinct roots. In the first equation a coincidence would
require $u=D$ or $u=2D$, excluded by distinctness and parity.
In the second $v\ne0$ and the quadratic has no real roots.
The square root on the left is integral outside $pM$ since
its square is.

Apply [Bérczes, Evertse and Győry, Theorem 2.2, (2.6)](https://arxiv.org/pdf/1301.7168#page=4)
over $\mathbf Q$ with $S$ the archimedean place and the primes
of $pM$. Thus $s=|S|=2+\omega(M)$, $Q_S\le pM$. The joint
height of 1 and the coefficients is at most $\log(17D^2)$.
For $Z=A$ or $B$ respectively the theorem gives, rounding up,
$$
   \log\mathsf h(Z)
     \le 4096\cdot3^4s\log(12s)
            +540\log(pM)+4050\log(17D^2)
     < 1.2\cdot10^9\log(2M).
$$
Indeed $s\log(12s)\le30\log(2M)$, using $(s-1)!\le M$
and $\log((s-1)!)\ge(s/8)\log s$ for $s\ge4$, or directly
for $s=2,3$. Also $p\le G\le(2M)^{131072}$ and $D\le M^2G$.
Substitution into (6) proves (1). Every grid root is below
$\sqrt2\,x$ by the corner relation and the midpoint equations.
