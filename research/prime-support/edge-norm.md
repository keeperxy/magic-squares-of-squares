# An edge inequality and the rank of the Gaussian indices

**Proposed proof, 2026-12-27.** The argument is AI-generated and has
not been peer reviewed. It applies at arbitrary height.

**Result.** Each exceptional edge gives two comparisons between its
missing prime powers and the prime powers in a ratio of phases. In the
notation below they are
$$
                       97 A^2 < 9 B^2.                     \tag{1}
$$
If $5\nmid B$, the stronger inequality $41 A^2<B^2$ holds.
In particular the Gaussian valuation matrix has rank at least three.
[Christopher D. Long][long] proved the rank bound in a research note
using a pair of coupled edge identities. Here a single edge comparison
at a time suffices. We use a different elliptic curve.

## 1. The two comparisons

Use the [Gaussian representation](../laurent-certificates/proof.md#1-from-offsets-to-phases)
of a primitive square with center $e^2$. The four signed offsets in
order are $a,b,a+b,a-b$. Write $m_i$ for the primitive row of group $i$,
$k_i$ for its maximum absolute entry and $P_i=\prod_{p\in i}p^{g_p}$
where $g_p$ is the gcd of the four original indices at $p$. Thus $e=\prod_i P_i^{k_i}$. Choose the prime $\pi_p$ over each $p$ so that the original row in
this orientation is $g_p m_i$. For $\alpha_i=\prod_{p\in i}\pi_p^{g_p}$
of norm $P_i$, put
$$
 X_i=(\alpha_i/\bar\alpha_i)^2,\quad
 W_j=\prod_i X_i^{m_{ij}},\quad D_j=e^2 s_j\Im W_j,\qquad s_j\in\{1,-1\}.
$$
Every row has at most one entry of magnitude below $k_i$. Call this
the exceptional position. The $W_j$ are distinct up to inversion,
since the four offsets are nonzero and distinct in absolute value.

Suppose group $i$ has an exceptional edge $o$ (one of the last two
positions). Let $t$ be the other edge and $u$ **either** corner. Set
$$
 \epsilon_j=\operatorname{sign}(m_{ij})\quad(j=t,u),\qquad
 d_l=\epsilon_t m_{lt}-\epsilon_u m_{lu},\qquad
 A=P_i^{k_i-|m_{io}|},\quad B=\prod_{l\ne i}P_l^{|d_l|}.
$$
In particular $d_i=0$. We prove (1) without any assumption on the
other rows.

Fix $p\mid P_i$ and put $g=g_p$. The exceptional offset vanishes
modulo $p^{2g(k_i-|m_{io}|)}$ by the two Gaussian valuations of its
encoding. As $D_t=\pm2D_u\pm D_o$ for each choice of $u$, it follows
that $D_t\equiv\pm2D_u\pmod{A^2}$ with a fixed sign for that choice.

Orient the two monomials as $V_j=W_j^{\epsilon_j}$. At the prime
$\bar\pi_p$ conjugate to the one in $\alpha_i$, $e^2V_j$ is a unit
and $e^2/V_j$ has valuation $4gk_i$. Reduce
$2iD_j=e^2s_j\epsilon_j(V_j-1/V_j)$ to obtain
$$
 V_t/V_u\equiv 2\sigma
 \pmod{\bar\pi_p^{\,2g(k_i-|m_{io}|)}},\qquad \sigma=\pm1 .
$$
The sign is the same at every prime in this group. Now
$V_t/V_u=(\beta/\bar\beta)^2$ where $\beta$ is the product over
$l\ne i$ of $\alpha_l^{d_l}$ for $d_l>0$ and
$\bar\alpha_l^{-d_l}$ for $d_l<0$. Its norm is $B$ and it is coprime
to its conjugate. Taking the Gaussian norm gives
$$
 A^2\mid N(\beta^2-2\sigma\bar\beta^2).
$$

Writing $\beta^2=U+iV$, we have $U^2+V^2=B^2$. Neither coordinate
vanishes, since otherwise the ratio of the two monomials would be a
root of unity, impossible by distinctness and prime support. The norm
is $U^2+9V^2$ or $9U^2+V^2$. Swapping the letters if necessary, put
$$
 h=(U^2+9V^2)/A^2 .
$$
This is a positive integer with $hA^2<9B^2$. It is $1\bmod8$ since
$A$ and $B$ are odd. Section 2 shows that $h$ cannot be a square.
The nonsquares below 73 that are $1\bmod8$ are $17,33,41,57,65$.
The first, third and fifth are $2\bmod3$, impossible because
$3\nmid A$ and $hA^2\equiv U^2\bmod3$. The other two have 3-adic
valuation one, whereas $3\mid U^2+9V^2$ implies $9\mid U^2+9V^2$.
This gives $h\ge73$, already sufficient for the rank argument.
Section 3 rules out 73 and gives the stronger bounds stated above.

## 2. A small elliptic obstruction

We show that $U^2+V^2=B^2$ and $U^2+9V^2=H^2$ are incompatible over
$\mathbb Q$ when $UV\ne0$. Indeed,
$$
 x=B^2/V^2,\qquad y=BUH/V^3
$$
would give $x>1$ on $E:y^2=x(x-1)(x+8)$.

This is the [simultaneous-square curve](hourglass-sunit.md) in the
hourglass argument after the translation $x=T+1$. Here are the details
of [2-isogeny descent][yu] on this model. The curve has parameters
$(a,b)=(7,-8)$ in $y^2=x(x^2+ax+b)$. Its square-class image is a
subgroup of $\{1,-1,2,-2\}$ containing $-2$ from $(0,0)$. The class
$-1$ would require coprime integers $r,s$ with
$$
             -r^4+7r^2s^2+8s^4
$$
a square. It is $2\bmod3$ for all primitive pairs. Thus the image has
order two. The dual parameters are $(-14,81)$, and
$x^2-14x+81=(x-7)^2+32$ forces nonnegative abscissas. Its image is
contained in $\{1,3\}$. By the descent formula the product of the image
orders is $4\cdot 2^{\operatorname{rank} E(\mathbb Q)}$, so the rank
is zero.

The good reductions at 5 and 7 each have eight points. For example the
numbers of ordinates in order of increasing residue $x$ are
$(1,1,1,2,2)$ at 5 and $(1,1,0,0,2,2,1)$ at 7, before adding infinity.
Reduction is injective on torsion of order prime to the residue
characteristic, so the two counts bound the rational torsion order
by eight. The eight points are
$$
 O,\ (0,0),\ (1,0),\ (-8,0),\ (-2,\pm6),\ (4,\pm12).
$$
Only $x=4$ could apply, and then $U^2/V^2=x-1=3$, a contradiction.
This proves the assertion and excludes $H=A\sqrt h$ for square $h$.

## 3. Two extra congruence exclusions

The positive integer $h$ cannot be 73 or 241. Suppose $h=p$ is one of
these primes. We have
$$
          pA^2=U^2+9V^2=B^2+8V^2=9B^2-8U^2 .
$$
The support of $\beta$ is disjoint from that of $\bar\beta$, so
$\gcd(U,V)=1$. In particular $p$ divides neither $B$ nor $V$, and
$V$ is coprime to both $A$ and $B$. Each prime of $A$ is $1\bmod8$.
Indeed the ratio $V_t/V_u$ is a square at that split prime and reduces
to $\pm2$. Thus 2 is a quadratic residue there, and the prime is
$1\bmod4$. Consequently $A\equiv1\bmod8$ and $B\equiv1\bmod4$.

For an odd prime dividing $V$, the congruence $pA^2\equiv B^2$ shows
that $p$ is a square modulo that prime. By quadratic reciprocity,
including $(2/p)=1$, we obtain $(V/p)=1$. Similarly
$pA^2\equiv8V^2\bmod B$ gives $(B/p)=(2/B)$ in Jacobi symbols.
The following table uses $8(V/B)^2=-1\bmod p$. The Legendre symbols
of 3 at 73 and of 111 at 241 are respectively $1$ and $-1$.

| $p$ | $V/B\bmod p$ | $(B/p)$ | $B\bmod8$ | $(r,s)$ | $(a,b)$ |
|---:|---|---:|---:|---|---|
| 73 | $\pm3$ | $1$ | $1$ | $(8,3)$ | $(9,1)$ |
| 241 | $\pm111$ | $-1$ | $5$ | $(4,15)$ | $(21,5)$ |

Reducing $pA^2=B^2+8V^2$ modulo 16 now gives $V$ odd in both
cases, so $U$ is even. The last two columns satisfy
$p=r^2+s^2=a^2-8b^2$. They give the identities
$$
 \begin{aligned}
 (pA)^2-(rU+3sV)^2&=(sU-3rV)^2,\\
 (3aB-8bU)^2-(pA)^2&=8(aU-3bB)^2 .
 \end{aligned}
$$

Factor the differences on the left. In each row no odd prime other
than $p$ can divide both factors. Such a prime would divide $A$ and
both linear forms in that row. The forms have determinant $-3p$
up to sign, and $3\nmid A$. This would force $U,V$ in the first
row, or $U,B$ in the second, to have a common prime factor.
Consequently any positive factor of 2-adic valuation one is twice
a square or twice $p$ times a square. If it is nonzero modulo 3
it must be $2\bmod3$, since $p\equiv1\bmod3$.

In the first row choose the signs of $U,V$ to give $rU\equiv A\bmod3$
and $3sV\equiv1\bmod4$. This is possible since $U^2\equiv A^2\bmod3$
and $sV$ is odd. The nonnegative factor $pA+rU+3sV$ is $2\bmod4$
and $2A\bmod3$, forcing $A\equiv1\bmod3$.

In the second row choose the sign of $U$ anew so $bU\equiv-A\bmod3$.
Since $3a>8b$ and $B>|U|$, the second identity gives
$3aB-8bU\ge pA$. The factor $3aB-8bU-pA$ is $2\bmod4$ and
$-2A\bmod3$, forcing $A\equiv-1\bmod3$. This is a contradiction.

Thus $h\ge97$, since 81 is a square and 89 is $2\bmod3$. The
isolated norm equations really do admit 97. For example
$(U,V,A,B)=(27390284,6778413,3463729,28216565)$ works. This example
makes no claim about lifting to a square.

When $5\nmid B$, exactly one of $U,V$ is divisible by 5 because
$U^2+V^2=B^2$. It follows that $h\equiv1,4\bmod5$. Among the
positive integers $h<369$ with $h\equiv1\bmod8$, $h\equiv1,4\bmod5$
and either $h\equiv1\bmod3$ or $9\mid h$, the only nonsquare is 241.
This was just excluded. Thus $369A^2<9B^2$ in this case.

## 4. Low rank

We include the linear argument from [Long's rank reduction][long].
No rows would give $e=1$, which allows no nonzero offset. With a
single row direction two of the three or more extreme columns agree
up to sign. In rank two choose two independent
rows and divide each by its maximum magnitude. They must have different
exceptions, one each. Otherwise three common extreme columns would
force a repetition up to sign on the whole row space. On the two
common extremes the relative signs must differ, for the same reason.
A linear combination with both coefficients nonzero attains the sum
of their absolute values at exactly one of these columns. No other
position can reach it. This is incompatible with three extreme entries.
There are therefore just two directions, hence two groups.

If the first group has a corner exception, orient its three extreme
columns consistently. Apply the [corner height bound](../width-six/README.md#2-height-of-an-oriented-triple)
to this triple, then the ordinary triple bound with the groups reversed.
Writing $k,l$ for the widths and $n>0$ for the gap at the first group's
exception gives
$$
 P_1^{2k+4n}<2P_2^{2l},\qquad P_2^{2l}<3P_1^{2k}.
$$
In these bounds we have relaxed the exponent of the other group to its
minimum $-2l$ or $-2k$. Multiplication is impossible since $P_1\ge5$.
This also rules out a corner in the second group.

Both exceptions must now be edges. Orient the corners positively in
the first row. Their second-row entries have opposite signs. Choose
the corner making $|d_2|$ equal to the gap at the second exception,
which is possible even if that entry is zero. Then (1) gives
$P_1^{n_1}<P_2^{n_2}$ for the two gaps $n_1,n_2$. Interchanging the
groups gives the reverse strict inequality. This excludes rank two.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/valuation-rank.md
[yu]: https://www.math.kent.edu/~yu/research/comp.pdf#page=3
