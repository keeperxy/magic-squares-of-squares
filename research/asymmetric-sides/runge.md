# An effective route for two partial sides

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

For the seven roots in the [finiteness theorem](finiteness.md)
the finite set is **effectively computable in principle**.
The [numerical height calculation](height.md) gives an
explicit upper bound. No practical enumeration follows.

Sections 1–4 below replace the use of Faltings's and Siegel's
theorems in §§4–6 of the [finite-share proof](README.md).
They start from §§1–3 and §7 of that proof. The argument is
of Runge type. The two prime supports let us avoid a pole on
the fixed curve. The main point is to prove that an unused
pole always exists, even on an individual irreducible component.
We compare mixed coefficients of the logarithm of the component
equation expanded from the two coordinate axes.

Section 5 explains effectivity, including the remaining
bounded-prime case of [the large-exponent argument](unbounded.md).

## 1. Using a missing boundary point

Recall that $X,u,v$ satisfy
$$
     (1+X^2)(u^2+v^2)=1+6Xuv+X^2u^2v^2.                        \tag{1}
$$
By (1) in the finite-share proof, $u$ has finite support
only over $p$ and $v$ only over $q$. At both places over $p$
we have $v\equiv\epsilon$ for a single sign $\epsilon$, since
this holds at one place and $\bar v=1/v$. Likewise at both
places over $q$ we have $u\equiv\tau$ for a sign $\tau$.
Fix the signs. The two primes can still vary.

After §3 of the finite-share proof we work on a fixed
geometrically irreducible curve. Use its smooth projective
normalization and a fixed number field containing the points
under consideration. We can project away $w_3$ and work
directly in $U,V$, or $U,v$ in the bounded case. These
projections have finite fibers. Discard the finitely many
singular points of the image when passing to the normalization.
Both displayed coordinates are nonconstant. For the bounded
case this follows also from the quadratic in §2 below.

Here $u=U^b$ and $v=V^d$ with $b,d>0$ (take $V=v,d=1$
in the bounded case). Both coordinates and their inverses
are bounded at all infinite places. At finite places their
supports are disjoint, exactly as for $u,v$.

**Observation.** Any of the following geometric points on
the normalization suffices for effective finiteness.

1. A common zero or pole of the two coordinates, allowing
   either to be zero and the other infinite.
2. A zero or pole of $U$ with $v=-\epsilon$.
3. A zero or pole of $V$ with $u=-\tau$.

Indeed call such a point $R$ and enlarge the fixed field to
include it. Choose a nonconstant function $f$ with poles
only at $R$ by Riemann–Roch. If $t$ is any nonconstant
function with a pole there, then $f$ is integral over the
polynomial ring in $t$ over this field. The inverse image
of the affine line under $t$ is finite over that line and
$f$ is regular on the inverse image.

In case 1 take the powers $U^{\pm1},V^{\pm1}$ which have
poles at $R$. At every finite place at least one of the
two values at our points is integral. In case 2 take
$U^{\pm1}$ with a pole at $R$, and $1/(v+\epsilon)$.
If the first value is nonintegral the place lies over $p$,
where $v+\epsilon$ is a unit since $p$ is odd.
Case 3 is symmetric.

Thus two fixed monic equations bound the denominators of
$f$ at our points. At the infinite places the equation using
a coordinate or its inverse bounds the absolute values too.
This gives a finite set of possible values in the fixed
number field, and each fiber is finite. The argument only
needs the existence of a pole of the indicated kind, with
no rationality requirement on it over the initial field.

## 2. Bounded second side gcd

When $B$ is bounded we fix $q,h$ and have
$$
                    X=\mu U^a,\qquad u=U^b,\qquad \mu>0.
$$
At the chosen place over $q$, $u$ is a unit and $X$
has positive order. Hence $\mu$ has positive order at any
extension of this place.

Consider (1) as a quadratic in $v$ after this substitution.
Its discriminant divided by four is the polynomial
$$
          (1+X^2)+(6X^2-1-X^4)u^2+X^2(1+X^2)u^4.
$$
At the place just specified it reduces to $1-U^{2b}$.
This is a nonsquare over the algebraic closure of the
residue field. Each root has multiplicity $q^{v_q(b)}$,
which is odd. A square over the algebraic closure in
characteristic zero would have a polynomial square root
with integral coefficients there, by multiplicativity of
the Gauss norm, and would reduce to a square. Thus the
quadratic is geometrically irreducible. It is primitive
since the linear coefficient is a monomial and the constant
coefficient is nonzero at $U=0$. Both points at $U=0$,
$v=\pm1$, are smooth. One is unused by §1, proving this case.

## 3. Comparing the two axes

For $A_0,B\to\infty$ the lifted equation is (1) with
$$
          X=\mu U^aV^c,\qquad u=U^b,\qquad v=V^d,\qquad
          \mu>0,\quad \gcd(a,b)=\gcd(c,d)=1 .                  \tag{2}
$$
In both patterns $d/c>2$. In the two-change pattern $b/a>2$,
and in the one-change pattern $a/b>2$. Indeed §7 of the
finite-share proof gives the lower bound $17/10$ for the
corresponding limits of $r,s$, so the bounds for $2r-1,2s-1$
are at least $12/5$.

Take any geometrically irreducible factor $C(U,V)$ carrying
points of the indicated pattern. Suppose the observation
of §1 does not apply. The closure in
$\mathbf P^1\times\mathbf P^1$ misses the four corners, so
$C(0,0)\ne0$ and all four corner coefficients of its
bidegree box are nonzero. At $U=0$ the ambient equation
becomes $V^{2d}=1$, with simple roots. Similarly at $V=0$
it becomes $U^{2b}=1$. Thus for the sets of roots
$$
          S=\{\zeta:C(0,\zeta)=0\},\qquad
          T=\{\xi:C(\xi,0)=0\}
$$
we have
$$
          |S|=\deg_V C>0,\quad |T|=\deg_U C>0,\quad
          \zeta^d=\epsilon,\quad \xi^b=\tau .                  \tag{3}
$$
The signs follow from the exclusion of cases 2 and 3 in §1.

Let $V_\zeta(U)$ and $U_\xi(V)$ be the formal roots through
these simple roots. For $i,j>0$ write $L_{ij}$ for the
coefficient of $U^i V^j$ in $\log(C(U,V)/C(0,0))$. Factoring
the polynomial over the formal series fields in the two
ways gives
$$
 L_{ij}
   =-\frac1j[U^i]\sum_{\zeta\in S}V_\zeta(U)^{-j}
   =-\frac1i[V^j]\sum_{\xi\in T}U_\xi(V)^{-i}.                  \tag{4}
$$
For example $C(U,V)/C(U,0)$ is the product of the terms
$1-V/V_\zeta(U)$. The factor $C(U,0)$ contributes no mixed
coefficients.

As $d>c$, the first change at the $V=0$ axis comes from
$X^2$. Expanding (1) gives
$$
   U_\xi(V)=\xi\left(1-\frac{\mu^2\xi^{2a}}{2b}V^{2c}
                                             +O(V^{2c+1})\right).
$$
Consequently
$$
        L_{i,2c}=-\frac{\mu^2}{2b}\sum_{\xi\in T}\xi^{2a-i}.
                                                                    \tag{5}
$$

**One change.** Here $b<a$. At $U=0$, equation (1) gives
$V_\zeta(U)=\zeta+O(U^{2b})$. Choose $1\le i\le b$ with
$i\equiv 2a\bmod b$. By (4) the left side of (5) is zero,
but every term on the right is the same nonzero number
$\tau^{(2a-i)/b}$ by (3). This proves the one-change case.

**Two changes.** Now $a<b$, so the first change at $U=0$
also comes from $X^2$. The transpose of (5) yields
$$
        L_{2a,j}=-\frac{\mu^2}{2d}\sum_{\zeta\in S}\zeta^{2c-j}.
$$
Taking $j=2c$ and $j=2c+d$ in turn gives
$$
       |S|/d=|T|/b,\qquad
       L_{2a,2c+d}=-\epsilon\,\frac{\mu^2}{2d}|S|\ne0 .         \tag{6}
$$
On the other hand $U_\xi(V)$ is a formal series in
$V^c,V^d$ containing only terms $V^{cA+dB}$ with $A+B$
even. To see this, replace the two powers by independent
variables in (1)–(2). Simultaneously negating them leaves
the equation unchanged, and the root through $\xi$ is
unique. The same support rule holds for $U_\xi(V)^{-2a}$.

Thus by (4) the equation $cA+dB=2c+d$ must have a solution
in nonnegative integers with $A+B$ even. All solutions are
$(A,B)=(2+dt,1-ct)$. Since $d>2$, negative $t$ is impossible.
At zero the sum is odd. This forces $c=1,t=1$ and $d$ even.

## 4. The last possible exponents

Now $c=1$ and $d$ is even. Write $F(U,V)$ for the polynomial
obtained by substituting (2) into (1) and moving the right
side to the left. Its only term odd in $V$ is
$-6\mu U^{a+b}V^{d+1}$. Modulo $V^{d+1}$ the equation is
therefore even in $V$. By uniqueness, each formal branch
$U_\xi(V)$ is even modulo $V^{d+1}$. Hence (4) gives
$L_{ij}=0$ for every $i>0$ and odd $j<d$.

Using $i=2a$ in the transpose of (5) yields
$$
         \sum_{\zeta\in S}\zeta^{2-j}=0
                       \qquad(j=1,3,\ldots,d-1).
$$
As $\zeta^d=\epsilon$ on $S$, shifting these indices by two
modulo $d$ gives $\sum_{\zeta\in S}\zeta^{-j}=0$ for the
same odd indices. Thus the pure $V$-coefficients of
$\log(C(U,V)/C(0,0))$ at those degrees vanish as well, by
factoring $C(0,V)$.

Exponentiating shows that $C$ is even in $V$ modulo $V^{d+1}$.
By (3) its $V$-degree is at most $d$, so it is even exactly.
It must then divide both $F(U,V)$ and $F(U,-V)$, hence their
difference $-12\mu U^{a+b}V^{d+1}$. This contradicts
$C(0,0)\ne0$. Thus in every case an unused point exists.

## 5. Effectivity

We give details to avoid relying on a noneffective passage
to subsequences. All logarithms in this section are natural.
The constants are deliberately loose.

### Two explicit thresholds

Use the notation from [the large-exponent argument](unbounded.md).
We first show that
$$
              \rho\ge10^7,\qquad \log A\ge10^4                 \tag{7}
$$
are incompatible. No assumption on $\sigma/\rho$ is needed.
In both orientations $A\ge B$. All $w_i$ and their inverses
have real absolute values below four at either embedding,
so the bound for $X,u,v$ and their inverses is 16.

We can take $C_1=2^{64}$ in (3) of the large-exponent
argument. Indeed $|W|<2^{29}$ by its definition. For a
degree parameter $d\ge2$ there, the
[coefficient lemma](../paired-pade/polynomials.md) gives
$D\le2^{6d+2}$, $\|P\|_1\le60(d+1)88^d$ and
$\|q\|_1\le(2d+1)\|P\|_1$ by truncation. Thus each real
absolute value of the form there is at most
$$
    2^{6d+2}60(d+1)88^d\,16^{2d}
                      \big(2^{29}+4(2d+1)16^2\big)<2^{64d}.
$$
For $d=\lfloor\rho/3\rfloor$ and $t=\rho/3-d$ the minimum
on the left of (3) there is
$\rho/3+\min(-3+2t,-1-4t)\ge\rho/3-5$.
Putting $\theta=\log B/\log A$ gives
$$
  \rho/3-5\le J_{d+1}\theta
                   +(\rho/3+1)\,64\log(2)/\log A.
$$
Under (7) this excludes $J_{d+1}=1$ and gives
$\theta\ge0.49$ from $J_{d+1}\le2\rho/3+3$.

In the two-change case the height recurrence (6) of the
large-exponent argument has error at most
$E=4h(X)+\log432$. The coefficient matrix and its adjugate
have entries of degree at most two and four and coefficient
sums bounded by six and 72 respectively. Evaluating each
matrix costs at most an additional factor three at infinity.
The coefficient maximum of the product of two linear forms
of maximum norm one lies between $1/2$ and two at a real
place. For the lower bound the only case to check has the
two leading absolute values in opposite positions. If the
two outer coefficients of the product are smaller than $1/2$,
the middle one then has absolute value at least $3/4$.

Consequently $|H_1-H_0|\le H_0/n+(n+1)E/2$ by summing
the recurrence to $\pm n$. Also $h(X)\le\log A+\log16$
and
$$
   0\le H_0-\tfrac12\rho\log A\le\log16,\qquad
   0\le H_1-\tfrac12\sigma\log B\le\log16 .
$$
Taking $n=1000$ and using (7) yields
$|\sigma\theta/\rho-1|\le0.01$.

We can now apply [the two-gap proof](finiteness.md) directly.
Both weights $\omega$ are at least $0.99\rho$ and all five
order estimates in §3 there are at least $0.688\rho$.
Under (7) the three intervals of §2 are disjoint and the
dyadic estimates of §4 hold with the $O(\log\rho)$ errors
bounded by $\lceil\log_2(2\rho)\rceil$. Hence one of the two
forms there is nonzero. Its norm has logarithm at least
$$
       (1.376\cdot1.49-2.01)\rho\log A>0.04\rho\log A.
$$
But each real absolute value is at most $2^{24\rho}$.
Indeed the [Newton bounds](../side-diagonal/newton.md)
give $D_0\le2^{10\rho}$, $\|P\|_1\le2^{5\rho}$, and both
truncations have coefficient sum at most $2^{6\rho}$.
The powers of $X$ in them have absolute exponent at most
$2d<\rho$. In (5) of that proof use
$|\beta|\le305, |Y|\le32, |Z|\le256$ at either embedding.
This gives the stated bound and contradicts (7).

### When $A$ is bounded

For $\log A<10^4$ we can enumerate the possibilities for
$A,B,p,q$. Then $X$ in the two-change case, or $u$ in the
one-change case, has bounded denominators and both real
absolute values bounded. Enumerate that element in
$K=\mathbf Q(\sqrt2)$ as well. The discriminant quartics $f$
in §3 of the [large-exponent argument](unbounded.md)
are squarefree of degree four. They give
$$
 f(t)=y^2,\qquad y=(1+X^2-X^2u^2)v-3Xu,
 \qquad
 t=\begin{cases}u& X\text{ fixed},\\ X& u\text{ fixed}.\end{cases}
$$
Both coordinates and all polynomial coefficients are integral
outside the fixed places over $p,q$. Thus
[Bérczes, Evertse and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4)
gives an explicit height bound for $t$ over the fixed field.
Equation (1) has nonzero linear coefficient in $v$, so there
are only finitely many $v$ for each $t$, including when the
quadratic coefficient is zero. This replaces Siegel's theorem
in that step.

### When $\rho$ is bounded

It remains to implement the fixed-curve reduction with
$\rho<10^7$. The weights of §1 of the finite-share proof
then satisfy $10^{-7}\le\alpha\le10^7$ and $\beta>1$.
All trace inequalities there and in §7 have computable
constants. For instance the norm of $(1+X^2)u^2-1$
is bounded by $(257\cdot256+1)^2$, so for
$M=3+2\cdot10^7$ we have
$$
              \beta\log B\le M\log A_0+2\log(257\cdot256+1).
$$
In §7 one can use $C\le16N$, $|Y|\le 30P^2$ from the
displayed trace identities and the bounds for the $w_i$.
All subsequent comparisons use only products, sums and roots.

For $\beta\le12M$ cover the closed rectangle of weights
by finitely many rational boxes as in §2 of the finite-share
proof. This is a terminating procedure. Enumerate boxes and
integer exponent bounds and solve the rational linear
conditions cutting off weight below $D/3$ throughout each
box. Only finitely many indices need testing since the
weights are bounded away from zero and the two indices
have fixed lower bounds. A test of the two endpoints of
each weight interval suffices. Require a nonzero class
modulo (1). The dimension calculation at weight $D/2$
in that proof guarantees such a choice on an open
neighborhood of each point of the rectangle. The enumeration
therefore reaches a finite cover, which can be checked on
rational endpoints. Use all four choices of signs.

For $\beta\ge12M$ use the one-weight construction with
$D>4M$ in the same way on the compact $\alpha$ interval.
In its norm estimate the coefficient of $\log A_0$ on
the right is at most $M+D/6<2D/3$ after the displayed
trace bound. Thus both constructions give an effective
upper bound on $A_0$ unless the relevant form vanishes.
Bounded $A_0$ implies bounded $A,B$ and is covered as above.
Otherwise we have finitely many explicitly obtainable curves
and possibly isolated points.

On each curve obtain the two elimination polynomials of §3
of the finite-share proof. The possible ties of minimum
order involve a finite list of pairs of monomials. The
coefficient orders are all zero outside an explicit finite
set of primes. At primes in that set both orientations
are enumerable. A tie with just one differing exponent
bounds the corresponding order at one of those fixed
primes. This bounds $A_0$ or $B$ since $\alpha$ is bounded
away from zero and $j\ge h$. Ties with both differences
of the same sign likewise bound both orders. The remaining
ties give the finitely many positive slopes and integer
offsets in (5)–(6) of that proof. If the putative limiting
ratio is below $12/5$ where §3 above requires a larger
ratio than two, the bound $A^7\ll(p^k/A)^{10}$ or its
transpose from §7 bounds the corresponding side gcd.
Indeed the deficit in the linear exponent is then strictly
positive and the fixed offsets occur only at fixed primes.
For one change use $s>r$ for the second ratio.

The constants in (7) of the finite-share proof are
enumerable by the same finite-support and real bounds
used there. The normalizing unit restricts both unscaled
coordinates to a fixed real interval, and the exponents
$a,b,c,d$ come from the finite tie lists. Thus all fixed
fields and all components in §§1–4 above can be found by
finite algebraic operations. A constant $U$ bounds $p^n$
and hence $A_0$. A constant $V$ bounds $q^j$ and hence
$B$, leading to §2.

Finally the two integral equations in §1 are effective even
without a quantitative Riemann–Roch algorithm. Enumerate
nonconstant rational functions and pairs of monic equations
over the two indicated polynomial rings, testing identities
in the function field. Existence proved in §1 ensures
termination. Include separately the finitely many points
where a denominator in a chosen representation vanishes.
The coefficients give finite denominator and
real bounds by the monic root bound. Enumerating algebraic
integers in a fixed field with all conjugates bounded, after
clearing the fixed denominators, finishes the step.
The orders of $X,u,v$ recover the primes and
$2k=m+n,\ 2\ell=h+j$ in the original notation. Once $x$
is known all seven roots are bounded by the elementary
corner inequalities. This completes the effective reduction.
