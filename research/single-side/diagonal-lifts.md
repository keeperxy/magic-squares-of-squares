# A single shared diagonal exceeds a hundred million

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $x=p^kq^\ell$ be one of the two largest coefficient corner
roots of a primitive magic square of nine distinct positive
integer squares, with distinct primes $p,q$. Suppose the only
nontrivial incident gcd is $G=p^g$ on the diagonal.

**Theorem.** Under these hypotheses,
$$
                            \boxed{G>10^8.}
$$
This is a lower bound on the shared power. For $g=1$ it is a
bound on $p$ itself. The computation has no input bound on
$k,q,\ell$ and uses the same two exponents and residue tables
as the [single-side proof](lifts.md).

Suppose $G<10^8$, since equality is impossible for odd $G$.
Use $w_i,w_j,w_b$ of the [diagonal calculation](../diagonal-series/README.md#1-two-ratios-supported-at-one-prime).
The index $b$ denotes the diagonal, $i$ the side matching it
over $p$. We use only $15g<k$ from the
[earlier diagonal theorem](../diagonal-series/README.md#4-the-finite-certificates)
and $p\equiv1\bmod 8$.

## 1. A height bound at this scale

For $k/g<1024$, the estimate $x<29p^{3k}/G$ from the
[diagonal factorization](../partial-diagonal/) gives
$\log x<\log29+3072\log G<60000$.
Otherwise apply the [finite-place estimate](../single-height/)
with $H=19$, valid since $\log G<19$.
In that proof $\log p\le\log G<H$ and $T=(2k-g)\log p>H$
hold in this range. All crude numerical inequalities used there
already hold for $H\ge14$, in particular $12H+23\le14H$. In §§4–6 there one may use
$$
 d\le8,\quad f=1,\quad D_0=49,\quad
 \log M=49/2+3\log49+\log19<40,\quad
 \log\Theta\le\log(110000MH)<55.
$$
Hence $\log(C(d)p^f\Theta)<65+19+55=139$. At
$T=\exp(150)/3$ we have
$\log(T/\log(500T))>143$, contradicting the upper bound of 139.
The quotient is increasing for $T\ge1$, and $\log x<3T$.
Both ranges give
$$
                         \log\log x<150.                          \tag{1}
$$

## 2. Exchange the diagonal and the matching side

Put $t=w_i/w_b,\ T=w_i/w_j$. In the earlier diagonal notation
these are $1/X,1/V$. Invert all three $w$'s if necessary to
make $t>1$. We know $t+1/t<8$, and at one place over $p$ the
orders of $t,T$ are $g,2k$ with opposite orders at the other
place. There is no further finite support. Thus in the notation
of [the side proof](lifts.md#1-short-ratios-and-two-free-exponents)
$$
          t=\alpha^g\eta^e,\qquad T=\alpha^{2k}\eta^m .
$$
Here $e$ ranges over the same short list obtained by unit
normalization. The checker includes both choices of $\alpha$.

The negative-sign table in the side proof has its diagonal
in the position called $i$ there. Feed it our triple
$(w_b,w_i,w_j)$ in place of its $(w_i,w_b,w_j)$. This changes
the two arguments to
$$
                 t'=1/t,\qquad T'=T/t .                         \tag{2}
$$
Indeed if $I,Z,J$ correspond to the squared normalized endpoints
of our $i,b,j$, the table now tests $I-(Z-J)=1$ and the two
means of $Z$ with $I,J$, exactly the required equations.
When the auxiliary prime is $q$ all three endpoints are units.
Normalizing by the endpoint on $b$ gives the zero right side
of the pole test. The same exchange works in the direct test
for larger fields, whose derivation uses only the corner equation,
the midpoint equations and integrality at the auxiliary prime.

Consequently the first cycle index becomes $-[t]$ and the
second one is
$$
                    2k[\alpha]+m[\eta]-[t].
$$
In particular the two coefficients of the *differences* of
exponents in the last step of the sieve are unchanged.
The sign field of a diagonal model is zero in the code.
This selects the shifted indices in both stages.

## 3. The certificate

From the repository root run

~~~sh
g++ -std=c++17 -O3 -fopenmp -Wall -Wextra research/single-side/lifts.cpp -o /tmp/single-line-lifts
OMP_NUM_THREADS=4 /tmp/single-line-lifts diagonal
~~~

The [checker](lifts.cpp) uses the sieve of Eratosthenes
through $10^8-1$. Since only primes $1\bmod8$ are wanted,
the generator list uses their index after integer division by
eight. The generator and unit checks from the side proof still
apply. The unadjusted value in the normalization is between
$\eta^{-1}$ and $\eta^2$, so the first numerator is at most
$17G<1.7\cdot10^9$. Multiplication uses signed 64-bit
intermediates and checks the result fits before narrowing.
The loop increment $Gp$ is below $10^{16}$.

The run gives **3,371,532** models and **11,140** surviving
base classes. The **2,106** reduced classes all satisfy
$|k_0|\le g$ and $|m_0|\le2g+4$. Each forces a divisor
exceeding $2^{217}$ of $k-k_0$, using the same
[independent primes](lifts.md#4-independent-divisors-of-the-same-difference).
But by (1)
$$
                 0<k-k_0\le k+g<\log x<e^{150}<2^{217}.
$$
This excludes every model and proves the theorem.
