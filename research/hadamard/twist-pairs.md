# Reciprocity for two intersecting outer lines

**2026-12-29. Proposed AI-generated proof, unrefereed.** Assume a
primitive proper grid, all center primes full, with the four occupied
directions of one parity and **both axial products nonsquare**.
There is no bound on the center, the block sizes, or the number of
primes per block.

The pair $\{6529,8831\}$ surviving the
[axial tests, §4](axial-twist.md#4-a-lower-bound-when-both-twists-are-nonsquare)
is impossible. More precisely,
$$
 D_aD_b\ge 59\,335\,489,\qquad
 6529\in\{D_a,D_b\}\quad\Longrightarrow\quad
 \max(D_a,D_b)\ge 1\,634\,039\,809.
$$
The main obstruction in §§1–2 applies to whole families of line
classes. Section 3 gives a separate test for two inert primes.
Only the numerical bounds in §4 require enumeration.

## 1. An integer for each intersection

Use the [Hadamard phases](README.md#1-orientation) and the notation
of [the axial twists](axial-twist.md). In the array of squares
$e^2(1+ma+nb)$ put $c=a+b,d=a-b$. For $s=\pm1$ write $x_j^s$
for the **indexed** signed root of $1+sj$, so $x_j^+=x_j$ and
$x_j^-=y_j$, with $ex_j^s\equiv1\pmod4$. Thus
$$
 x_j^s=\Re Z_j+s\Im Z_j,\qquad |Z_j|=1,\qquad \Im Z_j^2=j .
$$
Let $G_s,H_t$ be the positive integer root gcds on the lines
$m=s,n=t$, respectively. Let $g_s,h_t$ be their positive squarefree
parts. Thus $D_b=g_+g_-$ and $D_a=h_+h_-$. Write
$m^*=(-1)^{(m-1)/2}m$ for odd positive $m$, and $\chi_p$ for the
quadratic character. By the [progression rule](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression),
the signs of $x_a^s,x_b^t$ are those of $g_s^*,h_t^*$ respectively.

We may reverse either axis or interchange them. For $\tau=\pm1$
write
$$
 z_\tau^2=Z_a Z_b^\tau,\quad z_\tau=\gamma_\tau/\bar\gamma_\tau,
 \qquad X_\tau=\mathrm N\gamma_\tau,\qquad z_+ z_-=Z_a,\quad z_+/z_-=Z_b .
$$
Indeed in Hadamard order $\gamma_+=\alpha_1\alpha_2$ and
$\gamma_-=\alpha_3\alpha_4$. In any ordering use the blocks
where the exponents in $Z_a,Z_b$ have ratio $\tau$, conjugating
as necessary to match $Z_a$. Take the real coordinates odd.
Then $X_+X_-=e$. At every $q\mid G_+G_-H_+H_-$ the
[order law](axial-twist.md#2-orders-signs-and-reciprocity)
gives $q\equiv\pm1\pmod{32}$ and $\chi_q(X_\tau)=1$, since each
$X_\tau$ contains two blocks with equal character.

For $\tau=st$ put $z_\tau=u+\mathrm i v$ and form the odd integer
$$
 F_{s,t}=X_\tau(u-sv).
$$
We claim the Jacobi law
$$
 \boxed{\displaystyle
       \left(\frac{|F_{s,t}|}{g_s h_t}\right)=1.}                 \tag{1}
$$

In fact $a-\tau b=2\Re(z_\tau^2)\Im(z_{-\tau}^2)$, so
$$
 e^2(a-\tau b)=2F_{s,t}F_{-s,-t}\Im(\gamma_{-\tau}^4).
$$
No prime $p$ of this nonzero offset divides $e$ by fullness,
or an outer gcd since there one of $a,b$ is zero and the other
is $\pm1$. At $p\mid F_{s,t}$ we have $u=sv$, $2u^2=1$ and
$Z_a Z_b^\tau=s\mathrm i$. In particular $a=\tau b$ and
$x_a^s=x_b^t$ modulo $p$.

The two intersecting progressions now have equal signed midpoints,
a shared endpoint and remaining endpoints equal up to sign. Their
gcd characters agree. Indeed for integer roots $U,V,W$ the
progression rule takes the character of any nonzero
$2V\pm(U+W)$ modulo $p$. Flipping $W$ preserves this character
when 2 is a square, by
$$
 (2V+U+W)(2V+U-W)=2(V+U)^2.
$$
If $V+U=0$, compare the two expressions with $-U$ instead.
This works since $V-U$ cannot vanish as well, and reversing
both endpoints just interchanges the choices in the rule. Thus
$\chi_p(g_s^*h_t^*)=1$. Multiplication over $|F_{s,t}|$ and
quadratic reciprocity give (1).

## 2. A split-prime obstruction

For a prime $q\equiv1\pmod{32}$ with $2^{(q-1)/4}=1\bmod q$ put
$$
 \kappa(q)=(2+R)^{(q-1)/4}\bmod q,\qquad R^2=2\bmod q .
$$
This sign is independent of the root. Both $2\pm R$ are squares
by the [sixteenth-root identity](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression)
and their product is 2.

**If every prime of $g_s h_t$ satisfies these hypotheses, then**
$$
                 \prod_{q\mid g_s h_t}\kappa(q)=1.             \tag{2}
$$
Indeed modulo any outer gcd prime the phase at one corner is a
fourth root of unity and the other is a primitive eighth root, so
$z_\tau^2$ is a primitive eighth root. In particular $2\Im z_\tau^2$
is a square root of 2. Now $(u-sv)^2=1-s\Im z_\tau^2$ and
$\chi_q(X_\tau)=1$, giving $\chi_q(F_{s,t})=\kappa(q)$.
The absolute value in (1) is immaterial at split primes.

For example, $1612^2=2\bmod6529$ and
$$
 2^{1632}=1,\qquad 1614^{1632}=-1\pmod{6529}.
$$
If one axis kernel is 6529, one of its lines has kernel 6529.
Neither line on the other axis can have kernel 1, by (2). This
already excludes **every prime value** of the other axis kernel,
including 8831.

**A restriction even when both other lines are nonsquare.**
Suppose $g_+g_-=Q$ is supported on the split primes of (2), and
$\prod_{q\mid Q}\kappa(q)=-1$. Suppose also that one of $g_+,g_-$
is 1. For each $t$, an **odd** number of primes $p\mid h_t$
satisfy
$$
       \chi_p(h_{-t}^*)=-1,\qquad \Re Z_a=0\bmod p.           \tag{3}
$$
In particular at least one such prime exists in each line. If
$p$ is inert it must also satisfy $\chi_p(Q)=-1$.

To see this, multiply (1) for the two choices of $s$ at fixed $t$.
The product of the two integers is
$$
 F_{+,t}F_{-,t}=e(\Re Z_a-t\Im Z_b).
$$
The absolute value has no effect on the combined symbol over
$h_t$. Indeed if $h_t\equiv3\bmod4$ then $x_b^t<0$.
Both $x_a^+,x_a^-$ are positive, so $\Re Z_a>1/\sqrt2$.
If $x_b^{-t}>0$ then $t\Im Z_b<0$, and otherwise
$|\Im Z_b|<1/\sqrt2$. Thus the displayed product is positive
in this case. Since $\chi_p(e)=1$ at every outer gcd prime, we get
$$
             \prod_{p\mid h_t}\chi_p(\Re Z_a-t\Im Z_b)=-1.
$$
At $p\mid h_t$ put $R=x_b^{-t}$, so $R^2=2$ and $t\Im Z_b=-R/2$.
If $\Re Z_a=0$ the character is $\chi_p(R)=\chi_p(h_{-t}^*)$
by the flat opposite line. Otherwise $Z_a=\pm1$.
For the plus sign $2+R$ is a square, and for the minus sign
$-2+R$ has character $\chi_p(-1)$. The minus sign is impossible
at an inert prime because $x_a^+=x_a^-=-1$ would contradict
the [transverse law](axial-twist.md#2-orders-signs-and-reciprocity)
on the square line. Likewise $\Re Z_a=0$ gives opposite signs on
the transverse roots, forcing $\chi_p(Q)=-1$ at inert primes.
This proves (3).

## 3. Two inert primes

Suppose $D_b=q$ and $D_a=l$ are both primes $-1\bmod32$.
For either prime $p$, let $R$ be the square root of 2 that is
itself a square, and $U$ the square root of $(2+R)/4$ that is
itself a square. Both exist by the sixteenth-root identity and
are unique since $-1$ is a nonsquare. Define
$$
 V=R/(4U),\qquad \mu(p)=\chi_p\big((1+U+V)/(1+U)\big).
$$
Then
$$
                       \boxed{\mu(q)=\mu(l).}                  \tag{4}
$$
This eliminates, for example, $\{191,462911\}$ and
$\{6719,15359\}$, which pass the kernel tests in the axial table.
It does not eliminate $\{6719,8831\}$.

Reverse axes as needed so $g_+=h_+=1$, $g_-=q$, $h_-=l$.
Write $\gamma_-=x+\mathrm i y$ and $z_-=u+\mathrm i v$.
We first show
$$
         \left(\frac{m}{ql}\right)=1
                \quad (m=x,\ x+y,\ x-y).                      \tag{5}
$$
These nonzero integers divide $e^2(a-b)$ up to powers of two,
by $a-b=2\Re(z_+^2)\Im(z_-^2)$ and
$\Im(z_-^2)=4xy(x^2-y^2)/X_-^2$. For any odd $p$ dividing
one of them, $z_-^2=Z_a/Z_b=\pm1$ modulo $p$. As in §1,
$p$ is outside the center and the outer gcds. Compare $G_s,H_s$
for $s=+,-$. Their signed midpoints agree up to the **same**
sign for both choices of $s$. They have a shared endpoint and
the remaining endpoints are $ex_d,ey_d$, equal up to a sign
independent of $s$. The midpoint sign contributes its character
to the ratio of gcd characters. Reversing just one endpoint
contributes $\chi_p(2)$ by the identity in §1, now allowing 2
to be a nonsquare. Both contributions cancel on multiplying
over $s$. Hence $\chi_p(ql)=1$. This gives (5) by reciprocity
since $ql\equiv1\bmod8$.

At $q$ we have $a=1$, $x_a^+=R$ by the opposite line, and
$x_b^+=1$, $x_b^-=\chi_q(-l)$ by transversality. At $l$ the
roles reverse. Substitution gives at both primes
$$
          (u+\mathrm i v)^2=(1+\mathrm i b_0)R/2,\qquad
          b_0=\chi_q(-l)=-\chi_l(-q),
$$
using reciprocity for the last equality. Consequently
$(u,v)=\pm(U,b_0V)$ there. Put $T=y/x=v/(1+u)$.
By (5), $\chi_q(1\pm T)=\chi_l(1\pm T)$ for both signs.
Also $\chi_p(1-T^2)=\chi_p(u)$ since
$1-T^2=uX_-/x^2$. Thus the sign in $\pm(U,b_0V)$ agrees
at the two primes. If negative, replace $(u,v)$ by $(-u,-v)$
at both primes. This changes $T$ to $-1/T$, preserving the two
character equalities. Indeed $1+u=2x^2/X_-$ is a square
at either prime, and $V$ is a square by its definition. Before
the replacement $v=-b_0V$, so $\chi_p(T)=-b_0$ at both primes.
Thus the factors from division by $T$ agree, as do the
characters of $-1$. With positive sign the two characters of
$1\pm T$ coincide since $\chi_p(U)=1$. They equal $\mu(p)$,
proving (4).

## 4. Numerical bounds

Use the [kernel tests of §4](axial-twist.md#4-a-lower-bound-when-both-twists-are-nonsquare).
Up to product $59\,335\,489$ there are just two passing pairs,
$\{6529,8831\}$ and $\{6719,8831\}$. Equation (2) excludes the
first. The second gives the stated bound. The previous maximum
bound $\max(D_a,D_b)\ge8831$ is unchanged.

For $D_b=6529$ we also use the following restrictions.

* Each $h_t^*$ has positive character at $17,97,6529$.
* At $41$ and at $113$ at most one $h_t^*$ has negative character.
* At every split prime of $h_t$, the character of 6529 is positive
  and that of $h_{-t}^*$ is $2^{(p-1)/4}\bmod p$.
* Each $h_t$ has a prime as in (3). We need only check the opposite
  character and the inert-prime condition, discarding the phase test.

The assertions at 6529 and at primes of $h_t$ follow from §2 and
[the transverse and opposite rules](axial-twist.md#2-orders-signs-and-reciprocity).
At 17 the offsets vanish by the [small-prime tests](axial-twist.md#3-small-primes),
with $\chi_{17}(e)=1$, so use the flat rule.

At $41,97,113$ outside the center and outer gcds, the possible
counts of negative characters on **all four lines** are respectively
$\{0,1\},\{0,1,4\},\{0,1\}$ by the calculation below. At 97 the
two $G$ lines already have exactly one negative since
$\chi_{97}(6529)=-1$. Of the three primes only 97 can divide an
outer gcd. It cannot divide an $H$ gcd by transversality, and if
it divides a $G$ gcd then both $H$ characters are positive.

The [fourth-power slope test](../four-prime-endpoints/quartic.md#6-several-primes-per-direction)
excludes 41 and 97 from the center. For 113 it permits only
$b/a=\pm15$ in integral offset ratios. Reverse $b$ if needed,
then divide every root by $ex_a$ modulo 113. The center vanishes,
so the squared entries in slot order are $1,15,16,-14$ and their
negatives. Use root
pairs $(1,15),(44,18),(4,60),(41,50)$. Independent root signs
do not affect the characters as $-1,2$ are squares, by §1.
The four $2V+U+W$ are $47,140,142,137$, all nonsquares.
Undoing the scaling multiplies all four characters by the same
sign. One $G$ kernel is 1, so all must be positive.

### Certificate

The Python calculation uses the standard library. In the first
loop use Hadamard order before permuting axes. As in the axial
tests, norm-one exponents have common parity determining
$\chi_p(e)$ and their sum is divisible by four. In the last loop
$a,b$ denote signed line kernels. Try the smaller absolute value
first, then use $ab\equiv1\bmod192$ to enumerate the other one.
The only factorization inputs are possible twist or line kernels.

~~~python
from itertools import product
from math import gcd, isqrt

def chi(x, p):
    return (pow(x, (p-1)//2, p) + 1) % p - 1

for p, r, s in [(41, 16, 27), (97, 77, 59), (113, 22, 46)]:
    fourth = {pow(x, 4, p) for x in range(1, p)}
    slopes = {t for t in fourth if (1+t) % p in fourth and (1-t) % p in fourth}
    assert slopes == ({15, 98} if p == 113 else set())
    roots = {}
    x, y = 1, 0
    for k in range(p-1):
        roots.setdefault(2*x*y % p, []).append((k, (x+y) % p, (x-y) % p))
        x, y = (r*x-s*y) % p, (s*x+r*y) % p
    assert (r*r+s*s) % p == 1
    assert len({z[1:] for group in roots.values() for z in group}) == p-1
    def line(u, v, w):
        return chi(2*v+u+w, p) or chi(2*v-u-w, p)
    counts = set()
    for a, b in product(roots, repeat=2):
        for row in product(*(roots.get(i, ()) for i in (a, b, (a+b)%p, (a-b)%p))):
            k, _, _ = zip(*row)
            if sum(k) % 4 or len({i % 2 for i in k}) > 1:
                continue
            (_, x, X), (_, y, Y), (_, z, Z), (_, w, W) = row
            signs = line(z,x,w), line(Z,X,W), line(z,y,W), line(Z,Y,w)
            if 0 not in signs:
                counts.add(signs.count(-(-1)**k[0]))
    assert counts == ({0, 1, 4} if p == 97 else {0, 1})

def factors(d):
    n, out = abs(d), []
    for p in range(2, isqrt(n)+1):
        if n % p == 0:
            n //= p
            if n % p == 0 or p % 32 not in (1, 31):
                return []
            out.append(p)
    if n > 1:
        if n % 32 not in (1, 31):
            return []
        out.append(n)
    return out

S = (29, 37, 41, 73, 97, 113, 233)
def pair(a, b):
    return (gcd(a, b) == 1 and chi(a*b, 11) == 1
            and not any(chi(a, p) == chi(b, p) == -1 for p in S))

B = 6719 * 8831
ds = [d for d in range(-B//191, B//191+1) if abs(d) > 1 and d % 192 == 1
      and chi(d, 5) == chi(d, 17) == 1 and factors(d)]
assert sorted((a,b) for a,b in product(ds, repeat=2)
              if abs(a) < abs(b) and abs(a*b) <= B and pair(a,b)) == [
    (-6719, -8831), (6529, -8831)]

Q = 6529
assert factors(Q) == [Q] and 1612**2 % Q == 2
assert pow(2, 1632, Q) == 1 and pow(1614, 1632, Q) == Q-1

def mu(p):
    assert factors(p) == [p] and p % 32 == 31
    R = pow(2, (p+1)//4, p)
    U = pow((2+R)*pow(4,-1,p), (p+1)//4, p)
    V = R*pow(4*U,-1,p) % p
    return chi((1+U+V)*(1+U), p)

assert [mu(p) for p in (191,462911,6719,15359,8831)] == [-1,1,-1,1,-1]
assert all(chi(x,113) == -1 for x in (47,140,142,137))

def line_factors(a):
    if any(chi(a, p) != 1 for p in (17, 97, Q)):
        return []
    P = factors(a)
    if any(p % 4 == 1 and chi(Q, p) != 1 for p in P):
        return []
    return P

def opposite(P, b):
    return (all(chi(b, p) % p == pow(2, (p-1)//4, p) for p in P if p % 4 == 1)
            and any(chi(b, p) == -1 and (p % 4 == 1 or chi(Q, p) == -1)
                    for p in P))

M = 6337 * 257857
hits = []
for i in range(31, isqrt(M)+1, 2):
    a = i if i % 4 == 1 else -i
    P = line_factors(a)
    if not P:
        continue
    n = M//i
    for b in range(-n + (n + pow(a, -1, 192)) % 192, n+1, 192):
        if abs(b) <= i or gcd(a, b) != 1 or chi(a*b, 5) != 1:
            continue
        if not pair(Q, a*b) or any(chi(a, p) == chi(b, p) == -1 for p in (41,113)):
            continue
        if opposite(P, b) and opposite(line_factors(b), a):
            hits.append((a,b))
assert hits == [(6337,257857)]
~~~

Both bounds are necessary conditions. No surviving pair is asserted
to admit a grid.
