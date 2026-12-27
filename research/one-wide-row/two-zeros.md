# When each narrow row has a zero

This completes the [arbitrary-width reduction](README.md) for disjoint
groups of split primes. The notation, normalizations and height bounds
are those of that note. The check of these cases does not need the
stronger comparison for prime powers.

There are 17 row pairs to exclude, with eight offset sign choices apiece.
A product identity suffices for one pair. In the other 16, eliminate the
common power $T=X^k$. This gives one projected equation in $B=X^n,Y,Z$.
To use the information lost in the projection, take the **first-order**
expansion of the two original equations at a pole of $X$. Since the
auxiliary polynomials use just the powers $0,1$ of $B$, this is enough
at all $k>n>0$.

## 1. The dependent pair

For $o=0$ and rows $--0+,-+0-$ we have $W_1W_3=W_2^2$. At a pole
above $p^l\parallel P$ let $\pi$ denote the Gaussian prime. The three
ordinary monomials have order $-2kl$. The signed normalized offsets
are $s_j(W_j-W_j^{-1})/(2i)$. After scaling back we get

$$
 b(a-b)\equiv s_1s_3(a+b)^2\pmod{\pi^{4kl}} .
$$

Indeed each inverse changes the associated pole term by a relative
quantity of order $4kl$. Here $v_p(a)=2nl$ and $v_p(b)=0$, by the
nonzero wide exponents. Reduction modulo $\pi$ forces $s_1s_3=-1$.
Thus $a(a+3b)$ must vanish to order $4kl$, yet its order is $2nl$
since $p\ge5$.

## 2. Integrality at the two narrow rows

Write $v_j=(f_j,b_j)$ and $U^v=Y^{v_1}Z^{v_2}$. Put

$$
 V_j=B^{-[j=o]} U^{v_j},\qquad W_j=TV_j,\qquad
 A=s_0V_0+s_1V_1-s_2V_2,\qquad C=s_0V_0-s_1V_1-s_3V_3 .
$$

As in [Long's phase projection][projected], $TA$ and $TC$ are real,
so $H=AC^*-CA^*=0$. The star inverts all variables.

A list in [balanced.json](balanced.json) gives the coefficients of
$F$, with $[a,b,d,c]$ standing for $c B^aY^bZ^d$. Set $J=F-F^*$,
so $J=2i\,\operatorname{Im} F$. As in the main proof, negating variables
compresses the data and every sign choice is checked separately.

At the pole of $Y$, [balanced.py](balanced.py) subtracts dyadic Laurent
multiples of $H$ from $J$ until every $Y$ exponent is nonpositive.
The same is done independently at the pole of $Z$. In each calculation
the other variables are units, so this establishes integrality.
Conjugation handles the opposite places.

## 3. First-order calculation at the wide row

Keep $\pi,l$ as in Section 1. Let $t$ be the first ordinary slot and
$j,h$ the other two. The forms $(D_t,D_o)$ have determinant $\pm1$.
Write $D_j=a_jD_t+b'_jD_o$ and likewise for $h$, and put

$$
 u_j=v_j-v_t,\quad c_j=a_js_ts_j,\quad d_j=b'_js_os_j,\qquad
 V=U^{v_o-v_t}.
$$

Thus $c_j$ is a signed 1 or 2. Dividing the offset equation at $j$
by $s_jTU^{v_t}$ after removing the common factor $e^2/(2i)$ gives

$$
 U^{u_j}=c_j+d_jB^{-1}V+O_\pi((4k-2n)l).
$$

Here the argument of $O_\pi$ is a lower bound for valuation. Indeed
the inverse monomials carry $T^{-2}$ times at worst $B$. We have
$4k-2n\ge 2n+2$, and the square of $B^{-1}$ has order
$4nl\ge(2n+2)l$.

The two vectors $u_j,u_h$ are independent for all 16 remaining patterns.
For any exponent $e'$ use the unique decomposition
$e'=r+a u_j+b u_h$ with $r$ in their half-open fundamental
parallelogram and $a,b$ integers. The binomial expansion, also for
negative powers of units, gives

$$
 U^{e'}\equiv U^r c_j^a c_h^b
 \left(1+(a d_j/c_j+b d_h/c_h) B^{-1} V\right)
 \pmod{\pi^{(2n+2)l}} .
$$

Apply this to the terms in $J$ with $B$ exponent one. The sums of
the constant coefficients $c_j^ac_h^b$ with their polynomial weights
cancel separately for every $r$. Thus the pole cancels, leaving the
first-order terms to evaluate modulo $\pi^{2l}$. Their coefficients
are dyadic. Reduce their $U$ exponents again using only the constant
part of the expansion. Include the terms of $J$ with $B$ exponent
zero by the same constant rule. The negative powers of $B$ already
vanish modulo $\pi^{2l}$. This proves integrality at the wide row and
produces a residue $R$ with

$$
 J\equiv R\pmod{\pi^{2l}} .
$$

We next show that $J$ must be zero and that $R$ cannot vanish.

## 4. A small integer

The main proof shows that $j'=\operatorname{Im} F$ is now an integer
divisible by 24. We can sometimes improve this bound. For each of
$T,B,Y,Z$ the real part is $1\bmod32$ and the imaginary part is
$0\bmod8$ at 2. Indeed the phase is the fourth power of an odd-norm
Gaussian integer divided by its squared norm. If the norm is $1\bmod8$
its even coordinate is divisible by four, so the imaginary part of
the phase is $0\bmod16$. This applies to every narrow row whose
zero lies at an edge.

Let $w$ consist of the four imaginary parts divided by 8, reduced
modulo four. For every Laurent monomial of exponent $a$ the same
quantity is $a\cdot w$ modulo four, by multiplication. Impose both
original signed offset equations on $w$. For every allowed $w$ compute
the corresponding value of $j'/8$ modulo four and let $d$ be the gcd
of four and these values. Then $24d\mid j'$.

In 124 signed systems $\lVert F\rVert_1<24d$, where the norm is the
sum of absolute coefficients. In the other four the checker obtains

$$
 \lVert J^4\rVert_1=83\,075\,504<96^4,\qquad d=2 .
$$

As the variables have modulus one, this gives $|2j'|<96$. Hence $J=0$
in all 128 systems.

## 5. The nonzero residue

In 104 signed systems $R$ is a single nonzero dyadic coefficient times
a unit monomial. In 24 it is of the form $U^r(A_0+A_1U^z)$ with
$3z$ in the lattice of the two directions $u_j,u_h$. In the second
case let $c$ be the constant reduction of $U^{3z}$ by Section 3.
If $J=0$, then $A_0^3+cA_1^3$ must vanish modulo $\pi^{2l}$.
In the first case the single coefficient must vanish to that order.
The checker verifies in both cases that the numerator is nonzero
and has no squared prime divisor $p\equiv1\bmod4$, restricted to
$p\equiv1\bmod8$ for an edge exception. This is a contradiction.

[projected]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
