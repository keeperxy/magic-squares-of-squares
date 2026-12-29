# The bounded separation case in the Pell calculation

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** This note completes the [square-value theorem](pell.md)
for $1\le t\le100$. No bounds on the original corner or center are
assumed.

## 1. An explicit unit for each separation

Recall $q=3+2\sqrt2$, $Q=q^m$, $R=q^t$, $\sigma=\pm1$,
$m>4t$ and (3) of the [main calculation](pell.md#1-the-middle-range).
Take
$$
 d=\sqrt{R^2+\sigma}>0,\quad
 \rho=\begin{cases}1&\sigma=1,\\ \mathrm i&\sigma=-1,\end{cases}
 \quad h=\frac{d}{2\sqrt2 R},\quad
 W=Z+h(Q+\rho R/Q).
$$
We will bound the height of $W$ after removing a power of
$$
 \gamma=\frac{R+d}{R^{-1}+\rho d/R}.
$$
Both numerator and denominator are algebraic units, since changing
$d$ to $-d$ in each gives a product $-\sigma$ and all factors are
algebraic integers. In the chosen embedding
$R<|\gamma|<4R$. Indeed for $\sigma=-1$ the denominator has
modulus one, and for $\sigma=1$ it lies between 1 and $3/2$.
Put
$$
 b=\left\lfloor\frac{\log Q}{\log|\gamma|}\right\rfloor,\qquad
 W_0=W\gamma^{-b}.
$$
Thus $0\le b\le m$ and $Q/(4R)<|\gamma|^b\le Q$.

Here are details on the conjugates in $K=\mathbb Q(\sqrt2,\rho,d)$,
of degree at most eight. In every embedding there is a sign
$\kappa=\pm1$ for which the image of $\gamma$ has modulus
$|\gamma|^\kappa$ and the image of $W$ is
$Z+\kappa h Q+\theta hR/Q$ with $|\theta|=1$.

* If the embedding fixes $q$, write $d\mapsto\epsilon d$,
  $\rho\mapsto\delta\rho$, with $\epsilon,\delta=\pm1$ and
  $\delta=1$ if $\sigma=1$. Take $\kappa=\epsilon$.
  For $\sigma=-1$ both choices in the denominator have modulus
  one. For $\sigma=1$ both numerator and denominator invert
  up to sign when $\epsilon=-1$.
* Otherwise $R\mapsto R^{-1}$ and $d\mapsto\epsilon\rho d/R$.
  With the same notation for $\delta$, take $\kappa=-\epsilon\delta\sigma$.
  Indeed the image of $h$ is $-\epsilon\rho Rh$, and that of
  $\gamma$ is
  $$
           \frac{R^{-1}+\epsilon\rho d/R}{R+\epsilon\delta\sigma d}.
  $$
  This gives the asserted modulus in both cases.

Thus the image of $W$ has magnitude at most $3Q$ when
$\kappa=1$ and at most $2R^2/Q$ otherwise by $|Z-hQ|\le R^2/Q$.
Every conjugate of $W_0$ has magnitude at most $12R^2$.
Also $4W_0$ is an algebraic integer.

## 2. The exponent bound

The number
$$
 B=\frac{W_0}{2h}\gamma^b q^{-m}=\frac{W}{2hQ}
$$
satisfies $0<|B-1|\le 3R^2/Q^2$. Nonvanishing of the difference
is immediate from its imaginary part for $\sigma=-1$. For
$\sigma=1$, equality would give $Z=h(Q-R/Q)$, whereas
$$
       Z^2-h^2(Q-R/Q)^2=\frac{6-R^2-R^{-2}+2R+2/R}{8}<0 .
$$
Thus the principal logarithm satisfies
$0<|\log B|\le6R^2/Q^2$ and $\log|\log B|<-m$, using $m>4t$.
It is an integer linear form in principal logarithms of
$W_0/(2h),\gamma,q,-1$ with coefficients of magnitude at
most $4m$, since the last logarithm corrects for whole turns.
Omit any zero terms.

Use the [Baker–Wüstholz theorem][BW] in the formulation of
[Wüstholz, *One Century of Logarithmic Forms*, §5, pp. 5–6][W].
For $s\le4$ logarithms, field degree $D\le8$, its constant
$$
        18(s+1)!\,s^{s+1}(32D)^{s+2}\log(2sD)
$$
is below $3\cdot10^{21}$. Each modified height is below $10^5$.
For detail, with absolute logarithmic Weil height the bounds
on conjugates and the integral multiples give
$$
 H(W_0)\le\log(48R^2),\quad H(2h)\le\log(4R),\quad
 H(\gamma)\le\log(4R).
$$
Here $2(2h)$ is integral. Use the sum of the first two bounds
for $W_0/(2h)$, $\log R<200$, and
$|\log\alpha|\le D H(\alpha)+\pi$ for a principal logarithm.
These estimates also allow the factor $D$ for relative height.
The modified height of the coefficient vector is at most
$\log(4m)$. Consequently
$$
                  m<3\cdot10^{41}\log(4m),\qquad m<10^{45}.
$$
The second bound follows by monotonicity of $m/\log(4m)$
and $\log(4\cdot10^{45})<106$.

## 3. Exact residue lifting

For an odd prime $p$, let $h_p$ be the first positive index
with $V_{h_p}=0\bmod p$. It exists by $p+1$ since $q$ is a
norm-one unit modulo $p$ and its order divides $p-1$ or $p+1$
according as 2 is split or inert. Then $q^{h_p}=\pm1\bmod p$,
so shifting $m$ by $h_p$ preserves
$$
                    1+V_m^2+\sigma V_m V_{m-2t}\pmod p.
$$
Start with all classes modulo one for every $t,\sigma$.
At each enlargement of the modulus lift all classes and
filter by each newly available prime. We only discard
nonsquares. In particular zero is retained.

The following complete Python 3 calculation uses integer arithmetic.

```python
from math import isqrt, lcm

def primes_and_periods():
    for p in range(3, 30000, 2):
        if any(p % j == 0 for j in range(3, isqrt(p) + 1, 2)):
            continue
        a, b = 1, 0
        for h in range(1, p + 2):
            a, b = (3*a + 4*b) % p, (2*a + 3*b) % p
            if b == 0:
                yield p, h
                break

periods = list(primes_and_periods())
states = {(t, s): [0] for t in range(1, 101) for s in (-1, 1)}
M = 1
for j in range(2, 108):
    L = lcm(M, j)
    if L == M:
        continue
    for key, old in states.items():
        states[key] = [r + i*M for r in old for i in range(L//M)]
    for p, h in periods:
        if L % h or M % h == 0:
            continue
        squares = {i*i % p for i in range(p//2 + 1)}
        a, b = 1, 0
        V = []
        for i in range(h + 201):
            V.append(b)
            a, b = (3*a + 4*b) % p, (2*a + 3*b) % p
        for (t, s), old in states.items():
            keep = []
            for r in old:
                u = r % h
                w = V[u-2*t] if u >= 2*t else -V[2*t-u]
                if (1 + V[u]*(V[u] + s*w)) % p in squares:
                    keep.append(r)
            states[t, s] = keep
    M = L
    if j in (7, 17, 61, 64, 107):
        print(j, sum(map(len, states.values())))
print(M)
print(sum(4*t < r < 10**45 for (t, s), old in states.items() for r in old))
```

The aggregate counts at $j=7,17,61,64,107$ are respectively
$2066,1597,1597,1601,1601$. The last modulus is
$77607213796072782293863037935883766647448772800$.
It exceeds $10^{45}$, so any eligible $m$ equals its least
nonnegative residue. The final count in $4t<m<10^{45}$ is
**zero**. This completes the bounded separation case.

[BW]: https://doi.org/10.1515/crll.1993.442.19
[W]: https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5
