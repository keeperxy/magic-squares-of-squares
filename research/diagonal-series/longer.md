# Two more forms for a single partial diagonal

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Keep the hypotheses of the [single-diagonal theorem](README.md).
At one of the two largest coefficient corners $x=p^kq^\ell$,
both neighboring corners are coprime to $x$ and the opposite
corner has gcd $G=p^g>1$ with $x$. Put
$$
                    n=k/g,\qquad \rho=2n-1 .
$$

**Proposition.** If $15\le n\le30$ then $G<10^8$.
The [lower bound from local lifts](../single-side/diagonal-lifts.md)
at $10^8$, together with the [earlier bound](README.md) $n>15$,
therefore gives $n>30$.

## Two Laurent identities

Use $X,W,V$ and the eight columns
$$
       (f_0,\ldots,f_7)=(1,L,Y_i,Y_i',Y_j,Y_j',Z,LZ)
$$
of [the series construction](README.md#2-two-further-midpoints-with-no-denominator-at-q).
The [coefficient file](longer.txt) has two blocks.
A header gives $l,u,N$ and each further line gives $a,b,t,d$
for a term $dX^a W^b f_t$. Include its reflection by
[the rule in §3](README.md#3-reflection-size-and-order), counting
a fixed term only once. The resulting sum $F$ is rational and
integral away from $p$.

One form suffices per interval. To see why it is nonzero, work
modulo two in $\mathbb Z[\sqrt2]$ with odd denominators inverted.
Since the grid roots are odd, $w_i,w_j,w_b$ all reduce to the
same unit $1+\sqrt2$, whose square reduces to one. Thus
$X,W,V\equiv1$ and
$$
          L=V(w_i^2+w_j^2-w_b^2-3)\equiv0 .
$$
The four $Y$ columns are zero modulo two by the factors
$e_m=\pm2\sqrt2\,r_m/x$ in their definitions. Hence $F$ reduces
to the sum of coefficients with $t=0$, which is odd in both blocks.

Write $d_{abt}$ for the coefficients after reflection.
The verifier checks
$$
 \sum_{a,b}d_{ab0}\equiv1\bmod2,\qquad
 \mathcal H(F)<10^{8N},\qquad
 [X^a W^b]F=0\quad\text{if }a+\min(lb,ub)<N ,
$$
where $\mathcal H$ is the real upper bound from §3. At the chosen
prime above $p$, the orders of $X,W$ are $g,\rho g$ respectively.
Thus for every rational $\rho\in[l,u]$, the last check gives
$\operatorname{ord}_p F\ge gN$. Together the checks give
$$
               G^N\le |F|\le\mathcal H(F)<10^{8N}.
$$

## Verification

Run [the verifier](longer.py) from the repository root with Python
3.9 or later. It reuses the exact Gaussian integer series in
[series.py](series.py) and the reflection and height calculations
in [verify.py](verify.py).

~~~sh
python3 -B research/diagonal-series/longer.py
~~~

| $[l,u]$ | $N$ | Representatives | Decimal digits of $\mathcal H(F)$ |
|---|---:|---:|---:|
| $[29,47]$ | 18 | 433 | 144 |
| $[47,59]$ | 32 | 402 | 217 |

For construction, we imposed the same series conditions on the
reflected terms in a finite rectangle and reduced the integer
kernel with columns weighted by the real size of the reflected
pair. For the first form we initially used $[35,45]$ and order
26. Its height allowed the wider interval at order 18. Only the
two displayed intervals and the explicit coefficients enter
the verification.
