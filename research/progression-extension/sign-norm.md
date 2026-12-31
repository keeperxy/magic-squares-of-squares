# A norm bound when exactly one relative sign agrees

**Proposed proof, AI-generated and unrefereed.**

Use the notation of the [two-side trace bounds](partial.md).
At either of the two largest coefficient corners let $x=PQ$ with
$P=p^k$, $Q=q^j$. The two incident sides have progression gcds
$A=p^a>1$, $B=q^b>1$. Suppose the relative signs for the two lines
primitive at $p$ agree at $p,q$. We prove
$$
     Q/B<8(P/A)^2,\qquad P/A<8Q^2 .
$$
In particular the two fractions $a/k,b/j$ cannot be equal.

## 1. Orders

The trace bounds imply $A^4<5B/2$, $B^4<5P^2/(2A)$, $8a\le k$
and $3b\le2j$. Agreement on the other pair would also give
$B^4<5A/2$, impossible for $A,B\ge7$. Put
$w_i=(Z_i+\sqrt2 y_i)/x$, with the sides numbered 1 and 2
and diagonal 3. Choose signs of the endpoints $Z_i$ and places
above $p,q$ so the orders are as follows.

| element | above $p$ | above $q$ |
|---|---:|---:|
| $w_1$ | $k-a$ | $j$ |
| $w_2$ | $k$ | $b-j$ |
| $w_3$ | $k$ | $-j$ |

The conjugate orders are negatives. All other finite orders vanish.
Each $w_i$ has norm $-1$ and is positive. Write
$$
 H=w_1^2+w_2^2-w_3^2,\qquad
 E=w_1^{-2}+w_2^2-w_3^2 .
$$
Both elements have trace 6 by the grid identity
$z_1^2+z_2^2=x^2+z_3^2$. A bar denotes conjugation.

## 2. Norms

At the chosen place above $p$, the unique smallest order in $H$
is $2(k-a)>0$. Thus $\bar H=6-H$ has order zero. Likewise
$\bar E$ has order $2(j-b)>0$ at the chosen place above $q$,
so $E$ has order zero there. Moreover $E=H+w_1^{-2}-w_1^2$
has order $-2(k-a)$ at the chosen place above $p$, and
$\bar E=6-E$ has the same order. Similarly
$H=E+w_1^2-w_1^{-2}$ and $\bar H=6-H$ both have order $-2j$
at the chosen place above $q$. Thus for nonzero integers $h,e$
prime to $pq$,
$$
     N(H)=h(P/A)^2/Q^4,\qquad N(E)=e(Q/B)^2/(P/A)^4 .
$$
Each element with trace 6 has norm $9-2L^2$, with $L$ its
coefficient of $\sqrt2$. Here
$$
 |L|\le 2\big(f(z_1^2/x^2)+f(z_2^2/x^2)+f(z_3^2/x^2)\big)<6,
 \qquad f(t)=\sqrt{t(1+t)/2}.
$$
Indeed $f$ is increasing and concave, $z_3^2/x^2<1$ and
$(z_1^2+z_2^2)/x^2<2$. Thus both absolute norms are below 63.
This proves both claimed inequalities.

If $a/k=b/j$, put $r=k/a=j/b\ge8$. The first inequality gives
$(B/A^2)^{r-1}<8$. But $B/A^2>2A^2/5>19$, impossible.
