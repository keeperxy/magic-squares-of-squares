# Prime vertex denominators with two a fourth power

**Proposed computer-assisted proof, 2026-12-30. AI-generated research, unrefereed.**

The [case of 73](../hadamard/seventy-three.md) also has a shorter,
standalone calculation of the two twists.

**Theorem.** In a proper primitive grid no signed vertex has least
denominator equal to any of the primes in the table below. This
places no restriction on the multiplicities of center primes.

The [prime-denominator argument](README.md#2-reduction-to-one-circle-variable)
tests that two is **not** a fourth power modulo the prime in order
to rule out a deficient edge slot. Here two **is** a fourth power.
We locate the deficient slot by reducing at the outer progression
gcds. The same calculation also ties together several bits of
the rational square classes.

Run the [certificate](fourth.gp) from the repository root.
It uses the common [twist tests](twists.gp) and [descent](descent.gp).
Tested with PARI/GP 2.17.3 and 2.19.1.

~~~sh
gp -fq -s512M research/prime-vertices/fourth.gp
~~~

By default all rows are checked. To restrict the run to one listed prime,
use, for example, `MAGIC_PRIME=281 gp -fq -s512M research/prime-vertices/fourth.gp`.

## 1. Locating the exceptional slot

Use the notation of [the prime-denominator reduction](README.md#2-reduction-to-one-circle-variable).
Thus $p=x^2+y^2$ with $x$ odd, $y$ even and positive, and
$$
     A=x^2-y^2,\quad B=2xy,\quad U=(A+\mathrm i B)/p,\quad
     J=A^2-B^2 .
$$
Let $L$ be the product of the four outer gcds. As there, the
certificate checks the four-norm matrix has full column rank,
giving $[J]=[(-1)^{(L-1)/2}L]$ over $\mathbf Q$. Consequently
every prime in
$$
    \mathcal Q=\{q:v_q(J)\text{ odd},\ (p/q)=-1\}
$$
divides $L$. In each row $\mathcal Q$ is nonempty.

Among the four opposite pairs at $1\pm j$, $j=a,b,c,d$, the
central gcds are $1,1,1,p$ in some order. Indeed at each prime
of the center at least three indices have full magnitude.
Away from $p$ their signed sum is zero, so all four are full.
At $p$ the sum has absolute value one, so exactly one magnitude
is deficient by one. Call its slot exceptional.

At a prime $q\in\mathcal Q$, the slots with offsets $\pm1$
modulo $q$ are $c,d$ and the midpoint of the disappearing
outer progression. By
[the local character rule](../hadamard/edge-denominator.md#1-local-character-rules)
the central gcds of these three slots have the same quadratic
character modulo $q$. They cannot include the exceptional slot
since $(p/q)=-1$. Thus the exceptional slot is a corner.
Exchange $a,b$ and invert the phase at $d$ if needed,
adjusting signs to preserve $U$, so that $b$ is exceptional.

We now have $v_p(b/a)>0$ as in the prime-denominator argument.
Moreover, at **every** $q\in\mathcal Q$ the same conclusion
about the exceptional slot gives $a=\pm1$, $b=0$ modulo $q$.
In particular $Z_c^2=Z_d^2=\pm\mathrm i$ there with the same sign.

## 2. Coupled supports and the two references

The edge slots are full at every prime, so use the circle parameter
$$
   C+\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}=
   \left(\frac{m+\mathrm i l}{N}\right)^2,
   \qquad m^2+l^2=N^2,\quad(m,l)=1,\quad m\text{ odd},\quad 4\mid l.
$$
For each $q\in\mathcal Q$ the denominator $N$ is a unit, since $N$ is supported on the center.
The square of $C+\mathrm iD$ is $-1$ modulo $q$ when
$s_c=s_d$ and $1$ otherwise, so $C=0$ in the first case
and $D=0$ in the second. Since $C=(m^2-l^2)/N^2$ and
$D=2ml/N^2$, it follows that
$$
                   q\nmid ml\quad\Longleftrightarrow\quad s_c=s_d .
$$

Use the [rational class tests](README.md#3-rational-square-classes-of-the-quartics)
and [matching](README.md#4-matching-the-lists) for
$h=-4AB\pm p^2$ and $g=-8AB-h$. For the chosen sign write
$h^2+4J^2=f^2\Delta$ with $\Delta$ squarefree.
At $q\in\mathcal Q$ the test at $J$ gives
$q\mid k$ exactly when $q\nmid ml$ because $v_q(J)$ is odd.
Thus **all** the primes in $\mathcal Q$ occur in the selected
twist $k$, or none do. This is the final filter in the checker.

The three counts are the list sizes for $h,g$ respectively
and the number of distinct twists for $h$ after matching.
After the final filter the two remaining twists are $1,k_0$ in every row.

| $p$ | $h$ | $\Delta$ | $f$ | $\mathcal Q$ | Counts | $k_0$ |
|---:|---:|---:|---:|:---|:---:|---:|
| 73 | 5231 | 221 | 365 | 7, 103 | 4 / 8 / 4 | 684229 |
| 257 | 98689 | 15821 | 1285 | 7, 41 | 4 / 4 / 2 | 213827341 |
| 281 | 68879 | 3965 | 1405 | 23, 71 | 4 / 8 / 4 | 507054665 |
| 2281 | -4986479 | 225437 | 11405 | 7, 3209 | 4 / 8 / 2 | 40939244297 |
| 3217 | 1968671 | 1084397 | 16085 | 23, 89 | 4 / 4 / 2 | 1632095475757 |
| 4177 | 1053791 | 297245 | 54301 | 7, 409 | 4 / 4 / 2 | 803281263421 |
| 15361 | 635904961 | 34085 | 3702001 | 7, 857 | 4 / 8 / 2 | 1924013191681 |

For each row the [dyadic descent](README.md#5-the-dyadic-calculation)
gives the four dimensions $(2,2,2,3)$ for both twists.
Thus $m,l$ are projectively $(1,0)$ or $(A,-B)$.
The [reference exclusions](README.md#6-the-two-references)
apply verbatim. The former would give $D=0$. For the latter
the script checks $v_p(\rho)=2$ and the nonsquare condition
for $(1-X^2)/(1+2X\rho+\rho^2)$ with $X=J/p^2$ and
$\rho=(1-2X^2)/(2X^3)$. This contradicts $v_p(b/a)>0$
for equal edge signs and the rationality of $a$ otherwise.
