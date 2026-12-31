# Excluding three exponent classes by comparing gcd characters

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Assume the [single diagonal setting](diagonal.md), with **even**
$g$. Put $\lambda=1+\sqrt2$ and
$$
 t=w_i/w_b=(u+v\sqrt2)/G,\qquad W=w_j/w_b,\qquad
 C=u^2-v^2,\quad G=p^g .
$$
As in the [two-ratio reduction](../diagonal-series/#1-two-ratios-supported-at-one-prime),
choose a positive norm-one generator $\alpha$ supported over $p$,
oriented so that for integers $a,m,n$
$$
          t=\alpha^g\lambda^{2a},\qquad W=\alpha^{2m}\lambda^{2n}.
$$
Write $\delta=[2/p]_4$ and $\eta=\chi_p(2+\sqrt2)$.
The [divisor and reciprocity formulas](diagonal.md) give
$$
             X\mid C,\qquad Y\mid v,\qquad
                    \chi_p(X)=\chi_p(Y)=\delta.                 \tag{1}
$$

**Theorem.** If $(\delta,\eta)\ne(1,1)$, there is an effectively
computable integer $N_t$ depending only on the short ratio such
that none of
$$
              (0,0),\qquad (g,2a+1),\qquad (g,2a-1)            \tag{2}
$$
is possible for $(m,n)$ modulo $N_t$. The modulus can be chosen
as the least common multiple of $r-1$ over a finite set of split
primes $r\ne p$. These are the classes of the three comparison
values $W=1,t^2\lambda^{\pm2}$. The theorem requires no rank
bound. It leaves other exponent classes open. With
[an even exponent of the other prime](even-cofactor.md), a further
argument covers $k$ odd for all four pairs of signs.

**Application.** For $G=73^2$, two explicit primes suffice after
the known exponent sieve. Together with
[the earlier covering argument](odd-diagonal.md) this gives
$G\ge89^2=7921$ for every single partial diagonal.

## 1. The character test

For a split auxiliary prime $r\nmid 2G$, suppose
$A=t^2+W^2-1$ is a unit in $\mathbb F_r[\sqrt2]$. This rules
out $r=q$. Indeed at the common pole above $q$ the identity
$$
                   A w_b^2+\bar A w_b^{-2}=6                  \tag{3}
$$
forces $A$ to vanish in that component. Equation (3) is just
$z_i^2+z_j^2=x^2+z_b^2$ in norm-minus-one coordinates.

Suppose also that $e$ is nonzero modulo $r$. By
[the midpoint rule](diagonal.md#2-two-ways-to-read-a-line),
$$
 \chi_r(X)=d_r((x/e)^2)d_r((y_j/e)^2),\qquad
 \chi_r(Y)=d_r((x/e)^2)d_r((y_i/e)^2),                         \tag{4}
$$
since $G$ is square. In particular, if local solutions force
$\chi_r(X)$ at several primes, one can multiply the forced signs.
If the product character agrees with $\chi_p$ at every prime
factor of $C$, the product must be $\delta$. The same argument
uses $Y$ and the odd prime factors of $v$. Finding a suitable
product is linear algebra over $\mathbb F_2$.

For the general theorem we use (4) in a different way. For each
of the finitely many odd divisors $X,Y$ in (1) and each value in
(2), we will construct one auxiliary prime excluding that case.
All primes in this construction may be taken to be $1\bmod8$,
avoiding any finite list. Two positive odd nonsquares can
simultaneously be made nonresidues at such a prime. Indeed their
two nonzero vectors of prime exponent parities are equal or
independent, so a linear functional on those vectors takes the
value one on both. Prescribe the corresponding characters at the
odd primes in their support, use reciprocity and the Chinese
remainder theorem, and apply [Dirichlet's theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=1).

## 2. The first solution of (3)

For $h=\pm1$ put $W_h=t^2\lambda^{2h}$. At $W=W_h$ equation (3)
has the solution $w_b^2=1/W_h$. At $W=1$ the two solutions are
$1/W_+$ and $1/W_-$. In either case at $w_b^2=1/W_h$ we have
$w_i^2=\lambda^{-2h}$ and $z_j^2=z_b^2$ after normalization by
$x^2$. These squared coordinates are those of the integer
comparison with
$$
 x_0=z_{i,0}=y_{i,0}=G,\qquad
 z_{j,0}=z_{b,0}=|u+2hv|,\qquad
 y_{j,0}=e_0=E_h=u+hv .
$$
The central gcds there are $U_0=Y_0=1$ and $X_0=E_h$ by
$(G,(u+hv)(u+2hv))=1$. Away from the finitely many primes
dividing these entries, (4) therefore requires
$$
                  \chi_r(Y)=1,\qquad \chi_r(XE_h)=1 .          \tag{5}
$$

We have $\chi_p(E_h)=\eta$. In fact $u+v\sqrt2$ is a primitive
square in $\mathbb Z[\sqrt2]$, say $(c+d\sqrt2)^2$, by the
[norm parametrization](../pair-local/#1-finite-input). Thus
$u\equiv 2c^2\bmod p$ and $v/u\equiv\pm1/\sqrt2\bmod p$.
If $\delta=-1$, the integer $Y$ in (5) is nonsquare. If
$\delta=1$ the hypothesis gives $\eta=-1$, so $XE_h$ is
nonsquare. This supplies one nonsquare test per solution and
already handles $W=1$.

## 3. The other solution at each $W_h$

Put
$$
 b=h(u^2+6v^2)+6uv,\qquad
 \Delta=3G^2+2b\sqrt2,\qquad F=9G^4-8b^2 .
$$
At $W=W_h$ we have $A/W_h=\Delta/G^2$ by expansion. Here
$(b,G)=1$, since $b/v^2\equiv8h+6u/v\bmod p$ cannot vanish
when $(u/v)^2=2$. Thus $p\nmid F$, and we can avoid the
auxiliary primes dividing $F$.

In the split algebra $w_b^2=(c,c^{-1})$ by its norm, so the
two components cannot be chosen independently. By the product
of the two roots of (3), the second value of
$w_b^2$ is $\bar\Delta/(W_h\Delta)$. Hence at a split prime it
requires $F$ to be a square. Indeed $W_h$ is a square and
$\bar\Delta/\Delta=\bar\Delta^2/F$. If $F$ is nonsquare over
the rationals, $|F|$ is also nonsquare because $F\equiv1\bmod8$.
Use $|F|$ as the test for this solution.

It remains to treat an integer square $F=K^2$. Take the
comparison $w_b=\lambda^{-h}t^{-1}\bar\Delta/K$, of norm $-1$.
Its square determines the squared coordinates, including over
any split field away from the denominators. Set
$$
 \begin{aligned}
 P&=-3hG^2-4b,& Q&=3G^2+2hb,\\
 x'&=GK,& Z_i'&=GP,& y_i'&=GQ,\\
 Z_b'&=uP-2vQ,& e'&=uQ-vP,\\
 y_j'&=u(3G^2-2hb)+v(3hG^2-4b).
 \end{aligned}
$$
These are the coordinates obtained from $w_i=t w_b$ and
$w_j=W_h w_b$. The midpoint between $Z_i',Z_b'$ requires
$$
                  B=((GP)^2+(uP-2vQ)^2)/2
$$
to be a square modulo the auxiliary prime. This is a positive
odd integer. If it is nonsquare over the rationals, it supplies
the required test.

Suppose finally that $B$ is an integer square as well.
We claim that the two central progressions with endpoint
pairs $(x',Z_b')$ and $(y_j',\sqrt B)$, both of midpoint $e'$,
have the **same** gcd $d=(3,b)$. Use absolute values of the
signed roots. Indeed $(P,Q)=d$, by adding $2hQ$ and $hQ$
to $P$. The matrix from $(P,Q)$ to $(Z_b',e')$ has determinant
$G^2$, and $e'\equiv2b(hu+2v)\not\equiv0\bmod p$.
This gives $(Z_b',e')=d$. For the other line use
$$
 e'+y_j'=6G^2(u+hv),\qquad e'-y_j'=4b(hu+2v).
$$
Here $(u+hv,b)=(u+hv,hu+2v)=1$ by reduction modulo $u+hv$.
Also $3\nmid hu+2v$, since otherwise $G^2=u^2-2v^2$ would
be $-v^2\bmod3$. Thus $(e',y_j')=d$. The progression equations
follow from the norms and (3), in particular $y_j'^2+B=2e'^2$.

At $p$, $x'=Z_i'=0$ in the residue field and $e'$ is a unit.
Then $y_j'^2=e'^2$. The common gcd forces
$d_p(0)=d_p(1)$, or $\eta=1$. Thus $\delta=-1$ under the
theorem's hypothesis. At any auxiliary prime avoiding the
comparison denominators and $e'$, (4) now forces $\chi_r(X)=1$
because the two comparison gcds are equal. The integer $X$ is
nonsquare by (1), giving the last test.

For each value in (2) the two solutions therefore each supply
a positive odd nonsquare required to be a residue. Choose a
single prime making both nonresidues by §1. These comparisons
work also for congruences to the indicated $W$ since only
$W^2$ enters (3) and the squared coordinates. At each chosen
prime all norm-one elements have period dividing $r-1$ by
splitting. Taking the common multiple over the divisor pairs
and three targets proves the theorem.

## 4. Application at $73^2$

Take $p=73$, $G=5329$, $\delta=1$. There are two primitive
ratios $t>1$ with $u<4G$. The rows give $\alpha=(89+b\sqrt2)/73$,
$t=\alpha^2\lambda^{2a}$ and the prime used for (4).

| $u$ | $v$ | $b$ | $a$ | $C$ | $r$ |
|---:|---:|---:|---:|---|---:|
| 5907 | 1802 | −36 | 1 | $5\cdot13\cdot593\cdot821$ | 463 |
| 10513 | 6408 | 36 | 0 | $5\cdot821\cdot16921$ | 113 |

For the finite exponent calculation replace the three elements
$(w_i,w_b,w_j)$ by $(1/w_b,1/w_i,1/w_j)$. Their ratios from
the first are exactly $t,W$. Their squared coordinates satisfy
the [negative-sign midpoint tests](classes.md#exponent-classes),
since the squared corner identity is $1+z_b^2/x^2=(z_i^2+z_j^2)/x^2$
and both missing midpoints involve $z_b$. In particular
[the existing sieve](classes.py) applies without the pole-depth
or rank assumptions of that note.

For each row it leaves three pairs $(m,n)$ modulo
$5737172641200$. At the indicated prime, $r-1$ divides this
modulus. The three values of $W$ are precisely $1,W_+,W_-$.
In all three cases $A$ is a unit, so $r\ne q$. Enumerating the
norm-minus-one elements $w_b$ from their two components
$(z,-1/z)$ gives four lifts at $1$ and two at each $W_h$
after the midpoint conditions. Every lift has $e/x\ne0$
and gives $\chi_r(X)=-1$ by (4). But $\chi_r$ agrees with
$\chi_{73}$ on all prime factors of $C$, contradicting (1).

Run [the certificate](matching.py) from the repository root
with Python 3.9 or later. It checks only ratios, exponent
classes and finite-field identities.

~~~sh
python3 -B research/single-side/matching.py
~~~
