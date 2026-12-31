# A common diagonal cannot take a fifth of both prime exponents

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [common diagonal setting](README.md) in a primitive magic
square of nine distinct positive squares. Let $x=p^kq^\ell$ be one of the
two largest coefficient corner roots, $t$ its opposite and
$G=(x,t)=p^gq^h$, where $p,q$ are distinct primes and $g,h>0$.
The two other incident progressions are primitive.

**Theorem.** At every height,
$$
                     \boxed{\min(g/k,h/\ell)<1/5.}
$$
In particular this excludes $k\le4g,\ \ell\le4h$, and also excludes $x=G^5$.
We use four homogeneous forms of degree 16. The extra ingredient
in the [diagonal expansion](common-diagonal.md#1-the-local-signs)
is the center root, whose sign we can align at both primes.

## 1. The center and the two local parameters

Write the roots in coefficient order as
$$
              \begin{pmatrix}
                 x&d&c\\ a&e&f\\ z&b&t
              \end{pmatrix}.
$$
By the [corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
all roots are odd, $0<t<x$ and $(x,zc)=1$. We have
$$
\begin{gathered}
        z^2+c^2=x^2+t^2=2e^2,\\
        2a^2=x^2+z^2,\quad 2d^2=x^2+c^2,\qquad
        2b^2=t^2+z^2,\quad 2f^2=t^2+c^2 .
\end{gathered}
$$
At $r=p,q$ put $n=\operatorname{ord}_r x$ and
$s=\operatorname{ord}_r G$. The [full-power exclusion](../full-double-support/)
gives $0<s<n$, so $\operatorname{ord}_r t=s$. Modulo $r$,
$c/z$ and $z/a$ are square roots of $-1$ and $2$ respectively.
Hence $r\equiv1\bmod8$.
Use the parameters
$$
      T=t^2/z^2,\qquad U=x^2/t^2,\qquad X=TU=x^2/z^2.
$$
Their orders are $2s,2(n-s),2n$, respectively.

Choose the sign of $d$ so that $a/z$ and $d/c$ agree modulo $p$.
They must be opposite modulo $q$. Indeed
$$
            (2ad-zc)(2ad+zc)=x^2(2x^2+t^2).
$$
At a prime of agreement $2ad\equiv zc$, so the second factor
is a unit and the first has order $2n+2s$. Agreement at both
would give $x^2G^2\mid 2ad-zc$, impossible since
$0<|2ad-zc|\le a^2+d^2+(z^2+c^2)/2<3x^2$.

Since $2e^2=x^2+t^2$, the unit $e/t$ also reduces to a square
root of $1/2$ at each prime. Choose its sign to agree with $a/z$
at $p$. If it disagrees at $q$, interchange the neighbors, swapping
$(z,a,b)$ with $(c,d,f)$. Now $e/t$ agrees with $a/z$ at both
primes. We allow signed midpoints throughout.

At each prime take $\rho^2=2,\ \iota^2=-1$ in $\mathbb Z_r$ with
$\rho\equiv z/a$ and $\iota\equiv c/z$ modulo $r$.
With all radicals expanded at constant term one, put
$$
\begin{aligned}
 A&=\sqrt{1+X}, & B&=\sqrt{1+T}, & C&=\sqrt{1-X-T},\\
 D&=\sqrt{1-2X-T}, & F&=\sqrt{1-X-2T}, & E&=\sqrt{1+U}.
\end{aligned}
$$
Thus
$$
\begin{aligned}
 \frac{a}{z}&=\frac A\rho,&
 \frac{b}{z}&=\epsilon_b\frac B\rho,&
 \frac{c}{z}&=\iota C,\\
 \frac{d}{z}&=\epsilon_d\frac{\iota D}\rho,&
 \frac{f}{z}&=\epsilon_f\frac{\iota F}\rho,&
 \frac{e}{t}&=\frac E\rho .
\end{aligned}
$$
Choose the signs of $b,f$ to make all three $\epsilon$ positive
at $p$. At $q$, $\epsilon_d=-1$ and we keep all four choices of
$(\epsilon_b,\epsilon_f)$. Every series has coefficients integral
at odd primes, by squaring recursively, and converges here.

## 2. The four forms and their expansions

For each sign pair the [coefficient table](diagonal-fifths.txt)
specifies an integer $N$ as follows. In a line $w,\ j,\ c_0,c_1,\ldots$,
the word $w$ is a squarefree product of letters from $a,b,c,d,e,f$,
with $1$ denoting the empty product. Let $\delta$ indicate whether
$e$ occurs and let $v$ count the other letters. Add to $N$ the terms
$$
         \sum_{i=0}^{j-\delta}
            c_i\, w\,z^{16-2j-v} t^{2j-2i-\delta} x^{2i}.       \tag{1}
$$
All exponents are nonnegative. For instance the first coefficient
on the $w=ae,\ j=3$ line in the $(+,+)$ block contributes
$-18432\,ae\,z^9t^5$.

Write $\eta=\iota$ for $(-,+)$ and $\eta=1$ otherwise. Then at
both primes the same rational series occurs in
$$
                  \frac{N}{\eta z^{16}}=P(U,T)+E Q(U,T)=H(U,T).
$$
Indeed let $R$ count the letters of $w$ in $a,b,d,e,f$ and $I$
those in $c,d,f$. Every word has even $R$, has $I$ odd exactly
in the $(-,+)$ case, and acquires an even number of sign changes
at $q$. In (1) replace each letter other than $e$ by its capital
series, omit $e$, and multiply the resulting product by
$$
          \frac{(-1)^{\lfloor I/2\rfloor}}{2^{R/2}}\,
                     T^j\sum_i c_i U^i .
$$
Add this to $P$ if $\delta=0$, to $Q$ if $\delta=1$. The example
above contributes $-9216\,A T^3$ to $Q$.

For all four forms, every nonzero term $U^iT^j$ of $H$ satisfies
$$
                  j\ge8,\qquad i+j\ge18,\qquad 4i+j\ge42.       \tag{2}
$$
For $(+,-)$ we have the stronger conditions
$$
       j\ge10,\qquad
       \sum_{4i+j=42} [U^iT^j]H\,U^iT^j
                    =\frac{3003^2}{32}U^8T^{10}.               \tag{3}
$$

Only finitely many coefficients need checking. The degrees in $U$
of $[T^j]P$ and $[T^j]Q$ are at most $j$ and $j-1$, respectively.
Indeed (1) starts with $i\le j-\delta$, and in each unit radical
$\sqrt{1+T(\alpha+\beta U)}$ a power of $T$ contributes at most
one power of $U$.
Thus for $j<8$ (or $j<10$ in (3)) we can check that both
polynomials vanish identically before multiplying by $E$.
For the remaining checks $i\le9$ and $j\le42$ suffice. Indeed
when $j\ge8$, either $i+j<18$ or $4i+j\le42$ implies both bounds.
The [verifier](diagonal-fifths.py) expands the unit radicals by
the binomial theorem, then multiplies $Q$ by $\sqrt{1+U}$.
It uses exact rational arithmetic.

To construct the forms, take one column for each admissible
$(w,j,i)$ in (1) satisfying the sign and parity rules above.
The four sign pairs in table order give 242, 243, 227 and 228
columns. Each required zero coefficient of $P,Q$ or $H$ gives
one linear equation. Leave $[U^8T^{10}]H$ free in (3). We used
LLL on the integer kernels and selected short vectors or sums
of signed vectors. Only direct substitution is needed to check them.

## 3. Divisibility and nonvanishing

Suppose $k\le5g$ and $\ell\le5h$. At either prime the order of
$U^iT^j$ is $2L$ for $L=i(n-s)+js$. The three inequalities in
(2) impose $L-8n\ge2\min(n-s,s)$ at $n/s=1,2,5$, respectively.
They give this bound throughout the interval. For $i\ge8$,
$$
 L-8n=(i-8)(n-s)+(j-8)s\ge2\min(n-s,s).
$$
For $i\le8$ the other boundary in (2) gives
$$
 L-8n=(4i+j-40)s+(8-i)(5s-n)\ge2s.
$$
As $0<s<n$, each bound gives $\operatorname{ord}_r N\ge16n+4$.
Consequently
$$
                           x^{16}(pq)^4\mid N .                 \tag{4}
$$

In case $(+,-)$, (3) gives exactly one term with $L=8n+2s$.
For $i\ge8$ this follows from $j\ge10$ and $n>s$. For $i<8$
it follows from $4i+j>42$, even at $n=5s$. The coefficient is a
unit because $3003=3\cdot7\cdot11\cdot13$ and $r\ge17$. Hence
$N$ has order exactly $16n+4s$ and is nonzero. In the other
three cases the coefficient sum is odd, so $N$ is odd since
all roots are odd.

## 4. Size and verification

We have $0<t<x$, $|e|<x$ and $|z|,|c|<\sqrt2 x$ since
$z^2+c^2=x^2+t^2$. The other four midpoints also have absolute
value below $\sqrt2 x$. In (1) exactly $16-2j$ factors need
the latter bound. Therefore $|N|\le B_0x^{16}$ where
$B_0=\sum_{w,j,i}2^{8-j}|c_i|$. The checked values are

| Signs at $q$ | Nonzero terms | Coefficient sum | $B_0$ |
|---|---:|---:|---:|
| $(+,+)$ | 164 | 6807 | 53,927,646 |
| $(+,-)$ | 207 | 0 | 112,825,258,560 |
| $(-,+)$ | 191 | 4,160,673 | 127,483,690,698 |
| $(-,-)$ | 192 | 1,377,507 | 32,504,891,602 |

Run the certificate from the repository root with Python 3.9 or later.

~~~sh
python3 -B research/partial-double-support/diagonal-fifths.py
~~~

The smallest two primes congruent to one modulo eight are
17 and 41. Each $B_0$ is below $(17\cdot41)^4=236010384481$,
contradicting (4) for the nonzero integer $N$. This proves the theorem.
