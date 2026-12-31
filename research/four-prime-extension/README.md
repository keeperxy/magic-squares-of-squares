# A balanced edge with edge index on the second axis

**Proposed computer-assisted proof, 2026-12-31. AI-generated and
unrefereed.** This gives a separate certificate for agreeing axial
signs, including composite blocks with coherent signs. See §6
for Christian's complementary results.

## Setting and statement

Use the [one-balanced convention](../one-balanced/bounds.md#1-indexing-the-comparisons)
for a primitive grid of nine distinct positive squares with center $e^2$.
The balanced power $P=p^k\parallel e$ omits the edge $d$. The three
occupied full directions have a common parity $\epsilon$ and may have
any number of primes. Assume $m=1$ and $z=c$. Thus the balanced row is
the restriction of the full row indexed by $c$. Suppose the missing
full direction has **opposite** edge signs. With leading sign positive
it is $(1,-\epsilon,\eta,-\eta)$ for some $\eta=\pm1$, and the rows are
$$
\begin{array}{c|c}
 \text{block} & \text{row}\\ \hline
 \text{missing} & (1,-\epsilon,\eta,-\eta)\\
 Q_a & (1,\epsilon,-\eta,-\eta)\\
 Q_b & (1,\epsilon,\eta,\eta)\\
 N=Q_c & (1,-\epsilon,-\eta,\eta)\\
 P & (1,-\epsilon,-\eta,0)
\end{array}
$$
up to the sign of each row. Let $L_b$ be the product of the two outer
root gcds at midpoints $1\pm a$. On $a,c,d$ the blocks $Q_a,Q_b$ are
nonmatching, while $N$ and the missing direction are matching.
This is the axis on which [the deficient endpoint argument](../hadamard/endpoint-axis.md)
does not apply. The [corner index case](../hadamard/edge-corner.md)
$z=a,b$ was treated there; $z=c$ gives different exponents.

Assume $L_b$ is square. Let $h$ be the rational root with
$h^2=R_a-(R_c-R_d)/2$ when $\eta=1$, and $h^2=R_a+(R_c-R_d)/2$ when
$\eta=-1$, where $R_j=\Re Z_j^2$. It exists by the
[product identity](../hadamard/midpoint-axis.md#1-splitting-the-contribution-of-the-exceptional-prime),
which does not use fullness. Assume $N$ is a prime power. We call the
residues of $h/Z_a$ at the Gaussian poles of $Z_a$ above $p$ and
above $N$ the **axial signs** at $P$ and $N$. Both are $\pm1$ by §3.

**Theorem.** If the axial signs at $P$ and $N$ agree, then $L_b$ is
nonsquare. Equivalently, a square $L_b$ forces opposite axial signs
at the balanced prime and at $N$. The nonmatching blocks $Q_a,Q_b$ are
unrestricted, and so are all exponents.

The hypothesis on $N$ is only used to choose the sign of $h$ at all
poles of $\rho$ at once. A composite $N$ with a common axial sign at
all its primes works as well.

**Consequence for four distinct center primes of width one.** Let the
single balanced row omit an edge with edge index $z=c$, so the other
three primes are full. On the axis where the missing direction has
equal edge signs, $L_b$ is nonsquare by
[the deficient endpoint result](../hadamard/endpoint-axis.md). On the
other axis, the certificate below handles agreeing signs. The
proofs linked in §6 cover both signs for four primes. The
balanced corner and the edge with corner index are already settled
on both axes, see [the omitted corner](../hadamard/nonmatching-slot.md#the-second-axis-at-a-balanced-corner)
and [the corner index](../hadamard/edge-corner.md).

## 1. Phases and vertices

Write $\beta_1,\beta_2,\rho,\lambda$ for the phases of $Q_a,Q_b,N,P$.
Each phase is $\alpha/\bar\alpha$ for a primitive Gaussian parameter
$\alpha$ of the block with odd real part and even imaginary part.
In particular every phase is $1\bmod 4$. Here $\lambda$ comes from a
power of a single Gaussian prime above $p$, and $\rho$ from one above
the prime of $N$.

First let $\eta=1$. As in [the axial bound](../hadamard/axial-poles.md#1-both-configurations)
put
$$
 u=Z_aZ_b^{-\epsilon}Z_c/Z_d,\quad x=Z_aZ_b^{-\epsilon}Z_d/Z_c,\quad
 v_0=Z_aZ_b^{\epsilon}Z_cZ_d,\quad w_0=Z_aZ_b^{\epsilon}/(Z_cZ_d),
$$
with $(v,w)=(v_0,w_0)$ for $\epsilon=1$ and $(-w_0,-v_0)$ otherwise.
A row $s$ contributes to $u,x$ with exponents
$s_a-\epsilon s_b\pm(s_c-s_d)$. With the table these are
$$
\begin{array}{c|ccccc}
 & \text{missing} & Q_a & Q_b & N & P\\ \hline
 u & 4 & 0 & 0 & 0 & 1\\
 x & 0 & 0 & 0 & 4 & 3
\end{array}
$$
The missing direction is absent. Choosing the Gaussian primes so the
signs are positive,
$$
          u=\lambda,\qquad x=\rho^4\lambda^3 .                    \tag{1}
$$
The balanced row contributes $r_a+\epsilon r_b=0$ to $vw=Z_a^2Z_b^{2\epsilon}$.
Hence $f=1/(vw)=(\beta_1\beta_2)^{-4}$ up to orientation, and $f$ is
a unit at every place above $p$ or $N$. The rows of $P$ and $N$ have
sign $+1$ at $a$, so $\lambda$ and $\rho$ occur in $Z_a$ with exponent
one. Hence the poles of $\lambda$ and $\rho$ are poles of $Z_a$.

For $\eta=-1$ negate $b$ and exchange $c,d$. This preserves the axis,
reverses the parity and moves the deficient slot to $c$. The missing
row becomes $(1,-\epsilon',1,-1)$ with $\epsilon'=-\epsilon$, and the
same computation gives (1) again. The root $h$ in the statement is the
root $h^2=R_a-(R_c-R_d)/2$ in the new coordinates. Nothing below
depends on which endpoint is deficient.

## 2. Bounded functions

By [the quartic elimination](../hadamard/axial-bound.md#1-a-quartic-equation),
$T=h/Z_a$ satisfies
$$
 T^2=\frac{x^2+f}{x(u+x)},\qquad x^2ET^4-xLT^2+(ux^3+1)^2=0,
$$
with
$$
\begin{aligned}
 E&=u^2x^2(u+x)^2-(u-x)^2,\\
 L&=2u^2x^5+2u^3x^4-x^3+5ux^2-u^2x+u^3,\\
 D&=(4u^4+1)x^4+6u^2x^2+u^4+4 .
\end{aligned}
$$
Here $x\ne u$ and $ux^3\ne-1$ by the support of $\rho$, and $T\ne0$.
As in [the $(1,-3)$ calculation](../hadamard/split-y-13.md#1-four-vertices-and-three-auxiliary-functions)
the Gaussian rationals
$$
 y=\frac{2xET^2-L}{x-u},\qquad Z=\frac{ux^3+1}{T},\qquad
 W=\frac{y-(x-u)^2}{T}
$$
satisfy
$$
\begin{aligned}
 y^2&=D,\qquad Z^2=\tfrac{x}{2}\big(L-(x-u)y\big),\\
 W^2&=4u^5x^3+4u^4x^4-2u^3x+10u^2x^2-2ux^3+2uxy+2x^4-2x^2y .
\end{aligned}                                                    \tag{2}
$$
The nonmatching blocks have been eliminated. Put
$$
 Y=\frac{y}{x^2},\qquad S=\frac{Z}{ux^3}=\frac{1+1/(ux^3)}{T},\qquad
 V=\frac{W}{x^2}=\frac{(Y-(1-u/x)^2)S}{1+1/(ux^3)} .
$$
With $z=1/x$, (2) gives
$$
\begin{aligned}
 Y^2&=4u^4+1+6u^2z^2+(u^4+4)z^4,\\
 S^2&=1+uz+\frac{-z^2+5uz^3-u^2z^4+u^3z^5-(1-uz)Yz^2}{2u^2}.
\end{aligned}                                                    \tag{3}
$$
Since $|u|=|x|=1$, (2) gives $|y|^2\le16$, $|Z|^2\le(12+8)/2$ and
$|W|^2\le40$. Hence
$$
                 |Y|\le4,\qquad |S|\le4,\qquad |V|\le7 .          \tag{4}
$$

**Integrality.** At an odd place where $u,x$ are units, (2) shows
that $y,Z,W$ are integral, so $Y,S,V$ are. This covers every odd
place except the four places above $p$ and $N$. At the **zero of
$\lambda$**, $u$ and $x$ have orders $k$ and $3k$. Every term of
$L$ and $(x-u)y$ has order at least $k$, so $Z$ has order at least
$2k$. Likewise each term of $W^2$ has order at least $4k$. Thus
$$
 \lambda^6Y,\qquad \lambda^8S,\qquad \lambda^4V
$$
are integral there. At the **zero of $\rho$**, $x$ has order
$4k_N$ with $N=q^{k_N}$ and $u$ is a unit. Then $Z$ and $W$ have
order at least $2k_N$, and
$$
 \rho^8Y,\qquad \rho^{10}S,\qquad \rho^6V
$$
are integral there.

**At two.** All phases are $1\bmod4$, so $u\equiv x\equiv1\bmod4$.
Then $Y^2\equiv4+1+6+5\equiv0\bmod8$ by (3). Next
$L\equiv2+2+(-x^3+5ux^2-u^2x+u^3)\equiv0\bmod8$, since with
$u=x+4g$ the bracket is $4x^3+24gx^2\bmod8$. Also $(x-u)y\equiv0\bmod8$.
Hence $2S^2u^2x^5=L-(x-u)y\equiv0\bmod8$. The terms of $W^2$ free
of $y$ sum to $0\bmod4$, and $2xy(u-x)\equiv0\bmod 16$. Thus
$Y,S,V$ are integral and divisible by $1+\mathrm i$.

## 3. Branches at the two poles

**Pole of $\rho$.** Here $x$ has a pole while $u,f$ are units, so
$T^2\equiv1$. Choose the sign of $h$ so that $T\equiv1$, i.e. the
axial sign at $N$ is $+1$. Then $S\equiv1$. Keep $Y$ formal with its
monic equation (3), as $4u^4+1$ need not be a square.

**Pole of $\lambda$.** Put $s=1/\lambda$. Then $u=s^{-1}$ and
$z=\rho^{-4}s^3$, while $\rho$ and $f$ are units. Hence
$u/x$ and $f/x^2$ have orders $2k$ and $6k$, and $T^2\equiv1$.
Write $T\equiv\sigma$ with $\sigma=\pm1$, the axial sign at $P$.
Then $S\equiv\sigma$ as well. By (3),
$$
 Y^2/(4u^4)=1+\tfrac14s^4+\tfrac32\rho^{-8}s^8
             +\tfrac14\rho^{-16}s^{12}+\rho^{-16}s^{16},
$$
so $Y/(2\lambda^2)\equiv\xi$ for a sign $\xi=\pm1$. The expansion of
$S^2$ in (3) has constant term one and only positive powers of $s$.
The hypothesis of the theorem is $\sigma=1$. Both values of $\xi$
are treated.

Each square root is expanded by the binomial series about its residue
sign. The coefficients are Laurent polynomials in $\rho$ or $\lambda$
over $\mathbf Z[1/2]$, the series converge at the actual place, and
the residue sign identifies the actual root because $p$ and $q$ are
odd.

## 4. The certificate

For $\xi=\pm1$, [certificate.json](certificate.json) lists rows
$[i,j,m,c]$ with
$$
 H=\sum c\,\lambda^i\rho^j B_m,\qquad (B_0,B_1,B_2,B_3)=(1,Y,S,V).
$$
All $i$ are even and all $j$ are divisible by four, so by (1)
$H$ is a polynomial in $u^{\pm2}$ and $x/u^3$, and the choice of
orientation plays no further role. Each certificate has 103 terms with
$0\le i\le20$, $0\le j\le32$ and
$$
       i\ge(0,6,8,4)_m,\qquad j\ge(0,8,10,6)_m .                  \tag{5}
$$
The [verifier](verify.py) checks the following.

1. At the pole of $\lambda$, with $\sigma=1$ and the given $\xi$,
   all coefficients of $s^n$ with $n<4$ vanish identically as
   Laurent polynomials in $\rho$.
2. At the pole of $\rho$, with $S\equiv1$ and $Y$ formal, all
   coefficients of negative powers of $1/\rho$ vanish, separately in
   both components $1,Y$.
3. The coefficients $c$ with $m=0$ have odd sum.
4. The weighted sum $\sum|c|\,(1,4,4,7)_m$ equals $4812942$.

The expansions are derived from the original polynomials $D$ and $L$.

**Consequences.** By (5) and §2, $H$ is integral at both zeros and at
every other odd place. By check 2 it is integral at the pole of $\rho$.
By check 1 it is divisible by the fourth power of the Gaussian prime
power giving the pole of $\lambda$. At two, the phase factors $\lambda,\rho$ are
units and $Y,S,V$ vanish modulo $1+\mathrm i$, so check 3 makes $H$ a unit
there. Hence $H$ is a nonzero Gaussian integer and
$$
          P^2\le|H|\le 4812942,\qquad P\le2193 .                  \tag{6}
$$
The upper bound uses (4) and $|\lambda|=|\rho|=1$.

## 5. Conclusion for agreeing signs

By [the quartic matching theorem](../one-balanced/edge.md#1-statement)
$p\equiv1\bmod8$ and $2$ is a fourth power modulo $p$, so $p\ge73$.
For $k\ge2$ this gives $P\ge5329$, contradicting (6). For $k=1$ the
[odd exponent sieve](../one-balanced/sieve.md#5-completed-calculation)
gives $P>10^9$; its run with norm limit 42025 already covers (6).
This proves the theorem.

## 6. Both signs for four primes

Christian (keeperxy) proved the corresponding nonsquare result
for **both** axial signs in the four-prime setting. His
[edge-index argument](https://github.com/keeperxy/magic-squares-of-squares/blob/4d42b4908591a0a156dc017c021f4a3cce41f078/research/hadamard/edge-index.md)
for $m=1$ uses the two conjugate expansions. His proofs for $m=3$
treat [opposite missing edge signs](https://github.com/keeperxy/magic-squares-of-squares/blob/54475d883125ec21257f90e0fc6f3336232daabd/research/hadamard/edge-three.md)
and [equal missing edge signs](https://github.com/keeperxy/magic-squares-of-squares/blob/5dd8b1cdaa78e6d7f46ab3d61dd107ca2e565977/research/hadamard/equal-edge.md)
separately. These are unrefereed external proofs. The certificate
above for a coherent sign is independent of them.

## 7. Reproduction

From the repository root, with assertions enabled using the Python
standard library.

~~~sh
python3 -B research/four-prime-extension/verify.py
~~~

~~~text
xi=-1 terms=103 bound=4812942 P<=2193
xi=+1 terms=103 bound=4812942 P<=2193
~~~

The small odd range uses the existing sieve with python-flint 0.9.0:

~~~sh
(cd research/one-balanced && python3 -B sieve.py 42025)
~~~

~~~text
norm limit 42025 after preliminary filters 13 survivors [0, 0]
~~~

The certificate was found by exact linear algebra over $\mathbf Q$ on
the coefficient conditions of checks 1–2 for each class of exponents
modulo $(2,4)$, followed by saturation and LLL. The search code is
not needed for verification.
