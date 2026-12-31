# Two remaining midpoints and twelve Laurent polynomials

**Proposed computer-assisted proof, AI-generated and unrefereed.**

The [equal-fraction reduction](equal-sides.md) leaves three
possible identities $w_3=(1+\sqrt2)t^n$, with $n=3,5,7$.
This note excludes all three, using the two midpoint squares
not on a progression through the marked corner.

**Theorem.** At either of the two largest coefficient corners of
a primitive grid of nine distinct positive squares, suppose the
corner root has two distinct prime divisors. Suppose also that
its two incident sides have nontrivial progression gcds, each
supported at a different one of these primes. If the two
fractions of exponents carried by these gcds are equal, then
the common fraction is at most $1/8$.

## 1. The two places

Use §1 of the [reduction](equal-sides.md#1-signs-and-an-integer-divisor).
In the remaining cases $x=M^n$, $M=p^a q^b\ge119$, and
$\lambda=1+\sqrt2$, $d=\lambda^2$. The midpoint elements
$w_i=(Z_i+\sqrt2 y_i)/x$ have norm $-1$. Put
$$
     t=w_2/w_1,\qquad W=w_1w_2,\qquad D=W-W^{-1},\qquad m=2n-1 .
$$
Here $w_3=\lambda t^n$. At the unique places over $p,q$ at which
$t$ has a pole we have the following orders, normalized by $a,b$
respectively.

| Place | $t$ | $W$ | $w_3$ |
|---|---:|---:|---:|
| over $p$ | $-1$ | $-m$ | $-n$ |
| over $q$ | $-1$ | $m$ | $-n$ |

Let $s_{13},s_{23}$ be the positive roots at the midpoints of
the other sides. Thus $2s_{i3}^2=z_i^2+z_3^2$ for $i=1,2$.
Introduce signed variables $E=\pm2\sqrt2 s_{13}/x$ and
$F=\pm2\sqrt2 s_{23}/x$. The identities to use are
$$
\begin{aligned}
 (W+W^{-1})(t+t^{-1})&=6+dt^{2n}+d^{-1}t^{-2n},\\
 E^2&=W/t+t/W+dt^{2n}+d^{-1}t^{-2n}-4,\\
 F^2&=Wt+1/(Wt)+dt^{2n}+d^{-1}t^{-2n}-4.
\end{aligned}
$$
Indeed $w_1^2=W/t$, $w_2^2=Wt$, and
$w_i^2+w_i^{-2}=2+4z_i^2/x^2$. All of
$t^{\pm1},D,E,F$ are integral away from $M$. The last three
change sign under conjugation, while $t$ goes to $t^{-1}$.

## 2. Power series with prescribed leading terms

Put $r=t^{-1}$, $s=r^2$. Define the series
$$
\begin{aligned}
 A&=(d+d^{-1}s^n)\sum_{j=0}^{n-1}(-s)^j,\qquad
 B=\sqrt{A^2-4s^m},\quad B(0)=d,\\
 U&=(A+B)/2,\qquad V=(A-B)/2,\qquad C=d-4s^n+d^{-1}s^{2n},\\
 L&=\sqrt{C+sU+V},\quad L(0)=\lambda,\qquad
 J=\sqrt{C+U+sV},\quad J(0)=\lambda\sqrt2 .
\end{aligned}
$$
The first identity of §1 gives $A=r^m(W+W^{-1})$ since $n$
is odd and $d+d^{-1}=6$. The normalized expansions are

| Place | $r^m D$ | $r^n E$ | $r^n F$ |
|---|---|---|---|
| over $p$ | $B$ | $L$ | $J$ |
| over $q$ | $-B$ | $\epsilon J$ | $\eta L$ |

At the first place $r^m W$ is a unit and $r^m/W$ has positive
order. Their roles reverse at the second place. Hence the signs
on $B$ are forced. Substitution then gives the other two columns,
where we can choose the two global signs of $E,F$ at the first
place. The signs $\epsilon,\eta$ at the second place are arbitrary.
All the square roots have unit constant term at both odd primes.
The recursions therefore converge at these places and their
coefficients are integral there.

## 3. Rational certificates

For the three values of $n$ take the parameters in this table.

| $n$ | maximum weight $h$ | required order $g$ | columns | equations | bound on absolute value |
|---:|---:|---:|---:|---:|---:|
| 3 | 15 | 7 | 84 | 44 | $2^{32}$ |
| 5 | 21 | 11 | 100 | 64 | $2^{53}$ |
| 7 | 29 | 13 | 132 | 84 | $2^{68}$ |

Take $i,j,k,b\in\{0,1\}$, $a\ge0$, with
$a+mi+n(j+k)\le h$ odd. Use the rational functions
$$
 (\sqrt2)^b D^i E^j F^k
     \left(t^a+(-1)^{i+j+k+b}t^{-a}\right) .
$$
For $a=0$ omit the second term and use only even $i+j+k+b$.
Rationality follows from conjugation. Each integer linear
combination is integral away from $M$.

The [data](side_run.json) give one coefficient vector for each
$(n,\epsilon,\eta)$, with $n$ increasing and the signs running
in the order $(+,+),(+,-),(-,+),(-,-)$. Columns are ordered
lexicographically by $(i,j,k,a,b)$. These vectors were found
by integer lattice reduction. Verification only uses exact arithmetic.

For each vector the [verifier](side_run.py) substitutes the two
rows of §2. Both rational coordinates of each coefficient of
$r^{-h},r^{-h+2},\ldots,r^{g-2}$ vanish in both expansions.
There are no smaller powers or powers of opposite parity.
Thus the value is an integer divisible by $M^g$.

In the real embedding, $|\log t|<2\log(\lambda)/n$ by
$w_3=\lambda t^n$ and $|\log w_3|<\log\lambda$. In particular
$1/2<t<2$. The same concavity bound used in the reduction gives
$|\log W|<2\log\lambda$, hence $|D|<6$. Also $|E|,|F|<4$
from the endpoint bounds. For a coefficient $c$ the verifier
therefore adds
$$
 |c|6^i4^{j+k}2^{b+a}(1+\mathbf 1_{a>0})
$$
to the absolute bound. The resulting bounds in the table are
all below $119^g$, forcing a zero.

## 4. Nonvanishing

Since 2 is a nonsquare modulo 19, this prime does not divide
$M$. Enumerate the norm-one pairs $t,W$ in
$\mathbf F_{19}[\sqrt2]$ satisfying the first identity of §1.
Recover $a_i=z_i^2/x^2$ from $w_i^2+w_i^{-2}=2+4a_i$.
Require squares, including zero, for
$$
 a_i,\quad (1+a_i)/2\quad (1\le i\le3),\qquad
 (a_1+a_3)/2,\quad(a_2+a_3)/2 .
$$
Allow all choices for $E,F$ of the form $\sqrt2 c$ with
$c^2=2(a_i+a_3)$ for $i=1,2$ respectively. This leaves 48
tuples at each $n$. Every corresponding vector gives a nonzero
value on all 48 tuples, contradicting §3.

Run with standard Python and assertions enabled.

~~~sh
python3 -B side_run.py
~~~

Each line reports $n$, numbers of columns, equations and tuples,
the maximum bit length of the real bounds, and the required order.

~~~
3 84 44 48 32 7
5 100 64 48 53 11
7 132 84 48 68 13
~~~
