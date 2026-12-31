# A larger constant for each full block

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

In a primitive proper grid with all rows full and four occupied
directions of one parity, let $P$ denote the product of the
prime powers in any one direction. Then
$$
                         e>50000 P^2 .
$$
No square class condition on the axes is needed.

## 1. Two small integers

Use the notation of [the pencil argument](full-pencil.md#1-two-linear-forms)
with center-one offsets $a,b,c=a+b,d=a-b$. For the marked direction
normalize the signs $(1,s,u,v)$ to $(1,1,r,r)$ with $r=\pm1$.
Indeed if $u=-v$, exchange the corners and reverse $d$, giving
$(1,s,su,-sv)$ after projective rescaling. If the second sign
is negative, reverse $b$ and exchange $c,d$. These operations
preserve fullness and the common parity property. All rows
now have even parity.

Write $T=e/P^2$. The pencil argument gives integers
$$
 l=T^2(2R_a-rR_c-rR_d),\qquad
 m=T^2(2R_b-rR_c+rR_d),\qquad
 k=\frac{l-(1-r)m}{960^2}\ne0 .
$$
Indeed the numerator of $k$ equals $T^2\Phi$, using row one
or two in the table there. The same proof gives
$R_j\equiv1\bmod 2^{11}$ at two. By
[quartic matching](../four-prime-endpoints/quartic.md#1-consequences-for-four-full-directions),
$e\equiv1\bmod16$ and $P\equiv1\bmod8$ since $P$ is the norm
of a Gaussian integer of odd real part with imaginary part
divisible by eight. Thus $T^2\equiv1\bmod32$ and
$m\equiv2\bmod64$.

If $T\le C=50000$, then
$$
 |l|,|m|<4C^2,\qquad
 0<960^2|k|<
 \begin{cases}
 4C^2 & r=1,\\
 10C^2 & r=-1.
 \end{cases}
$$

## 2. Local tests

Use all odd primes $q\le211$ that pass the following test.
Inert primes are always used. For $q\equiv1\bmod4$ let $S$
be the set of nonzero fourth powers if $q\equiv1\bmod8$,
and nonzero squares otherwise. Use $q$ if there is no
$t\in S$ with $1+t,1-t\in S$.

In each case $q\nmid e$. For a split prime dividing $e$, all
four integral offsets are nonzero modulo $q$ by fullness.
In fact each is a nonzero square, by the grid equations.
Also $2e^2 R_j$ is a nonzero fourth power modulo $q$ since
$e^2 W_j=\alpha_j^4$ and exactly one of the conjugate
fourth powers survives at a chosen place over $q$.
There $e^2 R_j=\pm\mathrm i e^2 j$ modulo $q$.
If $q\equiv1\bmod8$ the sign is a fourth power.
Taking ratios to the first integral offset therefore gives
$t=b/a,1+t,1-t\in S$.

Let $G$ be the norm-one group in
$\mathbf F_q[\mathrm i]$ with $\mathrm i^2=-1$.
The four phases $W_j$ belong to $G^2$ and lie in a common
coset of $G^4$ by [fullness](full-pencil.md#1-two-linear-forms).
Also
$$
                         W_a W_b W_c W_d\in G^8 .
$$
Indeed in the Gaussian factorization of $W_j$ the exponent
of each block phase is twice the corresponding row sign.
The sum of the four signs in any row is a multiple of four.

For a split prime impose one further condition,
$$
                     T\text{ is a square modulo }q
                     \quad\Longleftrightarrow\quad W_a\in G^4 .
$$
Under projection to one factor of the split ring, $G$ identifies
with $\mathbf F_q^\times$ and $W_a=\alpha_a^4/e^2$. This
is a fourth power precisely when $e$ is a square, since
$4\mid q-1$. The factor $P^2$ does not change this square class.

Enumerate these phases, requiring the last two imaginary parts
to be the sum and difference of the first two. For every allowed
$T$ modulo $q$, record $(l,m)$ from the formulas in §1. It
suffices to run through $T$ up to sign since $-1$ is a square
at the split primes. The inert primes use only $T^2$.

## 3. Exhaustion

The [verifier](pencil_sieve.py) runs with standard Python.

~~~sh
python3 -B pencil_sieve.py
~~~

For each possible nonzero $k$, the value $l-(1-r)m$ is fixed.
Combine $m\equiv2\bmod64$ with every allowed residue of $m$
at $5,13,17,97,73,41$ by the Chinese remainder theorem. The
combined modulus is $20531501120>8C^2$, so there is at most
one lift of each residue with $|m|<4C^2$. Check both size bounds
and all other local tests. The output gives $r$, number of
auxiliary primes, number of $k$ tested, pairs before the other
local tests and survivors.

~~~
1 32 21700 2674594 0
-1 32 54252 3713137 0
~~~

Both signs are excluded, proving the bound.
