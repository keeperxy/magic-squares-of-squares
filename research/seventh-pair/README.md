# Complete local descent images for the seventh pair

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Take the [genus-twelve curve](../seventh-directions/README.md)
$C:Y^2=f(X)=S_7(X)$ and its Jacobian $J$. Write
$K=\mathbf Q[\theta]=\mathbf Q[X]/(f)$ and $L_p=K\otimes\mathbf Q_p$.
We determine the images of the local $X-\theta$ maps
$$
 J(\mathbf Q_p)/2J(\mathbf Q_p)
 \longrightarrow L_p^\times/(\mathbf Q_p^\times L_p^{\times2}).
$$

| $p$ | Local fields $(e,f_{\rm res})$ | Image dimension | Including scalars |
| ---: | :--- | ---: | ---: |
| 2 | $(1,2),(8,3)$ | 12 | 15 |
| 3 | $(2,1),(3,4),(1,6),(1,6)$ | 2 | 4 |

The last column is the dimension of the inverse image in
$L_p^\times/L_p^{\times2}$. These are local results only.
The [rational directions](../seventh-directions/README.md)
give separate lower bounds on the global rank.

## Representatives

At two take the three scalars $-1,2,5$, the classes $a-\theta$
for $a=-2,2,-4$, and $q(\theta)$ for the nine polynomials
$$
\begin{gathered}
 X^2-12X-10,\quad X^2-12X+10,\quad X^2-8X+6,\quad X^2-4X-2,\\
 X^2+6,\quad X^2-10,\quad X^2+8X+22,\quad (X^2-2)^2+32X,\\
 X^6+2X^4+64X^3-20X^2-128X+1560 .
\end{gathered}
$$
The sextic uses the residue degree three of the ramified field.
For $z=(X^2-2)/8$, the reduction of $z(\theta)$ there satisfies
$z^3+z+1=0$. Use the other irreducible cubic over $\mathbf F_2$
and lift it to $z^3+z^2+1+Xz+2$. Multiplying by $8^3$ gives the
listed sextic. Each root has two-adic valuation $1/2$ by the Newton
polygon. The integral $z$ reduces to a root of the chosen cubic.
Thus the ramification degree is a multiple of two and the residue
degree a multiple of three, exhausting degree six. Its class supplies
the fifteenth direction.

At three take $-1,3,1-\theta,\theta^2-10\theta+8$.

For a linear witness, $f(a)$ is a nonzero local square. For each
higher-degree witness the certificate verifies that $q$ is
irreducible over $\mathbf Q_p$ and $f(\alpha)$ is a nonzero square
in the field of a root $\alpha$. The orbit of a point over $\alpha$,
minus its degree times one infinity, contributes the norm of
$\alpha-\theta$, hence $q(\theta)$ for these even degrees.
The contribution of either infinity is trivial modulo scalars,
as $(X-\theta)/X$ is square sufficiently close to infinity.

## Completeness

Use the [even-degree Kummer description](../third-pair/rational-pair.md#1-the-descent-map-and-its-kernel)
with 26 roots. The scalar classes inject at each prime, as checked
by independence of the displayed columns. Thus no quadratic extension
of $\mathbf Q_p$ embeds in every field factor. An invariant subset
of roots up to complement must itself be invariant. Otherwise the
character describing interchange with its complement cuts out such
a quadratic extension, since each root stabilizer fixes its sign.

All $m$ local factors have even degree. Hence the even subsets
up to complement give $\dim J[2](\mathbf Q_p)=m-1$. The difference
of the two infinities is nonzero modulo doubling. Its geometric
halves correspond to odd subsets up to complement, since doubling
a branch point minus one infinity gives this difference and all
other halves differ by two-torsion. No odd subset is invariant.
This difference lies in the kernel of the displayed map.
The local group has an open subgroup isomorphic to $\mathbf Z_p^{12}$,
so its quotient by doubling has dimension $m-1+12[p=2]$.
Subtracting one gives precisely the upper bounds attained above.

The [PARI/GP certificate](verify.gp) uses orders maximal at the
primes under consideration. It records valuation parity and the
unit modulo squares after removing the valuation with a fixed
anti-uniformizer. Units are tested modulo the prime ideal to power
$2e+1$ at two and to power one at three, sufficient by Hensel's lemma.

~~~sh
gp -fq -s 160M research/seventh-pair/verify.gp
~~~
