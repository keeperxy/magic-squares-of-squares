# An obstruction from the midpoint on the matching pair

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [left-hand table of sign rows](README.md#1-the-three-orientations).
Equivalently, the two lines $b,i$ agree at both unshared primes,
whereas $j$ agrees with them at one prime and disagrees at the
other. Let
$$
                  t=w_i/w_b=(u+v\sqrt2)/p .
$$
Then **$u$ is not a square.** This argument also works with
arbitrary positive exponents on the two unshared primes.
It uses the midpoint of $z_i,z_b$ and needs no grid search
or lower bound on the height.

## 1. A second element of prescribed norm

Invert the three lines simultaneously if necessary so $t>1$.
As in [the half-trace calculation](../single-side/square-trace.md),
$u<4p$ and $u+v\sqrt2=(a+b'\sqrt2)^2$ for coprime positive
integers $a,b'$. If $u=d_0^2$ then
$$
           p=|d_0-2b'|(d_0+2b'),\qquad d_0^2<4p .
$$
Thus $d_0+2b'=p$, $|d_0-2b'|=1$ and $(p-1)^2<16p$.
Among split primes at least seven this leaves 7 and 17.
For 17 the odd choice $d_0=9$ is too large. For 7 we get
$d_0=3$, whence
$$
                  p=7,\qquad t=(9+4\sqrt2)/7.
$$
In particular $b$ is a side since a shared diagonal requires
$p\equiv1\bmod8$. Both unshared primes exceed seven.

Put
$$
 c=(12-3\sqrt2)/7,\qquad c^2=1+t^{-2},\qquad c\bar c=18/7 .
$$
Write $m$ for the midpoint root between $z_b,z_i$ and set
$$
      R=c w_i-\bar c/w_i\in\mathbf Q,\qquad E=2\sqrt2\,m/x.
$$
As $w_b=w_i/t$ we have
$$
       E^2=c^2 w_i^2+\bar c^2 w_i^{-2}-4,\qquad
                  N(R\pm E)=R^2-E^2=-8/7 .
$$
Here $N$ and the bar refer to $\mathbf Q(\sqrt2)/\mathbf Q$.
At the place over 7 where $t$ has a pole, $w_i$ has a pole
of order one, $c$ has order zero and $\bar c$ has order $-1$.
Thus $R$ has order $-1$. Take $F=R\pm E$ with order $-1$
there, so $\bar F$ has order zero. This is possible by the
norm and $F+\bar F=2R$.

At either unshared prime $\ell$, $c,\bar c$ are units and
$R$ has a pole of order $v_\ell(x)$ because exactly one of
$w_i,w_i^{-1}$ does. The two orders of $F$ are therefore
$v_\ell(x),-v_\ell(x)$ in some order. The four elements
$$
                           w_i,\ w_i^{-1},\ w_j,\ w_j^{-1}
$$
realize all four choices of one sign over each unshared prime.
This use of two primes allows the matching element to change
from the $i$-line to the $j$-line. Take the one $W$ matching
$F$ and put $d=F/W$. Then
$$
 N(d)=8/7,\qquad |d|,|\bar d|<50,\qquad
              2R=d W-\bar d/W.                                 \tag{1}
$$
Indeed $|E|<4$ and all $w_h^{\pm1}$ are below $13/4$, so
both absolute values are below
$(13/4)(4+(13/4)(24/7))<50$. At the two places over 7, in
the order just used, the order pair of $d$ is either
$(0,-1)$ or $(-2,1)$. It is integral away from 7 and a unit
away from 2 and 7. These assertions follow from the orders
just established and the norm in (1).

## 2. Two direct contradictions

If $W=w_i^{\pm1}$, write $2R=d' w_i-\bar d'/w_i$, with
$d'=d$ or $-\bar d$, respectively. Thus
$$
      \Gamma w_i^2=\bar\Gamma,\qquad \Gamma=d'-2c\ne0 .
$$
Nonvanishing follows from $N(d')\ne4N(c)$. At each unshared
prime $\ell$ the place where $w_i$ has a pole gives
$\operatorname{ord}_\ell\Gamma\ge2v_\ell(x)$ since $\bar\Gamma$
is integral there. Also the order pair of $d'$ at 7 is
$(0,-1)$ or $(1,-2)$, so $49N(\Gamma)$ is an integer.
But (1) gives
$$
            (17\cdot23)^2\le(qr)^2\le49|N(\Gamma)|
         <49\big(8/7+4\cdot18/7+100\cdot24/7\big),
$$
an impossibility.

Now let $W=w_j^{\pm1}$ and suppose $i$ is the other side.
Then $j$ is the diagonal, $m=y_j$ and $E=W+W^{-1}$.
The identity $F-\bar F=\pm2E$ gives
$$
      \Gamma W^2=-\bar\Gamma,\qquad \Gamma=d\mp2\ne0 .
$$
Again $49N(\Gamma)$ is integral by the two possible order pairs.
This time $(qr)^2\le49|N(\Gamma)|<49(8/7+4+200)$,
also impossible.

## 3. When the matching line is the diagonal

It remains that $W=w_j^{\pm1}$ and $i$ is the diagonal.
The corner relation $z_j^2=x^2+z_i^2-z_b^2$ gives
$$
  W^2+W^{-2}=(1-t^{-2})w_i^2+(1-t^2)w_i^{-2}+6 .              \tag{2}
$$
At exactly one of the unshared primes, say $\ell$, the
orders of $W$ and $w_i$ agree. Choose the place where both
have poles. Square the last identity of (1) and eliminate
$W^2$ by (2). The coefficient of $w_i^2$ is
$4c^2-d^2(1-t^{-2})$, and every other term is integral at
this place. As $N(1-t^{-2})=-128/49$ we get
$$
       d^2\equiv\frac{4c^2}{1-t^{-2}}=\frac{9\sqrt2}{2}
                                                   \pmod{\ell^2}.
$$
Thus $\ell^2$ divides the reduced numerator of
$N(d^2-9\sqrt2/2)$.

There are only eight $d$ to check up to sign. Put
$\eta=3+2\sqrt2$ and $d_1=(16+10\sqrt2)/7$.
The norm and the two order pairs in §1 give
$$
               d=\pm d_1 t^{2e}\eta^h,\qquad e=0,1,\quad h\in\mathbf Z .
$$
Indeed $d_1$ has norm $8/7$ and pair $(0,-1)$, while $t^2$
adds $(-2,2)$. The single prime above 2 has its order fixed
by the norm. Thus after the indicated division the quotient
is a norm-one unit. The bounds $8/(7\cdot50)<|d|<50$ now
give $-2\le h\le1$ for $e=0$ and $-3\le h\le0$ for $e=1$.

The table gives the absolute numerator in lowest terms, with
composites factored. For $d=a_0+b_0\sqrt2$ the rational
number to reduce is
$(a_0^2+2b_0^2)^2-2(2a_0b_0-9/2)^2$.

| $e$ | $h$ | Absolute numerator |
|---:|---:|---:|
| 0 | $-2$ | $31\cdot1759$ |
| 0 | $-1$ | $4993$ |
| 0 | $0$ | $1097$ |
| 0 | $1$ | $388991$ |
| 1 | $-3$ | $4578481$ |
| 1 | $-2$ | $308017$ |
| 1 | $-1$ | $128591$ |
| 1 | $0$ | $487\cdot21977$ |

The displayed factors are prime by trial division through
their square roots, at most 2140. All eight numerators are
squarefree, contradicting the required divisibility.

Finally, if $p=7$ then $7<u<28$ and $u^2-2v^2=49$
with $7\nmid uv$. Testing the odd integers in the indicated
interval gives only $(u,|v|)=(9,4),(11,6)$.
This leaves the latter pair.
