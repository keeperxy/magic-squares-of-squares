# The exact fourth power on a common side

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [common side hypotheses](side-quarters.md) at the large
corner $x=p^kq^\ell$ with $G=\gcd(x,t)=p^gq^h$. We prove
$$
                      \boxed{\min(g/k,h/\ell)<1/4.}
$$
The [six quadrics](side-quarters.md#1-the-six-quadrics) reduce the
case of two shares at least a quarter to $x=G^4$. We exclude it
by the unit argument from the [cube calculation](cube.md).

## 1. Local residues in the equality case

Assume $x=G^4$. For the two primes $r=p,q$, put $s=v_r(G)$.
Choose the primitive endpoint $i$ matching $t$ and the orientations
of the elements $w_t,w_i$ as in [the cube proof](cube.md#1-a-common-value-at-two-places).
At the two selected places their respective orders are now
$-3s,-4s$. As before their positive unit satisfies
$$
       \frac{w_t^4}{w_i^3}=\lambda^m,\qquad \lambda=1+\sqrt2,
       \qquad |m|\in\{1,3,5,7\}.
$$
Indeed at least one of $t,i$ is below $x$ since $x$ is one of
the two largest corner roots. Its $w$ and the inverse are below
$\lambda$, and the same bound for the other is $\sqrt2+\sqrt3$.
Thus $\lambda^{|m|}<\lambda^3(\sqrt2+\sqrt3)^4<\lambda^9$,
and the norm is $-1$.

Set $Y=\lambda^{2m}$. In the notation of the six quadrics we have
$X=x^2/e^2$, $T=t^2/e^2$ and $i^2/e^2\equiv2\bmod r^{2s}$.
At each selected place
$$
     \frac{4t^8}{x^2 i^6}
       =Y\frac{(1-w_t^{-2})^8}{(1-w_i^{-2})^6}
       \equiv Y\pmod{r^{2s}},\qquad
                      T^4/X\equiv2Y\pmod{r^{2s}} .             \tag{1}
$$
For the applicable row of the table write $c_4=c/d$ with
positive denominator. Since $v_r(X)=8s$, each of $T^5,XT,X^2$
has order at least $10s$. Hence (2) of that proof gives
$$
        n=N/x^2\in2\mathbf Z,\quad n\ne0,\qquad
                    dn\equiv2cuY\pmod{r^{2s}} .                \tag{2}
$$
Here $u=1$ or $u=\pm\sqrt2$. In the second case allow either
sign **independently** at each prime. Each $r^{2s}$ divides
the norm of at least one difference in (2). If
$\lambda^{2|m|}=a+b\sqrt2$, $z=dn$ and $v=2c$, the possible
absolute norms are
$$
        |z^2-2azv+v^2|\quad(u=1),\qquad
        |z^2\pm4bzv-2v^2|\quad(u=\pm\sqrt2).
$$
Both signs of $m$ are covered by these lists.

## 2. The only possible denominator

Run the [integer certificate](side_fourth.py) with Python 3.9
or later. The inputs are just the six table rows, their size and
parity bounds, and the four possible absolute exponents.

~~~sh
python3 -B research/partial-double-support/side_fourth.py
~~~

For each of the 776 choices it checks that the norms are
nonzero and extracts all primes $\pm1\bmod8$ whose squares
divide either member of the list. It also checks fourth powers
of those primes. Two distinct primes survive only when
$|m|=7$, in the second row with $n=\pm52$. They are 7 and 17,
neither to the fourth power. Thus $G=119$.

Invert both elements if necessary to put $m=7$. Let
$V=w_t/w_i$. Then $w_i=\lambda^7/V^4$, $w_t=\lambda^7/V^3$.
Writing $w_*=\sqrt2+\sqrt3$ gives
$$
              5<(\lambda^7/w_*)^{1/3}<V<
                         (\lambda^7 w_*)^{1/4}<7 .             \tag{3}
$$
But $V$ is positive of norm one with orders $1,-1$ above
7 and 17 and zero elsewhere. Put
$$
      A=\frac{3+\sqrt2}{3-\sqrt2},\qquad
      B=\frac{5+2\sqrt2}{5-2\sqrt2}.
$$
The numerators have norms 7 and 17. Therefore $V$ is
$A^{\pm1}B^{\pm1}$ times a power of $\lambda^2$.
The four representatives in $[1,\lambda^2)$ are
$$
         AB/\lambda^2,\quad \lambda^2A/B,\quad B/A,
                       \quad\lambda^4/(AB) .
$$
Each lies strictly between $5/4$ and $5$, by direct squaring
or $1.4142<\sqrt2<1.4143$. Multiplying once by $\lambda^2$
already gives a value greater than 7. This contradicts (3)
and proves the strict quarter bound.
