# A second square root from the heavy pair

**Proposed proof, 2026-12-27. AI-generated and unrefereed.**

The [quartic argument](quartic.md) keeps the scale of the offsets.
Taking a square root of the light phase gives the
[eight branches](interior.md#1-an-unused-branch) of $\zeta$.
We now double that number by also taking a square root of a
heavy phase. The [balance theorem](balance.md) uses these sixteen
branches to bound the nonfull prime products.

## 1. Factoring the heavy form

Use [the notation for the quartic](quartic.md#1-keeping-the-scale),
with the rows of $T$ numbered 0 and 1 here. Put $w=r^2=\zeta^4$
and define
$$
 \begin{pmatrix}a_0&b_0\\a_1&b_1\end{pmatrix}
  =\begin{pmatrix}1&Y^2\\Y^2&1\end{pmatrix}
     T\begin{pmatrix}1&-X^2\\-X^2&1\end{pmatrix},\qquad
 \Delta_0=u^2(1-Y^4)^2,\quad u=X/Y .
$$
Then $A=4a_0a_1$, $C=4b_0b_1$ and the quartic equation is
$$
            (a_0 w+b_0)(a_1 w+b_1)=\Delta_0 w .                \tag{1}
$$
Call the first oriented heavy phase $V$, so its partner is $Y^2/V$.
If $h_0,h_1$ are their signed sines then
$V=(Y^2 h_0+h_1)/\Im(Y^2)$. Substituting the light phases gives
$$
 \Gamma=\frac{u^2 V}{Xr}
       =-\frac{a_1+b_1/w}{1-Y^4}
       =-\frac{u^2(1-Y^4)}{a_0w+b_0}.                          \tag{2}
$$
All divisions in this identity are valid at the proposed point by
(1) and the nonzero valuations of $Y$. Moreover $\Gamma$ is a
Gaussian rational square there. Both $V$ and $Xr$ are square
phases, the latter by $Xr=X^2(r/X)$. Choose either root and put
$$
                G=2C(1-Y^4)\sqrt{\Gamma},\qquad F=A\zeta .
$$
Eliminating $1/w$ by the quartic gives
$$
   G^2=-4C(1-Y^4)(C a_1-b_1 B-b_1 A w).                       \tag{3}
$$
In particular $G$ is integral away from $L$, since $A w$ satisfies
the monic equation with linear and constant coefficients $B,AC$.
Also $|G|\le2^{12}$ in the complex norm by (2).

## 2. Independence of the new root

We work over $k=\mathbf Q(i)(z)$ with
$$
 X=z^n e_1,\qquad Y=z^m e_2,\qquad n>m>0,\quad\gcd(n,m)=1 .
$$
Here $e_1=e_2=1$ and $n>2$ in the ordinary case. In the
[twisted case](quartic.md#twists-for-use-with-varying-weights)
$e_1,e_2$ are integer powers of the same norm-one $v$ with
$e_2^n/e_1^m=v^{\pm1}$, and $v$ has nonzero order at an odd
Gaussian prime. These are the two cases needed in the varying-weight
argument. The preceding proofs give degrees two and eight for
$w$ and $\zeta$ over $k$, respectively.

Over $k(w)$ the extension obtained by adjoining $\zeta$ is cyclic
of degree four since $i\in k$. It has just one quadratic subfield,
obtained by adjoining $\sqrt w$. To prove $\Gamma$ is nonsquare
even in $k(\zeta)$ it therefore suffices to show neither $\Gamma$
nor $\Gamma w$ is square in $k(w)$. Their norms down to $k$ are
respectively
$$
                  u^2 a_1/b_0,\qquad u^2 b_1/a_0 .             \tag{4}
$$
For example the norm of $a_1 w+b_1$ is $\Delta_0 b_1/a_0$
by evaluating (1) at $-b_1/a_1$, and the norm of $w$ is $C/A$.

We prove both ratios in (4) are nonsquares. Write $s=z^2$.
A rational function in $s$ that becomes square after $s=z^2$
has even orders at all nonzero finite points before substitution.
Over algebraically closed constants it is therefore a monomial
times a square. This property persists after reduction at 2
when numerator and denominator have nonzero reductions. Indeed
divide each factor by a coefficient of minimal valuation before
reducing, and use multiplicativity of polynomial reduction after
such scaling. Every $e_j$ here reduces to 1 at the Gaussian prime
over 2, by norm one.

### Mixed case

The constant term of $a_1/b_0$ is $\pm2$, a nonsquare in
$\mathbf Q(i)$. For the other ratio reduction gives
$$
       \frac{b_1}{a_0}\ \longmapsto\
                        \frac{1+s^m+s^{m+n}}{1+s^n+s^{m+n}} .
$$
Each polynomial has only simple roots. Its derivative in
characteristic two is a monomial or a monomial times
$1+s^j$ with $j$ the other index. In the latter case the
polynomial is 1 at each nonzero root of its derivative.
A common zero has $s^m=s^n$ a primitive cube root of unity.
By coprimality $s$ itself must then be a primitive cube root,
so there are at most two common zeros. Since $m+n\ge3$ an odd
zero remains.

### Aligned case

Up to a common scalar,
$T=\left(\begin{smallmatrix}1&\sigma\\ \tau&-\sigma\tau\end{smallmatrix}\right)$
with $\sigma,\tau=\pm1$. Write $P_+=1+\tau Y^2$, $P_-=1-\tau Y^2$.
The four entries after removing that scalar are
$$
 \begin{array}{ll}
 a_0=P_+-\sigma X^2P_-, & b_0=\sigma P_- - X^2P_+,\\
 a_1=\tau(P_++\sigma X^2 P_-), & b_1=\tau(-\sigma P_- - X^2P_+).
 \end{array}
$$
For either ratio in (4), a common nonzero root of numerator
and denominator requires $P_+^2+P_-^2=0$, so $X^4=Y^4=-1$.
This is impossible in the twisted case by $e_2^n/e_1^m=v^{\pm1}$.
In the ordinary case it requires both $m,n$ odd and $s=\pm i$,
which reduces to 1.

Each numerator separately reduces to
$(1+s^m)(1+s^n)$. For opposite parities the root 1 has odd
multiplicity, and there is no common root in characteristic zero.
For two odd indices, $n>1$ and there is a simple root other than 1
by coprimality. It follows that even after deleting any common
factors in characteristic zero the numerator has an odd root away
from zero. Indeed the only deletions possible were factors supported
over the residue 1. Thus neither ratio becomes a square after
$s=z^2$.

This proves (4) consists of nonsquares in both cases. Consequently
$$
                     [k(F,G):k]=16.                            \tag{5}
$$
All arguments apply to the polynomials in the function field.
At individual points the rational and Gaussian square conditions
above concern their values.

## 3. Leading roots and their conjugacy classes

For a heavy exception of type $j$ the leading value of $w$ is
$\lambda_j=-T_{j2}/T_{j1}$ in the one-based column notation of
the quartic proof. Write
$$
       \gamma_j=T_{1-j,1}+T_{1-j,2}/\lambda_j
$$
with rows still numbered 0 and 1. In (2) use the first Laurent
expression for type 0 and the second for type 1. The nonzero
leading coefficients of $\Gamma$ for type 0 and $\Gamma/u^2$
for type 1 are respectively
$$
                      -\gamma_0,\qquad -1/(\lambda_1\gamma_1).
$$
All these quantities are dyadic units in the sense of having
absolute value $1/2,1$ or 2. Thus for each of the four roots
$\zeta_0^4=\lambda_j$ there are two signs of the new square
root, after dividing the root by $u$ in type 1. Conjugacy over
$\mathbf Q(i)$ is determined by this pair of leading values.
All series have dyadic denominators and each pair lifts uniquely,
using the expression with nonvanishing denominator at that branch.
An actual prime of $\bar\beta$ selects one class by reduction of
the two leading values. This is well-defined even when individual
roots are conjugate, since their normalized differences within
each equation only involve units at odd primes.

The numbers of classes are as follows. In the aligned rows the
two types are ordered by $\lambda=1,-1$. In the mixed rows they
are ordered by the exceptional corner and edge.

| Placement | Classes at first type | Classes at second type | Total |
| --- | ---: | ---: | ---: |
| Light corners | 4 | 4 | 8 |
| Light edges | 8 | 4 | 12 |
| Mixed with $\lambda_0=1$ | 8 | 2 | 10 |
| Mixed with $\lambda_0=-1$ | 4 | 2 | 6 |

Indeed $|\gamma_j|=2$ for light corners and 1 otherwise. For
$\lambda=1$ the first root is rational over $\mathbf Q(i)$ and
the two new signs are conjugate only for light corners. When
$\lambda=-1$ or $\pm1/2$, the field of the first root already
contains $\sqrt2$, and the two signs give separate classes over
that root. Each type has eight roots split into classes of equal
size.

## 4. Series bounds and a resultant

These details are used in [the quantitative estimate](balance.md).
Let $x,y$ denote the two variables $u,Y$ in either order. For the
coefficient norm and basis of [the series calculation](interior.md#2-heights-of-the-series),
write $H(b)$ for the property that both the norm through total
degree $k$ and a common power of two clearing the denominators are
at most $2^{b(k+1)}$ for every $k\ge0$. Use the following bounds.

* A product of $H(b)$ and $H(c)$ has $H(b+c)$, their sum
  has $H(1+\max(b,c))$.
* For $J(0,0)=0$ with $H(b)$ and $b\ge1$, both $(1+J)^{-1}$
  and $(1+J)^{1/2}$ have $H(2b+6)$. Indeed in a product of $l$
  positive-degree terms of total degree at most $k$ the bound
  is $2^{b(k+l)}$ with $l\le k$. The number of compositions
  through degree $k$ is at most $2^k$, and the dyadic denominators
  of the binomial coefficients divide $4^k$.

We have $H(512)$ for $w=\zeta^4$ and $F^j$ for $0\le j\le7$
by the same series calculation. The rational polynomials $a_i,b_i$
and $A,B,C$ have $H(16)$. The nonzero constants inverted in (2)
and their square roots have $H(4)$, as do their reciprocals.
Dividing by the constant before inversion, $1/w$ has $H(1100)$.
Both expressions for the normalized $\Gamma$ in §3 have $H(2400)$
on the branches where they are used. Taking the square root,
multiplying by $2C(1-Y^4)$ and possibly $u$, then by $F^j$,
shows that all sixteen series $F^j G^l$ for $0\le j\le7$,
$0\le l\le1$ have $H(2^{14})$.

For an auxiliary expression $E=E_0(F)+G E_1(F)$ of degrees at
most seven in $F$, use the resultant
$$
 R=\operatorname{Res}_F\left(F^8+A^3 B F^4+A^7 C,\
          A^3 E_0(F)^2-J(F) E_1(F)^2\right),
$$
where
$$
       J(F)=-4C(1-Y^4)\big(A^3(Ca_1-b_1 B)-b_1 F^4\big).
$$
By (3), $J(F)=A^3 G^2$. The polynomial has Gaussian integer
coefficients since $a_i,b_i$ are at worst half-integral.
If $E$ has value zero then $R$ vanishes there. For either ordinary
or twisted indeterminates, $R$ is nonzero whenever the coefficients
of $E$ do not all vanish as functions of the indeterminate,
by (5) and the degree bounds.

## Reproduction

The following calculation verifies the factored forms, the norm
identity, the reductions and class counts for all 48 signed
placements, using SymPy.

~~~sh
python3 -B research/paired-wide/quartic.py
~~~
