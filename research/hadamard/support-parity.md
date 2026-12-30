# When the outer characters restrict the aligned supports

**Proposed lemma, 2026-12-30. AI-generated research, unrefereed.**

The character conditions at the outer gcds can impose a restriction
even when every prime of the vertex denominator is one modulo eight.
In particular, at a prime $p\equiv9\pmod{16}$ where two is a fourth
power, **both** $A+B$ and $A-B$ must supply a prime for the
[coupled support test](../prime-vertices/fourth.md#2-coupled-supports-and-the-two-references)
when $p$ is the only prime of odd order in the denominator.

## 1. Two projections of the character conditions

Take a signed vertex $(A+\mathrm i B)/n$ of a proper primitive grid,
in lowest terms, with $A$ odd and $n$ nonsquare. As in the
[aligned support calculation](aligned-support.md#1-support),
assume $|A^2-B^2|/L$ is square. Write $D=\operatorname{sf}(n)$,
$P=\{p:p\mid D\}$ and $P_i=\{p\in P:p\equiv i\pmod8\}$
for $i=1,5$. Let $S_+,S_-$ contain respectively the primes of odd
order in $A+B,A-B$. They are disjoint, and their union $S$ is
the odd-order support of $L$. Use additive quadratic characters,
so $\chi_p(t)=1$ means a nonsquare. Symbols $(t/p)$ retain their
multiplicative meaning. Put
$$
 N=(\chi_p(q))_{q\in S,p\in P},\qquad
 Q=\{q\in S:(N\mathbf1)_q=1\},\qquad H=\mathrm{diag}(N\mathbf1).
$$
By reciprocity $Q$ consists of the $q$ with $(n/q)=-1$.
Write $N_1$ for the columns indexed by $P_1$.

Let $x,y$ be the common support bits of the two aligned classes
$[j_\epsilon]$ at $P,S$, respectively. By the support calculation,
$x$ records $N_E$ and $y$ records the selected axis product
$\Lambda$ modulo squares. Consider just the two equations of the
[joint calculation](joint-aligned.md)
$$
             Nw=Hy,\qquad N^{\mathsf T}y=\mathrm{diag}(1_{P_5})x.       \tag{1}
$$
For the first equation $w$ records the product of the central
gcd classes of the opposite corner and one edge. For example,
use $G_bG_d$ when $\Lambda=g_1g_2$, in the notation of the
[local character rules](edge-denominator.md#1-local-character-rules). At $q\mid\Lambda$ the three
slots on the vanishing line have equal characters, so the opposite
corner times an edge has character $\chi_q(D)$. At the other
axis that product has character zero. The second equation evaluates
the character of $\Lambda$ at the center primes. This is zero
on $P_1$. On $P_5$ the deficiency is in a corner. The two
signed edge indices agree exactly when the edge sum has larger
magnitude than the corner sum, which is exactly $x_p=1$.
This gives the second equation by the same local rules.

**Proposition.** The codimension of the possible $y$ after
eliminating $w,x$ in (1) is
$$
                r=\dim\bigl(\operatorname{im} N_1+
                                      H\ker N^{\mathsf T}\bigr).
$$
For the joint support $(x,y)$ after eliminating $w$ it is
$r+|P_5|$. These are exact codimensions for (1) alone.
In particular the joint restriction is nonvacuous exactly when
$N\ne0$.

Indeed $Hy\in\operatorname{im}N$ says that $y$ is orthogonal
to $H\ker N^{\mathsf T}$. The second equation requires
$N_1^{\mathsf T}y=0$ and fixes exactly the $P_5$ coordinates
of $x$. Finally the sum of all rows of $N$ equals $1_{P_5}$,
as shown in §2. Thus $N=0$ implies $P_5$ empty. The zero and all-one supports
always pass (1). When $S$ is nonempty, (1) alone forces a
square axis product exactly when $r=|S|-1$, since this is
equivalent to forcing $y$ constant.

For the first equation alone, the codimension is
$$
      |Q|-\operatorname{rank}N+\operatorname{rank}N_{S\setminus Q,*}.
$$
Indeed $w$ must annihilate all rows off $Q$, and its image on $Q$
then has dimension equal to the difference of the two ranks.
Equivalently, a constraint appears precisely when a product of
distinct $q\in S$, at least one from $Q$, is square modulo every
$p\in P$. The corresponding $y$ bits from $Q$ have even sum.
Combining the two equations always gives
$$
                 \sum_{q\in Q}y_q=\sum_{p\in P_5}x_p .
$$

## 2. Which factors supply primes?

The next identities depend only on the primitive triple.
There is an alternative description of $Q$ needing no symbols at all.
For **any** prime $q\mid A^2-B^2$,
$$
             (n/q)=-1\quad\Longleftrightarrow\quad
                      q\equiv7,9\pmod{16}.
$$
Indeed, the reduction of $U=(A+\mathrm i B)/n$ satisfies
$U^2=\pm\mathrm i$, so it has order eight in the norm-one group
of $\mathbf F_q[T]/(T^2+1)$, with $\mathrm i=T$. It is cyclic of order
$q-(-1/q)$, also in the split case. Write
$A+\mathrm i B=\pm(u+\mathrm i v)^2$, $n=u^2+v^2$.
The overall sign is square in the group. The reduction of
$(u+\mathrm i v)^2/n$ is a square in this group precisely when
$n$ is square in $\mathbf F_q$. One direction follows by dividing
$u+\mathrm i v$ by a square root of $n$. Conversely, division by
a norm-one square root of $(u+\mathrm i v)^2/n$ gives an element
of square and norm both $n$, hence fixed by conjugation.
An element of order eight is nonsquare just when the group
order is divisible by eight but not by sixteen, as claimed.
In particular $|Q\cap S_\pm|$ is odd exactly when
$A\pm B\equiv\pm7\pmod{16}$, with either sign on the right.
Indeed all prime factors are $\pm1\bmod8$, so multiplication
modulo sixteen up to sign counts the $\pm7$ factors by parity.

For $p\in P$ take $i_p=-A/B\bmod p$ and put
$\theta_{p,\pm}=\chi_p(1\mp i_p)$. Then
$$
       \sum_{q\in S_\pm} N_{q,p}=\theta_{p,\pm},
       \qquad \theta_{p,+}+\theta_{p,-}=\chi_p(2).
$$
Indeed $B$ is a square modulo $p$. In the primitive
Pythagorean parametrization $n=u^2+v^2$, $B=\pm2uv$, the
ratio $u/v$ is a square root of $-1$ modulo $p$, of the same
character as $2$. Since $p\equiv1\pmod4$, signs are immaterial.
The identities now follow from $A=-i_p B$ and
$(1-i_p)(1+i_p)=2$. In particular
$$
 |Q\cap S_\pm|\equiv\sum_{p\in P}\theta_{p,\pm}\pmod2,\qquad
 \sum_{q\in Q\cap S_\pm} y_q=\sum_{p\in P}w_p\theta_{p,\pm}.
$$

For $p\in P_1$ both signs give the same bit, with
$$
        (-1)^{\theta_{p,\pm}}
             =(-1)^{(p-1)/8}(2/p)_4 .
$$
Here $(2/p)_4=2^{(p-1)/4}\bmod p$ is a sign.
In fact $(1\mp i_p)/\sqrt2$ is a primitive eighth root, giving
the first factor, while $\sqrt2$ gives the second. Whenever
this product is negative, the $p$ column of $N_1$ is nonzero
on **each** side. This gives a nontrivial restriction on $y$
for any such $p$ even when $n$ has other prime factors.

If $D=p$ then the first equation in (1) makes all $y_q$ on $Q$
equal. For $p\in P_1$ with the displayed product negative, each
side contributes an odd number of indices to $Q$, proving the
opening claim. For $p\in P_5$ exactly one side contributes an
odd number, and the common bit on $Q$ equals $x_p$.

Two small composite examples illustrate the distinction.
For $(n,A,B)=(65,33,56)$ the rows of $N$ at $89,23$ in column
order $5,13$ are $(0,1),(1,0)$. Both primes are in $Q$ but
$y$ alone is unrestricted. For $(145,-143,24)$ the rows at
$7,17,167$ in column order $5,29$ are $(1,0),(1,1),(1,0)$,
forcing $y_7=y_{167}$. These examples concern the binary
conditions only and make no existence claim about grids.

## 3. A check on the center, without a square-quotient hypothesis

For this section $n$ may also be square. Neither of the following
axis identities requires $|A^2-B^2|/L$ square. Let $e$ be the
positive center root and $g_a,g_b,g_c,g_d$ the four central
pair gcds. For **every** vertex,
$$
          (e/g_1g_2)=(n/g_1g_2),\qquad
          (e/g_3g_4)=(n/g_3g_4),                               \tag{2}
$$
where symbols with composite denominators are Jacobi symbols.

Indeed any $q\mid L$ is away from $e$. The phases $U,Z_c,Z_d$
all reduce to elements of order eight, since $q\mid A^2-B^2$
by the [common divisor theorem](common-parts.md#1-statement)
and both edge offsets are $\pm1$ there. The square test in §2
therefore gives
$$
          (n/q)=((e/g_c)/q)=((e/g_d)/q),
$$
using the [phase denominators](common-parts.md#2-denominators-and-a-norm-identity).
Every prime dividing $g_c$ is one modulo eight, because an
edge deficiency makes two square there. Each such prime has
trivial character on both axis products by the
[center character rule](edge-denominator.md#1-local-character-rules).
Thus multiplying over either axis with multiplicities and using
reciprocity removes $g_c$, proving (2).

In fact all four individual signs are the same. With $G_j$
the squarefree part of $g_j$, for $i=1,2,3,4$ we have
$$
          (en/g_i)=(G_c/g_i)=(g_i/G_c)
            =(G_a/G_c)\prod_{p\mid G_c}(2/p)_4 .
$$
The last equality is the row with missing slot $c$ in
[the center table (5)](edge-denominator.md#1-local-character-rules).
The same formula holds with $d$ in place of $c$. In particular
all four signs are positive if either edge class is trivial.

Multiplying both identities, reciprocity gives
$(2/e)=(L/e)=(L/n)=(2/n)$, since the center character rule
gives $(L/p)=(2/p)$ at every center prime. All the center
primes are one modulo four, so
$$
                 e\equiv n\pmod8 .
$$
Also $n\equiv g_a g_b g_c g_d\pmod8$ by equality of square
classes. Since $g_c,g_d\equiv1\pmod8$, the
[congruence modulo three](common-parts.md#1-statement) gives
$$
                  g_c\equiv g_d\equiv e\,g_a g_b\pmod{24}.
$$
For full rows this recovers the
[known center congruence](../full-parity-split/quotients.md#1-statement).

The congruence $e\equiv n\pmod8$ alone also follows at two.
For each slot $j=a,b,c,d$ write $n_j=e/g_j$. Parametrizing
$Z_j$ as in §2 gives
$v_2(j)=v_2(\Im Z_j^2)=2+v_2(uv)$ with $n_j=u^2+v^2$.
Hence $n_j\equiv1+j/2\pmod8$ in $\mathbf Z_2$, according as
the even parameter has order one or higher. Since $c=a+b$
and $d=a-b$, we have $n_c\equiv n_d\equiv n_a n_b\pmod8$.
Thus $n\equiv\prod_j n_j\equiv n_c\equiv e\pmod8$.
