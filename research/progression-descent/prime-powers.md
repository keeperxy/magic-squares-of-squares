# An effective prime-power bound and a sparse set of possible bases

**2026-12-29. Proposed AI-generated proof, unrefereed.** Use the
primitive seven positive roots of the [prime corner theorem](prime-corner.md).
The four corner squares are distinct. Here $x=p^k$ is a prime
power. No ordering of the corner roots is assumed. The proof
does not use a height bound for the full nine-square surface.

## 1. Statement

Write $q=3+2\sqrt2$, $q^n=U_n+V_n\sqrt2$. Define
$$
 h=\min\{n>0:p\mid V_n\},\qquad \nu=v_p(V_h),\qquad L=\log(10p).
$$
All logarithms are natural. We have $p\equiv\pm1\bmod8$,
$h\mid p-1$, and the following bounds.

* For the largest of the seven roots $Z$,
  $$ \log Z<10^{43}(\nu+1)L^4. $$
* If $p>10^{60}$ then $\nu$ is **even** and
  $h<10^{43}(\nu+1)L^4$. Exactly one incident progression has
  gcd greater than one, and that gcd is $p^{\nu/2}$.
  In particular $\nu=1$ implies an absolute bound
  $\log Z<10^{53}$.
* The number of primitive ordered seven-root tuples of this kind
  with $p\le P$, including **all** exponents $k$, is
  $$
           O\left(P\exp\left(-\frac{\log P}{53\log\log P}\right)\right)
           \qquad(P\to\infty).
  $$
  In particular the possible prime bases have summable reciprocals.

The prime-power case is not settled by these estimates. The
height estimate uses only real logarithmic forms. The count also
uses a $p$-adic estimate of Stewart and a uniform bound for
solutions of a multiplicative group equation.

## 2. Two primitive lines

By the [prime corner theorem](prime-corner.md) two lines are
primitive and one has gcd $p^g$ with $0<g<k$. Write $g_i$ for
the three exponents, so $\{g_i\}=\{0,0,g\}$ as a multiset.
The two primitive lines give a square root of 2 modulo $p$,
and comparing the two embeddings over $p$ gives $h$ as the order
of $q^2$ modulo either place. In particular $h\mid p-1$ and
$h>1$ since $V_1=2$.

Let $\lambda=1+\sqrt2$ and put
$$
 w_i=(z_i+\sqrt2 y_i)/x>1,\quad
 M=\max_i\log w_i,\quad R=1+M,\quad H=\log(100R).
$$
Every $w_i$ has norm $-1$. Its orders above $p$ are
$k-g_i,-(k-g_i)$, and it is a unit at other finite places.
The two primitive elements are in the same orbit under units and
conjugation. Denote their positive relative exponent by $m$ as
in [the trace argument](prime-corner.md#2-denominators-of-traces).
Thus $q^m$ is either their product or their ratio in some order,
and $m\le 2M/\log q<2R$.

The calculation there with $\eta=q^m w^2$ still applies to
these two lines. On the other side of the trace identity the
rational coordinate of the nonprimitive $w_i^2$ has denominator
exactly $p^{2(k-g)}$, which does not change on adding or
subtracting 3. Consequently $v_p(U_m)=2g$ when the nonprimitive
line is the diagonal and $v_p(V_m)=2g$ otherwise. In either case
$$
           h\mid 2m,\qquad 2g=v_p(V_{2m})=\nu+v_p(m).          \tag{1}
$$
Indeed $U_m,V_m$ are coprime. For the last equality apply the
binomial expansion at a place over $p$ to
$(q^{2h})^{2m/h}-1$. Raising a unit congruent to 1 to an
exponent prime to $p$ preserves the positive order of its
difference from 1, and raising to $p$ increases it by one.
Also $2g\log p<2m\log q\le4M$.

## 3. Aligning the three local signs

At one fixed place over $p$ replace each $w_i$ by itself or its
conjugate so that it has positive order. Write $w_i'$ for the
result, and $(s_1,s_2,s_3)=(1,1,-1)$. Then
$$
                    F=\sum_i s_i(w_i')^2=3+Y\sqrt2
$$
with $Y\in\mathbb Q$, since the rational coordinate is fixed by
the corner relation. The order of $F$ at this place is at least
$2(k-g)$, and its conjugate $6-F$ is integral there. There are
no other denominator primes. Thus $F\bar F$ is a nonzero integer
divisible by $p^{2(k-g)}$. Both real absolute values are at most
$3e^{2M}$, so
$$
            (k-g)\log p\le\log3+2M,\qquad k\log p<7R .         \tag{2}
$$

Choose a positive norm-one element $\alpha$ with orders $1,-1$
above $p$, no others, and $1\le\alpha<q$. To see existence,
$\mathbb Z[\sqrt2]$ is norm Euclidean by rounding the two
coordinates separately. Take a generator of a prime above $p$,
divide by its conjugate and adjust by a sign and a power of $q$.
Now the original positive $w_i$ have the form
$$
           w_i=\lambda q^{n_i}\alpha^{\epsilon_i(k-g_i)},
           \qquad |n_i|\le6R,\qquad\epsilon_i\in\{1,-1\}.
$$
The bound follows by taking real logs and using (2) and $p\ge7$.
The absolute logarithmic Weil height of $\alpha$ is at most
$\log(qp)<L$ since $p\alpha$ is integral.

## 4. The real sizes must be close

Use [Baker–Wüstholz][BW] with the
[constants specified here](sieve.md#2-the-exponent-bound).
For two logarithms over a field of degree at most two its constant
is below $10^{11}$, and for three below $10^{14}$. The modified
heights of $q,\alpha$ are at most $4,4L$. All integer coefficient
magnitudes below are at most $24R$, so the modified height of
the coefficient vector is at most $H$. Terms with zero logarithm
or zero coefficient can always be omitted.

Put $\Delta=M-\min_i\log w_i$. Interchange 1 and 2 as needed
so $w_1>w_2$. The equation
$$
             \sum_{i=1}^3 s_i(w_i^2+w_i^{-2})=6                \tag{3}
$$
gives $|w_1^2-w_3^2|\le 9w_2^2$. If the smallest element is $w_3$,
then $w_1^2\le6+w_3^2+w_3^{-2}\le8w_3^2$ and $\Delta<2$.
Otherwise, the nonzero logarithm $\Lambda=\log(w_1/w_3)$
satisfies
$$
          1-e^{-2|\Lambda|}\le 9e^{-2\Delta}.
$$
For $\Delta\ge2$ this implies $|\Lambda|\le10e^{-2\Delta}$.
The two-logarithm lower bound
$\log|\Lambda|>-2\cdot10^{12}LH$ therefore gives
$$
                      \Delta<10^{13}LH.                       \tag{4}
$$

## 5. Using a pair with the same sign

Among the original three $\epsilon_i$ two agree. Call those
indices $i,j$ and the remaining one $t$. The height of $w_i/w_j$
is at most $\Delta+g\log p$, since the real conjugate is its
inverse and its denominator divides $p^g$. Define
$$
                  c=-s_t\big(s_i(w_i/w_j)^2+s_j\big).
$$
By (3),
$$
                 0<|w_t^2-cw_j^2|<9,
$$
as the three inverse squares have magnitude below one. Suppose
$M-\Delta\ge\log10$, since otherwise (4) already bounds $M$.
Then $c>0$ and
$$
       0<|\log(w_t^2/(cw_j^2))|<10\exp(-2(M-\Delta)).
$$
The modified height of $c$ is at most
$8(\Delta+gL+1)$ by the sum and product inequalities for
logarithmic height. This time the linear form uses $\log q$,
$\log\alpha$ and $\log c$. Its log absolute value is greater
than $-10^{18}L(\Delta+gL+1)H$. Combining with (4) gives
$$
 R<10^{32}L^2(H+g)H<10^{33}(\nu+1)L^2H^2,                     \tag{5}
$$
where $2g=\nu+v_p(m)\le\nu+H$ by (1).

We have $\nu\log p< h\log q<2h\le 2p$. Set
$R_0=10^{42}(\nu+1)L^4$. Then $\log(100R_0)<40L$.
Since $R/(\log(100R))^2$ is increasing for $R\ge1$,
(5) gives $R<R_0$. With (2), $\log Z\le k\log p+M<8R$
proves the height bound.

If $p\mid m$, then $ph\mid 2m$ and
$$
            ph\le 2m<4R_0<10^{44}h L^4 .
$$
This fails for $p>10^{60}$ by monotonicity of $p/L^4$.
Hence $\nu=2g$ for those primes. Also $h\le 2m<4R_0$,
as required.

## 6. Counting the bases

Apply [Stewart, Lemma 8][S] with his pair $q,q^{-1}$.
Its sum is 6, product 1, and quotient $q^2$ has degree two
and is not a root of unity. The odd primes here are unramified.
The order of $q^{2h}-1$ at either place over $p$ equals $\nu$.
Consequently, for sufficiently large $p$,
$$
 \nu \le p\exp\left(-\frac{\log p}{51.9\log\log p}\right)
                 \log q\log h .
$$
Using $h\mid p-1$ and $h<10^{43}(\nu+1)L^4$, and absorbing the
fixed powers of the logarithm, gives
$$
              h\ll p\exp\left(-\frac{\log p}{52\log\log p}\right).
$$
For $P/2<p\le P$ and fixed $h$ each possible prime accounts for
$\nu\log p\gg h/(\log P)^3$ in $\log V_h<h\log q$.
There are thus at most $O((\log P)^3)$ bases per index.
Counting the indices proves the bound of §1 on this interval.
Summing dyadically preserves it since
$u\exp(-\log u/(53\log\log u))$ grows at least as fast as
$u^{1/2}$ in the sense that their ratio is eventually increasing.
The reciprocal sum converges by the same dyadic bound, since the
exponential factor decays faster than any power of $1/\log P$.

## 7. A uniform count per prime, and a fixed-support version

For clarity, more generally let $x$ have all its prime factors in
a prescribed finite set of size $s$. Infinite multiplicities are
allowed in the sense that no bound on exponents is imposed.
The six terms $(w_1^2,w_1^{-2},w_2^2,w_2^{-2},w_3^2,w_3^{-2})$
in (3) lie in a subgroup of rank at most $3(s+1)$. Indeed each
of the three norm-one coordinates has opposite orders above
split primes, zero order above inert primes and only one free
unit exponent. The three inverse coordinates add no rank.

No nonempty subsum of the signed terms in (3) vanishes. All
six unsigned terms are $3+2\sqrt2$ modulo four, by oddness of the
roots. This is a unit, so a vanishing subsum must have equal
counts of positive and negative terms, as four positive terms
alone cannot vanish. One term on each side would repeat a corner.
With two on each side, the two positive terms must have rational
sum since the two negative terms are an inverse pair. Choosing
one from each of the first two pairs cannot give rational sum,
since $z_1 y_1\ne z_2 y_2$. Choosing an inverse pair repeats a
corner by equality of the rational coordinates.

The [Evertse–Schlickewei–Schmidt theorem][ESS], applied to (3)
divided by six, therefore bounds the number of such six-tuples
solely in terms of $s$. Each recovers the positive $w_i$, hence
$z_i/x,y_i/x$ and the primitive tuple uniquely. For $s=1$ the
uniform bound combined with §6 proves the stated count. This
fixed-support argument alone supplies no bound on the exponents.

[BW]: https://doi.org/10.1515/crll.1993.442.19
[S]: https://arxiv.org/pdf/1008.1274#page=10
[ESS]: https://annals.math.princeton.edu/2002/155-3/p04
