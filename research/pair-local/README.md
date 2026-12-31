# A local obstruction for two partial sides with independent exponents

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the notation of the [signed side reduction](../third-pair/README.md).
Let $x=p^k q^\ell$ for different odd primes, with the two partial
side gcds $A=p^g>1$, $B=q^h>1$. Write $M=AB$, and put
$$
  w_i=(Z_i+\sqrt2 y_i)/x>0,\qquad Z_i=\pm z_i,\qquad
  \lambda=1+\sqrt2 .
$$
Each $w_i$ has norm $-1$ by $x^2+z_i^2=2y_i^2$. Suppose that at
one place above each of $p,q$ the three orders are, respectively,
$$
                  (k-g,k,k),\qquad (\ell,\ell-h,-\ell).
$$
The other orders are their negatives by the norm, and zero away
from these primes. For $t=w_2/w_1$ assume $1<(t+t^{-1})/2<3$.

**Claim.** Under these hypotheses, for $M\le200\,000$ the equation
$$
                    z_1^2+z_2^2=x^2+z_3^2                     \tag{1}
$$
is impossible. This uses only seven roots. There is no bound on
$x,k,\ell$ or the unit exponents and no equality of the two shares
is assumed. The result applies after an independent bound on $M$.

## 1. Finite input

The two primes split in $\mathbf Z[\sqrt2]$. At the indicated places
$t$ has orders $g,-h$. Thus $t=(u+v\sqrt2)/M$ with $(u,v)=1$,
$u^2-2v^2=M^2$ and $M<u<3M$. Invert all $w_i$ and change the
chosen places if necessary so $v<0$. Inversion negates each $Z_i$.

The numerator of $t$ is totally positive with all prime orders even.
The ring is norm Euclidean and the totally positive units are the
even powers of $\lambda$. Hence this numerator is a square and
$$
 u=r^2+2s^2,\qquad v=-2rs,\qquad M=|r^2-2s^2|,
 \qquad r,s>0,\quad r\text{ odd},\quad (r,s)=1 .
$$
The resulting finite range satisfies
$$
                 r^2+2s^2 < 3\cdot200\,000.
$$
The script factors each $M$ by a sieve and retains precisely
those with two distinct prime factors. This gives 25,528 ratios.

Choose positive norm-one generators $\alpha,\beta$ with respective
denominators $p,q$ and the same orientations as $t$. For example,
write $\alpha=(a+b\sqrt2)/p$ with $a^2-2b^2=p^2$, $a>0$,
$(a,b)=1$. The script takes such a pair from the same parametrization
with denominator $p$, and checks
$$
      (u+v\sqrt2)(a-b\sqrt2)\equiv0\pmod p .
$$
Indeed the two primitive numerators each vanish in just one factor
of the split ring modulo $p$. The congruence selects the same
vanishing factor for both numerators before conjugation. Thus
$\alpha$ has order $1$ at the indicated place over $p$. The same
construction gives $\beta$ of order $-1$ at the indicated place
over $q$.

Comparing all prime orders and signs now gives, for integers $e,i,j$,
$$
 \begin{aligned}
 t &=\lambda^{2e}\alpha^g\beta^h,\\
 w_1&=\lambda^{2i+1}\alpha^{k-g}\beta^{-\ell},\qquad w_2=t w_1,\\
 w_3&=\lambda^{2j+1}\alpha^k\beta^\ell .
 \end{aligned}                                                 \tag{2}
$$
We may always take $p>q$. Swapping the primes and the corresponding
exponents in (2) amounts to replacing $(w_1,w_2)$ by
$(w_2^{-1},w_1^{-1})$ and $i$ by $-i-e-1$, keeping $t,w_3$.
This preserves (1).

## 2. Simultaneous residue conditions

At each auxiliary prime $P\nmid 2M$, work in
$\mathbf F_P[\sqrt2]$ with the relation $(\sqrt2)^2=2$,
including the split case. The script lists the norm-one group
modulo sign as powers of an element $\eta$, directly checking
coverage against all pairs of coefficients. Let $d$ be the length
of this cycle. Record the indices of
$t,\alpha,\beta,\lambda^2$ as $T,a,b,c$ modulo $d$.
For $\eta^z=X+Y\sqrt2$ put $S(z)=(X+2Y)^2$. This is the squared
rational coefficient of $\lambda\eta^z$, independent of sign.

The first and third indices of $w_i/\lambda$ and the equation (1)
after division by $x^2$ are
$$
 \begin{aligned}
 U &= a(k-g)-b\ell+ci,\qquad V=ak+b\ell+cj \pmod d,\\
 S(U)+S(U+T)&=1+S(V)\pmod P .
 \end{aligned}
$$
There is a common period $d$ in $k,\ell$ and a common period
$m=d/\gcd(d,c)$ in $i,j$. Keep all satisfying quadruples modulo
$(H,H,N,N)$, starting with $H=N=1$. At each new prime replace
$H,N$ by $\operatorname{lcm}(H,d),\operatorname{lcm}(N,m)$ and
test every lift of every surviving class. Skip primes dividing
$M$. The procedure retains exactly the residue classes compatible
with all primes used so far, including when periods have common
factors. Thus an empty set rules out every integral quadruple.

Run the [certificate](verify.py) with Python 3.9 or newer.

~~~sh
python3 research/pair-local/verify.py
~~~

The surviving ratio counts are given below. Each row also includes
ratios for which that prime had to be skipped.

| Auxiliary prime | Ratios still possible |
| ---: | ---: |
| 41 | 22,635 |
| 29 | 21,747 |
| 59 | 16,145 |
| 19 | 7,383 |
| 31 | 3,915 |
| 11 | 2,278 |
| 5 | 1,554 |
| 7 | 1,041 |
| 17 | 467 |
| 179 | 48 |
| 73 | 16 |
| 107 | 2 |
| 53 | 0 |

The final zero proves the claim. Retaining the orders in (2) is
essential to this argument. With only the ratio fixed, the
degenerate assignment $w_1=\lambda$, $w_2=w_3=\lambda t$
would satisfy (1) identically.
