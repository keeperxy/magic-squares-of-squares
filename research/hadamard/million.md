# A million bound from four outer gcds

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**

In a primitive magic square of nine distinct positive squares
assume all center primes are full and exactly four directions of
one parity occur. If **both products of opposite outer root gcds
are nonsquares**, then **every whole block exceeds one million**.
A block can contain several prime powers. The other three blocks
are unrestricted in size.

In particular, suppose the center root $e$ has exactly four prime
divisors, all full with the same parity. The
[endpoint rank restriction](../endpoints/) forces four occupied
directions. The independent
[axial integer obstruction](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/248c6841c40b3d9beb5884a60bae8d9cbd101562/research/axial-integers/README.md#1-statement)
gives the two nonsquare products since each direction contains
a single prime power. Hence
$$
          p^k\parallel e\quad\Longrightarrow\quad p^k>10^6 .
$$
This bounds the entire prime power. A smaller base prime could
still occur to a higher exponent. The general four-prime case
remains open.

## 1. The input list

Use the [Hadamard orientation](README.md#1-orientation) and take
one block of norm $B$. The [quartic rule](../four-prime-endpoints/quartic.md)
and simultaneous conjugation let us take $\alpha=x+\mathrm i y$
with $x,y>0$, $x$ odd, $8\mid y$, $\gcd(x,y)=1$ and
$x^2+y^2=B$. In particular $B$ is odd, so equality with $10^6$
is impossible. For its row $s$ write
$$
      U=\prod Z_j^{s_j}=\alpha^8/B^4,\qquad K=\Re(\alpha^{16}).
$$
A prime $p\mid B$ must admit $t,1+t,1-t$ all nonzero squares
and, for $p\equiv1\bmod8$, all fourth powers by the
[center test](../four-prime-endpoints/quartic.md#6-several-primes-per-direction).
The [script](million.py) checks this is impossible at
$5,13,17,41,73,89,97$. Excluding their multiples leaves **17,870**
pairs below $10^6$. We start directly with these pairs. The
earlier elliptic lists below 10000 are unnecessary.

Factor $|K|$ by factoring the absolute values of
$\Re(\alpha^8)\pm\Im(\alpha^8)$ separately. The two integers are
odd and coprime by primitivity. Both factors are included with all
multiplicities in the product check. We use only distinct prime
bases for the assignment step.

## 2. Auxiliary primes

Apply [the four-character test](outer-classes.md) in each of the
four rows. A prime of a line gcd divides $K$, and two distinct
line gcds are coprime. Assign each prime $q\mid K$ to one of the
four lines if its valuation in that gcd is odd, or omit it.
The representatives $g=(g_0,g_1,g_2,g_3)$ in midpoint order
$+a,-a,+b,-b$ are products of $q^*=(-1)^{(q-1)/2}q$.
An omission is allowed regardless of the exponent in $K$.
We require at least one assignment on each axis.

For each odd prime $p\le601$ with $p\nmid BK$, take the union
of the possibilities off the center and at the center. For
example, at $B=7529$, $p=53$, row $++++$, the choice $i=23$,
$X=(1,19,16,8)$, $Y=(23,13,3,28)$ gives phase 16 and pattern
$(-,+,+,+)$ on the center branch only. This check was suggested
in [the discussion of issue 2](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8196564137).
The [small certificate](outer_classes.py) checks this example.
After applying its primes through 53, including the center
branch leaves 192 assignments on that row, compared with 128
when the branch at 53 is omitted.

Two optimizations do not alter the accepted set.

* The vertex and the two local tests depend only on $x/y\bmod p$
  in the projective line, since simultaneous scaling cancels in
  $\alpha^8/B^4$. The last table entry represents $y=0\bmod p$.
* For each $p$ record the subset of prime bases $q$ with
  $\chi_p(q^*)=-1$. The four signs of $g$ are the four parities
  of the numbers of these bases placed on the lines. Thus two
  tests with the same subset can be combined by intersecting
  their allowed sign patterns. As soon as all members of a
  subset have been placed or omitted, its test is final.
  The script stores each pattern in four bits. Placing a factor
  toggles exactly one bit in each affected pattern.

This leaves **396 assignments on 101 pairs**, counting the row.

## 3. Testing a prime assigned to a line

Let $q$ be assigned to a line. Then $q\nmid e$. For normalized
offsets $(a,b,c,d)=(a,b,a+b,a-b)$, the four possibilities for
$(a,b)$ in the chosen line order are
$(-1,0),(1,0),(0,-1),(0,1)$ modulo $q$.
One phase $Z_j$ therefore has fourth power 1. Also
$U^4=-1\bmod q$, so $\alpha/\bar\alpha$ has order 32 in the
norm-one group. Thus $32\mid q-\chi_q(-1)$. The phase of order
dividing four is a square in this group. Its character equals
$\chi_q(e)$ by the [phase character formula in §2](outer-classes.md),
so the scale is $+1$.

Write $U=r+\mathrm i t$ modulo $q$. As $r^2=t^2$ and
$r^2+t^2=1$, take $\lambda=2r$ as a square root of 2.
The normalized root pairs at offsets $0,1,-1$ belong to
$$
 (\pm1,\pm1),\qquad(\pm\lambda,0),\qquad(0,\pm\lambda),
$$
respectively. Enumerate these 32 quadruples of pairs, requiring
the specified $U$ and the three characters on the other lines.
Both midpoint expressions vanish on the assigned line, giving
the zero at the same position as in $(\chi_q(g_j))_j$.

A useful shortcut at split $q$ is that the two perpendicular
gcds must have positive character. Their midpoint roots are
$\pm1$ and exactly one endpoint is zero. Both $2\pm\lambda$
are squares, since $U$ is a circle square and $2\pm2r$ are
four times squares of its half-angle coordinates. Also $-1$
is a square. The opposite line has three roots $\pm\lambda$,
so its character is $\chi_q(\lambda)$ as 2 is a square.
The script uses the direct enumeration at both split and inert
primes.

Exactly **twelve assignments on three parameters** remain.

| $B$ | $x$ | $y$ |
|---:|---:|---:|
| 142561 | 369 | 80 |
| 277841 | 521 | 80 |
| 456913 | 73 | 672 |

Write $l=\Re(\alpha^8)-\Im(\alpha^8)$ and
$r=\Re(\alpha^8)+\Im(\alpha^8)$. For each of these three
parameters the exact list of **square-class representatives** is
$$
\begin{array}{c|cc}
 ++--&(l,1,r,1)&(1,r,1,l)\\
 +-+-&(1,l,r,1)&(r,1,1,l).
\end{array}
$$

## 4. The last three parameters

The [residual checks](million_residual.py) finish the argument.

**456913.** Apply the [signed root test](composite-blocks.md#1-signed-roots-at-a-prime-in-the-block)
at 37 and 53, both in the block. The first prime leaves two
row/tuple pairs and the second leaves neither.

**277841.** The same test at 109 gives $t=4,27$. Use
[the signed curve](signed-blocks.md#1-the-seven-curves) with
$d=1$, $A=-\Im(\alpha^8)$ and $n=B^4$.
There are 16 candidate Gaussian classes, with trivial norm
kernel. Thus $R=P_1+2Q$, with $P_1$ reducing to infinity.
The possible doubled abscissas at 109 are
$3,22,35,36,71,80$. The two slopes require $16$ or $87$.

**142561.** Here the two-mark obstruction works for all assignments.
Use [the mixed curve](../four-prime-endpoints/README.md#3-one-elliptic-curve-for-both-choices-of-coordinate)
with $N=B^4$ and $a+\mathrm i b=\alpha^8$. Its coefficients are
$h=3N^2$, $c=4K$, $M=h^2+c^2$ in $Y^2=X((X-h)^2+c^2)$.
The [Gaussian tests](signed-blocks.md#2-obtaining-a-half), omitting
even norms since $M$ is odd as in [the halving argument](halving-7529.md#2-a-chain-of-rational-halves),
give eight classes. The script checks the independence of the
abscissa classes of $P_a,P_b,T$ by all seven nonempty products.
The Gaussian map has kernel $2E(\mathbb Q)$, so these points
form a basis modulo doubling. There is exactly one nonidentity
rational point of order two. Hence the rank is two, and
$H=\langle P_a,P_b,T\rangle$ has finite odd index.

At 37 the order of the reduced curve is 40 and both marked
points double to $T$. To rule out an index divisible by 5,
test every projective relation $(1:j)$ or $(0:1)$ modulo 5.
At a good prime $q$ multiply the reduction of each combination by
$\#E(\mathbb F_q)/5$. This kills a point divisible by 5 in
$E(\mathbb Q)$. At 11 the order is 10 and only $(1:3)$ survives.
At 59 the order is 60 and this relation also fails. Thus the
index is coprime to 40. Indeed, a multiple of 5 in the index
would give a nonzero kernel of $H/5H \to E(\mathbb Q)/5E(\mathbb Q)$,
since both groups have dimension two over $\mathbb F_5$ by the
torsion calculation in the cited proof. The
[reduction and index obstruction](../four-prime-endpoints/README.md#5-the-reduction-and-index-obstruction)
now excludes the block. No elliptic rank software is needed.

## Reproduction

Run from the root with Python 3 and PARI/GP on the path.

~~~sh
python3 -B research/hadamard/million.py --jobs 4
~~~

The default is one worker. GP runs single-threaded per worker
with proven factorization and primality checks. The output is
independent of the worker count. To repeat only the final step
on the twelve listed assignments, run

~~~sh
python3 -B research/hadamard/million_residual.py
~~~
