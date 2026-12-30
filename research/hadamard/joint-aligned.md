# Joint linear conditions on the aligned classes

**Proposed proof, 2026-12-30. AI-generated research, unrefereed.**

The [aligned matrix](aligned-matrix.md) bounds the two twisting
classes of a pair of quartics. For a proper primitive grid, the
same vector also encodes a choice of one of two axes at certain
primes, and a comparison of two orders at others. We impose those
conditions simultaneously, including extra tests at primes of
**even** order which have no column in the first block.

## 1. Two equations on the original support

Use a vertex $U=(A+\mathrm iB)/n$ in lowest terms, $n>1$, with
$A$ odd. Assume throughout that $|J|/L$ is square, where $J=B^2-A^2$
and $L$ is the product of the four outer gcds. Take $s_a=s_b=1$
and $s_c=s_d$. To obtain the last equality if needed, replace
$(a,b)$ by $(-b,a)$, sending $(c,d)$ to $(d,-c)$, and change the
signs accordingly to preserve the same $U$. Reversing either
corner separately preserves equality of the two edge signs.

Use the [support notation](aligned-support.md#1-support), so the
selected axis product is $\Lambda=g_1g_2$ with midpoints $+a,-a$.
Let $P$ and $S$ be the primes of odd order in $n$ and $J$,
respectively. Write $D=\operatorname{sf}(n)$ and let
$P_i$ contain the members of $P$ congruent to $i$ modulo eight
for $i=1,5$. In the notation of the aligned matrix put
$$
     x=(v_{0,p})_{p\in P},\qquad y=(v_{0,q})_{q\in S}.
$$
By the support theorem, $x_p=[|E|>|F|]$ and $y_q=[q\mid\Lambda]$.
Indeed $S$ is the odd-order support of $L$, and its four factors
are pairwise coprime. The order comparison uses $E=s_c m_c+s_d m_d$
and $F=m_a+m_b$ in either split component at $p$.

Use additive quadratic characters $\chi_p$. Define
$$
                 N=(\chi_p(q))_{q\in S,p\in P}.
$$
Use $G_a,G_b,G_c,G_d$ for the squarefree parts of the four
central gcds, whose product is $D$. Let $w$ record $G_bG_d$
on $P$, **complementing** the convention of
[the edge calculation](edge-denominator.md#3-linear-conditions-for-composite-denominators).
Then
$$
 \boxed{Nw=\operatorname{diag}(N\mathbf1)y,\qquad
        N^{\mathsf T}y=\operatorname{diag}(1_{P_5})x.}             \tag{1}
$$
In fact, at $q\mid\Lambda$ the three slots $a,c,d$ have equal
characters by [the local rule](edge-denominator.md#1-local-character-rules).
Thus $\chi_q(G_bG_d)=\chi_q(D)$. At $q\mid L/\Lambda$ the slots
$b,c,d$ have equal characters and $\chi_q(G_bG_d)=0$. This gives
the first equation by reciprocity. For the second, the left hand
side evaluates $\chi_p(\Lambda)$. It is zero at $P_1$ by the
[center rule](aligned-support.md#3-coupling-the-signs). At $P_5$
the edges are both full, and one corner is deficient. For
$p^k\parallel e$ we have $0<|F|<2k$ and $|E|$ is zero or $2k$.
The latter occurs exactly when the two edge orders agree and
therefore exactly when $\chi_p(\Lambda)=1$.

See [the parity argument](support-parity.md) for rank formulas
for these two equations alone.

## 2. Appending the edge equations

Let $S'$ consist of $S$ and every remaining prime $q\mid J$ with
$\chi_q(3)=1$. By [the common divisor theorem](common-parts.md)
every prime in $S'$ divides $L$. Introduce $y_q=[q\mid\Lambda]$
also on $S'\setminus S$. Use $N'$ for the extension of $N$ to
these rows, and subscripts 1 and 5 for column blocks. The first
equation of (1) holds equally with $N',y_{S'}$.

Put $Z=G_cG_d$, supported on $P_1$, and take its indicator $z$
there. Use the symmetric Legendre matrix $M$ on $P$ whose
off-diagonal entries are $\chi_p(r)$ and whose row sums vanish.
At $p\in P_1$ let $\tau_p=\chi_p(\sqrt2)$,
$\theta_p=\chi_p(A+B)$. Introduce an auxiliary vector $t$ on $S$.
Append
$$
 \begin{aligned}
   N'_1z&=0,& M_{11}z&=0,\\
   (Mw)_1&=\operatorname{diag}(\tau)z,& w_5&=x_5+M_{51}z,\\
   N_1^{\mathsf T}t&=\operatorname{diag}(\theta)z,&
   0&=\tau^{\mathsf T}z=\sum_{p\in P_1,\ p\equiv9\bmod16}z_p .
 \end{aligned}                                                    \tag{2}
$$
These are the [edge equations](edge-denominator.md#3-linear-conditions-for-composite-denominators)
and the two product constraints of that note. In replacing
$\mathbf1+w$ by $w$, use $M\mathbf1=0$ and
$\chi_p(g_3g_4)=1+x_p$ on $P_5$. To obtain $t$, use the parity
of the orders in $g_1g_3(A+B)$. This product has odd-order
support contained in $S$ by coprimality within both pairs
$(g_1g_3,g_2g_4)$ and $(A+B,A-B)$. The character of $A+B$
on $P_1$ is $\chi_p(1-\mathrm i)$ with $\mathrm i=-A/B$ since
$B$ is square modulo $p$.

For example, if all of $P$ is five modulo eight, then $z$ is
empty so $w=x$. Already on $S$ one obtains
$$
        (NN^{\mathsf T}+\operatorname{diag}(N\mathbf1))y=0 .
$$
If the kernel has dimension one, $y$ and $x=N^{\mathsf T}y$
are all zero or all one, since $N^{\mathsf T}\mathbf1=\mathbf1$.
This conclusion includes the case of empty $P$ when $|S|=1$.

## 3. Characters at even orders

Write $j_+$ for the rational representative indicated in
[the aligned matrix](aligned-matrix.md#1-statement) and $H$ for
the product of the rational representatives from just the two
discriminant blocks. Thus a test of $\chi_r(H)$ uses the entries
$\chi_r(u)$ on those two blocks. At a prime $r\equiv1\bmod4$
outside the base block a test of $\chi_r(j_+)$ uses the same
entries on the base and positive blocks, since signs do not matter.
Write $T_{(r)}=T/r^{v_r(T)}$ for a unit part.

At $p\mid n$ of even order $k$ put
$x_p=[|E|\ge |F|]$ as an extra unknown. Append
$$
 \begin{aligned}
   \chi_p(H)&=\sum_{q\in S}\chi_p(q)y_q=\chi_p(2)x_p,\\
   \chi_p(j_+)&=\chi_p(n_{(p)}(A+B))\,x_p
                                       &&(k\equiv2\bmod4).
 \end{aligned}                                                    \tag{3}
$$
The first line follows from [coupling the signs](aligned-support.md#3-coupling-the-signs).
For the second, equality of $|E|$ and $|F|$ would force a full
row with $k=4v_p(e)$ by
[the center calculation](aligned-support.md#2-at-primes-of-the-vertex-denominator).
In either strict case that calculation gives the assertion using
$B(1-\mathrm i)=A+B\bmod p$.

At $q\mid J$ of even order append
$$
 \begin{aligned}
    \chi_q(H)&=\begin{cases} y_q & q\in S',\\0 &q\notin S',\end{cases}\\
    \chi_q(j_+)&=\chi_q(2J_{(q)}h_+)\, y_q
                       &&(q\in S',\ q\equiv1\bmod4),
 \qquad h_+=n^2-4AB .
 \end{aligned}                                                    \tag{4}
$$
The first equation follows from the same coupling. In the
second, $q\mid L$ and $q\nmid e$. For $y_q=0$ the parameter
of the support proof satisfies $ml=0\bmod q$, so $A_+/J$
reduces to $m^2-l^2$ in the component in which
$h_++n\sqrt{d_+}$ has positive order. This is a nonzero square.
For $y_q=1$ the parameter satisfies $m=\pm l\bmod q$. In the
other component $A_+$ reduces to $2h_+ml$ with $ml$ square.
This proves (4). It is important here to select the primes
in $S'\setminus S$ despite their even orders in $J$.

## 4. Projected dimensions and a finite check

Let $r$ be the dimension of the kernel projected onto the
**original** columns, and $a_0$ its dimension projected onto
the **original** $y$ columns indexed by $S$. To compute a
projection dimension subtract from the full nullity the nullity
of the matrix with the projected columns removed.

The bounds $r\ge3$ and $a_0\ge1$ hold even with all the extra
conditions. The two toggles of the discriminant blocks extend
with zero auxiliaries because each $d_\epsilon$ is locally
square at $nJ$. For the second reference $(m,l)=(A,B)$ take
$w=\mathbf1$, $z=t=0$ and all $x,y$ equal to one, including
the new columns. This satisfies (1) and (2) by
$\chi_p(J)=\chi_p(2)$ at $p\mid n$. The order of $m+\mathrm i l$
in the chosen component is $2v_p(n)$, giving the high-order
branch in (3) directly. At $q\mid J$ we have $m=\pm l\bmod q$,
giving (4). Here $S$ is nonempty by Fermat's descent as in
[the original matrix proof](aligned-matrix.md#3-proof).

Consequently $r=3$ limits the grid to the two reference pairs
of classes, while $a_0=1$ forces **at least one outer axis
product to be a square**. The first conclusion is a restriction
on twists. It does not by itself exclude the vertex.

The [integer checker](joint_aligned.py) enumerates
$(A,B,n)=(u^2-v^2,2uv,u^2+v^2)$ with $u,v$ positive coprime,
$u$ odd and $v$ even, through $n=10\,000$. It tests all 1,593
such triples and uses the 1,554 for which the
[four-norm matrix](../free-support/vertex-norms.md#1-statement)
has trivial kernel, ensuring the square hypothesis for any grid
with that vertex. Its counts refer to triples, counting different
representations of a denominator separately.

| Conditions | $r=3$ | $a_0=1$ |
|---|---:|---:|
| Original aligned matrix | 1,027 | 1,265 |
| Also (1) | 1,184 | 1,449 |
| All conditions | 1,241 | 1,466 |

The full test strictly decreases $r$ on 272 triples. For
$(A,B,n)=(-87,416,425)$ the dimensions $(r,a_0)$ successively
equal $(5,3),(4,2),(3,1)$. For $(-1679,2400,2929)$ the first
two stages both give $(4,2)$, but $2929=29\cdot101$ and the
special case of §2 brings this down to $(3,1)$.

Run `python3 -B research/hadamard/joint_aligned.py`.
