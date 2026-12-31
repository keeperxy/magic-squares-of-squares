# Four further intervals for opposite endpoint signs

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of
[the opposite-sign midpoint proof](midpoint-opposite.md).
Here the index at $a$ is $m$, the full indices at $c,d$ have
opposite signs, one matching direction is absent and its partner
is a prime power.

**Theorem.** The product $L_b$ is nonsquare for
$k/3<|m|\le5k/7$. Together with the previous calculation this
covers $0<|m|\le5k/7$.

## 1. Subdivision by the ratio of the two orders

Suppose $L_b$ is square. Keep the two local parameters
$\alpha,\beta$, with orders $A=k+\delta m,B=k-\delta m$,
and signs $\delta,\sigma$ from §§1–2 of the cited proof. Set
$$
     j=\left\lceil\frac{\max(A,B)}{\min(A,B)}\right\rceil
       =\left\lceil\frac{k+|m|}{k-|m|}\right\rceil .
$$
The four intervals $j=3,4,5,6$ have successive endpoints
$k/3,k/2,3k/5,2k/3,5k/7$, each open on the left and closed
on the right. Let $R=(j-1,1)$, $S=(j,1)$ when
$A>B$, reversing the coordinates of both rays when $A<B$.
The determinant has absolute value one. Therefore
$$
       (A,B)=rR+sS,\quad r,s\in\mathbf Z,\quad r\ge0,\quad s\ge1 .
$$
We must have $A\equiv B\pmod2$, so $r$ is even for odd $j$
and $s$ is even for even $j$.

The [coefficient file](midpoint_sectors.json) contains four lists
indexed by $j$ in ascending order. In each list the eight groups
use the sign pairs $(+,+),(+,-),(-,+),(-,-)$ in order, first
$A>B$ and then $A<B$ for each pair. The two or three polynomials per
group use exactly the row encoding and seven basis entries of
[the previous leading-term calculation](midpoint-opposite.md#3-leading-coefficients).
The [verifier](midpoint_sectors.py) specifies the exponent
pair $E=(x,y)$ for each group in the same order.

## 2. Local tests and integer bounds

Put $g=R\cdot E$, $l=S\cdot E$, both positive. The verifier
uses the previous local calculation for the corresponding
two weights. Every exponent pair $D$ in $2F$ with nonzero
coefficient satisfies
$$
                 R\cdot D\ge g,\qquad S\cdot D\ge l.
$$
Only a finite expansion is necessary since both coordinates
of both rays are at least one. Each additional degree in
$\alpha^2,\beta^2$ increases each weight by at least two.

At least one polynomial attains order $G=rg+sl$.

* For $r>0$ only $D=E$ can contribute at that order. The
  numerators of its coefficients have gcd a power of two.
* For $r=0$ write $S=(u,v)$. Keep all terms with $S\cdot D=l$.
  Each $D-E$ is an integral multiple of $(v,-u)$. Use the unit
  $\alpha^v/\beta^u$ itself as polynomial variable, removing
  a common Laurent monomial and clearing powers of two in each
  nonempty sum. Pairwise resultants, or gcds for two constants,
  have gcd supported on two and three. Since $p\equiv1\bmod4$,
  not all sums can vanish in the residue field.

The full-place test, integrality at the remaining primes and
absolute bound are those of
[the preceding proof](midpoint-opposite.md#4-integrality-and-the-small-cases).
The code uses a deeper truncation at the full place and checks
its sufficiency for every monomial. For the polynomial of exact
order $G$ this gives
$$
                        0<p^G\le |F|\le W.
$$
Here $W$ is the absolute coefficient sum using the same basis
weights as before.

For each polynomial, list all primes $p\equiv1\bmod4$ and
pairs $r,s$ above with $p^G\le W$. The loops terminate using
$g,l>0$ and $s\ge1$, or $s\ge2$ when $j$ is even. For each prime
write $p=c^2+d^2$ with $c$ odd and $d$ even. Up to conjugation
$\lambda=(c+\mathrm i d)^2/p$. Use the inert-prime test from
the preceding proof at $U=\lambda^A$ or $\lambda^{A+2B}$
according as $\delta=1$ or $-1$. The code starts with all
nonzero integers $n$ of absolute value at most $\lfloor W/p^G\rfloor$
and removes $n$ if $p^G n$ is not among the possible residues
of $F$. No integer survives. This proves the theorem.

## 3. Reproduction

Run from the repository root with standard Python 3.10 or later
and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_sectors.py
~~~

Each line gives $j$, the group number, polynomial count, largest
$W$, residual check count, largest quotient bound and largest
inert prime used, with zeros for empty lists.

~~~text
3 1 3 16187 0 0 0
3 2 3 18248 2 1 7
3 3 3 2697777 3 6 59
3 4 3 4813641422786825 5 788667 239
3 5 3 75643 0 0 0
3 6 3 8778402592 3 898 131
3 7 3 219107759530 5 22436 163
3 8 3 6424747249323 21 16447352 223
4 1 3 341535 0 0 0
4 2 3 6431 0 0 0
4 3 3 42607066 0 0 0
4 4 3 1598802417311613217 0 0 0
4 5 3 398605 0 0 0
4 6 3 56727719046717 0 0 0
4 7 3 362298490319 0 0 0
4 8 3 1528638187079448 3 16 47
5 1 3 246105 0 0 0
5 2 3 19822026 2 2 43
5 3 3 2079092 0 0 0
5 4 3 1274006477856 6 130458 191
5 5 3 156372 0 0 0
5 6 3 484199110562 3 1983 127
5 7 3 11867542148 3 48 83
5 8 3 895975199844805 9 3669914 239
6 1 2 215642 0 0 0
6 2 3 178835888 0 0 0
6 3 3 1648196 0 0 0
6 4 3 415174975389026300 6 4353 131
6 5 2 10995 0 0 0
6 6 3 201458027812 0 0 0
6 7 3 35565703829 0 0 0
6 8 3 81236224273095429191 3 1362 127
~~~
