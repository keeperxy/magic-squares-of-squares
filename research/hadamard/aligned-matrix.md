# A binary matrix for simultaneous aligned square conditions

**Proposed proof, 2026-12-29. AI-generated research, unrefereed.**

The two [aligned quartics](uniform-aligned.md) give square
classes over two real quadratic fields. This note restricts them
by a single binary matrix involving only factorizations and rational
residue symbols. The matrix applies to **all simultaneous rational
points**, before imposing any grid conditions. Its construction
uses the elementary local calculations in
[the support argument](aligned-support.md).

## 1. Statement

Fix a primitive triple $A^2+B^2=n^2$, $n>1$, $A$ odd.
Use
$$
 J=B^2-A^2,\qquad h_\epsilon=-4AB+\epsilon n^2,\qquad
                   d_\epsilon=5n^2-8\epsilon AB .
$$
For each $\epsilon=\pm1$ put
$$
  A_\epsilon=J(m^2-l^2)+(h_\epsilon+n\sqrt{d_\epsilon})ml,
            \qquad j_\epsilon=JA_\epsilon .
$$
Suppose $m,l$ are coprime integers such that both
$\operatorname{N}(A_\epsilon)$ are nonzero squares. As before
normalize $m$ odd, $4\mid l$ by rotation. In this note
$\chi_p(x)$ is the quadratic character **written additively**,
zero for a nonzero square and one for a nonsquare. For nonzero
integers $x$ write $x_{(p)}=x/p^{v_p(x)}$.

Use three blocks of prime indices.

* $B_0$ consists of the prime divisors of $nJ$ having odd order.
* $B_\epsilon$ consists of the prime divisors of $d_\epsilon$
  having odd order, together with the primes $p$ of order two
  modulo four for which $\chi_p((d_\epsilon)_{(p)})=0$.

Every prime in the last two blocks is one modulo four. Those
blocks are kept separate even if an index occurs in both.
The matrix below has a column for each of the three blocks'
indices, acting on a vector $(v_0,v_+,v_-)$.

**Theorem.** A solution determines a vector in the kernel of the
matrix such that in $\mathbf Q(\sqrt{d_\epsilon})$ one has
$$
 [j_\epsilon]=
 \left[\prod_{r\in B_0}(r^*)^{v_{0,r}}
             \prod_{p\in B_\epsilon}p^{v_{\epsilon,p}}\right],
 \qquad r^*=(-1)^{(r-1)/2}r.                                   \tag{1}
$$
There are always two independent kernel vectors toggling the
odd-order primes of each $d_\epsilon$, which preserve (1).
The second [reference parameter](uniform-aligned.md#4-two-explicit-classes-with-reference-points)
gives a third vector with $v_0$ all ones.
Thus **nullity three forces precisely the two reference pairs
of classes**. In this case any further solution forces rank at
least two on the corresponding curves over both quartic fields
by [the independence theorem](uniform-aligned.md).

For a proper grid with $|K|/L$ square, $v_0$ is prescribed by
[the axis and center formula](aligned-support.md#1-support).
In particular, if both axis products are nonsquares, **the
nullity must be at least four**. Indeed $v_0$ then includes some
but not all of the odd-order primes of $J$.

## 2. Matrix

Start with the symmetric matrix
$$
        \begin{pmatrix}
          D&C_+^{\mathsf T}&C_-^{\mathsf T}\\
          C_+&L_+&0\\
          C_-&0&L_-
        \end{pmatrix}.
$$

* $D$ is diagonal, with entries $\chi_r(2)$ on $r\mid n$
  and $\chi_r(3)$ on $r\mid J$.
* $C_\epsilon$ has entries $\chi_p(r)$, $p\in B_\epsilon$,
  $r\in B_0$.
* The off-diagonal entries of $L_\epsilon$ are $\chi_p(q)$
  at row $p$, column $q$. On the diagonal, for $a=v_p(d_\epsilon)$
  use
  $$
    \begin{cases}
     \chi_p((d_\epsilon)_{(p)})&a\text{ odd},\\
     \chi_p(-\mathrm i Jn\sqrt{(d_\epsilon)_{(p)}})&a\equiv2\pmod4 .
    \end{cases}                                                 \tag{2}
  $$
  Both square roots in the second row are defined modulo $p$
  and the choices of signs do not matter.

Finally append one row for every $r\in B_0$ with $r\equiv1\bmod4$.
Its entries in $B_-$ are all zero. In $B_0,B_+$ take
$\chi_r(q)$ for every column $q\ne r$, and in column $r$ take
$$
     \begin{cases}
       \chi_r(n_{(r)} B(1-\mathrm i)),\quad
            \mathrm i=-A/B\bmod r, &r\mid n,\\
       \chi_r(2J_{(r)} h_+), &r\mid J .
     \end{cases}                                                \tag{3}
$$

## 3. Proof

The case $ml=0$ is immediate with the zero vector. Otherwise
use the rational representatives
$$
  2J(a_0\pm w),\qquad a_0=J(m^2-l^2)+h_\epsilon ml,\qquad
         w^2=a_0^2-n^2d_\epsilon m^2l^2 .
$$
As in [the support proof](aligned-support.md#1-support) these
have no odd valuations outside $nJd_\epsilon$, and the rational
squarefree representative is one modulo four, determining its
sign. The integers $n,J,d_\epsilon$ are pairwise coprime.

**At $p\mid d_\epsilon$.** Write $a=v_p(d_\epsilon)$ and
$T=2Jm+h_\epsilon l$. We have
$$
    4J A_\epsilon=T^2-n^2d_\epsilon l^2
                         +4Jn\sqrt{d_\epsilon}\,ml.             \tag{4}
$$
If $p\mid ml$, the first square is a unit. Otherwise the least
order is the smaller of $2v_p(T)$ and $a/2$ unless they agree.
Use valuations normalized to $v(p)=1$.

If the square strictly dominates, $j_\epsilon$ is locally square.
For odd $a$ the other strict inequality would give order $a$
for $w^2$, impossible, and equality is also impossible. Therefore
a rational representative divided by $d_\epsilon$ to the power
$v_{\epsilon,p}$ must be locally square over $\mathbf Q_p$.
Here we used that the kernel of square classes to the ramified
quadratic extension consists of $1,[d_\epsilon]$. This is the
first diagonal in (2), since all $r^*$ may be replaced by $r$
at these split Gaussian primes.

If four divides $a$, either the first or the last term of (4)
gives even order. At a tie, at least one choice of sign of the
last term keeps this even order. The real quadratic completion
is split or unramified, so the rational class has even order too.
For $a\equiv2\bmod4$ no tie occurs. If the last term dominates,
the leading term of $w^2$ is $-n^2d_\epsilon m^2l^2$, so
$(d_\epsilon)_{(p)}$ is a square modulo $p$.
Here $p\mid T$ and $m/l\equiv-\mathrm i$ for a choice of
$\mathrm i$ modulo $p$. Hence the class has odd order and
unit character exactly the second diagonal in (2). If the
first term dominates the class is locally square, so the same
linear equation holds with $v_{\epsilon,p}=0$. This proves
all rows of $L_\epsilon,C_\epsilon$.

**At $r\mid n$.** The two fields split at $r$ by the explicit
square roots in [the center calculation](aligned-support.md#2-at-primes-of-the-vertex-denominator).
Choose $\mathrm i=-A/B\bmod r$ and lift it in $\mathbf Q_r$.
For $u=v_r(n)$, the identity
$h_\epsilon-2\mathrm i J=2\mathrm i(A+\mathrm i B)^2+\epsilon n^2$
shows that $T$ agrees with $2J(m+\mathrm il)$ modulo $r^{2u}$.
For $2v_r(m+\mathrm il)<u$ the first square in (4) dominates.
For $2v_r(m+\mathrm il)>u$ the last term dominates, with
$ml\equiv-\mathrm il^2$ and $J\equiv2B^2$. The rational class then
has order $u$ modulo two, and
$$
             \chi_r(j_\epsilon/n)=\chi_r(B(1-\epsilon\mathrm i)),
$$
where characters of classes of even order use the unit part.
At equality $u$ is even and at least one of the two embeddings
retains order $u$. This proves that the two classes have identical
order parity here. At $r\in B_0$ the two characters therefore
sum to $v_{0,r}\chi_r(2)$, proving the symmetric row by reciprocity.
The positive sign alone gives (3).

**At $r\mid J$.** Both fields split and the two orders of
$h_\epsilon+n\sqrt{d_\epsilon}$ are $0,2v_r(J)$.
As in [the axis calculation](aligned-support.md#1-support),
both classes have even order for $r\mid ml$ and otherwise have
the parity of $v_r(J)$. In the first case $A_\epsilon/J$ reduces
to $m^2-l^2$ at the second embedding. In the other case
$A_\epsilon$ reduces to $2h_\epsilon ml$ at the first embedding.
The sum of the two unit characters at $r\in B_0$ is consequently
$v_{0,r}\chi_r(3)$ since $h_+h_-\equiv3n^4$. This is the
symmetric row. If $r\equiv1\bmod4$, then in the first case
$m^2-l^2$ is a square modulo $r$. In the second one
$m^2\equiv l^2\bmod r$, since otherwise the order of $w^2$ in
the original quartic would equal the odd order of $J$.
Thus $ml$ is square in the residue field and (3) follows.

This proves (1) and the matrix conditions. Each choice of signs
of $w$ toggles exactly the odd-order primes of the corresponding
$d_\epsilon$, giving two independent kernel vectors since both
$d_\epsilon$ are five modulo eight. The second reference pair
has $v_0$ all ones by its explicit classes and the identity
$$
 d_\epsilon=((M-2\epsilon N)^2+N^2)
                       ((N+2\epsilon M)^2+M^2)
$$
when $A=M^2-N^2$, $B=2MN$. One may also use (4) directly at the reference $m=A,l=B$
with $v_r(A+\mathrm i B)=2v_r(n)$ at $r\mid n$.
The block $B_0$ is nonempty since $-J=K$ is one modulo eight
and cannot be a square by
[Fermat's descent](../four-prime-endpoints/signed.md#3-independence).
The three vectors are therefore independent.

## 4. Small examples

The [integer arithmetic script](aligned_matrix.py) uses trial
division for the small examples below. Run
`python3 -B research/hadamard/aligned_matrix.py`.
The two signs may be interchanged by changing the sign of $B$.

| $n$ | $(A,B)$ | Nullity |
|---:|:---:|---:|
| 5 | $(-3,4)$ | 3 |
| 13 | $(5,12)$ | 3 |
| 17 | $(-15,8)$ | 4 |
| 25 | $(-7,24)$ | 3 |
| 29 | $(21,20)$ | 3 |
| 37 | $(-35,12)$ | 3 |
| 41 | $(9,40)$ | 3 |
| 53 | $(45,28)$ | 4 |
| 61 | $(-11,60)$ | 3 |

At $n=17$ in a proper grid one more row applies. Here
$K=161=7\cdot23$. The [common divisor theorem](common-parts.md)
forces $7\mid L$ and $L\mid161$. Both 7 and 23 are nonsquares
modulo 17. Yet the [center character rule](aligned-support.md#3-coupling-the-signs)
gives $\chi_{17}(g_1g_2)=\chi_{17}(g_3g_4)=0$ in additive
notation. Thus $L=161$ and 7 and 23 must be on the same axis.
By [the support calculation](aligned-support.md#1-support),
$v_{0,7}=v_{0,23}$. Adding this row lowers the nullity to three.
The table and the extra row restrict the possible twists. They
do not assert the ranks of the corresponding curves.
