# Small divisors and quadratic characters for one partial diagonal

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [single diagonal hypotheses](../diagonal-series/). In
coefficient order write the positive roots as
$$
 \begin{pmatrix}
 x&y_j&z_j\\
 y_i&e&r_j\\
 z_i&r_i&z_b
 \end{pmatrix},
 \qquad x=p^k q^\ell,\qquad
 \gcd(x,z_i)=\gcd(x,z_j)=1,\qquad \gcd(x,z_b)=G=p^g>1 .
$$
Here $p,q$ are different primes, $p\equiv1\bmod8$ and
$q\equiv\pm1\bmod8$. In the notation of
[eight-gcd reciprocity](../progression-descent/reciprocity.md)
the first entry is $x^2=e^2+A+B$, and we use
$$
 \begin{aligned}
 X&=\gcd(e,y_j),&Y&=\gcd(e,y_i),& U&=G,& V&=H=\gcd(z_i,z_j),\\
 R_+&=S_+=1,&R_-&=L=\gcd(z_i,z_b),& S_-&=M=\gcd(z_j,z_b).
 \end{aligned}
$$
The eight gcds are pairwise coprime. The center primes are
$1\bmod4$, the primes of $GH$ are $1\bmod8$, and those of $LM$
are $\pm1\bmod8$. These facts and the signed progression rule
are proved in [§2 there](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression).

The character tests require **no input bound on the primes or exponents**.
For instance, for odd $g$ and $p\ne17$ we obtain $(p/17)=1$.
For even $g$ and odd $\ell$ the only possible $q\equiv1\bmod8$
up to 400 are $73,241,337$. More generally a fixed short ratio
restricts all five remaining gcds to divisors of explicit small
integers. The [single side](side-characters.md) admits similar tests.

**Consequence.** Every single partial diagonal has $G\ge7921$.
Section 6 gives $G\ge5329$ for even $g$, and
[matching the comparison characters](matching.md) excludes $73^2$.
A separate
[finite certificate for odd $g$](odd-diagonal.md) gives the
stronger $p>100000$ in that case.

## 1. Divisors of the short ratio

Use the orientation of [the two-ratio reduction](../diagonal-series/#1-two-ratios-supported-at-one-prime)
and write $Z_m=\pm z_m$. Invert all three norm-minus-one elements
if necessary to take
$$
 t=\frac{Z_i+\sqrt2 y_i}{Z_b+\sqrt2 e}
   =\frac{u+v\sqrt2}{G},\qquad u^2-2v^2=G^2,
 \quad (u,v)=1,\quad G<u<4G,\quad 0<v<3G .
$$
This $t$ is the reciprocal of the ratio called $X$ there.
Set $C=(u^2+G^2)/2=u^2-v^2=G^2+v^2$ and
$D=u^2-2G^2=2v^2-G^2\ne0$. Then
$$
 \boxed{\begin{gathered}
 H=(e,u),\qquad Y=(e,v),\qquad L=(z_b,v),\\
 X\mid(e,C)\mid X^2,\qquad M\mid(z_b,D)\mid M^2 .
 \end{gathered}}                                                \tag{1}
$$
In particular $LY\mid v$ and $GHXYLM\le GuvC|D|<1428G^7$.

Indeed,
$$
 G Z_i=u Z_b+2v e,\qquad G y_i=v Z_b+u e .
$$
Both $(e,z_b)$ and $(e,x)$ equal $G$ by the diagonal progression.
Also $(G,uvCD)=1$ by the norm equation and primitivity. Thus at
primes of $e$ outside $G$, taking gcds with $e$ in the two
identities gives the first two assertions, using $(e,z_i)=H$.
Taking gcds with $z_b$ in the first gives the third. For the
fourth use $2y_j^2=x^2+2e^2-z_i^2$ to get
$$
                    G^2y_j^2\equiv-C Z_b^2\pmod e .
$$
Also $2e^2=x^2+z_b^2$ and $z_j^2=x^2+z_b^2-z_i^2$ give
$$
                     G^2 z_j^2\equiv-D x^2\pmod {z_b}.
$$
Consequently $(e,C)=(e,y_j^2)$ and $(z_b,D)=(z_b,z_j^2)$
away from $G$. All four gcds are coprime to $G$.

The identities
$$
 \frac{x^2u}{G}=2y_i e-Z_i Z_b,\qquad
 \frac{x^2v}{G}=Z_i e-Z_b y_i
$$
give two further divisibilities. Multiply each right side by
the expression with its minus sign replaced by a plus and
cancel $x^2$ to obtain
$$
 u\mid x^2+z_i^2+z_b^2,\qquad
 v\mid (z_i^2-z_b^2)/2=(x^2-z_j^2)/2 .                         \tag{2}
$$
In particular $(v,x)=1$.

## 2. Two ways to read a line

For an odd prime $r$ write $\chi_r$ for the quadratic character.
Suppose $r\equiv\pm1\bmod8$ and $s^2=2$ in $\mathbb F_r$.
On a positive progression $a^2+b^2=2c^2$ of odd roots put
$d=(a,b)$. Then
$$
              (b+c\sqrt2)/(d(1+\sqrt2))\in\mathbb Z[\sqrt2]^2 .
$$
To see this, divide the line by $d$, then put $m=2c-b$,
$n=b-c$ in the primitive coordinates. Here $m>0$ is odd,
$n$ is even and $m^2-2n^2=a^2$. The integers
$(m\pm a)/2$ are coprime and have product $2(n/2)^2$.
One is a square and the other twice a square, giving
$m+n\sqrt2$ as a square. The same proof allows either endpoint
sign.

We use the following two functions, always choosing a nonzero
argument of the character.
$$
 \begin{aligned}
 d_r(z)&=\chi_r\big((s+\sqrt z)/(1+s)\big),
       &d_r((b/c)^2)&=\chi_r(c/d) &&(r\nmid c),\\
 D_r(z)&=\chi_r\big((\sqrt z+s\sqrt{(1+z)/2})/(1+s)\big),
       &D_r((b/a)^2)&=\chi_r(a/d) &&(r\nmid a,\ r\equiv1\bmod8).
 \end{aligned}                                                   \tag{3}
$$
The first row follows by dividing the square above by $c/d$.
Changing the square root multiplies the argument by a square
when both choices are nonzero since $2-z$ is a square.
In the second row divide by $a/d$. Changing both signs is
harmless since $-1$ is a square, and the two endpoint signs
are allowed. The two functions measure different roots.

For any odd $r\mid v$ with $(2/r)=1$, (2) gives $z_j^2=x^2$
and $z_i^2=z_b^2$ in the residue field. Thus the central lines
for $G,H,X$ have identical endpoint squares and common midpoint
$e$. None of their gcds is divisible by $r$ by (1).
For $r\nmid e$ use the first row of (3). For $r\mid e$ we
have $r\equiv1\bmod8$ and can use the second row at nonzero
endpoints. Hence
$$
             \chi_r(GH)=\chi_r(GX)=1\quad(r\mid v,\ (2/r)=1).     \tag{4}
$$

## 3. Characters at fixed primes

The following central rule applies to **any primitive grid**.
At each of $r=7,31,47$ the four characters of $e/X,e/Y,e/G,e/H$
in that order are among
$$
                          ++++,\qquad +---,\qquad -+-- .
$$
In particular $\chi_r(H)=\chi_r(G)$ at all three primes. If
$\chi_r(G)=-1$, at least three pairwise coprime central gcds
have negative character there.

Indeed $r\nmid e$. For an offset $h$ divided by $e^2$, require
both $1\pm h$ to be squares and use the first row of (3).
Listing one of each pair $\pm h$ gives the table below.
Substitution of $h=a,b,a+b,a-b$ gives the three patterns.

| $r$ | $d_r(1+h)=+1$ | $d_r(1+h)=-1$ |
|---:|---|---|
| 7 | 0 | 1 |
| 31 | 0, 1, 4 | 7, 13 |
| 47 | 0, 1, 6, 23 | 11, 16, 20 |

Next take $r=17,41$ with $r\nmid x$ and reduce
$$
              (a,b,c)=(z_b^2,z_i^2,z_j^2)/x^2 .
$$
All three entries lie in the domain of $D_r$ and satisfy
$a+1=b+c$, with $a+b,a+c$ squares. The complete domains are

| $r$ | $D_r=+1$ | $D_r=-1$ | triples |
|---:|---|---|---:|
| 17 | 1, 15 | 0, 8, 16 | 10 |
| 41 | 0, 1, 8, 32, 39, 40 | 4, 9, 20, 31, 36 | 28 |

At 17, $D_{17}(b)=D_{17}(c)$ forces the same value at $a$.
Thus at any corner prime to 17, if its two side gcds have
equal character, so does its diagonal gcd. Here this gives
$\chi_{17}(G)=1$. If additionally $\chi_{17}(x)=-1$, the
only triple is $(16,0,0)$, so $17\mid H\mid u$.

At 41, if $\chi_{41}(G)=-1$, the two equal side characters
are opposite the diagonal character. The only triple is
$(39,20,20)$, so
$$
 \chi_{41}(x)=-1,\qquad
 \chi_{41}(L)=\chi_{41}(M)=-1,\qquad
 \chi_{41}(H)=\chi_{41}(X)=\chi_{41}(Y)=1 .
$$
Indeed $z_i/x,z_j/x,e/x=\pm15$ independently and $z_b/x=\pm11$.
Both 15 and 11 are nonresidues, so $z_i,z_j,z_b,e$ are
residues. For $L,M$ use $D_{41}(4)=-1$. For $H,X,Y$ use
$d_{41}(1)=d_{41}(20)=1$. Thus $z_b$ has at least three
distinct prime factors, and some prime of $v$ is a nonresidue
by $L\mid v$. Substituting these roots and $y_i/x=\pm20$
in the formulas preceding (2) also gives
$$
                         uv\equiv\pm 2G^2\pmod{41}.
$$
Section 5 excludes $q=17,41$, so the two results for $r\nmid x$
apply whenever $p\ne r$.

There is a further rule at **any corner** with $\chi_{41}(x)=-1$
whose three incident gcds have character $+1$. Every one of the
five remaining gcds then has character $-1$ at 41. Indeed all
three $D_{41}$ values are negative, leaving only $(20,31,31)$.
Then $z_i/x,z_j/x,e/x$ are each $\pm20$, and 20 is a residue.
Thus $z_i,z_j,e$ are nonresidues. Apply $D_{41}(39)=1$ at the
two remaining outer lines since $20/31=39$ in the field. At the
other three central lines use $d_{41}(1)=d_{41}(23)=1$ since
$y_i^2/e^2=y_j^2/e^2=16/31=23$.

## 4. Reciprocity at the other prime

Write $\delta=[2/p]_4=2^{(p-1)/4}\bmod p$ as a sign.
For $r\equiv\pm1\bmod8$ put $\eta(r)=\chi_r(2+\sqrt2)$,
equal to $+1$ at $r\equiv\pm1\bmod16$ and $-1$ otherwise.
Extend the signs multiplicatively on their respective supports.
Then
$$
 \boxed{
 \chi_q(X)^\ell=\chi_q(Y)^\ell=\delta^{g+k},\qquad
 \chi_q(H)^\ell=\eta(H)\delta^g .
 }                                                             \tag{5}
$$
In particular for odd $\ell$ we have $\chi_q(XY)=1$.
For even $\ell$, if $\delta=-1$ then $k\equiv g\bmod2$.

Here are the details using [the reciprocity identities (1)–(5)](../progression-descent/reciprocity.md).
At $p\mid G$ those identities give $\chi_p(H)=1$ and
$\chi_p(X)=\chi_p(Y)=\delta$ since $R_+=S_+=1$. In their
notation $h=(G/H)=1$ by reciprocity. Therefore
$$
          (H/X)=(H/Y)=[2/H]_4=\delta^g .
$$
At $r\mid X$, equations (4)–(5) there give
$\chi_r(R_+H)=\chi_r(S_+)[B/r]_4$, where $B\equiv x^2\bmod r$.
Consequently $\chi_r(H)=\chi_r(x)$, and the same holds at
$r\mid Y$ by transposition. At $r\mid H$ the primitive line
$x,y_i,z_i$ has one zero endpoint. Hence
$\chi_r(y_i)=\eta(r)$ and $\chi_r(x)=\eta(r)[2/r]_4$.
Multiplying with multiplicities gives
$$
       (x/X)=(x/Y)=\delta^g,\qquad (x/H)=\eta(H)\delta^g .
$$
Quadratic reciprocity with $x=p^k q^\ell$ proves (5).

## 5. The local condition at q

At $q$ all three other corners are units. Put $z=(z_i/z_b)^2$.
Then $1-z=(z_j/z_b)^2$ and
$$
   z,\quad 1-z,\quad 1+z,\quad 2-z
           \quad\text{are squares},\qquad z\notin\{0,1\}.
$$
When $q\equiv1\bmod8$ there is also the condition
$$
              [z/q]_4=[(1-z)/q]_4=\chi_q(G).                   \tag{6}
$$
Indeed the three lines at $x$ each have one zero endpoint.
Thus $\chi_q(y_i)=\chi_q(y_j)=\eta(q)$ and
$\chi_q(e)=\eta(q)\chi_q(G)$. The ratios $y_i/e,y_j/e$
are square roots of $z,1-z$ respectively. For odd $\ell$, (5)
and the first row of (3) also require $d_q(z)=d_q(1-z)$.

For example, the following table lists all constraints on
$\chi_q(G)$ obtained by these tests at primes $q\equiv\pm1\bmod8$
up to 400. At primes absent from a row both signs pass that row.

| Exponent | Impossible $q$ | Sign $+1$ required | Sign $-1$ required |
|---|---|---|---|
| arbitrary $\ell$ | 7, 17, 31, 41 | 73, 137 | 89, 97, 233, 281 |
| odd $\ell$ | 7, 17, 31, 41, 89, 137, 257 | 73 | 97, 113, 193, 233, 281, 313, 353 |

In particular $q=89,97,233,281$ requires $g$ odd and
$(p/q)=-1$.

## 6. The two least even powers

A useful part of the argument at $p$ is independent of $g$.
By §4 and [the opposite-line identity](../progression-descent/reciprocity.md#1-statement),
$$
       YL\mid v,\qquad \chi_p(Y)=\delta,\qquad
       \eta(L)=(2/Y).                                         \tag{7}
$$
This uses $R_+=1$ in $\eta(R_+R_-)=(2/Y)$.

In particular, if $\delta=-1$, the integer $v$ must have
a prime divisor $r\equiv1\bmod4$ with $\chi_r(p)=-1$.
For odd $g$ there is a sharper form. Write
$u+v\sqrt2=(a+b\sqrt2)^2$, where $a,b>0$ are coprime,
by the [primitive norm parametrization](../pair-local/#1-finite-input).
Then $r$ must divide $a$ and satisfy $r\equiv5\bmod8$.
Indeed $r\mid v=2ab$ and
$\chi_r(a^2-2b^2)=\chi_r(\pm p^g)=-1$.
If every prime divisor of $v$ that is $1\bmod4$ divides $a$,
then $\chi_p(Y)=(2/Y)$ by the same calculation at each prime
of $Y$. Thus $v$ also needs a prime $\pm7\bmod16$ in $L$.

**Finite application.** For $G=17^2,41^2$, both signs
$[2/p]_4$ are $-1$. The complete lists from $0<v<3G$,
$u^2=G^2+2v^2$, $u<4G$ and $(u,v)=1$ are below.
The last column retains just the divisors of $v$ supported
on primes $1\bmod4$.

| $G$ | $u$ | $v$ | Possible $Y$ before (7) |
|---:|---:|---:|---|
| 289 | 387 | 182 | 1, 13 |
| 289 | 433 | 228 | 1 |
| 1681 | 1683 | 58 | 1, 29 |
| 1681 | 4817 | 3192 | 1 |
| 1681 | 5281 | 3540 | 1, 5 |

Only $Y=29$ is a nonresidue at the corresponding $p$. Then
$L$ is odd and divides $58/29$, so $L=1$. This contradicts
$\eta(L)=(2/29)=-1$. Thus for even $g$ necessarily
$G\ge73^2=5329$.

These character arguments do not exclude every single
diagonal. Reproduce the small tables in §§3, 5 and 6 from the
repository root with Python 3.8 or later.

~~~sh
python3 -B research/single-side/diagonal.py
~~~
