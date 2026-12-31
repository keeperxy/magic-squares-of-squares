# A bounded side exponent when lines 1 and 2 agree

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

Use the [side and diagonal hypotheses](../side-diagonal/README.md#1-the-three-patterns)
with **lines 1 and 2 agreeing** at the second prime, as in
[Case II](../side-diagonal/toric.md#2-quartics-in-two-units). Write
$$
  x=p^k q^\ell,\quad A=p^g,\quad B=q^h,\quad
  n=k/g,\quad m=\ell/h,\qquad \tau=2n-1,\quad \nu=2m-1 .
$$

**Theorem.** For $1<\tau<48$ and arbitrary $\nu$,
$$
         \log_2 A<10^{320},\qquad \boxed{\log\log x<741}.        \tag{1}
$$
The two logarithms in the box are natural. No bound on the
reduced denominators is needed. This leaves the finite range below
the bound open.

The first auxiliary equation uses only the two places above $p$.
Its restriction to the monomial curve supplied by the $p$-orders
stays nonzero, by reduction at the conjugate place above $q$.
This makes $\log B$ large whenever $\log A$ is sufficiently large.
We then obtain the other slope from the **same** auxiliary equation
and use the [Newton polygon argument](../side-diagonal/polygon.md).

## 1. The two orders and the height of the corner

Put $L=\log_2 A$ and $M=\log_2 B$. The
[sign argument](../side-diagonal/README.md#4-agreement-of-1-and-2)
gives $2M<L$ and $\nu>7$. In $K=\mathbf Q(\sqrt2)$ take the
orders of $w_1,w_2,w_3$ to be $(k-g,k,k)$ and
$(\ell,\ell,h-\ell)$ at the original places over $p,q$.
Set
$$
       X=w_1/w_2,\qquad u=(w_1w_3)^{-1},\qquad v=w_2/w_3 .
$$
These are $Z,1/G,VG$ of Case II. They have norm one, are units
off $p,q$, and have absolute values and reciprocals below 10 at
both real embeddings since $|w_i|,|1/w_i|<\sqrt2+\sqrt3$.
Use the **opposite** place $\mathfrak p$ at $p$ and the original
place $\mathfrak q$ at $q$, with the underlying rational prime
of order one. Then
$$
 \begin{aligned}
   (1+X^2)(u^2+v^2)&=1+6Xuv+X^2u^2v^2,\\
   \operatorname{ord}_{\mathfrak p}(X,u,v)&=g(1,\tau,0),\\
   \operatorname{ord}_{\mathfrak q}(X,u,v)&=h(0,-1,\nu).
 \end{aligned}                                                    \tag{2}
$$
Conjugation negates the orders. Put
$$
        C=1+X^2-X^2u^2,\qquad
        Y=(1+X^2)u^2-1=6Xuv-Cv^2 .
$$
At $\mathfrak q$ the terms on the right have orders
$(\nu-1)h$ and $2(\nu-1)h$ since $C$ has order $-2h$.
Thus $Y$ has order $(\nu-1)h$ there. It is a unit at
$\bar{\mathfrak q}$ and $\mathfrak p$, and has order
$-2(\tau+1)g$ at $\bar{\mathfrak p}$. Elsewhere it is integral.
Its two real absolute values are below $2^{14}$. Taking norms gives
$$
  (\nu-1)M\le 2(\tau+1)L+28,\qquad
  \log_2 x=\frac{(\tau+1)L+(\nu+1)M}{2}<74L+14 .               \tag{3}
$$
In particular it suffices to bound $L$. Suppose $L\ge10^{320}$.

## 2. An auxiliary equation using only the first prime

Use the [discriminant](../asymmetric-sides/unbounded.md#2-a-discriminant-with-a-second-order-error)
$$
 \begin{aligned}
   W&=Cv/(Xu)-3,\\
   (XuW)^2&=\mathcal D(X,u)
       =1+X^2+(6X^2-1-X^4)u^2+X^2(1+X^2)u^4 .
 \end{aligned}                                                    \tag{4}
$$
Indeed $\bar W=Y/(Xuv)-3=-W$. At $\mathfrak q$ the order
of $W+3$ is $(\nu-1)h$, so $W$ is integral at both places
above $q$ and also off $p,q$. At both real embeddings $|W|<2^{24}$.

Write $I=\lceil32\tau\rceil$, $J=32$. Seek a nonzero pair
of integer Laurent polynomials $F_0,F_1$ supported in
$[-I,I]\times[-J,J]$ such that $F_0+WF_1$ has formal weight
at least **17** at each of the two $p$-branches used by the point.
This target pays for the possible pole of order $32h$ above $q$
and leaves a gain of more than $L$ since $2M<L$.
At $\mathfrak p$ take weights $1,\tau$ on $X,u$ and expand
$$
           W=\delta (Xu)^{-1}\sqrt{\mathcal D(X,u)}
$$
with the square root of constant term one and the actual sign
$\delta=\pm1$. At $\bar{\mathfrak p}$ use $X^{-1},u^{-1}$
as the local variables, negate the exponents of the $F_i$ and
use the opposite sign by $\bar W=-W$. These series converge
with integral coefficients at the indicated places since
their denominators are dyadic and $p$ is odd.

Kill each monomial of weight below 17 separately, even when
weights coincide. The exponents start at least at $-I-1,-J-1$.
After shifting to the nonnegative quadrant, cover each index
by the unit square above and to its right. The total number
of conditions at the two places is at most
$$
     \frac{(I+2+\tau(J+2)+17)^2}{\tau}
       \le 86^2\tau <8192\tau \le 2(2I+1)(2J+1).
$$
The last number is the number of unknowns, below $4\cdot10^5$.

No term of the square root past total degree 4000 is needed,
since $I\le1536$ and $I+1+\tau(J+1)+17<4000$.
The binomial coefficients $\binom{1/2}{j}$ have absolute value
at most one and denominators dividing $4^j$, as follows by
expanding $\sqrt{1+z}=(1+z)(1+z)^{-1/2}$. The sum of the
absolute coefficients of $\mathcal D-1$ is 11. Multiplying by
$4^{4000}$ thus gives integer entries bounded by
$48^{4000}<2^{25000}$. Maximal minors of independent rows on
a set of pivot columns and one additional column give a
nonzero solution with coefficient absolute values below
$2^{10^{11}}$. In rank zero take a coordinate vector.

We need coprime coefficients without increasing the cost at $q$.
Write $X^Iu^J F_i=D E_i$ where $D$ is a primitive integer
representative of the polynomial gcd over $\mathbf Q$. The $E_i$
are integral by Gauss's lemma. Choose any monomial $X^r u^s$
of $D$ with nonzero coefficient. Replace $F_i$ by
$$
       \widetilde F_i=X^{r-I}u^{s-J}E_i .
$$
This divides both by $X^{-r}u^{-s}D$, of weight at most
zero in both expansions because its constant term is nonzero.
Weights add since the initial forms multiply, so the two lower
bounds of 17 persist. The original support box also persists.
Indeed each coordinate minimum and maximum adds under
multiplication of polynomials, and $r,s$ lie between the
corresponding extrema of $D$. This division precedes evaluation.

Write $\|\,\cdot\,\|_1$ for the sum of absolute coefficients.
We have $\|E_i\|_1<2^{10^{17}}$. To see this, substitute
$X=T,\ u=T^{2I+1}$, preserving all coefficients of the
shifted polynomials and their factors, with degree below
$2\cdot10^5$. For a nonzero dividend the leading coefficient
of its integral divisor is bounded by $2^{10^{11}}$ and each
root by $1+2^{10^{11}}$. Expanding the linear factors gives
the claim.

Now $\widetilde F_0+W\widetilde F_1$ has order at least
$17g$ at both places over $p$, at least $-32h$ at both
places over $q$, and is integral elsewhere. Its two real
absolute values are below $2^{10^{18}}$. A nonzero value
would give $17L-32M<10^{18}$ by its norm, impossible since
$17L-32M>L$. Hence the point satisfies
$$
   R(X,u)=X^2u^2 E_0^2-\mathcal D(X,u)E_1^2=0,\qquad
   \deg_X R\le6148,\quad \deg_u R\le132,\quad
   \|R\|_1<2^{10^{18}} .                                        \tag{5}
$$
The polynomial is nonzero since $\mathcal D$ is nonsquare
in $\mathbf Q(X,u)$. A rational square root would be polynomial
and specialize at $X=0$ to a square root of $1-u^2$.

## 3. The first slope forces a large second prime power

Two distinct terms in (5) have equal least order at $\mathfrak p$.
The difference $(i,j)$ of their exponents satisfies
$|i+j\tau|L\le10^{18}$ by the coefficient bound. Since $\tau>1$
and $L\ge10^{320}$, the entries are nonzero of opposite signs.
Writing $-i/j=a/b$ in lowest terms gives
$$
       1\le b\le132,\qquad b\le a\le6148,\qquad
       |b\tau-a|L\le10^{18}.                                    \tag{6}
$$
Allowing $a=b=1$ is important.

Put $e=u^b/X^a$ at the point. Its order at $\bar{\mathfrak q}$
is $bh>0$. We claim that the binomial $u^b-eX^a$ is coprime to
$R$ over $\overline K$. Choose $\eta^b=e$ and substitute
$$
                    X=T^b,\qquad u=\eta T^a .
$$
The kernel of this substitution is generated by the binomial.
Indeed after division by it the remaining $u$-exponents
$0,\ldots,b-1$ give distinct exponents of $T$ modulo $b$.
In particular the binomial is irreducible.

At any extension of $\bar{\mathfrak q}$ we have
$\operatorname{ord}(\eta)>0$. Thus
$$
           \mathcal D(T^b,\eta T^a)\ \bmod\bar{\mathfrak q}
                          =1+T^{2b}.
$$
All roots of the reduction have odd multiplicity $q^{v_q(b)}$,
since $q$ is odd. A square in $\overline K(T)$ would have
a polynomial square root, integral at this place by the
coefficient recursion from its constant term $\pm1$. This
would give a square after reduction, a contradiction.
Consequently an identically vanishing specialization of $R$
would force **both** $E_0,E_1$ to vanish identically there by
(5). Both would then be divisible by $u^b-eX^a$. Taking the
product of the distinct conjugates of this monic binomial gives
a common factor over $\mathbf Q$, a contradiction.

To make the comparison quantitative put
$$
       D_e=p^{|b(2k-g)-ag|}q^{bh}.
$$
Then $D_e e$ is integral and
$\log_2 D_e\le10^{18}+132M$ by (6). At both real embeddings
$|e|\le10^{a+b}<2^{26000}$. The resultant
$$
        S(X)=\operatorname{Res}_u\big(R(X,u),D_e(u^b-eX^a)\big)
$$
is nonzero by the claim and vanishes at the given $X$.
Its coefficients are algebraic integers. At either embedding,
writing $r=\deg_u R$, the determinant gives
$$
  \|S\|_1\le (r+b)!\,\|R\|_1^b
                    \big(D_e(1+|e|)\big)^r
           <2^{10^{21}+132^2 M}.
$$
After removing a power of $X$, its nonzero constant coefficient
has order at least $g$ at $\mathfrak p$, by evaluation.
Its absolute norm is therefore at least $A$. It follows that
$$
                L<2\cdot10^{21}+34848M,\qquad M>10^{315}.       \tag{7}
$$
This step uses no bound on $\nu$.

## 4. A second slope from the same polynomial

Set $t=u^{-1}$ and recall $Y=(1+X^2)u^2-1$. Write
$$
    R(X,u)R(-X,u)=R_0(X^2,u),\qquad
    R_q(t,Y)=t^{264}R_0\big(t^2(1+Y)-1,t^{-1}\big).
$$
This is a nonzero integer polynomial, since the change from
$(X^2,u)$ to $(t,Y)$ is birational. It vanishes at our point.
By (5) its degrees in $t,Y$ are at most $12560,6148$,
respectively, and $\|R_q\|_1\le3^{6148}\|R\|_1^2<2^{10^{19}}$.
The $\mathfrak q$-orders are $h,(\nu-1)h$ by §1. Two terms
of least order again give a reduced positive slope $c/d$ with
$$
    1\le c\le12560,\qquad 1\le d\le6148,\qquad
    |d(\nu-1)-c|M\le10^{19}.                                    \tag{8}
$$
Here $\nu-1>6$ and (7) guarantee opposite nonzero differences.

Define $U,U'$ and $V,V'$ by reducing the two pairs
$(a+b,a-b)$ and $(c+2d,c)$ to coprime pairs, respectively.
Then $0\le U'<U<10^5$, $0<V'<V<10^5$, and
$$
 \begin{aligned}
   n_0&=\frac{U}{U-U'}=\frac{1+a/b}{2},
       & |n-n_0|L&<10^{19},\\
   m_0&=\frac{V}{V-V'}=1+\frac{c}{2d},
       & |m-m_0|M&<10^{19}.
 \end{aligned}                                                    \tag{9}
$$

## 5. The section, including the endpoint

Return to the original places over $p,q$. For
$T_1=w_1^2,\ T_2=w_2^2,\ T_3=-w_3^2$ we have
$\sum_i(T_i+T_i^{-1})=6$. Take
$$
   a_1=(U',V),\qquad a_2=(U,V),\qquad a_3=(U,-V'),\qquad
   \Lambda=\sum_i\mathbf Z a_i .
$$
These are the data of
[the small monomial construction](../side-diagonal/toric.md#5-a-small-monomial-in-three-units)
with $\sigma=1$ and $(u,v,w)$ there equal to $(U',V,V')$.
Its estimates (9)–(11) follow unchanged from (9) here.
Indeed the two order errors of each $T_i$, multiplied by
the logarithm of the underlying prime, are below $2\cdot10^{19}$.
The minors are nonzero even for $U'=0$, in particular
$\det(a_1,a_2)=-(U-U')V$. Thus the same primitive relation,
Bézout coefficients and representation of lattice vectors work.
We obtain the polynomial and character of (10) there with
the same coefficient bound $2^{10^{105}}$ after clearing
denominators and the same error bound
$10^{150}(1+\|z\|_\infty)$ in (11).

For $U'>0$ the [section lemma](../side-diagonal/sections.md)
excludes any axis-parallel rectangle factor since $\sigma=1$.
Here is the endpoint check for $U'=0$, when $U=1$. The three
absolute relation coefficients are proportional to
$1+V'/V,1,1$, still satisfying the strict triangle inequalities.
The proof of at most three nodes in §1 of that lemma therefore
applies. The lattice has index one, since it contains $(1,0)$
and projects onto the second axis. The six points $\pm a_i$
still form a hexagon with binomial edges, with horizontal length
one, vertical length $V+V'$ and two slanted edges since $V'<V$.
Thus any rectangle factor would have width one and some height
$j>0$. The same intersection count in §2 of the lemma gives
$$
                          2(V+j-j)=2V\le3 ,
$$
impossible since $V\ge2$. This covers the fitted slope $a/b=1$.

Finally the [polygon proof](../side-diagonal/polygon.md)
uses the size and comparability hypotheses there only through
the two coordinate costs once the character estimates hold.
Here the smaller cost satisfies
$$
     \min\left(\frac{2L}{U-U'},\frac{2M}{V-V'}\right)>10^{305}
$$
by (7) and (9). For clarity, in §1 of that proof this exceeds
the per-term order errors $10^{162}$ and coefficient orders
bounded by $2\cdot10^{130}$, all on the base-two logarithmic
scale. Thus the factor through the point has all four axis
edges and, by the section result, a further edge. Sections 2–3
apply with the same degree and coefficient bounds. In §4 the
order errors are below $10^{202}$, so each of the four lower
bounds for a nonzero auxiliary value exceeds $10^{304}$,
contradicting the real bound $2^{10^{242}}$ by the norm.
The final elimination then gives a nonzero integral constant
coefficient with absolute norm above $2^{10^{304}}$ and at
most $2^{2\cdot10^{300}}$. This contradiction proves $L<10^{320}$.
By (3), $\log\log x<\log(75\cdot10^{320}\log 2)<741$,
as asserted.
