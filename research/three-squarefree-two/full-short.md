# Effective bounds when the orders can be aligned

**2026-12-31. Proposed proofs, AI-generated and unrefereed.**
The effective estimates in §§1–4 are elementary. The counting
results in §§5–7 use a genus-three curve.

Let $x=c$ or $d$ be a large coefficient corner in a primitive
proper grid of nine squares. Use the two side indices $1,2$
and the diagonal index $3$, with
$$
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x,\qquad
 2y_i^2=x^2+z_i^2,\qquad w_i=(Z_i+\sqrt2\,y_i)/x,\quad Z_i=\pm z_i .
$$
Write $x=MN$ with $(M,N)=1$. At each prime of $N$ choose one
of the two places over it in $K=\mathbf Q(\sqrt2)$. Assume the
endpoint signs and places can be chosen so that **all three
orders are nonnegative at every chosen place**. Put
$$
             P_i=(N,z_i),\qquad E=N/(P_1P_2P_3).
$$

**Theorem.** Without any restriction on the number or exponents
of the primes in $N$,
$$
       E<8M^2,\qquad P_h^2<3M^2 P_iP_j
                    \quad(\{h,i,j\}=\{1,2,3\}).                \tag{1}
$$
If $h$ is a side and $P_h$ is a nontrivial prime power, then
$$
                   P_h^4<\tfrac52 M^2 P_i P_j .                 \tag{2}
$$
In particular $x<14M^4$ if at most one $P_i$ exceeds 1, and
$x<72M^7$ if at most two exceed 1.

## 1. Application to one strictly partial and one full prime

Take $x=Mp^kq^\ell$ with distinct primes $p,q$ coprime to $M$.
Let $p$ be shared to exponent $g$ with $0<g<k$ and $q$ shared
in full on line $h$. Write $P=p^g$, $Q=q^\ell$ and $e=k-g$.
Orient the two other lines $i,j$ to agree over $q$, and set
$$
       W=w_h,\quad V=w_i/w_j,\qquad
       a=|\operatorname{ord}_p(W)|,\quad n=|\operatorname{ord}_p(V)|,
$$
using either place over $p$. These are the orders of the
[fully shared discriminant](full-discriminant.md#1-the-two-discriminants),
with the variable strictly partial prime now called $p$.

* If $n=0$, the two primitive lines at $q$ have equal orders at
  $p$. Thus $p$ is shared on $h$, $a=e$ and $P_h=PQ$.
  We obtain $PQ<\sqrt3 M$ and $x<14M^4$.
* If $a=k$ and $n=k-e=g$, the orders of $w_i,w_j$ over $p$
  have the same sign, of magnitudes $k,e$. Thus $p$ is shared
  on a different line. We obtain $P,Q<3M^2$ and $x<72M^7$,
  with the stronger bounds in §4.

In either case $w_h$ has order zero over $q$, so inverting
it if necessary aligns all three orders at $p$ and preserves
alignment at $q$. Hence (1) applies with $N=p^kq^\ell$ and
$E=p^{k-g}$. These bounds give effective finiteness for fixed
$M$ even with both primes and all exponents variable.

## 2. The unshared part of the denominator

The [corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
give odd roots, pairwise coprime $P_i$, and split primes dividing
$x$. At a chosen place over $s^d\parallel N$, the order of
$w_i$ is $d-v_s(P_i)$, by the alignment assumption. The other
order is its negative since $w_i$ has norm $-1$.
Use the signed sum
$$
             L=w_1^2+w_2^2-w_3^2
              =3+2\sqrt2\,Y/x^2,\qquad
             Y=Z_1y_1+Z_2y_2-Z_3y_3 .
$$
At each chosen place $L$ has order at least $2v_s(E)$.
Its conjugate $6-L$ is integral there, so the same prime
contributes at least $2v_s(E)$ to the rational norm. Outside
$N$ the denominator of $L$ divides $M^2$. Therefore
$$
                  E^2\mid M^4 N_{K/\mathbf Q}(L)\in\mathbf Z.
$$
The norm is nonzero by the trace. Since
$\sum z_i^2=x^2+2z_3^2<3x^2$ and $\sum y_i^2<3x^2$,
Cauchy–Schwarz gives $|Y|<3x^2$. Thus
$|N_{K/\mathbf Q}(L)|=|9-8Y^2/x^4|<63$, proving $E<8M^2$.

## 3. The other two lines

Fix $h$ and use the two remaining indices $i,j$, with $j=3$
when $h$ is a side. Put $\epsilon=1$ for $h=3$ and $-1$
otherwise. For $R=w_iw_j$ and $V=w_i/w_j$ the corner relation
gives
$$
             (R+\epsilon/R)(V+\epsilon/V)
                       =6+\epsilon(w_h^2+w_h^{-2}).             \tag{3}
$$
Write $V=(A+B\sqrt2)/H$ with least positive denominator $H$.
At the primes in $N$ the orders of $V$ are the differences of
the two aligned orders, of absolute value $v_s(P_iP_j)$.
At every prime of $M$ the absolute orders are at most twice
its multiplicity. Hence
$$
 H\mid M^2P_iP_j,\qquad A^2-2B^2=H^2,\qquad
                 (A,B)=1,\quad (H,P_h)=1 .
$$
Here $H$ is odd, $A>H$ and $B\ne0$ since the endpoints
have distinct absolute values and $V$ is positive of norm one.

Take $s^c\parallel P_h$ and write $d=v_s(N)$. At the chosen
place $R$ has order $2d$ and the right side of (3) has order
at least $-2(d-c)$. Consequently $V+\epsilon/V$ has order
at least $2c$. As this is $2A/H$ or $2\sqrt2 B/H$,
$$
                  P_h^2\mid A\quad(h=3),\qquad
                  P_h^2\mid B\quad(h\ne3).                     \tag{4}
$$

For two sides
$$
         A/H=(2y_i y_j-Z_i Z_j)/x^2
             \le 1+(z_i^2+z_j^2)/x^2<3 .
$$
For a side and the diagonal the bounds $y_i<\sqrt{3/2}\,x$,
$z_i<\sqrt2 x$, $y_3,z_3<x$ give
$A/H<\sqrt6+\sqrt2<4$, so $|B|<3H$.
Together with (4) this proves the rest of (1).

For a side with $P_h$ a prime power, use the
[coordinate factorization](../full-mixed/README.md#1-two-kinds-of-coordinate-divisibility)
$$
                   \frac{A-H}{2}\frac{A+H}{2}=\frac{B^2}{2}.
$$
The factors on the left are positive coprime integers since
$A,H$ are odd and $(A,H)=1$. Thus $P_h^4$ divides one factor,
and both are below $5H/2$. This proves (2).

## 4. Combining the bounds

With at most one nontrivial $P_i$, their product is below
$\sqrt3 M$, so $x=MEP_1P_2P_3<8\sqrt3 M^4<14M^4$.
For two nontrivial shares $P,Q$, we have $P^2<3M^2Q$
and $Q^2<3M^2P$. The larger share is therefore below $3M^2$,
giving $x<72M^7$.

If both shares are prime powers, the following refinements
apply in particular to the second case in §1.

* For two sides multiply the two fourth-power bounds to get
  $(PQ)^3<(5/2)^2 M^4$, hence $x<15M^{13/3}$.
* For one side $P$ and one diagonal $Q$, cube
  $P^4<(5/2)M^2Q$ and take the fifth power of $Q^2<3M^2P$.
  Multiplication gives $(PQ)^7<(5/2)^3 3^5 M^{16}$, hence
  $x<26M^{37/7}$. Exchange $P,Q$ if needed.

### Counts in the two-prime application

With the subpolynomial factor $\mathcal B$ of the
[fixed-denominator theorem](ratios.md), §1 gives at most
$\mathcal B(M)$ grids for $n=0$, since the quotient of the two
remaining lines has denominator dividing $M^2$. For $n=g$ the
corresponding counts are
$$
 \begin{cases}
 M^{2/3}\mathcal B(M)&\text{for two sides},\\
 M^{6/7}\mathcal B(M)&\text{for a side and the diagonal}.
 \end{cases}
$$
Indeed in the first case the smaller share is
$\le(5/2)^{1/3}M^{2/3}$. In the second the side share $P$
satisfies $P^7<(75/4)M^6$ by squaring its fourth-power bound
and using the bound on $Q^2$. Fix the indicated share in each
case, calling it $P$. The quotient of its line by the line
without a share in $N$ has denominator dividing $M^2P$.
Now sum the fixed-denominator bound over the possible $P$.

## 5. All three lines, with arbitrary shares

Even with **no restriction on which lines are shared**, the
alignment hypothesis at the primes of $N$ gives at most
$$
           M^2\exp\!\left(O\!\left(\frac{\log(2M)}
                                    {\log\log(3M)}\right)\right)   \tag{5}
$$
grids for fixed $M$. This part uses a rational point bound and
does not give an effective height estimate.

Indeed §2 gives
$$
 L=3+2\sqrt2\,J,\qquad J=Y/x^2=T/M^2,\quad
             T\in\mathbf Z,\quad |T|<3M^2 .
$$
For the integrality use $M^2L\in\mathbf Z[\sqrt2]$ and odd $x$.
Fix one such $L$, and put $u=w_1^2,\ v=w_2^2,\ W=w_3$,
$m=L\bar L$. Then
$$
 u+v=L+W^2,\qquad u^{-1}+v^{-1}=\bar L+W^{-2},\qquad
 uv=\frac{W^2(L+W^2)}{1+\bar L W^2}.
$$
All denominators are nonzero by positivity. In particular
$D=(u-v)(1+\bar L W^2)$ satisfies
$$
 D^2=F(W)=
 (L+W^2)(1+\bar L W^2)
 \big((L+W^2)(1+\bar L W^2)-4W^2\big).                         \tag{6}
$$
A value of $W$ recovers $u,v$ up to interchange. Positivity
recovers the $w_i$, and then $z_i/x=|w_i-w_i^{-1}|/2$.
These three ratios give the entire grid up to boundedly many
symmetries, since its scale is fixed by primitivity.

In the variable $W^2$ the last factor has discriminant
$(m-1)(m-9)$. Its roots avoid zero and both linear factors,
and the linear factors have a common root only if $m=1$.
The exceptional values cannot occur.

* If $m=1$, then $L=3\pm2\sqrt2$ and $uv=LW^2$. The sum
  forces $\{u,v\}=\{L,W^2\}$, contradicting distinctness.
* If $m=9$, then $L=3$ and
  $(u-v)^2/(uv)=3(W+W^{-1})^2$. This is impossible since
  $uv$ is a square in $K$ and $3$ is not.

Thus (6) gives a genus-three curve over $K$ with eight simple
branch points. Faltings' theorem alone gives finiteness. For
(5), use the [rank argument](count.md#2-a-rank-bound-from-the-branch-points)
and the [uniform point bound](count.md#3-counting-grids).
Here $f=M^8F$ is integral with coefficients $O(M^8)$ at both
embeddings, and the rescaling multiplies $D$ by $M^4$.
For its leading coefficient $f_8$ we have
$$
 0<|N_{K/\mathbf Q}(2f_8\operatorname{disc} f)|\ll M^{240}.
$$
The splitting field has degree a power of two, by the quadratic
in $W^2$ followed by square roots. Hence exactly as there the
rank is $O(\log(2M)/\log\log(3M))$, and the number of points
per curve is at most exponential in one plus this rank.
Summing over the $O(M^2)$ choices of $T$ gives (5).

## 6. The reduced denominator and a restriction on the numerator

In fact the number of distinct $L$ in §5 is
$$
                   O\!\left(\frac{M^2}{(\log(2M))^{3/8}}\right). \tag{7}
$$
This is a saving for the number of curves, separate from the
rank-dependent point bound.

First write $J=t/b^2$ in lowest terms, with $b\mid M$.
To justify the square denominator, at a prime of $x$ either the
orders can be aligned by choice of place alone, so $J$ is integral,
or there are both positive and negative orders. In the latter
case choose the place with exactly one negative order, say $-a$.
Then $L$ has order $-2a$ from its unique pole term. Since the
prime is odd, the rational $J$ has this same order. This proves
the claim, in view of §5.

### The effective bounds with $b$ in place of $M$

This observation also sharpens the elementary theorem for any
choice of signs. Write
$$
 N'=x/b,\qquad P'_i=(N',z_i),\qquad E'=N'/(P'_1P'_2P'_3).
$$
Then (1), (2) and the resulting bounds on $x$ in §4 hold with
$b,N',P'_i,E'$ in place of $M,N,P_i,E$, **even if $b$ and $N'$
have common prime factors**.

To see this, for $s^d\parallel x$ set $a=v_s(b)$. When $a=0$
the orders align, as just proved, so all the earlier local
arguments apply. For $a=d$ all absolute orders of quotients
are at most $2a$, and $s$ is absent from $N'$. For $0<a<d$
the unique pole at the chosen place must be on the shared line
$h$, with order $-a$. The other two orders are both $d$, and
$v_s(P'_h)=d-a$. Thus their quotient is a unit and each
quotient involving $h$ has absolute order $d+a=v_s(P'_h)+2a$.
This proves $H\mid b^2P'_iP'_j$ and $(H,P'_h)=1$ for the
quotient in §3, at all primes. The derivation of (4) uses only
the absolute order on the shared line, so it still applies.
Finally $E'$ has support only where $a=0$, giving
$(E')^2\mid b^4N_{K/\mathbf Q}(L)$ as before.

### Missing prime classes

For $i=1,2$ and $j$ the other side, set $C=(w_j/w_3+w_3/w_j)/2$,
a rational number. Expanding $4C^2=4-N_{K/\mathbf Q}(L-w_i^2)$
gives
$$
                 (xC)^2=3z_i^2+2J^2x^2-4J Z_i y_i.             \tag{8}
$$
Let $r^a\parallel t$ with $r$ an odd prime at which $3$ is
a quadratic nonresidue. Then $r^a$ divides **both** $z_1,z_2$.
Indeed if $v_r(z_i)=c<a$, division of (8) by $r^{2c}$ gives a
rational square reducing to three times a nonzero square, a
contradiction. In particular $r\nmid x$ by primitivity. Now
$z_3^2\equiv-x^2$ and $2y_1^2\equiv x^2$ modulo $r$, so $-1$
and $2$ are both squares. Such a prime must be $17\bmod24$.
Thus **no prime $5,7,19\bmod24$ divides $t$**. Here $t\ne0$
by the exclusion of $m=9$.

The remaining nonresidue class $17\bmod24$ cannot be removed
by imposing the two further midpoint conditions locally. For
any prime $r$ in that class take $x=1$, $z_1=r$, $z_2=r(1+r)$
over $\mathbf Q_r$. Then $y_3^2=(z_1^2+z_2^2)/2$ is $r^2$
times a unit reducing to one. The radicands for $z_3,y_1,y_2$
reduce to $-1,1/2,1/2$, respectively, and the two additional
radicands $(z_i^2+z_3^2)/2$ reduce to $-1/2$. Hensel's lemma
therefore supplies all roots, with $J\equiv0\bmod r$.
In fact $v_r(J)=1$ by (8).

For clarity, an elementary upper bound for this sieve follows.
Let $\mathcal A$ consist of positive integers avoiding these
three prime classes. For $X\ge3$,
$$
 \sum_{\substack{n\le X\\n\in\mathcal A}}\frac1n
 \le\prod_{\substack{p\le X\\p\in\mathcal A}}(1-1/p)^{-1}
 \ll(\log X)^{5/8}.
$$
Indeed put $\sigma=1+1/\log X$. Replacing $1/p$ by $p^{-\sigma}$
in the logarithm costs $O(1)$ by the Chebyshev bound
$\sum_{p\le X}(\log p)/p\ll\log X$. Extend the product to all
allowed primes at $\sigma$. The indicator of the five allowed
unit classes expands in the characters modulo 24 with principal
coefficient $5/8$. Taking logarithms of the Dirichlet Euler
products, prime powers of exponent at least two cost $O(1)$,
and the principal term is at most $(5/8)\log\zeta(\sigma)$.
Every nonprincipal character here is real, with $L(\sigma,\chi)$
bounded above and away from zero. For instance, after the initial
term 1, the other seven terms through 24 have total absolute
value below $0.67$, and the tail has magnitude at most $4/25$
by partial summation, since the partial sums from 25 have
magnitude at most four.

Finally, summing $\log n=\sum_{p^j\mid n}\log p$ and using
$\sum_{p^j\le U}\log p\ll U$ gives
$$
 \sum_{\substack{n\le X\\n\in\mathcal A}}\log n
 \ll X\sum_{\substack{a\le X\\a\in\mathcal A}}1/a .
$$
Separating $n\le\sqrt X$ gives
$\#(\mathcal A\cap[1,X])\ll X/(\log X)^{3/8}$.
Apply this to $0<|t|<3b^2$ for each $b\mid M$. The terms with
$b\le\sqrt M$ contribute $O(M^{3/2})$ trivially, and for the
others use $\sum_{b\mid M} b^2\le\zeta(2)M^2$. This proves (7).

## 7. Summing the rank bounds

Writing $\omega$ for the number of distinct prime factors, one
can sharpen (5) to
$$
          O\!\left(A^{\omega(M)} M^2(\log(2M))^C\right)
$$
for absolute constants $A>1,C>0$. In particular the factor
beyond $M^2$ is polylogarithmic for $M$ with a bounded number
of prime factors. Summing over $M\le H$ gives
$O(H^3(\log(2H))^{C'})$ for another absolute $C'$.
The same count applies to all grids admitting **any** signed
$J$ with reduced denominator $b^2$ for $b\le H$. Indeed the
arguments from (6) onwards only require $|J|<3$ and
$M^2J\in\mathbf Z$, so one can use $M=b$ independently of
alignment.

To prove the estimates put
$$
              G(T)=T(T^2-M^4)(9M^4-8T^2).
$$
Outside the primes of $2MG(T)$ the factorization and discriminant
calculation in §5 still give eight simple branch points and unit
leading coefficient. Thus the same rank and point bounds give
at most $A^{1+\omega(M)+\omega(|G(T)|)}$ points per curve.
Here $G(T)\ne0$. Put $X=3M^2$. For $|T|\le X$ we have
$|G(T)|\le X^8$. With $k=\omega(|G(T)|)$, the product of the
smallest $\lfloor k/8\rfloor$ distinct prime divisors is at
most $X$, by comparing geometric means. Hence
$$
 A^k\le A^7
 \sum_{\substack{d\le X,\ d\mid G(T)\\d\ {\rm squarefree}}}
                           A^{8\omega(d)} .
$$
For any squarefree $d$ the polynomial has at most $5^{\omega(d)}$
root classes modulo $d$, by its leading coefficient $-8$ at odd
primes and the trivial bound at two. Each class contributes
$O(X/d)$ choices of $T$. Summing first over $T$ therefore costs
$$
 \ll X\prod_{p\le X}(1+5A^8/p)\ll X(\log(2X))^{5A^8}.
$$
Here the product estimate follows as in §6, now allowing all
prime classes. Finally
$\sum_{M\le H}A^{\omega(M)}\le H\prod_{p\le H}(1+(A-1)/p)$
by expanding over squarefree divisors. This proves both bounds.
