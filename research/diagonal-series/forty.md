# A single partial diagonal takes less than one fortieth

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $x=p^kq^\ell$ be either of the two largest coefficient corner
roots in a primitive magic square of nine distinct positive squares.
Assume $p,q$ are distinct primes, both neighboring corners are
coprime to $x$, and the opposite corner has gcd $G=p^g>1$ with $x$.

**Theorem.** At every height,
$$
                     \boxed{2k>83g.}
$$
In particular $k>40g$ and $k+\ell\ge43$.

The [preceding forms](longer.md) give $k>30g$, and
[the local lift argument](../single-side/diagonal-lifts.md)
gives $G>10^8$. It remains to exclude the one interval
$$
             59\le\rho=2k/g-1\le82.
$$

## One reflected form

Take the variables $X,W$ and columns
$(f_0,\dots,f_7)=(1,L,Y_i,Y_i',Y_j,Y_j',Z,LZ)$ from
[the diagonal expansion](README.md#2-two-further-midpoints-with-no-denominator-at-q).
Use [the coefficients](forty.txt) with the
[reflection and size rule](README.md#3-reflection-size-and-order)
to form
$$
              F=\sum d_{abt}X^a W^b f_t\in\mathbb Z[1/p].
$$
The first line is the triple $59,82,31$ giving the endpoints and
the order. The other 542 lines list $a,b,t,d_{abt}$ for one
representative of each reflected pair. Count fixed terms only once.

Three exact checks suffice.

1. The coefficients with $t=0$ after reflection have odd sum.
   By the [modulo two argument](longer.md#two-laurent-identities)
   this gives $F\ne0$.
2. In the Gaussian series of $F$, the coefficient of $X^aW^b$
   vanishes whenever $a+\min(59b,82b)<31$. Every surviving
   exponent pair therefore satisfies $a+\rho b\ge31$ on the
   entire interval. At the chosen place above $p$ the two
   orders are $g$ and $\rho g$, so $F\in G^{31}\mathbb Z$.
3. The integer upper bound $\mathcal H(F)$ has 248 decimal digits.
   Hence $G^{31}\le|F|\le\mathcal H(F)<10^{248}=(10^8)^{31}$,
   contradicting $G>10^8$.

## Verification

Run [the verifier](forty.py) with Python 3.9 or later from the
repository root. It uses [series.py](series.py) for the Gaussian
series and [verify.py](verify.py) for reflection and height.

~~~sh
python3 -B research/diagonal-series/forty.py
~~~

For construction we used indices $a\ge-78$, $b\ge-3$ whose
reflections satisfy the same bounds. We took $a,b$ both odd
for $t=1,3,5,7$ and both even otherwise. After omitting forbidden
fixed terms, there are 542 representatives. We first imposed
order 40 on $[59,79]$ and reduced the integral kernel with
the columns weighted by the real bounds for the reflected terms.
Since no term of the series has $b<-3$, increasing the upper
endpoint by three costs at most nine units of order.
The verifier checks the wider interval directly.
