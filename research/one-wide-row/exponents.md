# Eliminating the remaining exponents with varying Jacobi moduli

**Proposed computer-assisted proof, 2026-12-27.** The calculations use
[exponents.py](exponents.py) and [jacobi.cpp](jacobi.cpp). The argument
is unrefereed. This note treats the cases left by the [small-base
calculation](local.md) and [aligned reciprocity argument](reciprocity.md).

The large height bound in Christopher D. Long's [paired Wronskian
proof][long] is useful even though direct enumeration of the widths is
infeasible. A sieve at fixed primes first confines a width parameter
$j$ to the class of a small integer $j_0$. At $j_0$ the determinant
condition already has a square, so the class containing $j_0$ would
survive any finite collection of ordinary congruences. We test the
**exact power of two in the nonzero difference** $2(j-j_0)$.
Even an exponential bound on the width gives a practical bound on
this binary exponent. Different odd divisors of $j-j_0$ supply
different auxiliary moduli for each exponent.

An earlier example of choosing a modulus from a nonzero index
difference is J. H. E. Cohn, [*Square Fibonacci Numbers, Etc.*][cohn],
*Fibonacci Quarterly* 2 (1964), pp. 110–111, formulas (10)–(12)
and Theorem 1. Here Gaussian powers give a quarter-turn or an
eighth-turn at the selected primes. The additional divisors in (4)
and the height bound in (6) make the resulting Jacobi tests finite.

## 1. Parameters for the two square conditions

All bases and phases are as in the [main note](README.md).
In particular $X=(\alpha/\bar\alpha)^2$ with $N(\alpha)=P$. We are
in the range $k/n\ge50$ with $n=k-m$, $\gcd(k,n)=1$.
Use $z=(\beta/\bar\beta)^2=x+iy$, $C=N(\beta)$ and
$A+iB=\beta^4$, so $x=A/C^2,\ y=B/C^2$.

### Mixed corner

Here $\beta=\alpha$, $j=k$, and the [mixed determinant](mixed.md#1-the-square-root)
requires

$$
 \Delta(L,H)=(1+L-H)^2+4(1+L)(1-H)
 \quad\text{to be a rational square},
 \qquad
 L=\sigma\Re z^{2j},\quad H=\tau\Re z^{2j-n}. \tag{1}
$$

The signs $\sigma,\tau$ are independent for this necessary test.
For $n=1$ the base satisfies $P<625$. For $n=2$ it is $5,13$ or
$17$ and $j$ is odd. Choose the integer $j_0$ by the following rule.

| Gap | Choice of $j_0$ |
| --- | --- |
| 1 | $1$ if $\sigma=1$, and $0$ if $\sigma=-1$ |
| 2 | $\tau$ |

For example, $\sigma=-1,j_0=0$ gives $L=-1$, and $n=2,\tau=1,j_0=1$
gives $H=1$. At $L=2H^2-1$ the discriminant is $H^2(2H-3)^2$.
The remaining identity follows by $(L,H)\mapsto(-H,-L)$.

### Aligned pairs

Here $v=2j$ and we use the [two separate squares](reciprocity.md#1-two-separate-squares)

$$
 D_\pm=\Re z^{2j}+\frac{2y\pm1}{2x}\Im z^{2j}. \tag{2}
$$

| Exception | $\beta$ | $j$ | Base restriction |
| --- | --- | ---: | --- |
| Corner | $\alpha$ | $k$ | $P<256$ |
| Edge | $\alpha^2$ | $(1-k)/2$ | $P^2<2^{23}$ and the fourth-power test |

For $j$ odd use $j_0=1$. For $j$ even the
[Jacobi calculation](reciprocity.md) leaves only the edge bases
$257,577,1601$, and we use $j_0=0$ there. At zero both quantities
in (2) are one, and at one they are $1\pm y$, squares since $z$ is
a square on the rational circle. In particular none of our cases
has $j=j_0$ in the stated width range.

## 2. A forced congruence

The first computation proves, case by case,

$$
                        j\equiv j_0\pmod{600600}. \tag{3}
$$

Here is the entire procedure. Take each primitive Gaussian orientation
of the indicated norm up to units and conjugation, as in the
[small-base sieve](local.md#3-coverage). Start with both classes
modulo two for $n=1$ in the mixed case, and the prescribed parity in
all other cases. Increase the modulus by successive factors

$$
 2,3,2,5,3,2,7,2,11,13,5,17,19,23.
$$

At each step list all lifts of the old classes to the new modulus $l$.
For primes $p\le5000$ of the form $4d\pm1$ with $d\mid l$, $d>1$,
use (1) or both tests in (2) modulo $p$ when the denominators are
units. The checker uses each divisor $d$ only at the first opportunity
and may stop testing a step early. The prescribed center is checked
to survive. Zero counts as a square.

Indeed the norm-one group of the Gaussian algebra modulo $p$ has
order $p-(-1)^{(p-1)/2}=4d$, both in the field and split cases.
Since $z$ is the square of a norm-one element, $z^{2j}$ depends
only on $j\bmod d$. In (2), with $\Re z^{2j}=u$ and $\Im z^{2j}=w$,
the checker tests $(2Au+2Bw\pm C^2w)2A$, which scales by a nonzero
square. Thus every discarded class fails a necessary condition.
The calculation stops once $600600\mid l$ and every remaining class
satisfies (3).

Consequently write

$$
 2(j-j_0)=2^a u,\qquad a\ge4,\qquad u\text{ odd},\qquad 75075\mid u.
 \tag{4}
$$

Both signs of $u$ are allowed. The odd part $75075=3\cdot5^2\cdot7
\cdot11\cdot13$ supplies 48 positive divisors.

## 3. Bounds on the binary exponent

We give the explicit height calculation to specify a rigorous upper
endpoint for the finite check. Use A. Bérczes, J.-H. Evertse and
K. Győry, [*Effective results for hyper- and superelliptic equations
over number fields*, Theorem 2.2, equation (2.6)][beg],
[Publ. Math. Debrecen 82 (2013), 727–756][doi]. For a separable
polynomial $f$ of degree $r\ge3$ over $\mathbb Q(i)$ and
$S$-integral coefficients, a solution $U,V$ in $S$-integers of
$V^2=f(U)$ satisfies

$$
 h(U)\le (4rs)^{212 r^4 s}\,4^{8r^3}\,
 Q_S^{20r^3}\exp(100r^4\widehat h). \tag{5}
$$

Here $h$ is the absolute logarithmic height, $\widehat h$ the joint
logarithmic height of the coefficients and one, $s=|S|$, and $Q_S$
the product of the norms of the finite primes in $S$. We include the
complex place and both primes over each prime of $P$. Thus
$Q_S\le P^2$. We use $s=3$ for a prime $P$, and the upper bound 5
otherwise. A corner base below 625 has at most two distinct split
prime divisors as $5\cdot13\cdot17>625$. An edge base has at most
one since $73^2>\sqrt{2^{23}}$.

**Mixed case.** Use Long's [quartic][long] with
$U=\sigma X^{2k}$, $b=\sigma\tau X^{-n}$, $V=UW$ where
$W^2=4\Delta$. Its polynomial is

$$
 \begin{aligned}
 f(U)={}&(1-6b+b^2)U^4+12(1-b)U^3\\
        &+(24-6(b+b^{-1}))U^2+12(1-b^{-1})U+1-6b^{-1}+b^{-2}.
 \end{aligned}
$$

The discriminant by expansion is
$4096(b^2+1)^4(b^2+4)(4b^2+1)/b^6$, nonzero since $b$ has
infinite order on the unit circle. The coefficients have common
denominator dividing $(P^n)^4$ and complex absolute values below
64. Here use $C_*=P^n$, so $\widehat h\le\log(64 C_*^4)$.

**Aligned cases.** Take $U=z^{2j},\ V=2xU\sqrt{D_+}$. Equation (2)
gives the cubic

$$
 f(U)=xU\big((2\bar z-i)U^2+(2z+i)\big).
$$

It has three simple roots because $x\ne0$ and $|z|=1$.
Use $C_*=C$. The coefficients have common denominator dividing
$C_*^4$ and absolute values at most three, giving
$\widehat h\le\log(4 C_*^4)$.

In both cases $U$ is an $S$-unit and the displayed equation ensures
that $V$ is $S$-integral as well. In the mixed case $h(U)=2k\log P$,
in the aligned cases $h(U)=|2j|\log C$, by the opposite Gaussian
valuations. Thus $2^a\le|2(j-j_0)|<h(U)$ in the indicated width
range. In particular, with $b(t)$ the bit length of a positive integer,
taking base-two logarithms in (5) gives the upper bound used by
[exponents.py](exponents.py).

$$
 a\le 212r^4s\,b(4rs)+16r^3+40r^3 b(P)
      +100r^4\big(c+4b(C_*)\big),\quad
 c=\begin{cases}6&r=4,\\2&r=3.\end{cases} \tag{6}
$$

For example, the factor $4^{8r^3}$ contributes $16r^3$,
$Q_S\le P^2$ contributes at most $40r^3 b(P)$, and
$100r^4\widehat h/\log 2\le 100r^4(c+4b(C_*))$. The largest
endpoint in this calculation is $3,103,744$.

## 4. Two varying auxiliary moduli

Let $m$ in this section denote any positive divisor of 75075,
independently of the intermediate index in the main note.
For $\ell=a$ or $a+1$ take

$$
 E+iF=\beta^{2^{\ell+1}m},\qquad M_t=E+tF,\quad t=\pm1 .
$$

Both signed integers are $1\bmod8$ and prime to $C$. This follows
by the fourth-power formula and Gaussian primitivity. At every
divisor prime $p$ of $M_t$ both $E,F$ are units and $E=-tF$.
In particular $z^{2^\ell m}\equiv-ti$ there. All relevant rational
denominators are units. For $x$ in (2) this uses that $x=0$ modulo
$p$ would give $z^4=1$, impossible for $\ell\ge4$.

Write $u_4$ for the representative $1$ or $-1$ of $u\bmod4$, and
let $\epsilon$ represent $-t u_4 m\bmod4$ in the same way. Since
$m^{-1}\equiv m\bmod4$, for $\ell=a$ we have

$$
                z^{2(j-j_0)}\equiv\epsilon i\pmod p. \tag{7}
$$

For $\ell=a+1$, the imaginary-to-real ratio of $z^{2^a m}$ equals
$-t$ modulo $p$, and its real part is nonzero. Raising to the odd
power $u/m$ preserves or reverses that ratio according as $u/m$ is
$1$ or $-1$ modulo four. Thus for $\ell=a+1$

$$
 \frac{\Im z^{2(j-j_0)}}{\Re z^{2(j-j_0)}}\equiv\epsilon\pmod p .
 \tag{8}
$$

We use the following necessary condition. If a signed integer $d$
has to be a square modulo each prime of $M_t$, then its Jacobi
symbol against $|M_t|$ cannot be $-1$. Write $d_0$ for the positive
odd part of $d$. As in [the reciprocity calculation](reciprocity.md),

$$
 \left(\frac d{|M_t|}\right)=\left(\frac {M_t}{d_0}\right)
 \begin{cases}1&d>0,\\ \operatorname{sgn}M_t&d<0.\end{cases} \tag{9}
$$

In particular the huge modulus in the denominator can be replaced
by a small fixed one. The sign of $M_t$ need never be computed.

### Mixed case, mode 0

Use $\ell=a$ and (7). For each $\epsilon=\pm1$ substitute

$$
 L_\epsilon=-\epsilon\sigma\Im z^{2j_0},\qquad
 H_\epsilon=-\epsilon\tau\Im z^{2j_0-n}
$$

in (1). Multiply by $h^2$, where
$h=C^{2\max(|2j_0|,|2j_0-n|)}$, to obtain a positive integer.
The value is positive since the imaginary coordinates used here
are strictly between $-1$ and $1$. For smaller arithmetic the
checker removes a square factor. Write $a'+ib'=\beta^{4n}$ and
$c'=C^{2n}$. Both $c'\pm b'$ are integer squares by squaring
$\beta^{2n}$. The checker divides by the larger of those that divide
the integer exactly. One exists because one of $L_\epsilon,H_\epsilon$
comes from $\pm\Im z^n$ and the other is either zero or comes from
$\pm\Im z^{2n}$. This is also verified directly. The removed factor
is a unit at every $p\mid M_t$. Otherwise $z^{4n}=1$ there,
contradicting $z^{2^a m}=-ti$ for $n=1,2$.

Call the resulting integer $d_\epsilon$. Thus for each $t$, (9)
for $d_\epsilon$ must be zero or one.

**Example.** Take $\beta=1+2i$, $n=1$, $\sigma=-1$, $\tau=1$.
Then $j_0=0$ and $z=(-7-24i)/25$. At the two quarter-turns we have
$L_\epsilon=0$, $H_\epsilon=-24\epsilon/25$, so
$25^2\Delta=(25+24\epsilon)(125+24\epsilon)$. Removing the square
$25+24\epsilon$ gives $d_{+1}=149$, $d_{-1}=101$. At $a=4$ and
$m=1$, the two signed moduli are the real part of $(1+2i)^{32}$
plus or minus its imaginary part. Their residues modulo 149 are
111 and 57. Both are nonsquares. Whatever $u_4$ is, take $t=-u_4$
so that $\epsilon=1$. Equation (9) gives a contradiction. The
calculation for this entire problem repeats after 180 exponents.

### Aligned cases with $j_0=1$, mode 1

Use $\ell=a$. Substituting (7) in (2) gives the two necessary square
residues $\epsilon d_\pm$, where

$$
 d_\pm=2A\big(-2BC^2\pm(A^2-B^2)\big).
$$

Indeed the real and imaginary parts of $\epsilon i z^2$ give (2)
with these numerators over the square $(2AC)^2$.
A positive numerator with Jacobi symbol $-1$ on the right of (9)
excludes the chosen $u_4$. If both numerators are negative and
their two nonzero symbols are opposite, the common unknown sign
of $M_t$ cannot make both one. The checker applies these two rules
and keeps a zero symbol as inconclusive.

### Aligned cases with $j_0=0$, mode 2

Take $\ell=a+1$ and use (8) in the product of (2). Removing a
nonzero square gives the necessary square residue

$$
                      d_\epsilon=3C^4+8\epsilon AB.
$$

Indeed $(2x+2\epsilon y)^2-1=3+8\epsilon xy$. Here we use only
positive numerators, replacing negative ones by one in the checker.
Again a symbol $-1$ excludes the corresponding $u_4$.

## 5. Verification

The generator emits one line per problem, giving its name, the
two coordinates of $\beta$, two signed constants, mode and upper
endpoint (6). In modes 0 and 2 the constants are in order
$d_{+1},d_{-1}$. In mode 1 they are $d_+,d_-$. For each exponent
from 4 through the endpoint the checker starts with both possibilities
for $u_4$ and removes them by (9) over the divisors $m$ and the
two choices of $t$. A problem is certified only if **both**
possibilities are removed for every exponent.

For each constant $d$ one stores the Gaussian residue
$\beta^{2^{\ell+1}}$ modulo its positive odd part. Raise this residue
to $m$ for each auxiliary modulus, using its real coordinate plus
$t$ times its imaginary coordinate in (9). One squaring advances
the exponent. If the two stored residues return simultaneously to
the initial state, the subsequent calculation repeats exactly. A
mixed problem with its constants reversed has the identical test
after interchanging the signs of $u_4$.

The small-integer implementation uses moduli below $2^{62}$ and
unsigned 128-bit intermediates for products. Its binary Jacobi
algorithm strips powers of two, interchanges the arguments with
the quadratic reciprocity sign when needed, and subtracts the smaller
odd argument. For larger moduli it uses GMP throughout. Only the
bit of parity in the sign accumulator is relevant.

The fixed-prime sieve proves (3) in all 493 problems. There are 404
mixed cases, 39 aligned corners and 50 aligned edge cases, including
the three exceptional even classes. The ranges in (6) contain
1,048,473,177 binary exponents counted with multiplicity before the
two reductions just described. The full check on 2026-12-27 returned

~~~
Checked 493 problems, 101 duplicates, in 631608265 steps with 0 survivors
~~~

Thus no solution of (4) satisfies the necessary square conditions
(1) or (2) in its respective case. As the range of widths excludes
$j=j_0$, the [main theorem](README.md) follows.

## Reproduction

From the repository root, use Python 3.11 or newer, a C++20 compiler
with 64-bit unsigned long and unsigned 128-bit integers, and GMP
with the C++ headers. The calculation uses one thread.

~~~sh
set -e
work=$(mktemp -d "$HOME/.cache/one-wide-row.XXXXXXXX")
python3 -B research/one-wide-row/exponents.py > "$work/problems"
g++ -std=c++20 -O3 research/one-wide-row/jacobi.cpp -lgmpxx -lgmp -o "$work/jacobi"
"$work/jacobi" < "$work/problems" > "$work/output"
tail -n 1 "$work/output"
sha256sum "$work/problems" "$work/output"
rm "$work/problems" "$work/output" "$work/jacobi"
rmdir "$work"
~~~

The generated problem file and full output of the C++ checker,
respectively, have these SHA-256 digests with LF line endings.

~~~
ecaeed5ddcc1d9b7cdba735aa3b6c7963efb8539459b4bb70c641fcf66379e08  problems
ae666012cfa89cd223ef13e2c5a7ef022549924335c16f3f8e193780b4d55545  output
~~~

The exponent is bounded here by a theorem on integral points.
Consequently this procedure covers all integer widths satisfying the
hypotheses. A bound on the exponent of two in a difference is the
only large enumeration. Actual center heights and widths are never
enumerated.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-wronskian.md#5-from-the-gcd-to-the-center
[beg]: https://arxiv.org/pdf/1301.7168#page=4
[doi]: https://doi.org/10.5486/PMD.2013.5748
[cohn]: https://www.mathstat.dal.ca/FQ/Scanned/2-2/cohn2.pdf#page=2
