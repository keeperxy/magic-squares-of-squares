# The explicit gap for the minority block

**Proposed computer-assisted proof, 2026-12-27.** AI-generated
mathematics, unrefereed. Under the [three-to-one hypotheses](README.md),
$e>1000 P^4$. Only the integer quotients and local residues have finite
search ranges. The center, its primes and their exponents are unrestricted.

## 1. Variables and ranges

Retain the signs, rows and notation of
[the diagonal quartic](README.md#1-three-simultaneous-quotients).
Suppose $e\le1000 P^4$. For each of $t=a,c$ and each of the eight
$s=(1,\pm1,\pm1,\pm1)$ use $C_i=\sum_j c_{ij}$. By
[the quotient congruences](quotients.md) the nonzero integers $m_i$
satisfy
$$
 \begin{array}{ll}
 m_i\in C_i(1+240\mathbb Z) & (C_i\ne0),\\
 m_i\in 28800\mathbb Z & (C_i=0).
 \end{array}
$$
In the second line $28800=128\cdot9\cdot25$. Use the inclusive
product bounds $16\,000\,000$ and $27\,000\,000$, respectively,
by (4) of the main note.

For a test prime $p$ set
$$
 g=\gcd(8,p-1),\qquad [x]=x^{(p-1)/g}\bmod p .
$$
This includes $[0]=0$. We give a finite set containing the possible
triples $([m_i])_{i\ne t}$, allowing $p$ to divide the center.

Let $B_t=P$ and $B_i=Q_i$ otherwise. Write $\beta_j$ for the
norm-one Gaussian ratio attached to the whole block $B_j$, using
the chosen row orientations. The
[Gaussian formula](../global-gaussian/one-full.md#1-normalization)
gives
$$
 V_j=W_j^{s_j},\qquad V_t=\prod_l\beta_l^2,\qquad
 V_t/V_j=\beta_j^4\quad(j\ne t). \tag{1}
$$
There is no unit ambiguity with these root signs. For $p\nmid B_j$
the reduction of $\beta_j$ in the norm-one group of order
$n=p-(-1/p)$ satisfies
$$
                  \beta_j^{n/2}=\chi_p(B_j)
$$
by Frobenius or the two split coordinates. Here $\chi_p$ is the
quadratic character.

## 2. Residues away from the center

Suppose $p\nmid e$. All four $W_j$ are squares in the norm-one
group and lie in the same coset of fourth powers, since
$W_j^{n/4}=\chi_p(e)=:\epsilon$. For each of the two cosets
enumerate all four-tuples of its elements whose imaginary parts
have the form $(a',b',a'+b',a'-b')$. This allows zero and repeated
residues. For each such tuple use
$$
 f_i=\sum_j c_{ij}\Re W_j,\qquad m_i=f_i e^2/(P Q_i)^4\pmod p .
$$
For $g=2$ include the triple $([f_i])$. For $g=4$ include
$(\epsilon[f_i])$. For $g=8$ evaluate the phases in one split
component and include
$$
          \left(\eta[f_i]\,[V_t/V_i]\right)_{i\ne t}
                  \quad\text{for both }\eta^2=\epsilon .
$$
In fact (1) gives $[V_t/V_i]=\chi_p(Q_i)$ and one can take
$\eta=e^{(p-1)/4}\chi_p(P)$. Switching split components does not
affect the sign $[V_t/V_i]$.

## 3. Residues at a center prime

This part is needed only for split $p$. Let $l$ be the index with
$p\mid B_l$. Its sign row $r$ is $s$ if $l=t$, or $s$ with slot
$l$ flipped otherwise. Choose the prime above $p$ with this
orientation. Put $H_j=2R_j\bmod p$. Each is a nonzero fourth power
since exactly one of the conjugate Gaussian fourth powers
$R_j\pm\mathrm iD_j$ survives at the oriented prime. Also
$H_j=-2\mathrm i r_j D_j$ there. Thus for $b'=b/a\bmod p$,
$$
  h_j=H_j/H_a=r_a r_j D'_j,\qquad
             D'=(1,b',1+b',1-b').
$$
Enumerate $b'\in\mathbb F_p$ retaining only tuples of nonzero fourth
powers $h_j$.

For a form indexed by $i\ne t$ there are two cases.

* If $l=t$ or $l=i$, the row agrees with $s$ on the triple.
  For each slot of the triple, $E W_j^{-s_j}$ is a local unit
  reducing to $H_j$. Therefore
  $$
     m_i=\left(\frac e{P Q_i}\right)^4
             \sum_{j\ne i}\frac{c_{ij}}{E W_j^{-s_j}}
     \equiv (Q_k Q_u)^4 H_a^{-1} z_i,\qquad
     z_i=\sum_j c_{ij}/h_j ,
  $$
  where $k,u$ are the other two majority indices. The exact equality
  uses $E^2=e^4$ and $F_i=E\sum_j c_{ij}V_j$. The index $i$
  has zero coefficient.
* Otherwise only the term $l$ in that expression for $F_i$ survives.
  Thus
  $$
             m_i\equiv H_a z_i/(P Q_i)^4,\qquad z_i=c_{il}h_l .
  $$

If $g=4$, enter $([z_i])$. If $g=8$, we also need the quadratic
characters of the three blocks prime to $p$. For $j\ne t,l$,
(1) gives $\beta_j^4\equiv h_j/h_t$ by using the surviving
reciprocal expressions at both slots. When $l\ne t$ we also have
$$
  \beta_t^4=V_t V_l\bigg/\prod_{j\ne t,l}\beta_j^4,\qquad
  V_t V_l\equiv h_l/h_t.
$$
Thus the code uses $d_j=[h_j/h_t]$ for $j\ne t,l$ and, when needed,
$d_t=\prod_{j\ne t}[h_j/h_t]$. These are exactly $\chi_p(B_j)$
at the required indices. In the first case above multiply $[z_i]$
by $d_kd_u$ and in the second by $d_t d_i$. Include the resulting
triple and its negative, since $[H_a]=[H_a^{-1}]=\pm1$ is common.
This permits arbitrary exponents at $p$.

## 4. Finite certificate

Run from the repository root with Python 3 and the standard library.

~~~sh
python3 research/full-parity-split/levels.py
~~~

[The checker](levels.py) uses the split primes from 7 to 269, the
inert primes from 7 to 59 and the inert prime 191. It enumerates the
levels in order of absolute value, breaking ties by index. For a
product bound $B$ the smallest magnitude $x$ has $x^3\le B$, the
next $y$ has $y^2\le B/x$ and the largest is at most $B/(xy)$.
It keeps a triple only when all local tables admit it. No choice
made at one prime constrains the choices at another.

With $s_a=1$, the signs in the table are $(s_b,s_c,s_d)$. A surviving
triple is always exactly $(C_i)_{i\ne t}$.

| Signs | $t=a$ tested | Surviving $(m_b,m_c,m_d)$ | $t=c$ tested | Surviving $(m_a,m_b,m_d)$ |
|---|---:|---|---:|---|
| $+++$ | 1134 | none | 944 | none |
| $++-$ | 208471 | $(-2,1,1)$ | 944 | none |
| $+-+$ | 68899 | $(-2,-1,3)$ | 28843 | $(-4,-2,3)$ |
| $+--$ | 34243 | $(-4,1,3)$ | 28843 | $(-2,-4,3)$ |
| $-++$ | 1134 | none | 944 | none |
| $-+-$ | 68899 | $(-2,3,-1)$ | 87337 | $(4,-2,-1)$ |
| $--+$ | 208471 | $(-2,1,1)$ | 944 | none |
| $---$ | 34243 | $(-4,3,1)$ | 87337 | $(2,-4,1)$ |

## 5. The three remaining quartics

Using weights $(1,1,1)$ for $t=a$ and $(1,1,2)$ for $t=c$ in the
[diagonal equation](README.md#1-three-simultaneous-quotients), then
dividing by the coefficient gcd and permuting variables, gives
$$
 X^4+Y^4=2Z^4,\qquad X^4+2Y^4=3Z^4,\qquad X^4+3Y^4=4Z^4
$$
in four, four and two rows respectively. Here $X,Y,Z$ are the three
positive pairwise coprime majority block products, each greater than one.

The first is excluded by [Euler's theorem on three fourth powers
in progression](../global-descent/near-progression.md). For the second
we use [Rouse's solution][rouse], which reduces it to a genus-two
calculation. For the third we use Lucas's result, recorded together
with the second equation in [the survey, §2.1, p. 8][survey].
All three give $X=Y=Z$ on positive solutions. This is impossible,
completing the explicit exclusion. The Python calculation concerns
the level reduction only. The Diophantine results in this paragraph
are separate inputs.

[rouse]: https://mathoverflow.net/questions/480114/what-are-the-integer-solutions-to-x42y4-3z4/480861
[survey]: https://arxiv.org/pdf/2412.11933#page=8
