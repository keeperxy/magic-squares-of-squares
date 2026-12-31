# Independence of the three leading square classes

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
The three square roots in the
[principal-part calculation](simple-poles.md#3-simultaneous-cancellation-for-double-poles)
remain independent after specialization to the arithmetic parameter.
One of the obstructions is a small elliptic curve. We give its
two-isogeny descent explicitly.

**Theorem.** Let $K=\mathbf Q(\sqrt2)$ and
$$
 X=(u+v\sqrt2)/G,\qquad u^2-2v^2=G^2,\qquad
 G=p^g,\quad p\ge17\text{ prime},\quad g\ge1,
$$
where $u,v$ are integers with $0<u<4G$, $v\ne0$ and $p\nmid u$.
Put $z=X^2$. Then
$$
                 z-1,\qquad 1+z,\qquad 2z-1
$$
are independent in $K^\times/K^{\times2}$. These hypotheses hold
for the [single diagonal](README.md#1-two-ratios-supported-at-one-prime)
since $X$ has opposite orders $g,-g$ at the places over $p$ and
$X+1/X<8$.

## 1. The norm tests

The norm equation forces $u$ odd and $v$ even. The coprime
positive integers $(u+G)/2,(u-G)/2$ have product $2(v/2)^2$,
so they are $d^2,2e^2$ in some order. Thus $u=d^2+2e^2$,
$G=|d^2-2e^2|$, and $GX$ is the square of $d\pm e\sqrt2$.
Since $1+z=2uX/G$, this element has the class of $2u$ in $K$.
If it were a square, the odd integer $u$ would be a square $a^2$.
Indeed a rational number square in $K$ is a rational square or
twice one. But then
$$
                G=|a^2-4e^2|=|a-2e|(a+2e).
$$
The factors are coprime since $a$ is odd and $(d,e)=1$.
As $G$ is a prime power, $|a-2e|=1$, so $G=2a\pm1$.
Now $G\ge17$ and $a$ odd give $a\ge9$, contradicting
$a^2<4G\le8a+4$.

The three norms are
$$
 N(z-1)=-8v^2/G^2,\qquad N(1+z)=4u^2/G^2,\qquad
 N(2z-1)=(G^2-16v^2)/G^2 .
$$
The first has odd 2-adic valuation, the other two even. It
therefore suffices to show that $G^2-16v^2$ is not a square.
In fact this last assertion uses only odd $G$, $v\ne0$ and
$(G,v)=1$, besides the norm equation.

If $b^2+16v^2=G^2$, the primitive Pythagorean triple gives
$2|v|=mn$, $G=m^2+n^2$ for coprime $m,n>0$ with $n=2k$ even.
Consequently
$$
       u^2=G^2+2v^2=(m^2+2k^2)(m^2+8k^2).
$$
The gcd of these odd factors divides three. Thus either both
are squares or both are three times squares. The second factor
is $1\bmod8$, leaving only the first possibility. Taking
$x=(m/k)^2$ gives a rational point of positive $x$ on
$$
                         E:\quad y^2=x(x+2)(x+8).
$$
The next section excludes all such points.

## 2. The two-isogeny descent

The dual curve in this descent is
$$
                         E':\quad Y^2=X(X-2)(X-18).
$$
In this section $x,X$ denote rational curve coordinates only.
We use the two coordinate maps
$$
                  X=x+10+16/x,\qquad x=(X-20+36/X)/4
$$
in succession. We verify the lifting and descent directly.

For an equation $y^2=x(x^2+A x+B)$ with integral coefficients,
any positive rational $x$ on it has squarefree part $d>0$
dividing $B$. Indeed at a prime of negative order in $x$ the
right side has three times that order, and at a prime of positive
order not dividing $B$ it has the order of $x$. Both are even.
Writing $x=d r^2/s^2$ in coprime integers $r,s$ gives
$$
                 M^2=d r^4+A r^2s^2+(B/d)s^4
$$
with $M=ys^3/(dr)$ integral because its square is integral.

* On $E$ the possibility $d=2$ gives
  $M^2=2r^4+10r^2s^2+8s^4$, which is $2\bmod3$ for every
  coprime pair. Every positive $x$ is therefore a square.
* On $E'$ the possibility $d=3$ gives
  $M^2=3r^4-20r^2s^2+12s^4$. If $r$ is odd this is $3\bmod8$.
  If $r$ is even it is $12\bmod16$ since $s$ is odd.
  For $Y\ne0$ the transformation
  $X'=2(X-18)/(X-2)$ sends a positive coordinate to another
  positive coordinate on $E'$ and interchanges $d=3,6$ as well
  as $d=1,2$. Indeed $XX'=2(Y/(X-2))^2$ and
  $X'(X'-2)(X'-18)=(32Y/(X-2)^2)^2$. Thus one of $X,X'$
  is a square.

Now take any positive coordinate $x$ on $E$. The equation
$X^2-(4x+20)X+36=0$ has rational roots, since the discriminant
is $16y^2/x$ and $x$ is a square. Both roots are positive and
$Y=2X\sqrt x$ puts either on $E'$ with $Y\ne0$. Replacing
$X$ by $X'$ if needed makes $X$ a square and replaces
$x=(X-2)(X-18)/(4X)$ by $16/x$ if a replacement is made.
Next $r^2+(10-X)r+16=0$ has rational roots since its
discriminant is $Y^2/X$. Each gives a point $(r,r\sqrt X)$
on $E$. Composing the two maps shows that **one of $x,16/x$**
equals
$$
                   D(r)=\frac{(r^2-16)^2}{4r(r+2)(r+8)} .
$$

We may take $r>0$. If $r<0$, necessarily $-8<r<-2$, and
$r'=-2(r+8)/(r+2)$ is positive. This is again a coordinate on
$E$ and preserves $D$. In fact if $y_r^2=r(r+2)(r+8)$, the
new square is $(12y_r/(r+2)^2)^2$, and substitution in $D$
gives $D(r')=D(r)$. Replacing a positive $r$ by $16/r$ also
preserves $D$ and gives square $(16y_r/r^2)^2$ on $E$.

Every positive coordinate is a rational square, so its
2-adic valuation is even. Valuation two is impossible, as then
$r(r+2)(r+8)$ has valuation five. By using $16/r$ we may
therefore arrange $v_2(r)\le0$. Then
$$
                        v_2(D(r))=v_2(r)-2<0 .
$$
Thus each positive coordinate $x$ satisfies $v_2(x)<0$ or
$v_2(x)>4$. If any exist, inversion gives one of negative
valuation. Choose one with maximal negative valuation. The
preceding construction forces $x=D(r)$, as $16/x$ has positive
valuation. The new positive coordinate $r$ has
$v_2(r)=v_2(x)+2\le0$, necessarily still negative, a contradiction.
This proves the theorem.

## 3. Using the independence

Put $\lambda^2=z-1$, $s^2=1+z$, $t^2=2z-1$. The eight products
$\lambda^a s^b t^c$, $a,b,c\in\{0,1\}$, form a basis over $K$.
To certify a nonzero specialized expression, reduce all powers
to this basis and prove **one** of its coefficients nonzero.
For example a coefficient $\sum_j c_j V^j$ with $c_j\in K$
is nonzero if the minimum of
$\operatorname{ord}_{\mathfrak p}(c_j)+2kj$ is unique, where
$V$ and the exponent $k$ now have their
[diagonal meanings](README.md#1-two-ratios-supported-at-one-prime).
There is no need to compare orders between different basis
products. Equivalently a nonzero coefficient can be isolated by
averaging over the eight sign changes with its character.

This also separates the three terms $\lambda,\lambda s,t$
in the double-pole calculation at each arithmetic $X$. It does
not certify nonvanishing of an expression already reduced to
$K$, for instance one in which all three radicals have been
replaced by rational truncations. When taking a norm from the
larger field, the local orders of all conjugates must be counted.
