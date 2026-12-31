# A third of each prime exponent on one diagonal

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

In the [common diagonal case](README.md) write $x=p^kq^\ell$
for one of the two largest coefficient corners. Suppose
$G=p^gq^h$ is its diagonal gcd, with $0<g<k$ and $0<h<\ell$
by the [full-power exclusion](../full-double-support/). Both
primes are $1\bmod8$ by [Corollary 3](README.md#3-the-corollaries).

**Theorem.** If $k<3g$ or $\ell<3h$, then
$$
                 p^{M(k,g)}q^{M(\ell,h)}<60,\qquad M(n,s)=\min(s,3s-n,6s-2n).       \tag{1}
$$
Consequently, if both shares are at least $1/3$, then $x=G^3$.
In particular the case $x=p^2q^3$, $G=pq$ is impossible.

The proof uses both remaining midpoints. The
[side argument](common-side.md) gives the same consequence for
a shared side. The [unit calculation](cube.md) excludes the
remaining equality $x=G^3$.

## 1. The local signs

Display the roots in coefficient order, with independent signs
allowed on $b,d,f$:
$$
                \begin{pmatrix}
                x&d&c\\ a&e&f\\ z&b&t
                \end{pmatrix}.
$$
Thus $(x,z)=(x,c)=1$, $(x,t)=G$, $0<t<x$ and
$z^2+c^2=x^2+t^2$. Put $X=x^2/z^2$ and $T=t^2/z^2$.
At $r=p,q$ write $n=\operatorname{ord}_r x$ and
$s=\operatorname{ord}_r G$, so that
$\operatorname{ord}_r X=2n>2s=\operatorname{ord}_r T$.

Choose $\rho^2=2$, $\iota^2=-1$ in $\mathbb Z_r$. Define
the following square roots by their series with constant one:
$$
 A=\sqrt{1+X},\quad B=\sqrt{1+T},\quad C=\sqrt{1-X-T},
 \quad D=\sqrt{1-2X-T},\quad F=\sqrt{1-X-2T}.
$$
By the progression equations, we can choose the signs of
$\rho,\iota$ separately at each prime so that
$$
 \frac{a}{z}=\frac A\rho,\qquad \frac{c}{z}=\iota C,\qquad
 \frac{b}{z}=\epsilon_b\frac B\rho,\qquad
 \frac{d}{z}=\epsilon_d\frac{\iota D}\rho,\qquad
 \frac{f}{z}=\epsilon_f\frac{\iota F}\rho .
$$
Choose the global signs of $b,d,f$ so that all three
$\epsilon$ are positive at $p$. Then $\epsilon_d=-1$ at $q$.
Indeed $z/a$ and $c/d$ agree modulo $p$, so must be opposite
modulo $q$ by the [primitive trace argument](../double-series/README.md#1-the-common-variable-and-height-recurrence).

We label the cases by $(\epsilon_b,\epsilon_f)$ at $q$.
Exchanging the neighbors sends this pair to
$(-\epsilon_f,-\epsilon_b)$. To see this, $b/a$ and $f/d$
reduce to $\epsilon_b,-\epsilon_f$ there and both reduce to
one at $p$. The exchange interchanges these two ratios.
Thus it suffices to consider $(+,+),(+,-),(-,+)$.

## 2. The quartics

We exhibit a nonzero integer $N$ in each case such that
$$
       |N|<3600x^4,\qquad
       \operatorname{ord}_r N\ge 4n+2M(n,s)
                            \quad (r=p,q).                     \tag{2}
$$
The valuation bound is $\min(4n+2s,2n+6s,12s)$. Multiplication
of the two prime powers in (2) gives (1).

**Case $(+,+)$.** Use
$$
 \begin{aligned}
 N={}&-78z^4+78t^2z^2-2t^4+206x^2z^2+167x^2t^2+176x^4\\
     &+(128z^2-128t^2-512x^2)ab-128zacf+100zbcf .
 \end{aligned}
$$
This integer is odd since all roots are odd. At both primes
its quotient by $z^4$ is
$$
 -78+78T-2T^2+206X+167XT+176X^2
           +(64-64T-256X)AB+64ACF-50BCF .
$$
Modulo $(T^6,XT^4,X^2T^2,X^3T,X^4)$ this equals
$$
                       48X^3-48X^2T-15XT^3 .                  \tag{3}
$$
All terms have the valuation required in (2), since $n>s$.

**Case $(-,+)$.** Use the symmetric quartic
$$
 N=39z^2c^2-(x^2+t^2)^2+25x^2t^2-64zc(af+bd)+100abdf .
$$
At both primes $N/z^4$ is
$$
          -39C^2-(X+T)^2+25XT+32C(AF+BD)-25ABDF .
$$
Modulo the same ideal as in (3) this equals $-18XT^3$.
For both these series calculations one can simply substitute
$$
          1+u/2-u^2/8+u^3/16-5u^4/128+7u^5/256
$$
for $\sqrt{1+u}$ and discard the indicated monomials.
The omitted terms are integral at each odd prime.
All generators of the ideal have order at least the bound
in (2). At a prime with $n<3s$ they have order strictly
greater than $2n+6s$ because $n>s$. Such a prime exists
by hypothesis. Hence the term $-18XT^3$ proves nonvanishing.

For these two quartics use $|z|,|c|<\sqrt2 x$ and
$|a|,|b|,|d|,|f|<\sqrt{3/2}\,x$. The triangle inequality gives
the respective upper bounds $3253x^4$ and $794x^4$.

**Case $(+,-)$.** Use $N=x^2(ab+df-x^2-t^2)$. At both primes,
put $S=(X+T)/2$, $H=(X-T)/2$, $U=AB$, $V=DF$. Then
$$
 U^2=(1+S)^2-H^2,\qquad V^2=(1-3S)^2-H^2,
$$
and
$$
 \frac{2N}{x^2z^2}=U-V-4S
 =\frac{4SH^2}{U+V}\left(\frac1{1+S+U}+\frac1{1-3S+V}\right).
$$
Indeed $U^2-V^2=8S(1-S)$, and rationalizing
$2-2S-U-V$ gives the parenthesis times $H^2$.
The denominators are units and the parenthesis reduces to one.
Thus $N$ has order exactly $2n+6s$ and is nonzero. Its
absolute value is below $5x^4$. This proves (2) in the last case.

## 3. The two small primes

Write $\delta_r=[2/r]_4$ for the quartic character of 2.
We claim that
$$
                    \delta_p^{k-g}\delta_q^{\ell-h}=1.         \tag{4}
$$
In the [eight-gcd notation](../progression-descent/reciprocity.md)
put $J=(e,d)$, $V=(z,c)$, so $J$ is the gcd called $X$
there, $U=G$ and $R_+=S_+=1$. At each $r\mid G$ the
local rule (2) there gives $\chi_r(V)=1$ and
$\chi_r(J)=\delta_r$. Hence $(G/V)=1$ by reciprocity.
The global rule (3) gives $(V/J)=[2/G]_4$. At every prime of
$J$ the local identities (4)–(5) there, with $a$ their local
sign indicator, give
$\chi_r(V)=\chi_r(2)^a=[x^2/r]_4=\chi_r(x)$, since
$R_+=S_+=1$ removes the sign dependence and the remaining offset
is $x^2$ in the residue field. Thus
$$
      \delta_p^g\delta_q^h=(V/J)=(x/J)
                              =\delta_p^k\delta_q^\ell ,
$$
as claimed.

Now suppose $k\le3g$, $\ell\le3h$ with at least one strict.
If both are strict, the product in (1) is at least $17\cdot41$.
If only $k<3g$, (1) forces $p=17$ or $41$ and
$\min(g,3g-k)=1$. In either case $k-g$ is odd. Indeed $g=1$
forces $k=2$, and $3g-k=1$ also gives the assertion.
But $\delta_{17}=\delta_{41}=-1$ by direct powering, contradicting
(4) since $\ell-h=2h$. Exchanging primes proves the remaining case.
