# A square quotient of two Pell traces

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** This note supplies an input to the
[prime corner argument](prime-corner.md).

Write $q=3+2\sqrt2$ and $q^n=U_n+V_n\sqrt2$ for $n\ge0$.

**Lemma.** For $m>a\ge0$ there is no integer $x$ with
$U_m=U_a x^2$.

For $a=0$, odd $m$ gives $U_m\equiv3\bmod8$ by the recurrence,
and $U_{2r}=4V_r^2+1$ lies strictly between consecutive squares
for $r\ge1$. In the remaining case $b=U_a\ge3$ is odd and $x>1$
after taking absolute values. The same residue calculation forces
$m,a$ to have the same parity.

## 1. Two simultaneous Pell equations

For any positive index $r$ write
$(1+\sqrt2)^r=A_r+B_r\sqrt2$. Then
$$
          U_r=2A_r^2-(-1)^r=4B_r^2+(-1)^r.
$$
One of $U_r-1,U_r+1$ is a square, the other twice a square.
The order depends only on the parity of $r$. Put
$$
       \alpha=\sqrt{b-1}+\sqrt b,\qquad
       \beta=\sqrt{b+1}+\sqrt b.
$$
We conclude that there are positive odd integers $j,k$ with
$$
         \alpha^j+\alpha^{-j}=2x\sqrt b=\beta^k-\beta^{-k}.    \tag{1}
$$
In detail, for $\epsilon=\pm1$ write $b+\epsilon=d u^2$,
$bx^2+\epsilon=d v^2$, with $d=1$ or 2. Put
$\rho=u\sqrt d+\sqrt b$, $w=v\sqrt d+x\sqrt b$.
Multiplication by $\rho^{\pm2}$ preserves the form
$V\sqrt d+X\sqrt b$ with $V,X$ integral and
$dV^2-bX^2=\epsilon$. All elements reached from $w$ have $X$ odd.
Indeed $x$ is odd and the diagonal coefficients of the
multiplication matrix are $2b+\epsilon$, the off-diagonal ones
even. For any positive element $w'$ reached this way,
$2X\sqrt b=w'-\epsilon/w'$. Since $|X|\ge1$, this excludes
$1/\rho<w'<\rho$. Reducing $w$ by
$\rho^2$ into $[1/\rho,\rho)$ must therefore give $1/\rho$,
so $w$ is a positive odd power of $\rho$. This proves (1).

At $j=k=1$ both sides equal $2\sqrt b$. For any larger common
exponent $j$ the difference $\beta^j-\alpha^j$ has increased
and $\alpha^{-j}+\beta^{-j}$ has decreased. Both sides of (1)
strictly increase in their own exponent. Thus $j>k$.
Modulo $b$ the binomial expansions of the $\sqrt b$ coefficients
give
$$
               x\equiv(-1)^{(j-1)/2}j\equiv k\pmod b .
$$
One of $j+k,j-k$ is divisible by $2b$, hence $j>b$.

## 2. A uniform reduction to 23 small traces

From (1), with $\Lambda=k\log\beta-j\log\alpha$, we have
$$
 0<\Lambda=\log(1+\alpha^{-2j})-\log(1-\beta^{-2k})
                   <3\alpha^{-2j}.                            \tag{2}
$$
Use [Baker–Wüstholz][BW] on $2\Lambda$ with the
[constants and height convention here](sieve.md#2-the-exponent-bound).
The units $\alpha^2,\beta^2$ are in the compositum of
$\mathbb Q(\sqrt b)$ and $\mathbb Q(\sqrt{2b})$, of degree
at most four. Each has conjugates among itself and its reciprocal.
The coefficient height is at most $\log j$ and the modified
heights are bounded by $4\log\alpha,4\log\beta$. The theorem
constant is at most $18\cdot6\cdot 8\cdot128^4\log16<7\cdot10^{11}$.
Since $\log(2\Lambda)<-j\log\alpha$ we obtain
$$
                  j<2\cdot10^{13}\log\beta\log j.
$$
Here $\beta<b^2<j^2$ and $j/(\log j)^2$ increases for $j>8$.
Evaluation at $10^{18}$ gives $b<j<10^{18}$. By the recurrence
$U_{24}=1180872205318713601$, so $1\le a\le23$.

For each such $a$, the code below verifies by the recurrence
in (1) that $j<31$ gives only $x=1$. It also certifies coprime
integers $h,f$ with
$$
 0<h<f,\qquad 10^{19}\le f<10^{24},\qquad
             |f\log\alpha-h\log\beta|<1.01\cdot10^{-18}.
$$
Consequently for $j\ge31$,
$$
 0<|fk-jh|\log\beta
 \le f\Lambda+j|f\log\alpha-h\log\beta|
 <3\cdot10^{24}\alpha^{-62}+1.01 .
$$
Since $\alpha>3$, the right side is below $1.1$, whereas $\log\beta\ge\log(2+\sqrt3)>1.3$.
The integer $fk-jh$ is nonzero since $0<j<f$. This is a contradiction.

## 3. Reproducible integer certificate

All logarithms in the code are scaled by $P=10^{100}$. Two
integer square roots and fewer than 40 halvings approximate the
argument divided by a power of two within $42/P$. Use
$\log u=2\sum_{i\ge0}w^{2i+1}/(2i+1)$ for $w=(u-1)/(u+1)$
and $1\le u\le2$. The omitted tail at $i=120$ is less than
$3\cdot3^{-241}$. Truncations in $w,w^2$ cost at most $1/P,3/P$.
The error in each successive odd power increases by at most
$4/P$, hence each term costs at most $500/P$ including division.
Allowing for the multiple of $\log 2$ gives error below $10^{-90}$
in either unscaled logarithm. Thus the checked error below
$10^{-18}$ implies true error below $1.01\cdot10^{-18}$.

~~~python
from math import gcd,isqrt
P = 10**100

def root(n):
    return isqrt(P*P*n)

def series(s,t):
    w = s*P//t
    w2 = w*w//P
    term, total = w, 0
    for i in range(120):
        total += term//(2*i+1)
        term = term*w2//P
    return 2*total

def log_scaled(y):
    i = 0
    while y >= 2*P:
        y //= 2
        i += 1
    return series(y-P, y+P) + i*series(1,3)

def initial(b, sign):
    u,v = 1,4*b+3*sign
    for j in range(1,31,2):
        yield u
        u,v = v,(4*b+2*sign)*v-u

c,b = 1,3
while b < 10**18:
    assert set(initial(b,-1)) & set(initial(b,1)) == {1}
    A = log_scaled(root(b-1)+root(b))
    B = log_scaled(root(b+1)+root(b))
    r,s = A,B
    u,v,h,f = 0,1,1,0
    while f < 10**19:
        t,r = divmod(r,s)
        r,s = s,r
        u,v,h,f = h,f,u+t*h,v+t*f
    assert 0 < h < f < 10**24 and gcd(h,f) == 1
    assert abs(f*A-h*B) < P//10**18
    c,b = b,6*b-c
print(b)
~~~

The output is `1180872205318713601`, with no failed assertion.
The divisions after the two logarithm computations simply select
a continued fraction convergent. Only the checked inequalities matter.

[BW]: https://doi.org/10.1515/crll.1993.442.19
