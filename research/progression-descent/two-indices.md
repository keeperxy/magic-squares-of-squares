# Three square tests for relative unit indices

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** This note is used by the
[adjacent-corner theorem](adjacent.md) and its
[common-edge strengthening](common-edge.md).
It borrows the reciprocal approximation from [the first Pell
calculation](pell.md), whose approximation lemma is independent
of both finite sieves.

Put $\lambda=1+\sqrt2$, $q=\lambda^2$,
$q^j=U_j+V_j\sqrt2$ and $\lambda^j=A_j+B_j\sqrt2$.

**Lemma.** Let $m>n>0$.
If any of
$$
          2U_m U_n-2,\qquad 1+2V_m V_n,\qquad 1+V_m V_n           \tag{1}
$$
is a square, then $m-n=1$. Conversely all three are squares at
that separation.

## 1. Central range

Write $L=m+n$ and $d=m-n$. The first two expressions are respectively
$$
 U_L+U_d-2=4B_L^2+U_d+(-1)^L-2,\qquad
 \frac{U_L-U_d+2}{2}=A_L^2+\frac{2-U_d-(-1)^L}{2}.
$$
The third is $B_L^2+1+((-1)^L-U_d)/4$.
When $d=1$ the corrections vanish. Suppose $d\ge2$ and $m\le3n$.
Then $2d\le L$ so $U_d<0.52\,\lambda^L$. The first correction
is positive and smaller than $4B_L+1$, and the second is negative
and of magnitude less than $2A_L-1$, by the explicit powers of
$\lambda$ and $L\ge4$. The third correction lies
strictly between $-(2B_L-1)$ and zero as well.

For the remainder suppose $m>3n$ and that $W$ is a positive
integer with square one of the expressions in (1). Take
$(c,\sigma,C)$ equal to $(1/\sqrt2,1,-2)$, $(1/2,-1,1)$ or
$(1/(2\sqrt2),-1,1)$, respectively. Write
$$
 Q=\lambda^L,\qquad R=q^n,\qquad J=L/(4n)>1,\qquad Q=R^{2J}.
$$
Then
$$
 W^2=c^2 Q^2(1+\sigma R^{-2})+C+c^2 Q^{-2}(1+\sigma R^2),
 \qquad |W-c Q\sqrt{1+\sigma R^{-2}}|\le8/Q .                 \tag{2}
$$
The inequality follows by division by the sum of the positive
roots. For every integer $i$, $\operatorname{Tr}(c\lambda^i)$ is
an integer, since it equals $2B_i$, $A_i$ or $B_i$ respectively.

## 2. Bounded smaller index

### 2.1. Effective reduction

Suppose $n\le100$ and $m>3n$. Use (2) with
$L=m+n$, $Q=\lambda^L$, $R=q^n$, so $Q>R^2$.
We explain the modification to the [first unit argument](sieve.md#1-an-explicit-unit-for-each-separation)
since the trace coefficient and the norm of the exponential
base now vary. Write
$$
 D=\sqrt{R^2+\sigma},\qquad \rho=1\ \text{or}\ \mathrm i
 \quad(\rho^2=\sigma),\qquad h=cD/R,\qquad
 \tau=(\bar c/c)(-1)^L .
$$
In the field $\mathbb Q(\sqrt2,\rho,D)$ of degree at most eight put
$$
 Z=W+h(Q+\rho R/Q),\qquad
 \gamma=(R+D)(R^{-1}+\rho D/R)^\tau .
$$
Both factors of $\gamma$ are units by changing the sign of $D$,
and $R<|\gamma|<4R$. At every embedding the images have
the form
$$
 Z\longmapsto W+\kappa h Q+\theta hR/Q,\qquad
 |\gamma_{\rm image}|=|\gamma|^\kappa,\qquad
 \kappa\in\{\pm1\},\quad |\theta|=1 .
$$
Indeed when $\sqrt2$ is fixed, $\kappa$ is the sign on $D$.
Otherwise write $D\mapsto\epsilon\rho D/R$,
$\rho\mapsto\delta\rho$ with signs $\epsilon,\delta$.
Then $Q\mapsto(-1)^L/Q$, $c\mapsto\bar c$, and
$h\mapsto(\bar c/c)\epsilon\rho R h$. This gives
$\kappa=\tau\epsilon\delta\sigma$. The image of $\gamma$ is
$$
     (R^{-1}+\epsilon\rho D/R)(R+\epsilon\delta\sigma D)^\tau ,
$$
of the stated modulus, since $\delta=1$ for $\sigma=1$ and
$|R^{-1}\pm\rho D/R|=1$ for $\sigma=-1$.

Put $b=\lfloor\log Q/\log|\gamma|\rfloor$ and $Z_0=Z\gamma^{-b}$.
Equation (2) gives $|W-hQ|\le8/Q$. Thus the images of $Z$ have
magnitude at most $3Q$ or $(8+R)/Q$ according as $\kappa=1$
or $-1$. All conjugates of $Z_0$ have magnitude below $12R^2$
and $4Z_0$ is integral.

For $B=Z/(2hQ)$ we have $0<|B-1|\le4R/Q^2$, using
$h>0.34$. Nonvanishing follows from the imaginary part when
$\sigma=-1$. For $\sigma=1$,
$W^2-h^2(Q-R/Q)^2=-2+R+R^{-1}>0$.
Hence $0<|\log B|\le8R/Q^2$ and $\log|\log B|<-L/2$
since $\log R<\tfrac12\log Q$, $\log Q=L\log\lambda$
and $L\ge5$.
Apply [the logarithmic-form bound of the first sieve](sieve.md#2-the-exponent-bound)
to $Z_0/(2h),\gamma,\lambda,-1$ with exponents bounded by $4L$
including the whole-turn correction. Its same bounds $10^5$ on
the modified heights apply since $\log R<200$, $4h$ is integral
with conjugates below $8R$, and $Z_0$ satisfies the bounds above.
Thus $L<6\cdot10^{41}\log(4L)$, in particular $m<10^{62}$.

### 2.2. Exact finite check

For $n\le100$ the residual interval $3n<m<10^{62}$ is excluded
by the following integer certificate. For an odd prime the order
of $q$ modulo that prime divides $p-1$ or $p+1$ by its norm.
The sieve lifts $m$ through successive least common multiples.
Each new period that divides the current modulus gives a
necessary square condition, with zero included. The three values
of $s$ index the expressions in (1) in order $1,-1,0$.

~~~python
from math import isqrt, lcm

def periods():
    for p in range(3, 30000, 2):
        if any(p % j == 0 for j in range(3, isqrt(p) + 1, 2)):
            continue
        a, b = 1, 0
        for h in range(1, p + 2):
            a, b = (3*a + 4*b) % p, (2*a + 3*b) % p
            if (a,b) == (1,0):
                yield p, h
                break

tests = list(periods())
states = {(n, s): [0] for n in range(1, 101) for s in (-1, 1, 0)}
M = 1
for j in range(2, 158):
    L = lcm(M, j)
    if L == M:
        continue
    for key, old in states.items():
        states[key] = [r + i*M for r in old for i in range(L//M)]
    for p, h in tests:
        if L % h or M % h == 0:
            continue
        squares = {i*i % p for i in range(p//2 + 1)}
        a, b = 1, 0
        U,V = [],[]
        for i in range(h):
            U.append(a)
            V.append(b)
            a, b = (3*a + 4*b) % p, (2*a + 3*b) % p
        for (n, s), old in states.items():
            if s==1:
                states[n,s]=[r for r in old if (2*U[n%h]*U[r%h]-2)%p in squares]
            else:
                k = 2 if s == -1 else 1
                states[n,s]=[r for r in old if (1+k*V[n%h]*V[r%h])%p in squares]
    M = L
    if j in (7, 17, 61, 64, 107,157):
        print(j, sum(map(len, states.values())),flush=True)
print(M)
print(sum(3*n < r < 10**62 for (n,s), old in states.items() for r in old))
~~~

The output is

~~~
7 1831
17 1896
61 1896
64 1896
107 1896
157 1913
117671955487901874837890815641362681946988303003141220897970719568000
0
~~~

The final modulus exceeds $10^{62}$, so every putative index
equals its least nonnegative residue. The last line proves the
required exclusion. No completeness claim for the selected prime
list is needed.

## 3. Large smaller index

Now let $n>100$, still with $m>3n$.

### 3.1. When $1<J<15$

Use $\sqrt{1+\sigma X}=\sum a_j X^j$ with the
[binomial bounds](pell.md#2-a-bounded-number-of-terms).
Take the nearest integer $b$ to $J$ and $r=L-4bn$.
Thus $1\le b\le15$, $|r|\le2n$, and $b=1$ requires $r>0$.
With $D=4^b$ put
$$
      T_s=\sum_{j=0}^s a_j\operatorname{Tr}(c\lambda^{L-4nj}).
$$
For $s\le b$ we have $DT_s\in\mathbb Z$. From (2),
$$
 \frac{W-T_s}{c}=
 \sum_{j>s}a_j\lambda^{L-4nj}
   +\delta\sum_{j=0}^s a_j\lambda^{-L+4nj}+\epsilon,\qquad
 \delta=-(-1)^L\bar c/c\in\{\pm1\},\quad |\epsilon|\le24/Q.    \tag{3}
$$

If $|r|\le40$ take $s=b-1$. The right side differs from
$a_b\lambda^r$ by at most $30\lambda^{|r|-4n}$ by geometric
summation. Hence the algebraic integer
$$
                4D(W-T_s-c a_b\lambda^r)
$$
has absolute value at most $120D\lambda^{|r|-4n}$ and conjugate
absolute value at most $16D\lambda^{|r|}$. Their product is
less than one. This integer cannot vanish when $c\lambda^r$
is irrational, leaving only $r=0,c=1/2$. In that case $a_b/2$
has strictly larger reduced denominator than all previous
coefficients. In fact their denominators are powers of two
and $v_2(a_j/a_{j-1})=-1-v_2(j)$ for $j\ge1$. Thus
$W-T_s\ne a_b/2$ as well.

Otherwise take $s=b$ for $r>0$ and $s=b-1$ for $r<0$.
The two leading terms of (3) are
$$
 \begin{cases}
  \delta a_b\lambda^{-|r|}+a_{b+1}\lambda^{|r|-4n} & r>0,\\
  a_b\lambda^{-|r|}+\delta a_{b-1}\lambda^{|r|-4n} & r<0 .
 \end{cases}
$$
The error is at most $30\lambda^{-4n-|r|}$, since
$L\ge4n+|r|$ and the remaining tails have this starting
exponent or lower. When $|r|<2n$ the magnitude ratio of the
second term to the first is at most $4\lambda^{-2}<0.7$.
At equality $|r|=2n$ it differs from one by at least $1/20$
by the binomial coefficient ratio. Thus their sum has magnitude
at least $\lambda^{-|r|}/(20D)$. With $D\le2^{30}$ and
$|r|>40$, (3) gives $0<D|W-T_s|<1$, impossible.

### 3.2. When $J\ge15$

Take $k=\lfloor4J/7\rfloor$, $l=k+1$, $X=-\sigma R^{-2}$.
Use the symmetric Laurent polynomial $P$, truncation $A$,
error $\mathcal E=P\sqrt{1-X}-A$ and denominator $D_0$
from [§§3–4 of the Pell calculation](pell.md#3-a-reciprocal-approximant).
Only the polynomial bounds (5) and (8) there are needed.
Since $\bar X=1/X$, the quantity
$$
          I=W P(X)-\operatorname{Tr}(c Q A(X))
$$
satisfies $D_0 I\in\mathbb Z$. By (2) we have
$$
   I=c Q\mathcal E(X)+\mathcal R,\qquad
   |\mathcal R|\le10\|P\|_1R^{-2(J-k)} .
$$
Here $|P(X)|\le\|P\|_1R^{2k}$ and
$|A(1/X)|\le2\|P\|_1R^{2k}$. Put $a=J-k-1$ and
$b=l+k-J$. As in that calculation $b\ge k/8$ and
$a-b\ge k/4$. The main term in $D_0 I$ has magnitude between
$2^{-k-3}R^{-2b}$ and $2D_0\|P\|_1R^{-2b}$.
Since $R>2^{200}$ and $D_0\|P\|_1\le2^{27k+9}$, the error is
less than half the lower bound and the total magnitude is less
than one. This final contradiction proves the lemma.
