# Both shares on a common side are small

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $x=p^k q^\ell$ be one of the two largest coefficient corners of
a primitive magic square of nine distinct positive squares, where
$p,q$ are distinct primes. Suppose the progression gcd on one side
is $G=p^gq^h$ with $g,h>0$.

**Theorem.** At every height,
$$
             \boxed{\max(g/k,h/\ell)<1/5,\qquad
                    \min(g/k,h/\ell)<1/20.}
$$
In particular $k+\ell\ge27$. This excludes $(k,\ell)=(21,2)$
and, more generally, all cases with either exponent at most five.

The second inequality is the [twentieth bound](../side-twentieths.md).
Order the primes so that $k/g\ge\ell/h$. Write
$$
 P=p^g,\quad Q=q^h,\quad r=\ell/h-1,\quad \delta=\min(1,r).
$$
We know $k>20g$, $r>0$ and
$$
          M=\gcd(G,x/G)=P Q^\delta>20\,000                  \tag{1}
$$
by the [small-support theorem](../small-support.md).
We will exclude $0<r\le4$ without any upper bound on $k/g$.
The two parts of the proof are a norm estimate connecting the
prime powers and four Laurent forms. At $p$ we kill whole
coefficients in one variable as algebraic functions of the other.

## 1. A norm relating the two prime powers

Use $w_i,w_j,w_t,z,v,d$ from [§1 of the twentieth bound](../side-twentieths.md#1-choosing-the-two-parameters)
with the primes in the order just chosen. Thus
$$
 z=(w_t/w_i)^2,\quad v=w_t^{-2},\quad d=zv=w_i^{-2}.
$$
At the selected poles of $w_t$ the orders of $z,v$ are respectively
$(2g,2(k-g))$ above $p$ and $(2h,2rh)$ above $q$.
Also $w_i$ has a pole at each of the two places and $w_j$ has
a zero at the first and a pole at the second.

Put $u=1/(w_iw_j)$. This is a norm-one unit away from $q$,
of order $2\ell$ at the selected place over $q$.
By the first radical in the [table of squares](../side-twentieths.md#1-choosing-the-two-parameters),
$$
   (u-d/u)^2=Y_1^2=1+c z+\beta d+(1+c/z)d^2,
$$
where $(c,\beta)=(-1,4)$ in case D and $(1,-8)$ in case S.
Indeed $u-d/u=(w_j^{-1}-w_j)/w_i$.
Consequently
$$
         A=u^2-1-cz=(\beta+2)d+d^2(1+c/z-u^{-2}).
$$
At the selected place over $p$, the first term has order $2k$
and the second has greater order. Here $\beta+2=\pm6$ is a
unit since the primes of $x$ are $\pm1\bmod8$.
The conjugate $\bar A=u^{-2}-1-c/z$ has order $-2g$.
At the selected place over $q$, $A,\bar A$ have orders
$0,-4\ell$ respectively. Thus $q^{4\ell}A\bar A$ is a nonzero
integer divisible by $p^{2(k-g)}$.

Each of $u^2,z,u^2/z$ and its inverse is below $100$ in the
positive real embedding since $w_a^{\pm1}<\sqrt{10}$ and
$u^2/z=(w_jw_t)^{-2}$. Expansion of $A\bar A$ bounds it in
absolute value by $3+3\cdot101<400$. Hence
$$
             P^{19}<p^{k-g}<20 q^{2\ell}=20Q^{2(1+r)} .      \tag{2}
$$

## 2. Four forms and two sign rules

Use the four radicals and the reflection rule of
[§§1–2 of the twentieth bound](../side-twentieths.md#2-rational-laurent-forms).
This time choose the four signs positive at **$q$**.
At $p$ their signs $\eta$ satisfy $\eta_1=-\eta_2$ and the
other two signs are unrestricted. All products are allowed.

For $m=6,\ b=3$ we use
$$
 H=z^{-m}v^{-b}F,\qquad
 F=\sum_{A,i,j}C_{A,i,j}z^iv^jY_A,\qquad Y_A=\prod_{a\in A}Y_a.
$$
Here $A$ denotes a subset of $\{1,2,3,4\}$. For $a=|A|$,
the coefficient at $(A,2m-a-i,2b-a-j)$ is
$(-1)^{|A\cap\{1,3\}|} C_{A,i,j}$. All indices are nonnegative.
Reflection makes $H$ rational and integral away from $p,q$.

There are two forms for each of D and S. For all four,
the [real estimate](../side-twentieths.md#4-real-bounds-and-verification)
gives
$$
                             |H|<10^{24}.                     \tag{3}
$$

### The unbounded slope at $p$

We claim that $[v^j]F$ vanishes identically for $0\le j<b$,
with every possible choice of the signs at $p$.
To check this by finite arithmetic, put
$$
 D_a=1+c_a z,\qquad D_*=D_1D_3D_4
$$
with $c_a$ as in the [radical table](../side-twentieths.md#1-choosing-the-two-parameters).
In particular $D_1=D_2$. Group the products $Y_A$ by the three
bits
$$
    \nu=(|A\cap\{1,2\}|\bmod2,\ [3\in A],\ [4\in A]).
$$
Take the signs $(+,-,+,+)$ first. Another allowed sign choice
multiplies the entire group by $\eta_1^{\nu_1}\eta_3^{\nu_2}\eta_4^{\nu_3}$.

For each group the coefficient of $v^j$ is
$$
       \frac{\sqrt{D_1^{\nu_1}D_3^{\nu_2}D_4^{\nu_3}}}{D_*^j}
                   T_j(z),\qquad \deg T_j\le 2m+4j .         \tag{4}
$$
Indeed factor $\sqrt{D_a}$ out of each radical, then expand
$$
 \sqrt{1+\big(b_a z v+(c_a z+z^2)v^2\big)/D_a}.
$$
A contribution to order $j$ uses at most $j$ denominators and
has numerator degree at most $j$ before clearing them.
Multiplication by $D_*^j$ adds at most $3j$ to the degree.
The extra $D_1$ when both first radicals occur fits in the degree
allowance $2m$ because $i\le2m-|A|$. This proves (4).

The verifier checks zero coefficients through $z^{2m+4(b-1)}$
for each group and each $j<b$. The prefactor of $T_j$ in (4)
has constant term one, so $T_j=0$. It follows that
$\operatorname{ord}_p H\ge-2mg$.

Moreover for each allowed $\eta$ the two integers $[z^0v^b]F$
of the two forms have gcd supported on $2,3,5$.
At least one is a unit at $p$. For that form, $F/v^b$ has
nonzero reduction at the chosen prime since $z,v$ both have
positive order. Thus **at least one of the two $H$ is nonzero**.

### The bounded slope at $q$

Take all radical signs positive. The verifier checks the vanishing
of $[z^iv^j]F$ for
$$
             i<\max\{m+1,\ m+6+b-j,\ m+8+4(b-j)\}.           \tag{5}
$$
Only $j\le2b+2m$ needs checking. Indeed $[z^i]F$ has degree
at most $2b+2i$ in $v$ by the radical equations and the support
of $F$. Thus no $i\le m$ can occur later, and the first entry
of the maximum in (5) then suffices.

Let $L$ be affine on each of $[0,1]$ and $[1,4]$, with
$L(0)=1,\ L(1)=6,\ L(4)=8$. Every surviving term satisfies
$$
                  (i-m)+r(j-b)\ge L(r)
$$
by (5) at the three endpoints and linearity in between.
The expansions converge with integral coefficients at these
odd primes. Hence $\operatorname{ord}_q H\ge 2hL(r)$.

## 3. Contradiction

For a nonzero form the two orders give
$$
                     |H|\ge Q^{2L(r)}P^{-12}.
$$
We show that this exceeds $M^6$. Put
$D_0=20\,000^{19}/20$. Equations (1) and (2) give
$Q^{19\delta+2(1+r)}>D_0$. Define
$$
                 E(r)=19(2L(r)-6\delta)-36(1+r).
$$
At $r=0,1,4$ the respective values of $E(r)$ are $2,42,10$,
whereas $19\delta+2(1+r)$ has values $2,23,29$. Thus
$E(r)\ge(10/29)(19\delta+2(1+r))$ throughout, by linearity.
Since $D_0^{10}>20^{18\cdot29}$ we obtain
$$
 Q^{19(2L(r)-6\delta)}
      =Q^{E(r)+36(1+r)}
      >20^{18}Q^{36(1+r)}>P^{19\cdot18}
$$
by (2). Taking nineteenth roots gives $Q^{2L(r)}P^{-12}>M^6$.
But $M^6>20\,000^6>10^{24}$, contradicting (3).

## 4. Verification

Run [the verifier](verify.py) from the repository root using
Python 3.8 or later.

~~~sh
python3 -B research/partial-double-support/side-slopes/verify.py
~~~

Each block in [the coefficient file](forms.txt) begins with D
or S. A line gives the digits of $A$ (a dash for the empty
subset), then $i$, then the coefficients in increasing order of
$j$ starting at zero. Include the reflected terms, counting a
fixed term only once. All unlisted coefficients are zero.

The verifier substitutes $z=8u$ and expands each square root
by the integer binomial series for $\sqrt{1+4W}$ in a finite
rectangle containing the required indices at both primes.
It computes (3) by exact integer arithmetic. In lexicographic
order of the permitted sign tuples with $+$ before $-$ the
gcds of the leading coefficients are

| Case | Gcds |
|---|---|
| D | 60, 4, 4, 4, 12, 4, 20, 4 |
| S | 4, 4, 4, 4, 4, 4, 4, 4 |

For construction we first took the integer kernels for (4)
separately in each group. We imposed (5) on their sum, reduced
the resulting lattice with real size weights and selected two
short vectors per case. Only the explicit forms and the exact
coefficient checks enter the proof.
