# An odd power at a balanced corner

**Proposed computer-assisted proof, 2026-12-30. AI-generated and unrefereed.**

Use the [one-balanced hypotheses](../one-balanced/) for a primitive
magic square of nine distinct positive squares with center $e^2$.
There is one balanced prime power $M=p^k\parallel e$ omitting a
corner. The remaining primes occupy three distinct full directions
of the same parity. Write $s_*$ for the missing direction of this
parity and $m=1$ or $3$ for the absolute value of its dot product
with the [balanced sign row](../one-balanced/bounds.md#1-indexing-the-comparisons).

**Theorem.** Suppose $k$ is odd and the product of the two outer
root gcds with midpoints on the omitted corner axis is nonsquare.
Then
$$
\begin{array}{c|c|c}
  &\text{balanced prime power}&\text{center root}\\ \hline
 m=1 & M>10^8 & e>9\cdot10^{70}\\
 m=3 & M>10^7 & e>7\cdot10^{54}
\end{array}
$$
In particular, for **four distinct center primes** the nonsquare
condition follows from [the deficient midpoint theorem](split-y-last.md).
More generally it follows if each matching block of the projection
onto the omitted corner and the two edges contains at most one
prime. Indeed, [midpoint recovery](midpoint-axis.md) would require
both nonmatching blocks under the square assumption. This leaves
one matching block empty and the other a prime power, which is the
case treated by the deficient midpoint theorem. We impose no
condition on the product on the other axis.

## 1. The exceptional vertex

The orthogonality of the full rows to $s_*$ gives $n=M^m$ as the
[reduced denominator](variable-denominators.md#1-assigning-the-squarefree-parts-of-the-center-slots)
of $U_{s_*}$. Exactly one central squarefree class is nontrivial,
namely $d_j=p$ at the omitted corner $j$. For any vertex of
denominator at most $10^8$, table (R) of the
[general classification](variable-denominators.md) would force
this same corner to be inactive. Both outer gcds at its midpoints
would then be squares. This already proves the $m=1$ assertion on
$M$ and in fact excludes small denominators at **all eight** vertices.

For $m=3$ we check $M\le10^7$ below. Inserting the respective bounds
on $M$ into the [corner height estimates](../one-balanced/advance-corner.md)
$e>2^{-216}M^{17}$ for $m=1$ and $e>2^{-27}M^9$ for $m=3$
gives the stated bounds on $e$.

## 2. A short list of factors

Apply the symmetries of the general classification, including
the exchange of the two corner slots when the parity is negative.
Thus $j$ can be either corner, and we test both. Choose
$\alpha=u+\mathrm i v$ of norm $M$ with positive coprime
coordinates, $u$ odd and $v$ even. Up to conjugation and a real
unit, the Gaussian parameter of this vertex is $\alpha^3$, since
the parameter is primitive and $M$ is a power of one split prime.
Write
$$
 x=|\Re\alpha^3|,\quad y=|\Im\alpha^3|,\quad
 A+\mathrm i B=(x+\mathrm i y)^2,\quad n=M^3.
$$
This chooses $B>0$. With $C+\mathrm i D=\alpha^2$, the two
integers $A+B,A-B$ are, in some order,
$$
 (C-D)(M^2+4CD),\qquad (C+D)(M^2-4CD).
$$
Hence we can check the primes of $K=(A+B)(A-B)$ by trial division
on four integers of absolute value at most $3M^2$. No prime occurs
in two of these four factors. The two products are coprime by
primitivity and parity, and a common odd prime of $C\mp D$ and
$M^2\pm4CD$ would divide $6D^2$. It cannot be 3 since all primes
of $K$ are $\pm1\bmod8$. This last property also justifies
restricting trial divisors to these residue classes.

## 3. Necessary tests

Use [the four signed outer classes](variable-denominators.md#2-outer-assignments)
in midpoint order $+a,-a,+b,-b$. The following tests allow all
choices of the other prime powers.

* A prime $q\mid K$ can be omitted or assigned to one line, where
  it contributes $q^*=(-1)^{(q-1)/2}q$. If 3 is a nonsquare
  modulo $q$, the [common divisor theorem](common-parts.md#1-statement)
  forces assignment for odd $v_q(K)$ and omission for even order.
* When $\chi_q(p)=-1$, the two lines through $j$ are forbidden.
  Indeed, for either of those vanishing lines the offset at the
  **other** corner is zero. The [three remaining central characters](variable-denominators.md#3-the-assigned-primes)
  must agree, but they would include $-1,1,1$. We compute
  $\chi_q(p)=\chi_p(q)$ by reciprocity. At least one prime must
  be assigned to a line through $j$, by the nonsquare hypothesis.
* Use the [pole and auxiliary tests](variable-denominators.md#4-auxiliary-primes-and-poles)
  with the indicated $d_j=p$ and all other $d$ equal to one.
  At $p$ use the root $-x/y$ of $-1$. Here $T=3$, but we allow
  both $T=1$ and $T=3$ in the shared pole test. Its order argument
  can be set to 3 since it only checks oddness and whether the
  order is at least 3. At each odd prime up to 601 outside $nK$
  take the union of the regular and center branches as before.
* Finally, test the [vanishing line](variable-denominators.md#3-the-assigned-primes)
  at every assigned $q\le10^8$. Its own character is unrestricted.
  Only $A,B,n$ modulo $q$ enter and $q\nmid n$.

The [program](corner_cube.cpp) stores four bitsets of assigned primes.
A test's character pattern has a bit at $q$ if it sees $q^*$ as a
nonsquare. The four intersection parities with the line bitsets
give the requested signature. The recursion applies a test as
soon as all the primes in its pattern have been assigned or omitted.
A zero pattern is tested before any choices. At every step we
keep the common set of surviving sign rows.

## 4. Reproduction

Use GCC with C++20, signed 128-bit integers and assertions enabled.
The program forms $A,B,n$ in 128 bits and never forms $K$. Run in
this directory.

~~~sh
g++ -std=c++20 -O3 variable_build.cpp -o variable_build
g++ -std=c++20 -O3 corner_cube.cpp -o corner_cube
./variable_build > variable_tables.bin
./corner_cube 1 10000000 > corner-trace.txt
~~~

The two arguments are inclusive bounds on $M$. The counters add
over disjoint intervals. The complete totals are

| Count | Total |
|---|---:|
| Primitive parameters of odd prime-power norm | 332,206 |
| Corner choices admitting at least one eligible prime on that axis | 659,852 |
| Outer assignments for these choices before imposing the nonsquare condition | 332,619,210,162 |
| Assignment and sign rows reaching the vanishing-line checks | 30 |
| Surviving rows | 0 |

Each `check` line gives $M,u,v,j$, a bit mask of sign rows in
[table order](variable_tables.hpp), and the assigned pairs
`prime/line`. Indices start at zero. An unexcluded row would yield
a `survives` line and a nonzero exit status.

## 5. A separate consequence for even exponents

In the four-prime case take the omitted corner to be $b$ and
$c=a+b,d=a-b$. Suppose $m=1$ and $s_{*,c}=s_{*,d}$. Then
**both** outer products are nonsquares. Indeed the product for
midpoints $1\pm b$ is covered by the deficient midpoint theorem.
If the [single agreeing index](../one-balanced/bounds.md#1-indexing-the-comparisons)
is $a$, the balanced row has equal edge signs, so the
[outer product argument](../one-balanced/advance-outer.md)
forces $L_b$ nonsquare. If it is an edge, the balanced row
has opposite edge signs, so the [edge index result](../one-balanced/advance-axis.md)
again forces $L_b$ nonsquare. This $L_b$ is the product for
**step** $b$, hence for midpoints $1\pm a$.

For even $k$ in this subcase, $n=M$ is square. The
[square denominator bound](square-denominators.md) now gives
$M>10^{16}$ and the same $m=1$ height estimate gives
$e>9\cdot10^{206}$. This argument does not cover all even exponents.

## 6. A residue test for either index

Keep the omission $b$. With any number of primes in the full
directions, a square product $L_b$ at midpoints $1\pm a$ requires
$$
 p\equiv1\pmod8,\qquad
 2^{(p-1)/4}\equiv(-1)^{(p-1)/8}\pmod p.                    \tag{1}
$$
This test uses the two **individual** outer characters. Indeed
the [outer gcds are pairwise coprime](outer-classes.md#1-signed-classes-on-the-four-outer-progressions),
so $L_b$ square makes each of its two factors square.

To see (1), reduce the cleared roots $X_t,Y_t$ at $p$ and choose
$i^2=-1$ so $Y_a=-iX_a$. The vanishing of the cleared $b$ offset
gives $X_c^2=X_d^2=X_a^2\ne0$, and likewise for $Y$. By
[the full-slot formula](variable-denominators.md#1-assigning-the-squarefree-parts-of-the-center-slots)
we have $Y_t=-ih_tX_t$ and $\chi_p(X_t)=\chi_p(1-ih_t)$ for
$t=a,c,d$, since the three corresponding central classes are one.

If $p\equiv5\bmod8$, the characters of $1+i$ and $1-i$ are opposite,
since their ratio is $i$. But the three $X_t$ have the same character,
so all $h_t=1$. The negative line is then $-i$ times the positive
line modulo $p$. Their two gcd characters are opposite by the
[outer progression formula](outer-classes.md#1-signed-classes-on-the-four-outer-progressions),
contradicting the two squares.

For $p\equiv1\bmod8$ either nonzero $2X_a\pm(X_c+X_d)$ is
$2X_a$ or $4X_a$. Thus the positive gcd has character
$\chi_p(X_a)=\chi_p(1-i)$, which must be one. Now
$(1-i)^2=-2i$ and $(-i)^{(p-1)/4}=(-1)^{(p-1)/8}$ give (1).

Consequently, for four distinct center primes, even $k$ and
failure of (1), the two products are nonsquares regardless of
the signs. This gives the bound of §5 for $m=1$. For $m=3$ we
get $M^3>10^{16}$ and $e>7\cdot10^{39}$ by the same square
denominator theorem and $e>2^{-27}M^9$.

## 7. A second use of the equal-sign certificate

Take $b$ omitted, $m=1$ and the single agreeing index $z$ an
**edge**. For four distinct center primes, $L_b$ is nonsquare
for either pair of edge signs and **every exponent**. By §5
only opposite edge signs of the missing direction need attention.
Its restriction to $a,c,d$ then has opposite edge signs, and the
balanced row has equal edge signs since exactly one of the two
signs was reversed relative to that restriction after orientation.

Suppose $L_b$ is square. Use the
[projection onto $a,c,d$](axial-recovery.md#1-statement),
interchanging $c,d$ and negating $b$ as necessary to put the
missing direction at $Y_1$. Let the full block at $Y_2$ have norm
$N>1$ and phase $\rho=\gamma/\bar\gamma$. Let $\beta_1,\beta_2$
be the two full phases at $X_1,X_2$ before including $M$. The
exceptional row projects to a nonmatching block. Orient its phase
$\lambda$ positively at $a$ and put $\delta=\pm1$ for its common
edge sign. With full parity $\epsilon$ we have
$$
 Z_a=\beta_1\beta_2\rho\lambda,\quad
 Z_b=(\beta_1\beta_2/\rho)^\epsilon,\quad
 Z_c=F/\rho,\quad Z_d=F\rho,\qquad
 F=(\beta_1/\beta_2)\lambda^\delta .
$$

Write $\gamma=r+\mathrm i s$. We have
$b=(c-d)/2=-\Re(F^2)\Im(\rho^2)$.
The left side is integral at $p$ since the $b$ index is zero.
The real part on the right has valuation $-2k$ there, since
$F^2$ and $F^{-2}$ have opposite orders of magnitude $2k$.
Consequently
$$
 M^2\mid 4rs(r-s)(r+s).
$$
All four factors after the 4 are nonzero and pairwise coprime
at odd primes. One is divisible by $M^2$, so $M^4\le2N$.

Now the [two vertices](split-x.md#1-the-phases-and-the-two-height-scales)
are $u=Z_a Z_b^{-\epsilon}Z_c/Z_d=\lambda$ and
$x=Z_a Z_b^{-\epsilon}Z_d/Z_c=u\rho^4$. Thus the
[Laurent polynomial argument](split-x.md#2-a-laurent-polynomial-vanishing-at-the-second-pole)
gives $N^8\le B M^{23/2}$ with $B=653462445328885$.
To check the transfer, the quartic identities and the square
root of $R_a-(R_c-R_d)/2$ use precisely the present square
assumption at $1\pm a$. The other two vertices are units at the
pole of $\rho$, which is unique since $N$ is a prime power.
All pole and dyadic checks on the polynomial then use only
$u,x$ and their displayed relation. The earlier lower bound
on $N$ from an integral **$a$** is not used.
Combining gives
$$
                 M^{41}\le 2^{16}B^2<7^{41}.
$$
But $p\equiv1\bmod8$ by §6. This is impossible.

## 8. The effect on even exponents

In the same four-prime setting, let $m=3$ and suppose
$s_{*,c}=s_{*,d}$. If $L_b$ is square, the projection of
the balanced row occupies exactly the missing nonmatching block,
since it agrees up to orientation with the three ordinary signs of
$s_*$. The two matching blocks are each prime powers, so the
[axial recovery theorem](axial-recovery.md#1-statement) applies
and gives $M>10^9$ for that entire nonmatching block. If $L_b$ is
nonsquare, both axes are nonsquare as before. Thus $M^3>10^{16}$
in either case when $k$ is even.

Combining §§5–8, for even $k$ we have $M^m>10^{16}$ and hence
$e>9\cdot10^{206}$ for $m=1$ or $e>7\cdot10^{39}$ for $m=3$
**except possibly** when all of the following hold.

* The residue conditions (1) hold and $L_b$ is square.
* The missing direction has opposite edge signs.
* Either $m=3$ or $m=1$ with $z=a$.

In the latter $m=1$ case the exceptional row would join the
occupied matching block. One cannot assume the two local signs in
this block agree.

The [repeated matching block argument](other-axis.md) excludes
the latter possibility as well. This leaves only the $m=3$
case in the list above.

For $m=3$ with opposite missing edge signs the exceptional
prime [fills the missing matching direction](matching-three.md).
That proof excludes a square $L_b$ in this last case, completing
the even-exponent bounds above.
