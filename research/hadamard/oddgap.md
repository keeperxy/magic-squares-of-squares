# A larger odd-gap prime at one deficient edge

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the [base-prime tests](intermediate-edge.md#4-two-bounds-on-the-base-prime)
at one deficient edge $d=a-b$ at $p^k\parallel e$. Thus
$a,b,c=a+b$ are full, the index at $d$ has absolute value $|m|<k$,
and all other rows are full. Assume $k-|m|$ odd. This includes
$m=0$ when $k$ is odd.

**Claim.** If the product of outer root gcds on either axis is
a square, then $p\ge108649$. The only possibility below $200000$
is $108649$. No assumption on common parity or the number of
center primes is needed.

After interchanging $a,b$ and negating $d$ if necessary, the
[axial identity](../free-support/full-labels.md#2-a-product-identity)
gives rational square roots of both
$$
                  R_a\pm(R_c-R_d)/2,\qquad Z_j^2=R_j+\mathrm i j .
$$

Consider $q=5,41,89$. Each is outside the center. Indeed $q\ne p$
by the base-prime tests. At a full row over 41 or 89, both
$t=b/a$ and $1+t$ would reduce to nonzero fourth powers, and
$1-t$ would be a nonzero square, by the
[fourth-power comparison](../global-gaussian/hard-edges.md#1-a-congruence-when-the-same-slot-is-omitted).
Here $q\equiv1\pmod8$ for $41,89$, so minus one is a fourth
power. At five a full row is already impossible since neither
nonzero square $t$ gives both $1+t,1-t$ nonzero. The verifier
checks the empty fourth-power test as well.

At each $q$ the norm-one group identifies with $\mathbf F_q^*$
by taking the first split component. Its squares have two
classes modulo fourth powers. As in the base-prime tests
$Z_a^2,Z_b^2,Z_c^2$ lie in a common class. If $p$ were a
nonsquare modulo $q$, then $Z_d^2$ would lie in the other,
because its Gaussian parameter has norm $e/p^{k-|m|}$ in place
of $e$.

List every such assignment by squaring the elements of the
norm-one group. Impose $c=a+b,d=a-b$ on the imaginary
coordinates. The resulting counts for $q=5,41,89$ are
respectively $2,32,0$. Neither of the first two lists contains
a tuple where both axial expressions are squares in
$\mathbf F_q$, including zero. The roots are integral there by
their monic equations. Thus $p$ is a square at all three primes.
For $89$ no square-axis hypothesis was needed.

The base-prime tests require $p\equiv1\bmod24$,
$2^{(p-1)/4}\equiv1\bmod p$ and $p$ square at $7,17,31,47$.
Enumerating primes below $200000$ with the three additional
conditions proves the claim. Run [the verifier](oddgap.py) from
the repository root with standard Python and assertions enabled.

~~~sh
python3 -B research/hadamard/oddgap.py
~~~

~~~
5 2
41 32
89 0
[108649]
~~~
