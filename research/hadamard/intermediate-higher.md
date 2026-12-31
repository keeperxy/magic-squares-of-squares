# Positive indices from seven eighths

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the hypotheses and notation of
[the second intermediate axis](intermediate-other.md).

**Theorem.** The product $L_b$ is nonsquare for
$7k/8\le m<k$, equivalently $C\ge15B$ with
$B=k-m$ and $C=k+m$.

Suppose $L_b$ square. At the pole of $Z_a$ over $p$, the
[large-index proof](intermediate-high.md) already excludes
$h_\eta\sim-Z_a$. Use its coordinates and reflection for
$h_\eta\sim Z_a$.

## 1. Certificates and integral values

Each of the [eight arrays](intermediate_higher.json) specifies
a degree parameter $n=30$ and a function $f$ in the basis and
coefficient order of [the large-index proof](intermediate-high.md#3-two-certificates).
The [verifier](intermediate_higher.py) uses the same three
full-place checks and exceptional weight $u=15$ in that proof.
For every array the orders are
$$
          0,\ 0,\ 0,\ 8 .
$$
Thus $f$ is an integer, and with $H=1/h$ in the reflected
coordinates its expansion at $H=t=0$ has terms $H^i t^j$ with
$$
                i\ge0,\qquad d=15i+j\ge8 .
$$
All their coefficients have only powers of two in their denominators.
Since $C\ge15B$, such a term contributes order at least
$Ci+Bj\ge Bd$ at the indicated place over $p$.

The calculations at two and three are those of
[the first intermediate axis](steep-edge.md#3-local-calculations-at-two-and-three).
Here again $a,b,c$ are full, giving $16\mid a,b$ in $\mathbf Z_2$,
and the fourth slot has central gcd $p^B$. Take $A\equiv1\pmod4$
at two. For $\epsilon=-1$ replace $b$ by $-b$ and interchange
$p_+,p_-$ and $R_c,R_d$ in the dyadic calculation. This
preserves the eight basis entries. The sign classes in the table
refer to the resulting signs of $p_+,p_-$ relative to the roots
congruent to one modulo four. Class 1 means equal signs, class 2
opposite signs. The local calculation only uses the signed values
at two, independently of the reflection used over $p$.

For each listed sign pair the verifier checks zero modulo $2^v$
at all 210 points $a=16r,b=16s$ with $r,s\ge0$ integers and
$r+s\le19$. Since $v\le40$, the same interpolation proves
$2^v\mid f$ throughout the corresponding class. At three, all
four possible residues of every $f$ are nonzero. The same real
estimate as before, now of degree parameter 30, gives
$|f|<2^{v+T}$. Consequently
$$
                     0<|f/2^v|<2^T,\qquad p^{8B}\mid f/2^v .
$$

## 2. Extra powers of the base prime

The last column assigns pairs $(p,r)$ at a particular gap $B_0$.
It asserts an additional factor $p^r$ in $f/2^v$ whenever
$B=B_0$ and the prime is $p$. All other checks apply at every
gap and prime.

| Array | Sign class | $v$ | $T$ | $B_0$ | Extra powers $(p,r)$ |
|---|---:|---:|---:|---:|---|
| base1 | 1 | 28 | 141 | 1 | $(108649,1)$ |
| base2 | 2 | 28 | 141 | 1 | $(108649,1)$ |
| P73a | 1 | 28 | 167 | 2 | $(73,11)$ |
| P73b | 2 | 28 | 167 | 2 | $(73,11)$ |
| P89 | both | 20 | 181 | 2 | $(89,12)$ |
| P113 | both | 20 | 163 | 2 | $(113,8)$ |
| P233 | both | 20 | 176 | 2 | $(233,7),(257,6)$ |
| P281 | both | 20 | 167 | 2 | $(281,5),(337,4),(353,4)$ |

For a listed pair use the reflected polynomials $P,Q,F,M$
of [the interpolation argument](intermediate-high.md#2-interpolating-toward-the-full-direction).
Write $N=P^2-FQ^2$, $D=(P-Qz)M$, so $Df=N$.
An initial part or order here uses weights $15,1$ on $H,t$,
equivalently $-15,1$ on $h,t$.

* The initial forms of $P$ and $M$ are monomials with
  coefficients prime to $p$. The same holds for $D$, whose
  initial form is twice their product by the leading sign check.
* At weight $\operatorname{ord}(N)+j$, for integers $j\ge0$
  with $B_0 j<r$, all coefficients of $N$ are divisible by
  $p^{r-B_0j}$.

These exact checks imply the same divisibility for all coefficients
of $f$ of weight $8+j$. Indeed $\operatorname{ord}(N)=
\operatorname{ord}(D)+8$. Compare weights in $Df=N$ in increasing
order. Contributions from earlier parts of $f$ are divisible by
at least the required power by induction, since the coefficients
of $D$ are integral at $p$. Dividing the remaining part by the
initial monomial of $D$ preserves this divisibility. All these
operations precede specialization. The Laurent exponents are
bounded below separately, so only finitely many terms enter each
weight.

For $B=B_0$ the terms of weight $8+j$ therefore have order
at least $B(8+j)+\max(0,r-Bj)\ge8B+r$ after specialization.
This proves the claimed extra power.

## 3. Finishing the interval

Use base1 or base2 according to the actual sign class at two.
Then $p^{8B}<2^{141}$. Since $p\ge73$ and
$$
             2^{141}<\min(73^{24},512^{16},210000^8),
$$
only $B=1$ with $p<210000$ or $B=2$ with $p<512$ remains.
For $B=1$ the [odd-gap tests](oddgap.md) leave only 108649
up to this cutoff. For $B=2$ the [base-prime tests](intermediate-edge.md#4-two-bounds-on-the-base-prime)
give $p\equiv1\pmod8$ and $2^{(p-1)/4}\equiv1\pmod p$,
leaving precisely $73,89,113,233,257,281,337,353$.

Each remaining case occurs in the last column of the table
for its sign class. In each row the verifier checks
$p^{8B_0+r}>2^T$ for every listed pair, contradicting §1 and §2.

## 4. Reproduction

Run from the repository root with python-flint 0.9.0 and assertions
enabled.

~~~sh
python3 -B research/hadamard/intermediate_higher.py
~~~

Each line gives the label, orders at the two full types and at
the reflected full and exceptional weights, number of dyadic
evaluations and the four residues at three.

~~~
base1 [0, 0, 0, 8] 420 [1, 2, 2, 1]
base2 [0, 0, 0, 8] 420 [2, 2, 2, 1]
P73a [0, 0, 0, 8] 420 [2, 2, 1, 2]
P73b [0, 0, 0, 8] 420 [1, 1, 2, 1]
P89 [0, 0, 0, 8] 840 [2, 2, 2, 2]
P113 [0, 0, 0, 8] 840 [1, 1, 1, 2]
P233 [0, 0, 0, 8] 840 [1, 2, 2, 2]
P281 [0, 0, 0, 8] 840 [1, 2, 1, 1]
~~~

The search imposed linear conditions at the two full types,
the reflected nonmatching type and the exceptional weights.
It restricted the resulting integer lattice by congruences on
dyadic samples and on the first few weights of the Laurent
expansion. Lattice reduction used a norm from real samples.
The proof only uses the supplied arrays and the exact checks.
