# How the nonfull primes must split

**Proposed proof, 2026-12-27. AI-generated and unrefereed.**

**Update, 2026-12-29.** This estimate is the bounded-ratio input
to the [uniform finiteness argument](README.md#effective-finiteness-with-both-full-directions)
for a fixed discrepancy. That argument covers approach to either
endpoint as well.

Use coprime paired weights $0<M<N$ with $N>2$ and both nonfull
directions present. There is **no restriction on the number of primes**
in either of them, or on the full directions. Put
$$
 D=\min(M,N-M),\qquad K=\max(M,N-M).
$$
Use the [sixteen leading roots](heavy.md#3-leading-roots-and-their-conjugacy-classes)
at the primes of $\bar\beta$, grouped by conjugacy over $\mathbf Q(i)$.
Each nonfull prime selects one class. For **any union of classes**
let $16\rho$ be its number of roots, $L_1$ the part of $L$ supported
on its primes with their full multiplicities, and set
$$
              w=\frac{\log L_1}{\log L}.
$$

**Theorem.** For every such union,
$$
            |w-\rho|^{10}\,D^2\log_2 L\ \le\ 2^{131}K .          \tag{1}
$$
If at least one class is unused, we have the stronger bound
$$
                         D^2\log_2 L\le 2^{106}K.               \tag{2}
$$

For example, take the eight roots corresponding to one exceptional
column. Then $\rho=1/2$. Consequently, along any sequence with
$D^2\log L/K$ tending to infinity, **the logarithms of the two
nonfull prime products are asymptotic**, counting multiplicities.
In particular this is necessary on every closed interior interval
of ratios as $N$ tends to infinity. Every individual class must
also have its prescribed share of $\log L$ in the limit.

On such an interval $\epsilon\le M/N\le1-\epsilon$, (2) makes
the set of primitive arrays **effectively finite** whenever the
number of nonfull primes is below the number of classes. Indeed
$N\log_2 L\le2^{106}/\epsilon^2$, and the
[fixed-weight recovery](quartic.md#3-a-finite-bound-at-fixed-weights)
then applies. In particular this covers up to five nonfull primes
in every placement. By the [ordering theorem](README.md) at least
two other primes are full, giving these consequences.

| Placement | Classes | Effective finiteness on the interval if the center root has at most this many distinct primes |
| --- | ---: | ---: |
| Light corners | 8 | 9 |
| Light edges | 12 | 13 |
| Mixed with $\lambda_0=1$ | 10 | 11 |
| Mixed with $\lambda_0=-1$ | 6 | 7 |

For the mixed rows $\lambda_0$ is the relative sign of the light
pair after placing it at $a,a+b$. The stronger
[eight-branch estimate](interior.md) applies when a whole class of
the light root is absent. None of these bounds excludes the possibility
of increasingly close balance when all classes occur.

## 1. Two approximation orders

Use [the eight-branch proof](interior.md) and its
[extension by the heavy root](heavy.md), with the same $x,y,F,G$
and $h=K/D$. If $w=\rho$ then (1) holds. Otherwise pass to the
complement if necessary and set
$$
        \omega=\rho-w>0,\quad a=\omega/16,\quad
        T=\lceil 2^{17}/\omega^2\rceil .
$$
Use the separated and grouped cases of
[§3](interior.md#3-choosing-weights), including the conventions
on $q,h',m$, with
$$
                       Q=64T,\qquad \eta=1/(2^{15}T^3).
$$
Take an expression
$$
               E=\sum_{j=0}^7\sum_{l=0}^1 E_{jl}(x,y)F^j G^l
$$
with weight bound $(T-16j-32l)h'$ on the representative monomials
in $E_{jl}$. Impose the approximation on **all** sixteen branches.
Replace $U$ in the eight-branch construction by
$$
 U_1=T(1-a(1-\rho+\omega/2)),\qquad
 U_2=T(1+a(\rho-\omega/2))
$$
for the union and its complement respectively. The two averages are
$$
 \rho U_1+(1-\rho)U_2=T(1-\omega^2/32),\qquad
 w U_1+(1-w)U_2=T(1+\omega^2/32).                           \tag{3}
$$
The first controls the number of conditions. The second controls
the product of the local contributions.

For (2) use instead $T=8192$ with the same formulas for $Q,\eta$.
Omit one unused class and impose the approximation with $U=T+1$
at all remaining classes.

## 2. Dimensions

Extend the count $S(b)$ to real $b\ge0$ by the same sum and define
$$
                 I(b)=\int_0^q\max(b-v,0)\,dv ,
$$
also for $q=\infty$. Integrating over the unit intervals of
summation gives
$$
                 h'I(b)\le S(b)\le h'I(b+2).
$$
Indeed the lower summand bound is $h'(b-i)$, and the upper is
$h'(b-i+1)$ for $0\le i\le b$, since $h'\ge1$.
Write $J=I'(T)=\min(T,q)$. For $|z|\le T/2$ we have
$$
            I(T)+zJ\le I(T+z)\le I(T)+zJ+z^2 J/T.             \tag{4}
$$
The lower bound is convexity. If $q<T/2$ the function is linear
on this interval. Otherwise the derivative is 1-Lipschitz and
$J/T\ge1/2$.

Let $n,b_0$ denote the numbers of unknowns and equations. The
first bound in (4) gives $n\ge16h'(I(T)-144J)$. For the conditions
use the second bound with $z=U_i+2-T$, of magnitude at most $2aT$.
Each conjugacy class costs at most its size in equations per
coefficient, using the power basis of
[the series calculation](interior.md#2-heights-of-the-series)
or its subbasis for $\mathbf Q(i,\sqrt2)$ or $\mathbf Q(i)$.
By (3) we have
$$
 \begin{split}
 b_0 &\le 16\big(\rho S(U_1)+(1-\rho)S(U_2)\big)\\
     &\le 16h'\big(I(T)+(2-T\omega^2/32+4a^2 T)J\big)\\
     &= 16h'\big(I(T)+(2-T\omega^2/64)J\big).
 \end{split}
$$
Since $T\omega^2\ge 2^{17}$ and $I(T)\le TJ$, it follows that
$n>(1+1/T)b_0$.

For (2) the same inequality follows by
[the triangular sum comparison](interior.md#3-choosing-weights),
since
$$
        \frac{16\cdot8048\cdot8049}{15\cdot8194\cdot8195}
                          >1+1/8192 .
$$

## 3. Sizes and evaluation

Here are the changes to the estimates of
[§§4–7](interior.md#4-a-small-auxiliary-expression).
We have $U_i\le2T$ and $n\le64T^2 h$. The series are needed only
through total degree $\lfloor 6Th\rfloor$.
[The heavy-root calculation](heavy.md#4-series-bounds-and-a-resultant)
bounds both norm and common denominator through this degree by
$2^{2^{17}Th}$. Grouping requires at most the power $2T$ of
$v=t^m$. Thus clearing the equations gives row sums at most
$$
                         B_0=2^{2^{19}Th}L^{T|m|}.
$$
Use the same Gaussian integer box argument with
$Z=\lceil(6B_0)^T\rceil$. It gives a nonzero expression with
$$
 \|E\|_1\le 2n Z\le2^{2^{20}T^2h}L^{T^2|m|},\qquad
 |E(x,y,F,G)|,\ \|R\|_1\le 2^{2^{25}T^2h}L^{16T^2|m|}.          \tag{5}
$$
Here $R$ is the resultant from [the heavy-root proof](heavy.md#4-series-bounds-and-a-resultant).
Its two inputs have coefficient sums at most $2^{81}$ and
$2^{82}\|E\|_1^2$ respectively, by $2^{10}$ for $A,B,C$ and
the displayed polynomial $J(F)$ there. The Sylvester determinant
has size at most 26, with at most eighteen factors from the
first input and eight from the second. Its $x$-degree is at most
$8(2T+64)+18\cdot64<Q$.

If the value of $E$ is nonzero, at each prime of $\bar\beta$
the order in units of $v_l(L)$ is at least
$U_i h'D-2T|m|$ for the branch class used there. At primes of
$\beta$ the loss is at most $Th'D+T|m|$. For the new weight
allowance of $32h'$ use
$$
 G^2=-4C^2(1-Y^4)(a_1+b_1/\zeta^4)
$$
from [the heavy form](heavy.md#1-factoring-the-heavy-form).
Here $\zeta$ is a unit and each coefficient polynomial on the
right after expansion has total degree at most 40, so even
$20h'$ would suffice. At primes away from $L$, $F,G$ are integral.
Taking the norm uses exactly the second average in (3), and gives
$$
             |E|\ge L^{(T\omega^2 h'D/32-3T|m|)/2}
                    \ge L^{D/4}.
$$
For (2) the contribution $T\omega^2 h'D/32$ is replaced by $h'D$.

If the value is zero, the resultant proof is unchanged, using
[degree sixteen](heavy.md#2-independence-of-the-new-root) for
both ordinary and twisted variables. The exponent gaps give
$\|R\|_1\ge L^{\eta D/2}$ in the separated case and
$\|R\|_1\ge L^{D/(4q)}$ in the grouped case. For the latter use
$2Q\eta\le1/2$.

Since $1/(4Q)-16T^2\eta\ge\eta/2$ and $m=0$ in the separated
case, (5) gives
$$
             D^2\log_2 L\le 2^{41}T^5 K .
$$
Now $T\le2^{18}/\omega^2$ for (1) and $T=2^{13}$ for (2).
This proves both bounds.

## Reproduction

The following checks cover the signed forms and the numerical
margins. The inequalities in the proof do not depend on numerical
approximations.

~~~sh
python3 -B research/paired-wide/quartic.py
python3 -B research/paired-wide/interior.py
~~~
