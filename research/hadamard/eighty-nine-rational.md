# The rational abscissa image at 89

**2026-12-30. Proposed computer-assisted proof, AI-generated and
unrefereed.** Put
$$
 h=20401,\qquad J=-4879,\qquad
 M=J^2(h^2+4J^2)=(89J)^2\cdot64565.
$$
On $E:y^2=x(x^2+M)$ over $\mathbf Q$, the image of the
abscissa in $\mathbf Q^\times/\mathbf Q^{\times2}$ is precisely
$\{1,64565\}$, using the usual values $1,M$ at infinity
and $(0,0)$. Run [the certificate](eighty_nine_rational.gp)
from the repository root with PARI/GP 2.17.3 or 2.19.1.

~~~sh
gp -fq -s128M research/hadamard/eighty_nine_rational.gp
~~~

## 1. Possible Kummer classes

The [local conditions on the rational abscissa](../prime-vertices/adjacent.md#2-a-doubling-coset-over-the-rationals)
apply since $M>0$ and $M\equiv5\pmod8$. Running
[dualclass](../prime-vertices/adjacent.gp) on the squarefree
divisors leaves
$$
           1,\quad c=25789,\quad 64565,\quad 1216265 .
$$
The last class is $64565c$. Translation by $(0,0)$ takes
$x$ to $M/x$, so it suffices to exclude $[x]=[c]$.

Write $K=\mathbf Q(\sqrt{-64565})$, $R=-89J\sqrt{-64565}$,
so $R^2=-M$. Put $S=\{2,5,7,17,37,41,89,349\}$, the prime
support of $2M$. For a hypothetical point with $[x]=[c]$ the
Kummer coordinates in root order $0,R,-R$ are
$$
       ([c],[\beta],[\bar\beta]),\qquad \beta=x-R.
$$
Here $[\mathrm N\beta]=[c]$. At every prime of $K$ outside
$S$, $\beta$ has even order. Indeed a pole of $x$ has even
order by the curve equation. For integral $x$ at most one
of the three factors of $y^2$ can have positive order there.

Take $\beta_0=-16376c-11R$. Its norm is $c\cdot8002257^2$,
and the script verifies even order outside $S$. Since
$\beta/\beta_0$ has square norm, its class comes from a rational
number. To see this, divide by a rational square root of its
norm and use Hilbert 90, noting that $z/\bar z$ has class
$[\mathrm Nz]$. As $K$ is unramified outside $S$, the
rational multiplier has even order outside $S$. Thus
$$
        [\beta]=[\beta_0]\cdot b,\qquad
        b\in\langle[-1],[p]\ (p\in S)\rangle .
$$

## 2. An everywhere locally soluble two-covering

Use the class $(1,c,c)$ with covering coordinates
$(z,u+vR,u-vR,w)$, all of $z,u,v,w$ rational over the base.
The two equations
$$
   z^2-c(u\pm vR)^2=\pm Rw^2
$$
amount to $z^2=c(u^2-Mv^2)$ and $2cuv+w^2=0$.
There are real points, for example $(z,u,v,w)=(\sqrt c,1,0,0)$.
At odd primes outside $S$ the covering has smooth reduction,
as is clear from the two diagonal quadrics after adjoining
$R$. The four coefficients of the pencil vanish at four
distinct parameters. Thus the reduction is a smooth complete
intersection of genus one. It has a point by the Hasse bound,
which lifts by Hensel.

At $p\in S$ use
$$
      (z,u,v,w)=(c t,c,-2n^2,2nc),\qquad
      t^2=c-4(M/c)n^4 .
$$
The certificate chooses one root at each prime, with the
following residues modulo $8$ at two and $p^{1+v_p(t)}$
elsewhere.

| $p$ | 2 | 5 | 7 | 17 | 37 | 41 | 89 | 349 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $n$ | 1 | 1 | 1 | 1 | 4 | 12 | 1 | 1 |
| $t$ | 3 | 3 | 1 | 136 | 5 | 164 | 35 | 115 |

## 3. Tangent calculation

Apply [the Cassels pairing calculation at 65](sixty-five.md#4-a-tangent-pairing-for-the-second-row)
over $\mathbf Q$. Take the tangent on the conic omitting
$z$ at $(u,v,w)=(1,-1/(2c),1)$. On the conic omitting
$u+vR$ take the point $(z,u-vR,w)=(a,b_1,1)$, where the script
gives $a,b_1\in K$ explicitly and verifies $a^2-c b_1^2=-R$.
The two tangents are
$$
     L_0=2cv-u+2w,\qquad
     L_1=az-c b_1(u-vR)+Rw .
$$
The third is $\bar L_1$. Taking $R$ as the representative
of the conjugate pair, the pairing against the supposed
rational point is the product over the places $P$ of $K$ of
$$
                     (\beta,L_0 L_1)_P .
$$
In particular both places over a split prime use the same
base point. A rational point pairs trivially.

At primes above $S$ the script verifies the local square
classes at the displayed lifts. If $\tilde t$ is the
approximation to $t$ then
$$
 e=v_p(\tilde t^2-c+4(M/c)n^4)-v_p(2\tilde t)
        >v_p(2\tilde t)
$$
gives $v_p(t-\tilde t)\ge e$ by Hensel. The error in $L_1$
has order at least $e v_P(p)+v_P(ac)$, checked to exceed
$v_P(\widetilde L_1)+2v_P(2)$. The value of $L_0$ is exact.
Outside $S$, the [unimodular conic argument](sixty-five.md#4-a-tangent-pairing-for-the-second-row)
shows that on a primitive lift the valuation parity of $L_0L_1$
equals that of the fractional ideal $(a,b_1,1)$, since $L_0$
is primitive. We may choose a lift avoiding the tangent zeros
by local smoothness. Thus the outside factors are obtained
from the unit characters at the odd-order primes of this ideal.
The archimedean place of $K$ is complex.

With these fixed lifts the products at the arguments
$\beta_0,-1,2,5,7,17,37,41,89,349$ in place of $\beta$
are respectively
$$
                   -1,+1,+1,+1,+1,+1,+1,+1,+1,+1 .
$$
These are evaluations of symbols with fixed second
arguments. No Selmer condition on the individual multipliers
is required. Multiplicativity gives $-1$ for every $\beta$
in §1, contradicting triviality of the pairing. This proves
the abscissa assertion.
