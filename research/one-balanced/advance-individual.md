# A power bound from any single full direction

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** Under the [one-balanced hypotheses](README.md),
every one of the three full block products satisfies
$$
                  \boxed{\quad Q_i>e^{3/35}/8.\quad}
$$
In particular fixing *any* one of them bounds the center root
by $(8Q_i)^{35/3}$ without an ineffective step. The numbers of
primes per direction and their exponents are unrestricted.
Here are some stronger bounds, using the [usual indices](bounds.md#1-indexing-the-comparisons).
$$
 \begin{array}{c|c|c}
   &\text{corner omitted}&\text{edge omitted}\\ \hline
   m=3 & Q_i>e^{3/25}/2^{10} & Q_i>e^{3/35}/8\\
   m=1,\ i=z & Q_i>e^{38/187}/2^{17} & Q_i>e^{1/8}/8\\
   m=1,\ i\ne z & Q_i>e^{4/17}/2^{13} & Q_i>e^{3/16}/8
 \end{array}
$$

## 1. Vieta height propagation at $m=3$

Write $E=\log e$, $g=\log P$, $s_i=\log Q_i$ and $l=\log 5$.
For any two full vertices use the
[projected biquadratic](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration),
taking the third full direction as the orientation for projection.
The missing vertex up to inversion is $t$ (there denoted $\tau$),
and the variables $U,V$ are the two selected vertices up to
inversion and units. Write $h$ for log norm of the reduced
Gaussian denominator. For $m=3$ we have
$$
                  h(t)=3g,\qquad h(U)=g+4s_j,\qquad h(V)=g+4s_i .
$$
These follow from the absolute dot products $3,1,1$ of the balanced
row with the respective directions.

Here the variables have **smaller** absolute orders than $t$ at
$\pi$ above $p$, but every replacement preserves their absolute
order $k$. Indeed take the place where $t$ has a pole of order
$3k$. In the quadratic in $U$, the leading and constant
coefficients are
$$
        A=d_{12}+d_{10}V/t+d_{32}tV+d_{30}V^2,
                     \qquad -V^2\bar A .
$$
The minors $d_{ij}$ have magnitudes 1 or 2. If $V$ has a pole
of order $k$, both coefficients have order $-4k$ by a unique
minimal term in each. If $V$ has a zero of order $k$, both orders
are $-2k$. Thus $U$ and its replacement have opposite orders.
The same reasoning works upon interchange.

Now use $h(U')\ge g$ in the [height recurrence](../near-full/vieta.md#3-bounded-second-differences)
$h(U)+h(U')\le 2h(V)+2(3g+l)$ and sum over the two $j\ne i$.
This gives
$$
          s_j\le2s_i+3g/2+l/2,\qquad E\le 5s_i+4g+l.              \tag{1}
$$
At a corner $e>P^7/14$ by [the elementary calculation](advance.md),
giving $Q_i>e^{3/35}/2$. Using
$e>2^{-116}P^{10}$ from [the corner certificate](advance-corner.md)
gives the stronger corner bound in the table.

## 2. The case $m=1$

Now $h(t)=g$, and vertex $i$ has height $g+4s_i+2g\delta_i$
with $\delta_i=[i=z]$. The
[order bound for all iterates](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration)
gives height at least $g$ throughout. Make $n$ alternating replacements
starting with $j$ in the pair $i,j$. The upper recurrence gives
$$
         s_j\le(1+1/n)s_i+
        ((n+1)/4+(1+1/n)\delta_i/2-\delta_j/2)g+(n+1)l/4.
$$
Summing over the other two vertices gives
$$
   E\le(3+2/n)s_i+
    (1+(n+1)/2+(1+1/n)\delta_i-(1-\delta_i)/2)g+(n+1)l/2 .
$$
At either omission $e>2^{-16}P^8$ by
[the edge certificate](advance-edge.md) and
[the elementary corner estimate for $m=1$](advance-vieta.md).
Take $n=2$ if $i=z$, and $n=3$ otherwise. This gives both
$m=1$ edge bounds in the table for either omission. For the
stronger corner bounds use $e>2^{-216}P^{17}$ and $n=3,4$
respectively.

## 3. Weighted polynomials for $m=3$ at an edge

Use the [edge notation and series](advance-edge.md#2-a-local-branch-with-no-choice-of-residue-parameter)
with $d$ omitted. For either sign $\sigma=r_a r_b$ set
$t=\mu t_0$, $w=\mu v$, $\mu=-\sigma$. Thus $Z=1$, and
the system in both cases is
$$
   (Y+1/Y)(1+t^2w)=2B+t^2w/(2B),\qquad
   (Y-1/Y)(1-t^2w)=t(2B/w+w^2/(2B)).
$$
For $\sigma=-1$ this is the 'three' case, with $C=Y$.
For $\sigma=1$ call the case 'plus', taking $C^2=Y$ and using
only even powers of $D$, just as in 'positive' there.

Fix a block $Q_i$. In the trace of $C^n D^j w^{l'} t^h$
with the usual multiplier $2^{\max(j,0)}$ the exponents on the
full phases are, up to simultaneous negation,
$$
             (-rn-j,rn-j,4l'+2j),\qquad
             r=2\text{ for 'three', }1\text{ for 'plus'}.
$$
Use magnitude bound 24 for block $i$ and 4 for each other block.
Keep the lexicographically nonnegative tuples $(n,j,l',h)$
with $n,|j|,|l'|\le24$, $|h|\le17$ and $l'+h\equiv0\bmod3$.
Use order 18 and bit bound 180. By exchanging the corners it
suffices to take $i=a,c$. In 'plus' with $i=a$, the
[comparison at $a,b$](bounds.md#1-indexing-the-comparisons)
already gives $P^4<2Q_aQ_b$. With (1) this gives
$5g/2<3s_a+\log2+l/2$ and hence the desired result directly.

For the other three cases run [the weighted certificate](advance_individual.py)
with python-flint 0.9.0 and assertions enabled.
~~~sh
python3 -B advance_individual.py
~~~
The columns are case, exponent bounds, matrix dimensions, number of
retained vectors, residue tuples, tuples needing §4 and bit bound.
~~~
three (24, 4, 4) 804 1663 16 96 0 180
three (4, 4, 24) 788 1546 8 96 0 180
plus (4, 4, 24) 788 1592 14 192 24 180
~~~
The residue check in 'plus' takes $-w$ a fourth power and uses
the 'positive' rules for $C,D$. Given nonvanishing, as in
[the edge proof](advance-edge.md#6-reproduction-and-conclusion) we have
$$
             P^{36}<2^{180}Q_i^{24}\prod_{j\ne i}Q_j^4 .
$$
Thus $40g<180\log2+20s_i+4E$. By (1),
$6E<70s_i+180\log2+10l$, proving $Q_i>e^{3/35}/8$.

## 4. A change of variables at 11

It remains to check the 24 residues in 'plus'. Set $b_0=2B$,
$Y=C^2$. The script verifies
$$
               C=1,\qquad b_0^2=1,\qquad w^3=-1,\qquad
               t^2=w^2\qquad\text{modulo }11 .
$$
Put
$$
           t'=t/(wY^2),\qquad w'=Y^3w^3/b_0.
$$
Substitution turns the system of §3 into the 'both' equations
of [the edge proof](advance-edge.md#2-a-local-branch-with-no-choice-of-residue-parameter)
with variables $t',w'$. In fact $t'^2w'b_0Y=t^2w$ and
$t'(b_0Y^2+w'/Y)=t(b_0/w+w^2/b_0)$. We now have
$t'^2=1$ and $w'=-b_0$ modulo 11. Also $C\ne1$ as a Gaussian
number by disjoint supports.

For $a=(l'+h)/3$ the monomial including its multiplier becomes
$$
   2^{\max(j,0)+a}C^{n+4h-6a}D^{j+2a}(w')^a(t')^h .
$$
This uses $b_0=2D^2$. The script changes the multiplier to
$2^{\max(j+2a,0)}$, transferring the difference of exponents to
the coefficient and clearing any powers of two in the denominators
by one common factor. It then performs the
[quadratic reduction](advance-edge.md#5-dividing-by-a-sixth-power-at-the-eight-residues),
this time modulo $(C-1)^5$. For a retained trace sum it checks
that both remainder coefficients vanish identically through degree
three and the degree-four combination is a unit at all four
possibilities for $(b_0,t')$. This proves the required nonvanishing.
