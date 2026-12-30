# Pairing the two aligned quartics at a prime denominator

**2026-12-29. Proposed computer-assisted proof, AI-generated and
unrefereed.** There is no assumption on the number, multiplicity or
sign pattern of the center primes. The general problem remains open.

**Theorem.** In a magic square of nine distinct positive rational squares,
divide every entry by the center square. Write its four opposite pairs
as $1\pm j$, where $j=a,b,c,d$ with $c=a+b,\ d=a-b$. For roots
$x_j^2=1+j,\ y_j^2=1-j$ and signs $s_j=\pm1$ set
$$
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2,\qquad U=\prod_j Z_j^{s_j}.
$$
The least positive denominator of $U$ cannot be any of **19 primes**.
The table below gives 16. The [adjacent-factor calculation](adjacent.md)
adds **13, 61 and 1409** with the same reduction and a different
rank bound. This concerns the denominator of the **whole product**.
Any of these primes can still occur in the support allowed for the center.

A [separate certificate](fourth.md) excludes **seven more primes**
where two is a fourth power. The outer gcds then locate the
exceptional slot and impose a common support condition.

The method extends the [real quadratic descent at 17](../vertex-seventeen/).
It builds on Christian's [single-quartic argument at 29][twentynine]
and [dyadic argument at 13][thirteen]. At 29 the other sign of the
quartic also works, as shown here. The useful extra step for larger
primes is to match the two lists of rational square classes even
though they belong to *different* quadratic fields. At 241 each
list alone has eight possibilities. The common rational parameter
reduces the selected list to two.

## 1. Data and verification

Run the [certificate](verify.gp) from the repository root with
PARI/GP 2.17.3 or later.

~~~sh
gp -fq -s 512M research/prime-vertices/verify.gp
~~~

The command checks all 19 primes. In the following 16 cases
only $p$ and the selected sign (specified by $h$) are inputs.
The counts give the sizes of the individual lists for $h$ and the
other sign $g$ before matching. In every row the projection of the
matched pairs to the first list is $\{1,k_0\}$. For **each** of
these two twists the last four dimensions in §5 are $(2,2,2,3)$.

| $p$ | $h$ | $\Delta$ | $f$ | Counts | $k_0$ |
|---:|---:|---:|---:|:---:|---:|
| 29 | -2521 | 7565 | 29 | 2 / 2 | 101065 |
| 37 | 3049 | 10205 | 37 | 4 / 4 | 2599805 |
| 101 | 18121 | 66845 | 101 | 4 / 4 | 137677645 |
| 109 | 9959 | 629 | 545 | 4 / 4 | 510229 |
| 173 | -4391 | 81005 | 173 | 4 / 8 | 360581305 |
| 241 | -42239 | 89765 | 241 | 8 / 8 | 458686865 |
| 349 | 93479 | 178445 | 349 | 4 / 4 | 1770508061 |
| 401 | -96961 | 27053 | 2005 | 4 / 4 | 821574013 |
| 661 | -1143721 | 3598205 | 661 | 4 / 4 | 1504917869 |
| 941 | -2604601 | 7865645 | 941 | 8 / 4 | 629417722045 |
| 1021 | 3099001 | 373013 | 5105 | 4 / 4 | 19756587893 |
| 1061 | -3261001 | 9899165 | 1061 | 2 / 4 | 1022850281881 |
| 1229 | 826681 | 6184685 | 1229 | 4 / 4 | 11588466606301 |
| 1237 | 1101431 | 2387645 | 1237 | 4 / 4 | 6845507140745 |
| 1373 | -2693209 | 11041805 | 1373 | 2 / 4 | 4259905340105 |
| 1453 | 3419929 | 13173485 | 1453 | 4 / 4 | 5672633681485 |

## 2. Reduction to one circle variable

Use the [signed phase normalization](../hadamard/common-parts.md#2-denominators-and-a-norm-identity)
after clearing denominators and dividing the integer roots by their
common gcd. Denote the center root by $e$. Changing one root sign
inverts its phase up to a Gaussian unit, preserving the set of
denominators as the exponents vary. We can take all the normalized
roots to be $1\bmod4$ at two. Suppose the denominator of $U$ is $p$
in the table. Write $p=x^2+y^2$ with $x$ odd, $y$ even and positive.
Unique Gaussian factorization, $U\equiv1\bmod4$ and simultaneous
sign reversal give
$$
       U=(A+\mathrm i B)/p,\qquad
       A=x^2-y^2,\quad B=2xy,\quad J=A^2-B^2 .
$$
Let $L$ be the product of the four gcds of integer roots on the
outer lines of the coefficient grid $e^2(1+ma+nb)$, $m,n=-1,0,1$.
Set $\ell=(-1)^{(L-1)/2}L$. The function `kernel` checks full column
rank of the [four-norm matrix](../free-support/vertex-norms.md#1-statement),
taking **every** prime $q\mid J$ with $q\equiv\pm1\bmod24$ as a
column, even when its order is even. It follows that $[J]=[\ell]$
over $\mathbf Q$. We do not require $|J|=L$.

The signed orders of the normalized factors at a Gaussian prime
over $r^j\parallel e$ have magnitude at most $j$ and at least three
have magnitude $j$. Their sum is zero for $r\ne p$ and $\pm1$ at $p$.
Consequently all slots are full away from $p$. At $p$ exactly one
slot has magnitude $j-1$. Its integral offset $e^2j'$ vanishes
modulo $p$, and the other three are units. As in the
[fourth-power comparison at 17](../vertex-seventeen/README.md#1-the-exceptional-slot-and-the-two-axes),
the ratio of any two full offsets is a fourth power up to sign
modulo $p$. Indeed, orient the phases to have poles at the same
place. Their quotient is a circle square by evenness of all its
Gaussian exponents. The leading term of the ratio of their
squares gives the assertion.

The script checks $2^{(p-1)/4}\ne1\bmod p$. For $p\equiv1\bmod8$
minus one is a fourth power, and for $p\equiv5\bmod8$ neither
$2$ nor $-2$ is a square. Thus the exceptional slot cannot be
$c$ or $d$, which would make the other edge twice a corner up to
sign. Swap $a,b$ and invert the phase of $d$ if needed to make $b$
exceptional, preserving $U$ by changing the exponents. In particular
$v_p(b/a)>0$.

Reverse $s_c,s_d$ to get the neighboring product $V$. Put
$$
 C+\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}
   =\left(\frac{m+\mathrm i l}{N}\right)^2,\qquad
 m^2+l^2=N^2,\quad (m,l)=1,\quad m\text{ odd},\quad4\mid l.
$$
Both edge slots are full at every prime, so the circle square
root exists by halving exponents. It is $1\bmod4$ by normalization.
We have $V/U=(C+\mathrm i D)^2$. Neither $C$ nor $D$ is zero, since
$V/U=\pm1$ implies $c^2=d^2$.

## 3. Rational square classes of the quartics

For **both** $h=-4AB\pm p^2$ the [aligned square class](../aligned-curve/areas.md#1-removing-the-denominators)
of $\Re(UV)\mp\frac12\Im(U/V)$ gives
$$
  J[J(C^2-D^2)+hCD]\in\mathbf Q^{\times2}.
$$
For each choice write
$$
 h^2+4J^2=f^2\Delta,\qquad F=\mathbf Q(w),\quad w=\sqrt\Delta,\quad
 \alpha=(h+fw)/(2J),\qquad A_h=J(m^2-l^2)+(h+fw)ml.
$$
Here $\Delta$ is positive squarefree. The verifier checks
$\Delta\equiv5\bmod8$, $(h,J)=1$, $f$ squarefree supported on
primes $1\bmod4$, and $p\mid f,\ p\nmid\Delta$. We have
$$
 N_{F/\mathbf Q}(A_h)
   =J^2(m^2-l^2)^2+2Jhml(m^2-l^2)-4J^2m^2l^2
   =N^4 J[J(C^2-D^2)+hCD].
$$
Thus $J A_h$ also has square norm. Its class over $F$ has a
rational representative. In fact if the norm is $u^2$, write
$J A_h/u=v/\bar v$ by Hilbert 90, and use $u/N_{F/\mathbf Q}(v)$.
Choose the representative $k$ signed and squarefree. We have
$$
           q^2=k(C+\alpha D)=\frac{k A_h}{JN^2},
           \qquad q\in F^\times .                             \tag{1}
$$

The following local tests define the list `candidates`. Write
$\chi_r$ for the quadratic character modulo an odd prime $r$.
Outside $2Jf\Delta$ the factors $A_h,\bar A_h$ are coprime
since their difference is $2fwml$ and $(m,l)=1$. All orders
there are even. At two, $J A_h\equiv1\bmod4$. Two is inert,
so $k$ is odd and $k\equiv1\bmod4$ (a square root of one in
the residue field is one). We may omit the largest prime of
$\Delta$ by multiplying by the square $\Delta$ in $F$ and
removing rational square factors.

**At $r\mid\Delta$.** Use
$$
 J A_h=(Jm+hl/2)^2-f^2\Delta l^2/4+Jfwml.                    \tag{2}
$$
If the first term vanishes modulo $r$, then $ml$ is a unit.
In the valuation above $r$ normalized by $v(r)=2$, the last
term then has odd order $1+2v_r(f)$, less than that of the
middle term. It cannot be the leading term since the norm is a
square and the residue degree is one. The first term therefore
leads, also when it is a unit. Hence $J A_h$ is locally a square.
The test is $\chi_r(k)=1$ if $r\nmid k$ and
$\chi_r(k\Delta/r^2)=1$ otherwise.

**At $r\mid f$ with $r\nmid\Delta$.** If $2Jm+hl\not\equiv0\bmod r$,
(2) is a square unit locally. Thus $r\nmid k$, and at a split
prime $\chi_r(k)=1$. Otherwise $ml$ is a unit and
$$
           J A_h/l^2\equiv-hfw/2\pmod{r^2}.
$$
The norm divided by $r^2$ forces $-\Delta$ to be square modulo
$r$. As $r\equiv1\bmod4$, the prime splits. The order at each
place is one. Thus $r\mid k$ and
$$
     \chi_r(k/r)=\chi_r(-2h f/r)\,\Delta^{(r-1)/4}\pmod r .
$$
The two choices of $w$ give the same character. In particular at
an inert prime we require just $r\nmid k$.

**At $r\mid J$.** Put $v=v_r(J)$ and $J'=J/r^v$.
The prime splits and $h+fw$ has orders $2v,0$ by its norm
$-4J^2$ and trace $2h$. For $r\mid ml$ use the place with order
$2v$. Then $J A_h$ has order $2v$, with unit residue
$(J')^2(m^2-l^2)$. For $r\nmid ml$ use the other place. The
order is $v$ and the unit residue is $2J'hml$. In particular
$r\mid k$ exactly when $v$ is odd and $r\nmid ml$.

For $v$ odd and $r\equiv1\bmod4$ there is another test.
If $r\mid ml$ the first unit residue is square. Otherwise the
displayed norm of $A_h$ would have odd order $v$ unless
$m^2-l^2\equiv0\bmod r$. Thus $ml$ is a square modulo $r$
in this case. Require $\chi_r(k)=1$ for $r\nmid k$ and
$\chi_r(k/r)=\chi_r(2J'h)$ for $r\mid k$.

## 4. Matching the lists

Let $g=-8AB-h$ be the other sign and let $k'$ be its representative.
Although the fields differ, both calculations used the same $m,l$.
At $p$, divisibility of $k$ is equivalent to $2Jm+hl\equiv0\bmod p$,
and $g\equiv h\bmod p$. The tests at $J$ also force identical support.
For each odd-order prime $r$ of $J$, multiply the two unit residues
in §3. They are either both the same up to a square or differ by
the factor $h/g$ up to squares. In summary `compatible` requires
$$
 \gcd(k,pJ)=\gcd(k',pJ),\qquad
 \begin{cases}
  \chi_r(kk')=1 & r\nmid k,\\
  \chi_r(hg(k/r)(k'/r))=1 & r\mid k.
 \end{cases}
$$
The character conditions are only for $r$ of odd order in $J$.
All the prime factors of $pJ$ are unramified in both fields.
Thus multiplying either representative by its field radicand
does not change these tests at the split primes. The script takes
the projection of **all** compatible pairs to the chosen sign.

## 5. The dyadic calculation

Put $t=l/m$, so $C=(1-t^2)/(1+t^2)$ and $D=2t/(1+t^2)$.
For the selected $h$ and either $k$, use
$$
 M=1+\alpha^2,\qquad
 E_k:\ y^2=x^3-k^2Mx,\qquad
 P(t)=(-q^2,kq(\alpha C-D)).
$$
The identity $(C+\alpha D)^2+(\alpha C-D)^2=M$ proves that
this is a point over $F$. For $k=1$ take $t_0=0$, and for
$k=k_0$ take $t_0=-B/A$. The verifier finds $q_0$ over $F$
and checks (1) and the curve equation exactly at $t_0$.

Here are the variable inputs to the [descent at 17](../vertex-seventeen/README.md#3-the-two-elliptic-curves).
The [shared verifier](descent.gp) uses $S$ over the divisors of
$2Jf\Delta$, $K=F(r)$ with $r^2=M$, and the polynomial of $z=Jr$,
$$
 z^4-f^2\Delta z^2+f^2\Delta J^2,\qquad
 w=(2z^2-f^2\Delta)/(fh).
$$
It verifies both degrees and integral bases, the embedding,
the $S$-unit conditions for $M,r,kr$, and the unique dyadic
places of $F$ and $K$ with ramification degrees one and two
respectively and residue degree two. For both field extensions
the [Hilbert symbol dimension bound](../vertex-five/README.md#3-separating-a-factor-over-a-quartic-field)
is attained. From dimension $n$ and Hilbert matrix rank $s$ it
gives an upper bound $2n-1-s$. We start with $-1$ and the rational
primes below $S$. We use `bnfunits` only to propose the next
basis. Reducing exponents of its factored elements modulo two
can introduce outside factors. We check the full ideal factorization
of each representative for even orders outside $S$, then verify
independence in the local square class groups. These checks do
not assume the class group or unit index computed by `bnfinit`.

The local conditions are those of §3 at 17. In particular signs at
real embeddings with $kr<0$ are determined exactly by Sturm counts.
Use $[x(P)-kr]$ as the Kummer coordinate. At the unique dyadic place
$v$ of $F$, the classes
$$
                  [-kr],\qquad [x(P_0)-kr],\qquad [1-4kr]
$$
form a basis. The last comes from $x=1/4$. The verifier computes
the kernel of all the local constraints inside the global square
classes of even order outside $S$. Let $D_v$ be its dyadic image.
It checks, in order, the dimension of that kernel, of $D_v$, of
$D_v$ with the first two displayed classes adjoined, and of
$D_v$ with the last class adjoined. The result $(2,2,2,3)$ proves
that the global group modulo doubling injects locally and misses
$[1-4kr]$.

One detail in applying the [formal group argument](../vertex-seventeen/README.md#4-the-dyadic-disk)
is that $k$ need only be $1\bmod4$. The trace and norm of $\alpha$
are $h/J$ and $-1$, so $\alpha$ is a unit at $v$. Both $t,t_0$
are in $4\mathbf Z_2$. The ratio of their radicands in (1)
is $1\bmod8$. By Hensel we can choose the sign of $q$ with
$q/q_0\equiv1\bmod4$, and both roots reduce to one in the residue
field. Thus $(y(t)+y(t_0))/2\equiv\alpha\bmod2$. If
$n=v_2(t-t_0)$ is finite, then $n\ge2$ and
$$
 \frac{x(t)-x(t_0)}{2(t-t_0)}
 =\frac{-k(\alpha(1-tt_0)-t-t_0)}{(1+t^2)(1+t_0^2)}
 \equiv\alpha\bmod2 .
$$
As at 17, the difference has formal parameter $2^n\bmod 2^{n+1}$.
Repeated local halving lifts globally by injectivity, since all
local two-torsion is global. At parameter $2\bmod4$ this gives
the forbidden class $[1-4kr]$. Therefore $t=t_0$.

## 6. The two references

In fact §§3–5 classify the simultaneous nonzero square values of
the two norms $N(A_h),N(A_g)$ on coprime Pythagorean legs $m,l$,
with $m$ odd and $4\mid l$. The only projective possibilities
are $(1,0)$ and $(A,-B)$. Both work. At the first the norm is
$J^2$, and at the second, for $h=-4AB+\epsilon p^2$, it is
$J^2 p^2 (A-\epsilon B)^2$.

Neither possibility comes from a grid. The first would give
$D=0$. The second gives $C+\mathrm iD=\bar U^2$, hence $V=U^{-3}$.
This is the [doubled-corner relation](../endpoints/README.md#6-the-two-pairs)
$W_a^{2s_a}W_b^{2s_b}W_c^{s_c}W_d^{s_d}=1$ with $W_j=Z_j^2$.
There is also a direct check for every row of the table.
As in the [return to the grid at 17](../vertex-seventeen/README.md#5-returning-to-the-grid),
put $X=J/p^2$, $R=(1-2X^2)/(2X^3)$. Equal signs at $c,d$
would give $s_a s_b a/b=R$, impossible since $v_p(R)=2$.
Opposite signs would give $a^2=(1-X^2)/(1+2XR+R^2)$, which
the script checks is not a rational square.

For a separate formulation of the matching argument with general
prime multiplicities, see [Christian's binary matrix][matrix].
His convention uses $-J$ in the position of $J$ here and
correspondingly negates $l$.

[thirteen]: ../hadamard/thirteen-dyadic.md
[twentynine]: ../hadamard/twenty-nine.md
[matrix]: ../hadamard/aligned-matrix.md
