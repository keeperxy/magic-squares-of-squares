# Three disjoint Gaussian supports and a finite obstruction

## Statement

Take a primitive magic square of nine distinct positive squares, with
centre \(e^2\). At each prime of \(e\), form the row of four signed local
Gaussian indices. Divide each row by the gcd of its entries, identify
rows differing by a global sign, and keep just one copy of each resulting
row. The **width** of a remaining row is the maximum absolute value of
its four entries.

**Theorem.** The list of widths in decreasing order cannot be
\((2,1,1)\). This holds for arbitrary sizes, multiplicities and numbers
of primes in the three groups.

**Corollary.** In particular \(e=p^2qr\), for three distinct primes, is
impossible. If the \(p\)-row has an intermediate index, its width is two.
When the two width-one rows coincide up to sign, there are just two
groups. The two-group argument below covers this case. If all indices
are balanced or extreme, apply the
[three-block theorem, including its block transfer](../prime-support/three-block-squarefree.md#17-block-transfer-for-arbitrary-balancedextreme-exponents).

The theorem is a finite computer-assisted exclusion. The calculations
use exact arithmetic and do not bound the centre. The argument builds on
[Christopher D. Long's work on the 16 remaining classes][long], especially
the construction of integral Laurent expressions. We take all 134 classes
before the size filters and test the value of each expression near the
identity at 2. This gives another route to a case Long had already
addressed. The method is independent of the slope curves.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md

## 1. From offsets to phases

In a magic square the four pairs opposite about the centre have entries
\(e^2\pm D\), with signed offsets
\(D_0,D_1,D_2=D_0+D_1,D_3=D_0-D_1\) in some order. The first two pairs
are corners. All four offsets are nonzero and distinct in absolute
value. If \(e^2\pm D=u^2,v^2\), the Gaussian integer
\(z=(u+v)/2+i(u-v)/2\) has norm \(e^2\) and \(\Im z^2=D\).
An even \(e\) would make all roots even by reduction modulo 4.
A prime \(p\equiv3\bmod4\) dividing \(e\) would divide both roots of
each pair. Thus every prime of \(e\) splits in \(\mathbb Z[i]\).

For \(p^k\parallel e\), write \(p=\pi_p\bar\pi_p\). At an opposite pair
the exponents of these two primes in \(z\) are \(k+j,k-j\). The value of
\(j\) is the local index. The pair's offset is a unit at \(p\) precisely
when \(|j|=k\), as seen by reducing \(z^2-\bar z^2\) modulo \(\pi_p\).
At most one of the offsets can be a nonunit there. Two would force both
corner offsets to vanish modulo the odd prime \(p\), so all roots would be
divisible by \(p\). This proves the claimed row shape. For more detail see
[block balance](../prime-support/block-balance.md).

Regroup the primes as in the statement. After choosing each \(\pi_p\)
on the appropriate side, the raw row is \(g_p\) times the chosen
primitive row, \(g_p>0\). For group \(i\) put

\[
 X_i=\prod_{p\ \mathrm{in\ group}\ i}
       (\pi_p/\bar\pi_p)^{2g_p},\qquad
 M_t=\prod_i X_i^{t_i},\quad R_t=\Re M_t,\quad S_t=\Im M_t .
\]

Each \(X_i\) is a square on the rational unit circle. The groups are
nonempty and disjoint. At a prime \(\pi_p\) of group \(i\) the valuation of
\(M_t\) is \(2g_p t_i\), and at its conjugate it is the negative of that
number. Thus \(M_t\) can be a root of unity only for \(t=0\).

Up to sign, \(z^2/e^2\) is \(M_t\) with \(t\) the corresponding column.
A sign on the imaginary part can be absorbed by negating that column.
For the resulting signed columns \(a,b,c,d\) the two equations are

\[
 F=S_a+S_b-S_c=0,\qquad G=S_a-S_b-S_d=0.                 \tag{1}
\]

No column is zero and no two agree up to sign. Conversely, for the
exclusion it suffices to rule out (1) with these necessary conditions.

For every exponent \(t\), one has

\[
 S_t\equiv0\pmod{8},\qquad R_t\equiv1\pmod{32},\qquad
 S_t\equiv0\pmod3 .                                     \tag{2}
\]

Congruences on rationals are in the localization at the indicated prime.
For the first two, write \(\pi_p=h+ik\) with \(h,k\) of opposite parity.
The real and imaginary parts of \(\pi_p^4/p^2\) are
\(1-8h^2k^2/p^2\) and \(4hk(h^2-k^2)/p^2\). These congruences persist
under multiplication and inversion. Modulo 3 the norm-one group consists
of \(\{\pm1,\pm i\}\), whose squares are real.

## 2. Counting the necessary patterns

Every single-column deletion gives a signed sine relation with absolute
coefficients \(1,1,1\) or \(2,1,1\), by (1). Suppose column inversions
can orient the three so that each row has a constant sign away from
zeros. After inverting generators, make all entries nonnegative and
adjust the sine coefficients. The same signed sum of the three
monomials is a rational number \(H\), since its imaginary part vanishes.
It is integral at one prime over each split prime and hence at both by
rationality. There are no other denominators. If some row is nonzero
throughout this triple, \(p^2\mid H\) for any prime from that row.
But \(|H|\le4\) and \(H\ne0\). Three unit vectors summing to zero would
give a primitive cube root of unity in \(\mathbb Q(i)\). In the
\(2,1,1\) case equality in the triangle inequality would identify two
monomials up to sign. Both are impossible.

For clarity, if the two width-one rows in the corollary coalesce,
orient every column by the width-two row. At least three of the four
entries in the other row have the same weak sign, **or** the other row
has two strict signs of each kind. In the latter case the three
columns where the width-two row is extreme contain two equal columns.
Both alternatives are excluded.

The enumeration in [patterns.py](patterns.py) uses the following rules.

1. For width \(w>1\), choose the one exceptional position and its
   magnitude \(0<j<w\), \(\gcd(j,w)=1\). All other magnitudes are \(w\).
   For width one, use four ones or one zero and three ones.
2. Orient the first row nonnegatively by column inversions. Generate
   all other signs up to inversion of a whole row. Remove zero or
   repeated columns up to sign and the coherent triples proved
   impossible above.
3. Canonicalize over column signs, swapping corners, swapping edges,
   row signs, and sorting equal-width rows. Swapping the edges is
   implemented in (1) by changing the sign of the second corner.
   Swapping the corners changes the sign of the difference. Thus
   neither operation loses a possible solution.
4. For each resulting matrix try the eight column signs
   \((1,\pm1,\pm1,\pm1)\). Simultaneous negation preserves (1).

The list for \((2,1,1)\) has 134 matrices and 1,072 signed systems.
This enumeration uses neither the historical class table nor the
monomial size filter.

## 3. Proving integrality

For nonzero exponents, take an integer linear combination of one type

\[
 P_+=\sum_t c_t(R_t-1),\qquad P_-=\sum_t c_t S_t .       \tag{3}
\]

Choose one exponent of each pair \(t,-t\), combining like terms. Require
at least one nonzero coefficient after collecting terms. The strict
height bounds are

\[
 |P_+|<H_+=\sum_t|c_t|+\left|\sum_t c_t\right|,\qquad
 |P_-|<H_-=\sum_t|c_t|.
\]

Indeed \(|R_t|,|S_t|<1\) for all these nonzero exponents, by disjoint
support. Write \([t]=M_t-M_{-t}\). The Laurent polynomials
\(f=[a]+[b]-[c]\) and \(g=[a]-[b]-[d]\) vanish by (1).

For each coordinate \(i\) keep only terms whose exponent in \(i\) is
strictly positive. In that projection check that \(2P_+\) or \(2iP_-\)
belongs to the \(\mathbb Z[1/2]\)-span of the projections of
\(M_u f,M_u g\). The checker uses \(|u_j|\le r\), with \(r\) supplied
per certificate. Subtract the corresponding **unprojected** relations.
Only nonpositive exponents in \(i\) remain, so the value is integral at
each \(\bar\pi_p\) of that group. Since the value of \(P_\pm\) is
rational, it is integral at \(p\). At other primes, including 2, the
original expression (3) is already integral. Thus \(P_\pm\in\mathbb Z\).

[The membership check](integrality.py) uses integer row subtraction
and the Euclidean algorithm. Each stored pivot row is an integer
combination of input rows. To eliminate a target coefficient against
pivot \(2^h u\) with \(u\) odd, it requires divisibility by \(u\), then
scales the target by \(2^h\) and subtracts an integer multiple. A zero
remainder proves membership. This step avoids any assumption about
odd denominators in rational Gaussian elimination.

For \(H_+\le32\), (2) forces \(P_+=0\). If the polynomial has a single
term, or two terms with opposite coefficients, this forces \(M_t=1\)
or \(M_t=M_u^{\pm1}\), impossible for distinct sign representatives.
This is the `equal` check.

## 4. Direct tests at 2

Write \(v=v_2\), with \(v(0)=+\infty\), and use \(O_j\) for any
rational number of valuation at least \(j\), componentwise on vectors.
For a sine expression \(\sum c_t S_t\) call \(\sum c_t t\) its linear
row. Let \(A\) have rows \(a+b-c,\ a-b-d\).

If either row vanishes, (1) would say
\(\sin U+\sin V=\sin(U+V)\) for phases whose monomials \(L,N,LN\)
are all different from 1. Clearing denominators gives
\((L-1)(N-1)(LN-1)=0\), a contradiction (`addition`).

Two more tests use a saturated lattice
\(\Lambda\subset\mathbb Z^3\), given by the rational span of one or two
linear rows intersected with \(\mathbb Z^3\). Suppose the sine terms of
each selected equation cancel after projecting their exponents modulo
\(\Lambda\), with inversion reversing the sign and zero projecting to
a zero sine. Let \(s\) be the least valuation of \(S_t\) for nonzero
\(t\in\Lambda\). By (2) and independence, \(3\le s<\infty\). For any
\(u\in\Lambda\), \(1-R_u=S_u^2/(1+R_u)=O_{2s-1}\), so for arbitrary \(t\)

\[
 S_{t+u}-S_t=S_u+O_{s+5}.
\]

Consequently \(u\mapsto S_u\bmod 2^{s+5}\) is additive on \(\Lambda\).
Group the terms of each equation by projected exponent up to sign, and
choose a common representative in each group after the sign changes.
Choose \(0\) for the zero coset, whose sine is zero regardless of its
coefficient. The other representative terms cancel. The differences sum, modulo
\(2^{s+5}\), to the sine of the linear row, which must therefore vanish
modulo \(2^{s+5}\).

If the selected linear rows generate a sublattice of index \(I\) in
\(\Lambda\), then \(I S_u=O_{s+5}\) for all \(u\in\Lambda\). This
contradicts minimality of \(s\) when \(v(I)<5\). For a single nonzero
row \(l\) from \(F,G,F+G,F-G\), project by \(t\mapsto t\times l\).
Here \(I\) is the gcd of the row entries (`plane`). For both independent
rows of \(A\), project by dot product with their cross product. Then
\(I\) is the gcd of the three minors (`line`), by Smith normal form.

## 5. A finite expansion for the other systems

Let \(y_i=\Im X_i\), \(m=\min_i v(y_i)\ge3\), and use the rational
vector \(\theta_i=y_i+y_i^3/6\). Its minimum valuation is also \(m\).
For \(T=t\cdot\theta\) the needed expansions are

\[
 \begin{split}
 S_t&=T-T^3/6+O_{5m-3},\\
 R_t&=1-T^2/2+T^4/24+O_{6m-4}.                       \tag{4}
 \end{split}
\]

For a generator, squaring \(1-y_i^2/2-y_i^4/8\) gives \(1-y_i^2\)
up to \(O_{6m-3}\). The sum of that approximation and the true real
part has valuation one by (2). Division gives the claimed precision
and substitution of \(\theta_i\) gives (4). Inversion negates \(T\).
Under multiplication the displayed polynomials compose by addition of
\(T\) through degrees three and four respectively. In the imaginary
part the omitted products have degrees five and seven with denominator
valuations at most three and four. In the real part those of degrees six
and eight have denominator valuations at most four and six. Earlier
errors stay within the same bounds, since each imaginary part is
\(O_m\). This proves (4) by finite multiplication for all exponents.

Assume first that \(A\) has rank two. Write \(w\) for the cross product
of its rows, \(k=v(\gcd(w))\), \(D=w/\gcd(w)\), and require \(k<5\).
Choose \(j\) with \(D_j\) odd. The complementary minor has valuation \(k\).
Put \(n=\theta_j/D_j\). By (1) and (4), \(A\theta=O_{3m-1}\), hence

\[
 \theta=nD+O_{3m-1-k},\qquad v(n)=m.                  \tag{5}
\]

Indeed the error has zero \(j\)-th component and solving with that
minor loses at most \(k\) powers of two. The error valuation is
strictly greater than \(m\), giving the assertion about \(n\).

Let \(C(z)\) be the two cubic forms obtained by replacing \(S_t\)
in (1) by \((t\cdot z)^3\). Solve \(Ah=C(D)/6,\ h_j=0\).
Substituting (5) into the cubic terms, then solving once more, gives

\[
 \theta=nD+n^3h+O_{5m-L},\qquad
 L=\max(3+k,2+2k).                                  \tag{6}
\]

The two error sources before the second solve are \(O_{5m-3}\) from
(4) and \(O_{5m-2-k}\) from the cubic substitution including division
by six.

For a sine witness let \(w_1=v(\sum c_t(t\cdot D))\). By (4) and (5),

\[
 w_1<5-k\quad\Longrightarrow\quad v(P_-)=m+w_1.
\]

Thus \(P_-\) cannot be an integer if \(H_-\le24\cdot2^{w_1}\), since
(2) also gives the factor 3.

For a cosine witness calculate

\[
 Q=\sum_t c_t(t\cdot D)^2,\quad
 B=\sum_t c_t\left(2(t\cdot D)(t\cdot h)
                         -(t\cdot D)^4/12\right).
\]

Equations (4)–(6) give

\[
 -2P_+/n^2=Q+n^2B+O_{4m-L}.                          \tag{7}
\]

In the quadratic part the remaining cross term has valuation at least
\(4m+1-L\), and the square of the error in (5) contributes at least
\(4m-2-2k\). In the quartic part the error from (5) contributes at least
\(4m-3-k\). The remainder from (4) contributes at least \(4m-3\).
Thus the checker can use the following uniform sufficient conditions,
with \(w_2=v(Q)\),

\[
 w_2<\min(6+v(B),9,10-2k),\qquad H_+\le32\cdot2^{w_2}.
\]

The first implies \(v(P_+)=2m-1+w_2\) by (7). The second contradicts
integrality and the strict height bound. In particular these tests prove
nonvanishing, which a divisibility bound alone would not ensure.

## 6. When the two linear rows are dependent

Take a primitive pair \((u,v')\) with \(u A_1+v' A_2=0\).
Set \(x=S_a,\ y=S_b\), both nonzero, and

\[
 L=M_a M_b/M_c,\qquad N=M_a/(M_b M_d).
\]

Then \(L^uN^{v'}=1\). We claim

\[
 \frac{\Im L}{xy/2}=-(x+y)+O_{3m-2},\qquad
 \frac{\Im N}{xy/2}=x-y+O_{3m-2}.                    \tag{8}
\]

For the first quotient take \(T=M_a M_b,\ U=M_c\), and for the second
take \(T=M_a/M_b,\ U=M_d\). In either case

\[
 \Im(T/U)=(\Im T-\Im U)
 \left(\Re U+\frac{\Im U(\Im T+\Im U)}{\Re T+\Re U}\right).
\]

The parenthesis is \(1+O_{2m-1}\). The first factor is
\(x(R_b-1)\pm y(R_a-1)\) by (1). Divide by \(xy/2\) using
\(R_b-1=-y^2/(1+R_b)\), and similarly for \(a\).
Since \(2/(1+R_b)=1+O_{2m-2}\), this proves (8) even when one corner
has very high valuation.

Put \(s=v(xy/2)+m\). The imaginary parts of \(L,N\) are \(O_s\), and
their real parts are \(1+O_{2s-1}\). The imaginary part of their product
of powers is \(u\Im L+v'\Im N+O_{3s-1}=0\) by repeated multiplication.
On dividing by \(xy/2\) the error stays within \(O_{3m-2}\). By (4) and
(8) the new row

\[
 l=(v'-u)a-(u+v')b
 \quad\text{satisfies}\quad l\cdot\theta=O_{3m-2}.
\]

Pair \(l\) with either original row and use the pair with the smaller
minor valuation \(k\), requiring \(k<4\). With \(D,n\) defined as
before, (5) is replaced by \(\theta=nD+O_{3m-2-k}\), again with
\(v(n)=m\). For a sine witness use \(w_1<4-k\). For a cosine witness
use \(w_2<\min(4,5-k,8-2k)\). Indeed in \(-2P_+/n^2\) the quartic,
cross and squared error terms now have valuations at least
\(2m-2,2m-1-k,4m-4-2k\) respectively. The same strict height
contradictions follow.

## 7. Finite conclusion

[verify.py](verify.py) reconstructs the matrices and sign choices,
checks the [integer certificates](data/2-1-1.jsonl) in this exact order,
and applies the tests in Sections 3–6. On the 1,072 systems it finds

| Reason | Signed systems |
| --- | ---: |
| Projected cancellation, one row | 70 |
| Projected cancellation, two rows | 134 |
| Equal real parts or a real part equal to one | 46 |
| Cosine, independent rows | 806 |
| Sine, independent rows | 11 |
| Cosine, dependent rows | 4 |
| Sine, dependent rows | 1 |

Every system gives a contradiction. This proves the theorem, subject to
the finite calculation. No assumption on the distribution of primes or
on a maximum exponent in an individual prime block enters the argument.
