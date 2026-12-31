# The two exceptions at one half

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the hypotheses and notation of
[the second intermediate axis](intermediate-other.md).

**Theorem.** For $(k,m)=(2,1),(4,2)$ the outer product $L_b$
is nonsquare. Thus the exclusion for $-k<m<7k/13$, $m\ne0$,
has no exceptions.

## 1. Two polynomials and a finite quotient

Assume $L_b$ square and choose the axial roots as before.
At the exceptional prime put $h_\eta\sim\sigma Z_a$. Since
$C=3B$ and $B=m$, we use just one order check for each sign.

| Sign $\sigma$ | Polynomial | Degree | Check $(C,B,g_0)$ |
|---|---|---:|---|
| $-$ | D from the [previous proof](intermediate_other.json) | 13 | $(3,1,4)$ |
| $+$ | [E](intermediate_half.json) | 18 | $(3,1,6)$ |

Apply [the same checks](intermediate-other.md#3-full-rows) for
integrality on the full rows, the stated order, nonvanishing at
three and the real bound $W$. D and E give nonzero integers
$$
          F=p^g J,\qquad g=mg_0,\qquad
          1\le |J|\le L_0=\lfloor W/p^g\rfloor.
$$
This bounds $p$. The verifier lists every prime with
$p^g\le W$ satisfying the necessary
[base-prime tests](intermediate-edge.md#4-two-bounds-on-the-base-prime).
These are $p\equiv1\bmod8$ and $2^{(p-1)/4}\equiv1\bmod p$,
and when $m=1$ also $p\equiv1\bmod3$ and $p$ a square modulo
$7,17,31,47$.

## 2. Residues at inert primes

For each candidate choose $p=x_0^2+y_0^2$ with $x_0$ odd,
$x_0,y_0>0$, and let $\lambda=(x_0+\mathrm i y_0)/(x_0-\mathrm i y_0)$.
Conjugating all phases if necessary preserves $F$, since both
offsets change sign and have even total degree in every term.
The phase expressions of the previous proof give
$$
         Z_a Z_b^\epsilon Z_c^\eta Z_d^\eta=\lambda^{3k+m}.
$$
Hence for $W_j=Z_j^2$ we have the exact identity
$$
        W_a W_b^\epsilon(W_cW_d)^\eta=\lambda^{2(3k+m)} .        \tag{1}
$$

For every prime $q\equiv3\bmod4$ through 251 all quantities are
integral at $q$, with phases units. In $\mathbf F_q[\mathrm i]$
enumerate the norm-one group and square it to list all $W_j$.
For each square $W_j$ store one value of $\Re Z_j$, and
$Z_j^{(q+1)/2}$, unchanged under choice of the other root.
This last value agrees at $a,b,c$, since for a Gaussian parameter
$\gamma$ of norm $e$ the ratio $\gamma/\bar\gamma$ raised to
$(q+1)/2$ is the quadratic character of $e$ modulo $q$.

Take all tuples of these squares with that agreement, imposing
$c=a+b$, $d=a-b$ on the imaginary coordinates. For each
$\epsilon,\eta=\pm1$ take all roots in $\mathbf F_q$ of
$$
      h_\eta^2=R_a+\eta(R_c-R_d)/2,\qquad
      h_{-\eta}^2=R_a-\eta(R_c-R_d)/2 .
$$
Here $R_j=\Re W_j$. One choice of $\Re Z_a$ suffices for
$K,L,H$, since the other is absorbed by simultaneous negation
of the two axial roots. This includes zero residues.
Evaluate $F$ for each tuple and pair of roots, grouping its
possible residues by the signs and the left side of (1). The
verifier first evaluates the monomials in $x,y$ using
$x^u y^v=(-1)^{(u+v)/2}a^u b^v$. A matrix multiplication groups
these evaluations by the 64 remaining basis elements.

For fixed $p,k,m,\epsilon,\eta$, use (1) to select the set,
then multiply by $p^{-g}$ to obtain the allowed residues for $J$.

## 3. Exhausting the interval

If any set is empty the corresponding case is impossible.
Otherwise choose a subset of the auxiliary primes with product
$M\le2L_0+1$. The choice affects only running time. For each tuple
of allowed residues at the selected primes, form the ordinary
Chinese remainder sum $S$. The first integer at least $-L_0$ in
that class is $((S+L_0)\bmod M)-L_0$. Increase by $M$ through $L_0$
and test every nonzero value against all remaining sets.
No nonzero value survives.

## 4. Reproduction

Run [the verifier](intermediate_half.py) from the repository root
with Python 3.10 or later, python-flint 0.9.0 and assertions enabled.

~~~sh
python3 -B research/hadamard/intermediate_half.py
~~~

Each polynomial line gives the name, degree, number of coefficients,
test counts at three and $\lfloor W\rfloor+1$ as before. The next
two lines give $k,m,g$, the prime count, the largest $L_0$, and
the number of integers visited after combining the selected sets
over all primes and sign pairs, including zero when encountered.

~~~
D 13 2232 [14, 2, 0, 0] 325144602758868391
2 1 4 6 4880 147
4 2 8 3 403 191
E 18 4512 [16, 0, 0, 0] 1936795917848833008362445469481884
2 1 6 99 3561413648972 186021
4 2 12 10 84568677609 1809708
~~~
