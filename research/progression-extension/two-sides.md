# Unequal exponent fractions on two incident sides

**Proposed computer-assisted proof, AI-generated and unrefereed.**

At either of the two largest coefficient corners of a primitive magic
grid of nine distinct positive squares, let the root be $x=p^kq^j$
with two distinct prime divisors. Suppose its two incident sides
have progression gcds $A=p^a>1$ and $B=q^b>1$, respectively.
Label the sides 1 and 2, the diagonal 3. Use the relative signs
on the two progressions primitive at each prime, as in the
[trace bounds](partial.md). A *change* means that the relative sign
of such a pair differs between $p$ and $q$.

**Theorem.** With two changes,
$$
               \min(a/k,b/j)<1/12 .
$$
Without a sign hypothesis,
$$
               \min(a/k,b/j)<1/8 .
$$
In particular this removes the equality assumption in the earlier
[equal-fraction argument](equal-sides.md). The present proof uses
all nine squares. It leaves arbitrarily small fractions open.

The [supplementary calculation](twentieth.md) extends both cases
to a strict upper bound of $1/20$ on the smaller fraction.

## 1. Two changes

Write $P=p^k$, $Q=q^j$, $M=AB$. The trace bounds give
$$
   3a\le 2k,\qquad 3b\le 2j,\qquad
   2A^4<5Q^2/B,\qquad 2B^4<5P^2/A.
$$
Assume for a contradiction that $k/a,j/b\le12$. Put
$\rho=2k/a-1$, $\sigma=2j/b-1$. Both are in $[2,23]$.

Write $w_i=(Z_i+\sqrt2 y_i)/x$, with $Z_i=\pm z_i$ the signed
other endpoint, and $y_i$ the positive midpoint. These are positive
of norm $-1$. Let
$$
   t=w_2/w_1,\quad W=w_1w_2,\quad D=W-W^{-1},\quad
   Y=w_3^2/t,\qquad X=1/t,\quad Z=1/Y .
$$
Choose signs so that the three $w_i$ have orders $(-k+a,-k,-k)$
at one place over $p$. At one place over $q$ the orders are then
$(j,j-b,-j)$ by the two changes. Indeed each endpoint sign change
inverts its $w_i$, and the orders follow by factoring the midpoint
equation at a split prime, as in the trace bounds. There are no
other finite orders except at the conjugate places, where all
signs of the orders reverse.

The following orders are divided by $a$ in the first row and by
$b$ in the second.

| Place | $X$ | $Z$ | $W$ | $w_3$ |
|---|---:|---:|---:|---:|
| over $p$ | $1$ | $\rho$ | $-\rho$ | $-k/a$ |
| over $q$ | $1$ | $\sigma$ | $\sigma$ | $-j/b$ |

With $2s_{i3}^2=z_i^2+z_3^2$ for the remaining midpoints,
put $E=\pm2\sqrt2 s_{13}/x$, $F=\pm2\sqrt2 s_{23}/x$ and
$e=E/w_3$, $f=F/w_3$. The identities of the
[one-variable calculation](side-run.md#1-the-two-places) hold
with $w_3$ independent of $t$ and read
$$
\begin{aligned}
(W+W^{-1})(t+t^{-1})&=6+w_3^2+w_3^{-2},\\
 E^2&=W/t+t/W+w_3^2+w_3^{-2}-4,\\
 F^2&=Wt+1/(Wt)+w_3^2+w_3^{-2}-4 .
\end{aligned}
$$

## 2. Two series variables

Set
$$
 H=\frac{1+6XZ+X^2 Z^2}{1+X^2},\qquad C=1-4XZ+X^2 Z^2,
 \qquad U=ZW,\quad V=Z/W .
$$
Then $U+V=H$ and $UV=Z^2$. Over $p$ take the solution with
$U(0,0)=1$, given by iteration of $U=H-Z^2/U$. Over $q$
interchange $U,V$. In either case
$$
 ZD=U-V,\qquad e^2=C+X^2 U+V,\qquad f^2=C+U+X^2 V .
$$
The orders in §1 force the indicated solution for $U,V$.
Choose the global signs of $E,F$ so that the constant terms for
$e,f$ over $p$ are $1,\sqrt2$. Over $q$ these constant terms
are $\epsilon\sqrt2,\eta$ for some $\epsilon,\eta\in\{1,-1\}$.
The recursions for the square roots divide only by units at the
two primes. All series converge there since $X,Z$ have positive
orders, and the chosen constant terms uniquely determine the roots.

## 3. Integer values with large divisors

For $i,u,v,c\in\{0,1\}$, $r,l\in\mathbf Z$, put $s=u+v$.
A column consists of the following term and its conjugate.
$$
  (\sqrt2)^c D^i e^u f^v t^r Y^l .
$$
Conjugation multiplies by $(-1)^{i+c}$ and replaces $(r,l)$ by
$(s-r,s-l)$ because $\bar e=e tY$ and $\bar f=f tY$.
If the pair of exponents is fixed, take just the first term
and use only even $i+c$. Thus the columns are rational and
integral outside $M$.

The [data](two_sides.json) contain rows
$$
 [\rho_0,\rho_1,\sigma_0,\sigma_1,\epsilon,\eta,d,h,w,g,
     \text{coefficient vectors}] .
$$
The intervals are formed by successive entries of $2,4,8,15,23$.
They cover all possibilities after exchanging the two sides
and choosing signs afresh if necessary. Each rectangle has all
four sign pairs. Columns are in lexicographic order of
$(i,u,v,r,l,c)$ subject to
$$
 s-d\le r\le d,\qquad s-h\le l\le h,\qquad
 (2r,2l)\ge_{\rm lex}(s,s),\qquad r+l+i\equiv w\bmod 2
$$
and the fixed-pair convention. Integer lattice reduction served
only to find the vectors.

For each vector let $G$ be its linear combination of columns.
The [verifier](two_sides.py) proves the following statement for
every term $X^m Z^n$ with nonzero coefficient in its expansion.
$$
 m+\rho n\ge g\quad\text{over }p,\qquad
 m+\sigma n\ge g\quad\text{over }q .
$$
Indeed it suffices to check both endpoints $b_0$ of the relevant
interval by linearity. Multiply $G$ by $X^dZ^{h+1}$ to remove
negative exponents, substitute $X=4T$, $Z=4zT^{b_0}$ and work
modulo $T^L$ with $L=g+d+(h+1)b_0$. The coefficient of each
power of $T$ below $L$ is a polynomial in $z$ of degree at most
$\lfloor(L-1)/b_0\rfloor$. The code checks that its two rational
coordinates vanish at every integer from 1 through one more than
this degree bound. Distinct monomials of a fixed weight have
distinct powers of $z$, so all the required coefficients vanish.
The factors of four permit integer series arithmetic. In iterating
$U=H-Z^2/U$ each step gains at least $2b_0$ powers of $T$.

It follows that $G$ is an integer divisible by $M^g$.

## 4. A bound on $M$

Write $\lambda=1+\sqrt2$. The
[real bounds](equal-sides.md#1-signs-and-an-integer-divisor)
$|\log t|,|\log W|<2\log\lambda$ and $|\log w_3|<\log\lambda$
use no equality of fractions. They follow from concavity of
$\operatorname{arsinh}\sqrt s$ and $z_1^2+z_2^2<2x^2$.
Hence $t^{\pm1}<6$, $w_3^{\pm1}<3$, $|D|<6$ and
$|E|,|F|<4$. Since $Y=w_3^2/t$, each column has absolute value
at most
$$
  2^c6^{i+|r-l|}3^{|2l-u-v|}4^{u+v}
   (1+\mathbf 1_{(2r,2l)\ne(s,s)}) .
$$
For each vector the sum of these bounds times the absolute
coefficients is less than $(2^{18})^g$, as checked by the code.

If $M\ge 2^{18}$ all the corresponding integers $G$ must
therefore vanish. We check nonvanishing modulo 3. This prime
does not divide $x$ and is inert in $\mathbf Z[\sqrt2]$. Over
$\mathbf F_3[\sqrt2]$, the norm $-1$ elements are exactly
$\pm1\pm\sqrt2$. Thus each $w_i$ has one of these four values,
each $z_i^2/x^2=1$, and $E,F$ are independently among
$\pm\sqrt2$. The verifier forms $t,Y,D,e,f$ from these choices.
This gives 48 distinct tuples. For every tuple and every row of
the data, at least one of the vectors in that row has nonzero
value modulo 3. This proves $M<2^{18}$.

## 5. The finite complement

For each prime $p\le 2^{18}/7$ congruent to $\pm1\bmod8$,
the verifier finds a positive norm-one element
$\alpha_p=(u+v\sqrt2)/p$ with $p\nmid u$. It searches by
squaring elements of norm $\pm p$ and checks that every required
prime is represented. The orders of $\alpha_p$ are $1,-1$ at
the two places over $p$, and zero away from $p$.

Let $[z]$ denote multiplication of a positive norm-one element
by a power of $\lambda^2$ to bring it into $(1,\lambda^2)$.
We apply this only with a nontrivial denominator. The sign of
the second coordinate suffices to compare with 1. The finite
orders determine an element up to a unit, and the positive
units of norm one are the powers of $\lambda^2$.

Take each unordered pair of powers $A=p^a,B=q^b$ of distinct
such primes with $M\le2^{18}$. By simultaneous inversion of
the three $w_i$ the orientation at $p$ can be fixed. The orders
of $t,w_3$ at their poles are $-a,-k$ over $p$ and $-b,-j$
over $q$. Thus for some sign $\nu$,
$$
  t_0=[\alpha_p^a\alpha_q^{\nu b}],\quad
  t\in\{t_0,t_0/\lambda^2\},\qquad
  w_3=\lambda^{-1}[\alpha_p^k\alpha_q^{\nu j}] .
$$
The choices are exhaustive by the real bounds of §4 and
the norm $-1$ of $w_3$. The enumeration takes both signs and
all integers $3a/2\le k\le12a$, $3b/2\le j\le12b$ satisfying
the two strict trace bounds of §1.

Writing $\Re$ for the rational coordinate, set
$u=M\Re t$, $z=x\Re w_3$. By the orders, $W$ has denominator
$x^2/M$. The trace identity $2\Re W\Re t=3+\Re(w_3^2)$
and the norm of $W$ require
$$
   U=\frac{2x^2+z^2}{u}\in\mathbf Z,\qquad
   \frac{U^2-(x^2/M)^2}{2}\ \text{an integer square}.
$$
No case passes. This proves the assertion under two changes.

## 6. Other signs

An agreement for the pair of lines primitive at $p$ implies
$A^4<5B/2$ and $8a\le k$ by the trace bounds. Agreement for
both pairs would also give $B^4<5A/2$, impossible for
$A,B\ge7$. By symmetry the only case to exclude for the second
assertion is now $k=8a$, with no condition on $j/b$.

Here $P=A^8$, and $B^4<5A^{15}/2$, so
$A<(5/2)^5<98$. Put $D_0=A^{15}$. Applying
[§2 of the trace bounds](partial.md#2-two-relative-sign-patterns)
to the pair primitive at $q$ yields integers $U,V$ with
$$
 U^2-2V^2=D_0^2,\quad D_0<U<4D_0,\quad p\nmid UV,\quad B^2\mid V.
$$
One of $(U\pm D_0)/2$ is thus $LB^4$ with $L$ a positive
integer less than $(5/2)^5/A<14$.

For each of the twelve possible $A$ the code finds
$\gamma=(u+v\sqrt2)/A$ of norm one with $p\nmid v$ and
$A<u<\sqrt2 A$, $v>0$. Thus $1<\gamma<\lambda$.
The same reasoning with orders as in §5 gives
$(U+V\sqrt2)/D_0=\gamma^{15}\lambda^{2i}$ after changing
the sign of $V$ if needed. Since $\cosh(3\log\lambda)>4$,
we have $|2i|<18$. There are 28 possibilities within the
real bounds. Neither sign of $(U\pm D_0)/2$ gives $LB^4$ with
$1\le L\le13$ and $5B>2A^4$. This proves the second assertion.

Moreover the [norm bounds](sign-norm.md) rule out a single
agreement for any equal fractions, even below $1/8$.

## Reproduction

Run with standard Python and assertions enabled.

~~~sh
python3 -B two_sides.py
~~~

The first line counts rows, vectors and residue tuples. Each
rectangle is followed by the maximum bit length of the real
bounds divided by the required order, displayed as an unreduced
fraction for each of the four sign pairs in lexicographic order.
The finite check reports the cutoff, last slope, primes, pairs,
traces tested, integral traces and square hits. The last line
counts the powers $A$, traces and survivors from §6.

~~~

series 40 49 48
2 4 2 4 60/6 49/4 39/3 78/7
2 4 4 8 57/4 53/4 47/3 56/4
2 4 8 15 102/6 85/5 71/4 103/6
2 4 15 23 126/8 98/6 128/8 104/6
4 8 4 8 62/7 67/6 49/3 44/4
4 8 8 15 132/8 108/7 67/4 133/8
4 8 15 23 120/7 123/7 122/7 120/7
8 15 8 15 74/7 87/6 85/5 68/5
8 15 15 23 139/10 164/10 165/10 140/10
15 23 15 23 88/6 138/8 139/8 89/6
finite 262144 23 1966 8363 2760352 16177 0
agreement 12 28 0
~~~
