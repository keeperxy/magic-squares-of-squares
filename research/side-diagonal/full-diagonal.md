# A full diagonal and a nonprimitive side are incompatible

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

**Theorem.** Suppose nine positive integers satisfy
$$
 \begin{gathered}
 x^2+z_i^2=2y_i^2\quad(i=1,2,3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x,\\
                   z_i^2+z_3^2=2s_i^2\quad(i=1,2).
 \end{gathered}
$$
There is no such system with
$$
    x=PB,\qquad P=p^k,\quad B=q^\ell,\qquad
    \gcd(x,z_1)=A=p^g,\qquad \gcd(x,z_3)=B ,
$$
where $p,q$ are distinct primes and $1\le g\le k$, $\ell\ge1$.
This includes the two largest coefficient corners of a primitive
proper grid. The proof needs both additional midpoint equations
but does not require distinctness or a height bound.

The [full-side argument](../full-side-pair/) suggests a
divisibility between the rational coordinates of two norm-one
$S$-units.
For a full diagonal this gives an upper bound involving $B^2$.
The two additional midpoint equations supply the missing fourth
power of $B$.

## 1. A fourth power from the other two midpoints

Here is a useful more general observation. For any odd prime power
$B=q^\ell>1$ dividing $x,z_3$, with $q\nmid z_1z_2$, we have
$$
                        B^6<8x^2 .                              \tag{1}
$$
Indeed $B\mid y_3$ and
$$
    y_i^2-s_i^2=B^2 F,\quad
    F=(x/B)^2-(y_3/B)^2>0,\qquad y_1^2+y_2^2=x^2+y_3^2 .
$$
For $i=1,2$ choose $\epsilon_i=\pm1$ so that
$$
      d_i=(y_i+\epsilon_i s_i)/B^2,\qquad
      c_i=y_i-\epsilon_i s_i
$$
are positive integers with $q\nmid c_i$. This is possible
since $y_i$ is a $q$-unit and $q$ is odd. Then
$d_1c_1=d_2c_2=F$. Modulo $B^2$ we have
$c_i\equiv 2y_i$, hence $c_1^2+c_2^2\equiv0$. The identity
$$
             c_1^2(d_1^2+d_2^2)=d_2^2(c_1^2+c_2^2)
$$
gives $B^2\mid d_1^2+d_2^2$. Only $c_1$ was inverted.
In particular this holds also for $q\mid F$, when both
$d_i$ are divisible by $q$. Therefore
$$
          B^2\le d_1^2+d_2^2
                < 4(y_1^2+y_2^2)/B^4<8x^2/B^4,
$$
proving (1). In our setting this says $B^4<8P^2$.

## 2. The two ratios and the diagonal

Return to the theorem. The root $x$ is odd, since an even $x$
would make all endpoints even. The corner identity gives
$\gcd(x,z_2)=1$ by reduction at $p,q$. Thus both primes split
in $K=\mathbf Q(\sqrt2)$ by the second midpoint identity,
so both are at least seven.

Take $w_i=(Z_i+\sqrt2\,y_i)/x$ for $Z_i=\pm z_i$.
These are positive of norm $-1$ and reversing the sign of
$Z_i$ inverts $w_i$. At a prime dividing $x$ to order $j$,
the orders above it are $\pm(j-e)$ if the endpoint gcd has
order $e$. Indeed divide $Z_i\pm\sqrt2\,y_i$ by the common
prime power first. The product is the negative square of the
reduced denominator, and if $e<j$ the sum is a unit.
All other finite orders vanish.

At a place over $p$ make $w_2,w_3$ poles of order $k$.
Use the place over $q$ where $w_2$ has order $-\ell$ and
choose $w_1$ to have order $\ell$ there. Put
$$
 u=1/(w_1w_2),\qquad v=w_3/w_2,\qquad
 t=w_1w_2/w_3^2,\qquad s=w_1/w_2=tv^2,\qquad R=tu=w_3^{-2}.
$$
These elements have norm one and their orders are
$$
  \begin{array}{c|rrrrr}
                &t&u&v&s&R\\ \hline
        p       &m&n&0&m&2k\\
        q       &0&0&\ell&2\ell&0
  \end{array}
  \qquad \{m,n\}=\{g,2k-g\}.                                   \tag{2}
$$
Write $N=p^n$. For a positive norm-one element $W$ put
$$
  C(W)=(W+W^{-1})/2,\qquad D(W)=(W-W^{-1})/(2\sqrt2).
$$
These are its two rational coordinates. A column $(i,j)$
in (2) gives exact denominator $p^i q^j$ in both coordinates.
Indeed at a positive order the inverse has strictly smaller
order, and away from $p,q$ the coordinates are integral by
the original expressions. All five elements differ from one
because each column has a positive entry.

The real bounds are
$$
       1<C(v)<\sqrt6+\sqrt2,\quad 1<C(u)<3,\quad
       C(R)=1+2z_3^2/x^2<3 .                                    \tag{3}
$$
For the first, $z_2<\sqrt2 x$, $z_3<x$, $y_2<\sqrt{3/2}x$
and $y_3<x$. For the second use
$2y_1y_2+z_1z_2\le x^2+z_1^2+z_2^2<3x^2$.

The identity
$$
 (v-v^{-1})\left(w_2w_3-(w_2w_3)^{-1}\right)
                    =w_1^2+w_1^{-2}-6
$$
follows by expansion using the corner equation. At $p$ the
second factor has order $-2k$ and the right side has order
at least $-2(k-g)$. Thus for $v=(a_0+b_0\sqrt2)/B$ we
have $A^2\mid b_0$. The two positive integers
$(a_0\pm B)/2$ have product $b_0^2/2$, and $p$ divides
at most one since their difference is $B$. Consequently
$$
            A^4<\tfrac{1+\sqrt6+\sqrt2}{2} B
                         <\tfrac{100}{41} B .                   \tag{4}
$$

For the two sides the corresponding identity is
$$
                    C(R)+3=2 C(s) C(u).                        \tag{5}
$$
Indeed the right side is $C(w_1^2)+C(w_2^2)$.
At $q$ the left side is integral and $C(s)$ has order
$-2\ell$. Hence if $u=(c+d\sqrt2)/N$, then $B^2\mid c$.
By (3) we have $B^2<3N$, so $N>A$ by (4).
Thus $n=2k-g$, $m=g$ and $P^2=AN$.

## 3. A bound in the coordinates supported at the side prime

Write
$$
     t=(a+b\sqrt2)/A,\qquad
     s=(e+f\sqrt2)/(AB^2),\qquad r=c/B^2\in\mathbf Z_{>0}.
$$
Since $R=tu$, equation (5) reads
$$
                      ac+2bd+3AN=2er .
$$
Consequently $2bd\equiv-3AN\pmod r$. Squaring and using
$2d^2=c^2-N^2$, $\gcd(r,N)=1$, gives
$$
                    r\mid 9A^2+2b^2=a^2+8A^2 .
$$
Here $C(t)=C(R/u)<2C(R)C(u)<18$ since the absolute value
of $\sqrt2 D(W)$ is less than $C(W)$ for a positive norm-one
element. Therefore
$$
              N<c=rB^2\le (a^2+8A^2)B^2<332 A^2 B^2.
$$
By (1) this implies $B^4<8AN<2656 A^3 B^2$.
But (4) gives $A^8<6B^2<15936 A^3$. This contradicts
$A^5\ge7^5=16807$, proving the theorem.
