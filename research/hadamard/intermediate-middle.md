# Both signs between three and four

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of
[the second intermediate axis](intermediate-other.md).
Assume $k/2<m<3k/5$, equivalently $3B<C<4B$ with
$B=k-m$ and $C=k+m$.

**Theorem.** The product $L_b$ is nonsquare.

Suppose $L_b$ square. At the pole of $Z_a$ over $p$, write
$h_\eta\sim\sigma Z_a$. For each sign use one
[polynomial](intermediate_middle.json) in the signed root basis
of the lower interval. The [verifier](intermediate_middle.py)
applies the same full-row and nonvanishing checks, and gives
the following order and size bounds. The rows use the same
order as the coefficient file.

| $\sigma$ | Degree | $g$ at $(3,1)$ | $g$ at $(7,2)$ | $g$ at $(4,1)$ | Strict upper bound on $W$ |
|---|---:|---:|---:|---:|---:|
| $-$ | 15 | 5 | 7 | 0 | $\min(2857^7,73^{14})$ |
| $+$ | 19 | 2 | 8 | 0 | $\min(2857^8,73^{16})$ |

Here $g$ bounds the order of every term from below at the stated
pair $(C,B)$, so the bounds combine linearly with nonnegative
coefficients. Denote the order bound at $(7,2)$ by $l$.

* If $3B<C\le7B/2$, put $j=7B-2C$ and $r=C-3B$. Then
  $(C,B)=j(3,1)+r(7,2)$ and $r$ is positive and even.
  The order is at least $rl\ge2l$.
* If $7B/2\le C<4B$, put $d=4B-C$ and $u=2C-7B$. Then
  $(C,B)=d(7,2)+u(4,1)$ and the order is at least $dl$.
  If $d$ is even this is at least $2l$. If $d$ is odd then $B$
  is odd and $p\ge2857$ by the
  [base-prime tests](intermediate-edge.md#4-two-bounds-on-the-base-prime).

Since $p\ge73$ throughout, in each case this gives a nonzero
integer divisible by a power of $p$ larger than its absolute value.

Together with [the lower interval](intermediate-other.md),
[the two exceptions](intermediate-half.md) and
[the upper interval](intermediate-high.md), the argument
excludes the negative sign for every $0<|m|<k$. The [larger basis](intermediate-plus.md)
and [subsequent intervals](intermediate-further.md#consequence-for-both-axes)
extend the exclusion to the positive sign throughout the same range.

Run from the repository root with python-flint 0.9.0 and assertions
enabled. The output follows the lower-interval format.

~~~sh
python3 -B research/hadamard/intermediate_middle.py
~~~

~~~
A 15 3048 [12, 4, 0, 0] 3869959076403399
B 19 5064 [16, 0, 0, 0] 371061352523419065713058
~~~
