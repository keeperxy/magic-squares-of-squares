# The two smaller corners cannot both match the large pair

**2026-12-29. Proposed AI-generated proof, unrefereed.**
Use the [edge terminology](common-edge.md). This argument is
elementary and independent of the unit sieves.

**Theorem.** Label the two smaller coefficient corner roots $x,a$
and the larger ones $b,c$, with $x,c$ and $a,b$ opposite.
The edges to $b,c$ cannot match at both $x$ and $a$.

The proof needs only the four distinct positive rational corners,
the center $e$, and the midpoint roots $r,s,y$ of the pairs
$(x,b),(a,c),(x,a)$ respectively. In particular it uses
$$
     x^2+c^2=a^2+b^2=2e^2,\qquad x^2+a^2=2y^2.
$$
After clearing denominators and removing the common gcd, all
these roots are odd and prime to 3. Indeed the midpoint equations
give common parity, and the two opposite pairs force all four
corners to vanish modulo 3 if $3\mid e$, and none otherwise.

## 1. Three squares from two matches

Use $\lambda=1+\sqrt2$, $q=\lambda^2$,
$\lambda^i=A_i+B_i\sqrt2$ and $q^i=U_i+V_i\sqrt2$.
Since both large roots lie between $e$ and $\sqrt2 e$, the
ratio of $b+\sqrt2 r$ and $c+\sqrt2 e$ in either order is
below $\sqrt2$. Indeed these numbers have the form
$z+\sqrt{z^2+x^2}$. The same applies at $a$.
As the smallest norm-one unit above one is $q$, both matches
must be product relations, so
$$
 b+\sqrt2 r=q^m(-c+\sqrt2 e),\qquad
 c+\sqrt2 s=q^n(-b+\sqrt2 e)
$$
for positive integers $m,n$. Equality $m=n$ forces $b=c$.
Solving for $b,c$ gives, with $D=U_m U_n-1$,
$$
        Db=2e(U_m V_n-V_m),\qquad Dc=2e(U_n V_m-V_n).
$$
Thus the following are integer squares, as they are rational
squares and integers:
$$
 \begin{aligned}
 F_x&=(Dx/(2e))^2=-D+2U_n V_m V_n,\\
 F_a&=(Da/(2e))^2=-D+2U_m V_m V_n,\\
 H&=(Dy/(2e))^2=-D+(U_m+U_n)V_m V_n .
 \end{aligned}                                                \tag{1}
$$
Opposite parities are impossible since then $F_x\equiv6\bmod8$,
using $U_{2i}\equiv1$, $U_{2i+1}\equiv3\bmod8$ and $2\mid V_i$.

## 2. Odd indices and a Jacobi symbol

For odd $j>0$ the elementary Pell identities give
$$
    B_j\equiv1\pmod4,\qquad
    B_j\equiv\begin{cases}1&j\equiv\pm1\bmod8,\\
                           5&j\equiv\pm3\bmod8\end{cases}
                      \pmod8 .
$$
These follow by multiplying by $\lambda^2$ and using
$\lambda^8\equiv1\bmod8$. For $h\ge1$ we claim
$$
               \left(\frac{B_j}{U_{2^h}}\right)
                           =\left(\frac2j\right).             \tag{2}
$$
All symbols here are Jacobi symbols.

First $(B_i/B_j)=1$ for coprime odd positive $i,j$.
By quadratic reciprocity we may exchange indices.
Modulo $B_j$ we have $\lambda^{2j}\equiv-1$, so reducing $i$
modulo $2j$ and taking the absolute value of a least absolute
residue preserves the symbol, since $B_{-i}=B_i$ for odd $i$
and $(-1/B_j)=1$. This gives the Euclidean descent to index one.

For $i$ a positive power of two greater than one,
$B_i\equiv A_j B_{i-j}\bmod B_j$. The odd index $i-j$ is
coprime to $j$, hence
$$
          (B_i/B_j)=(A_j/B_j)=(2/B_j).
$$
The last equality holds prime by prime because
$A_j^2\equiv-1\bmod B_j$, and at every odd prime $p$ with
a square root of $-1$ its symbol is $(-1)^{(p-1)/4}=(2/p)$.
Apply this at $i$ and $2i$ and use $B_{2i}=2A_i B_i$.
It follows that $(A_i/B_j)=(2/B_j)$, proving (2) by
reciprocity, $A_{2^{h+1}}=U_{2^h}$ and the residues of $B_j$.

For odd $m,n$, choose the nonzero sum or difference $m\pm n$
divisible by four and put $k=v_2(m\pm n)\ge2$,
$L=U_{2^{k-1}}$. Then $q^{2^k}\equiv-1\bmod L$, whence
$U_m\equiv-U_n\bmod L$. By (1),
$$
       H\equiv 1+U_m^2=2B_{2m-1}B_{2m+1}\pmod L.
$$
The equality follows by multiplying the explicit powers.
Since $L\equiv1\bmod8$, (2) gives
$$
          (H/L)=(2/(2m-1))(2/(2m+1))=-1
$$
for odd $m$, contradicting the square condition.

## 3. Even indices and the valuations at 2 and 3

For even $i>0$ we have
$$
         v_2(V_i)=1+v_2(i),\qquad v_2(U_i-1)=2+2v_2(i)
$$
by $V_{2j}=2U_jV_j$, $V_j\equiv2\bmod4$ for odd $j$,
and $(U_i-1)(U_i+1)=2V_i^2$.
Write $k=\min(v_2(m),v_2(n))\ge1$.
If these two valuations differ then $v_2(D)=2+2k$ and
$v_2(2U_m V_m V_n)>2+2k$. This makes $v_2(F_a)=v_2(D)$,
contrary to $v_2(F_a)=2v_2(D)-2$ by (1).

Thus both valuations equal $k$. Now $v_2(D)=3+2k$, since
$D=U_{m-n}-1+2V_m V_n$ and $2^{k+1}\mid m-n$.
By (1),
$$
             F_a=2V_m V_n(U_m-1)-(U_{m-n}-1).                 \tag{3}
$$
The first term has valuation $5+4k$, and $F_a$ has valuation
$4+4k$. Consequently
$$
                         v_2(m-n)=1+2k.                      \tag{4}
$$
Put $d=\gcd(m,n)$, $M=m/d$, $N=n/d$. Both $M,N$ are odd.

If $k\ge2$ then $3\mid M-N$. Indeed for $4\mid i$,
$$
  U_i\equiv1\bmod3,\quad v_3(V_i)=1+v_3(i),\quad
  v_3(U_i-1)=2v_3(V_i).
$$
Here $q^4=577+408\sqrt2$ and cubing increases the valuation
of $V_i$ by one since $V_{3i}=V_i(3+8V_i^2)$. Raising $q^4$
to a power prime to three preserves the initial valuation by
the binomial expansion. Write $j=1+v_3(d)$.
Then $v_3(D)\ge2j$, so $v_3(F_a)\ge4j$ by (1).
The first term of (3) is divisible by $3^{4j}$, forcing
$1+v_3(m-n)\ge2j$ and hence $3\mid M-N$.

## 4. Primes of prescribed order

We use two elementary consequences of the odd-index Pell formulas.

* For any prime $\ell\equiv3\bmod4$ and $t\ge1$ there is
  a prime $p\equiv7\bmod8$ at which $q$ has order $\ell^t$.
  Indeed for $i=\ell^t$ the ratio $A_i/A_{i/\ell}$ is an odd
  integer congruent to 3 modulo four, by $A_j\equiv j\bmod4$
  for odd $j$. Every prime of $A_i$ sees 2 as a square by
  $A_i^2-2B_i^2=-1$, so some prime of the ratio is $7\bmod8$.
  It cannot divide $A_{i/\ell}$ as well. If it did, expanding
  $(A_{i/\ell}+\sqrt2 B_{i/\ell})^\ell$ and dividing its real
  part by $A_{i/\ell}$ would force $p=\ell$. Yet $A_i\equiv1$
  modulo $\ell$ by the Frobenius power. Thus $q^i=1$ modulo
  $p$, and $q^{i/\ell}\ne1$ since $U_j=1+2A_j^2$ for odd $j$.
* For every $t\ge1$ there is a prime $p\equiv5\bmod8$ at
  which $q$ has order $2\cdot3^t$. For $i=3^t$ the ratio
  $B_i/B_{i/3}$ is an odd integer congruent to 5 modulo eight.
  Every prime of $B_i$ sees $-1$ as a square. Thus some prime
  $p\equiv5\bmod8$ occurs in the ratio and cannot divide
  $B_{i/3}$ by the same expansion of the second coefficient
  (it would give $p=3$). Now $q^i=-1$ modulo $p$ but
  $q^{i/3}\ne-1$ since $U_j=4B_j^2-1$ for odd $j$.

Orders here are in the units of
$(\mathbb Z/p\mathbb Z)[\sqrt2]$. In either case
$V_j=0\bmod p$ is equivalent to $q^{2j}=1\bmod p$,
by subtraction of the inverse.

**Case $k\ge2$.** Take the second prime with $t=1+v_3(d)$.
Since $3\mid M-N$ and $M,N$ are coprime odd integers,
neither is divisible by three. Thus $v_3(m)=v_3(n)=t-1$
and $2\cdot3^t\mid m-n$. The order of $q$ gives $q^m=q^n$
modulo $p$ and $V_m,V_n\ne0$ there. Thus
$$
 F_a\equiv 2V_m^2(U_m-1)=8 V_m^2 V_{m/2}^2\pmod p ,
$$
a nonzero nonsquare since $(2/p)=-1$.

**Case $k=1$.** No prime $\ell\equiv3\bmod4$ can divide
$M$, $N$ or $(M+N)/2$. Indeed take the first prime above
with $t=1+v_\ell(d)$. If $\ell\mid M$ then $q^m=1\bmod p$
and $V_n\ne0\bmod p$, giving
$$
                F_a\equiv 1-U_n=-4 V_{n/2}^2\pmod p .
$$
This is a nonzero nonsquare, and the same applies to $N$ by
symmetry. If $\ell\mid(M+N)/2$ then $q^m=q^{-n}\bmod p$
and $V_m\ne0\bmod p$. Thus
$$
      F_a\equiv-2V_m^2(1+U_m)=-4V_m^2 U_{m/2}^2\pmod p ,
$$
again a nonzero nonsquare. By (4), $v_2(M-N)=2$. Hence
$M,N$ and $(M+N)/2$ are all odd and must all equal one
modulo four. But $M-N\equiv4\bmod8$ implies
$(M+N)/2\equiv M+2\bmod4$, a contradiction.
