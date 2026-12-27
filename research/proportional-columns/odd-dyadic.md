# Local lemma for the odd edge field

**Proposed lemma, 2026-12-27.** This is unrefereed AI-generated
mathematics. It supplies the dyadic facts in the
[uniform obstruction for two edges](edge-fields.md#3-odd-indices).

Let $a,b$ be coprime positive integers of opposite parity and $z$ any
root of
$$
                       (z^a-1)(z^b-1)=2 .
$$
**Lemma.** In $F=\mathbb Q_2(z)$ the element $r=2z/(1+z^2)$
has positive valuation, and both $-1$ and $u=2/(1+z^2)$ are
nonsquares.

Write $o$ for the odd exponent and $ek$ for the even one, with $k$
odd and $e\ge2$ a power of 2. Use integer valuation in $F$. The
element $z$ is a unit. Its residue is a root of $Z^o-1$ or $Z^k-1$.
Let $\omega$ be the odd-order root of unity lifting this residue
and let $F_0=\mathbb Q_2(\omega)$ be the corresponding unramified
extension, contained in $F$ by Hensel's lemma.

## 1. Ramification

At $\omega=1$ the multiplicity modulo 2 is $e+1$. The monic local
factor at this residue is Eisenstein after translation by 1. Indeed
its constant term after translation has valuation 1 over $F_0$ by
the original equation evaluated at 1, all other factors being units.
Thus $F$ has odd degree $e+1$ and $z-1$ is a uniformizer. We get
$v(1+z^2)=2$, so $v(u)=v(r)=e-1$ is positive and odd.
Also $i\notin F$ by odd degree.

At a nontrivial residue with $\omega^o=1$ the root is simple.
Thus $F=F_0$, $v(u)=v(r)=1$ and $i\notin F$.

It remains to consider $\omega\ne1$, $\omega^k=1$.
The residue has multiplicity $e$. Again the local factor after
translation by $\omega$ is Eisenstein, since the original polynomial
evaluates to $-2$ there. Thus $v(2)=e$, $F/F_0$ is totally ramified
and
$$
                 \pi=z^k-1
$$
is a uniformizer, since $k$ is odd. Also $v(u)=v(r)=e$.

Put $L=\omega^o$, $B=L-1$, and denote their residues by $l,b_0$.
Here $l\ne0,1$ and $b_0=l+1\ne0,1$. We use
$$
           \mu=z^o-1=L(1+\pi)^{o/k}-1.
$$
This binomial series has 2-adically integral coefficients and
converges. Equivalently, take the unique $k$-th root of $1+\pi$
congruent to 1 in the residue field, namely $z/\omega$.

## 2. The first coefficient

Put $V=2/\pi^e$. The defining equation gives
$$
 V=\frac{\mu}{1-\mu H},\qquad
 H=\sum_{j=1}^{e-1}\frac12\binom ej\pi^j .
$$
Writing $V\equiv B+c\pi\bmod\pi^2$ with $c$ read in the residue
field, we obtain
$$
              c=\begin{cases}
                    l & e\ge4,\\
                    l+b_0^2 & e=2 .
                 \end{cases}                                 \tag{1}
$$
In this notation a residue coefficient may always be lifted to
$\mathcal O_{F_0}$. Squares of units have zero coefficient at
$\pi$ because $e\ge2$. If $u$ were a square, then
$V/(1+z^2)$ would be a square, forcing $c=0$ since $1+z^2$ has
zero linear coefficient. For $e=2$ this requires $b_0^2+b_0+1=0$.

If $i\in F$, then $v(i-1)=e/2$ and
$$
                  V=-\frac{((i-1)/\pi^{e/2})^2}{i}.
$$
For $e\ge4$ this again requires $c=0$, impossible. When $e=2$
the residue of $(i-1)/\pi$ squares to $b_0$. Thus $c^2=b_0^3$,
or
$$
      0=b_0^4+b_0^3+b_0^2+1=(b_0+1)(b_0^3+b_0+1).
$$
Only the cubic factor is possible. We treat the two exceptional
cases separately.

## 3. Excluding a square $u$ when $e=2$ and $b_0^2+b_0+1=0$

Now $l=b_0^2$ and $\omega$ has order 3 by coprimality. For a residue
$x$ write $[x]$ for its Teichmüller lift. We will use
$$
                  B\equiv[b_0]+2[\sqrt{b_0}]\pmod4 .         \tag{2}
$$
Indeed $(\sqrt L-1)^2\equiv[b_0]\bmod4$ by reduction of the root
modulo 2, taking $\sqrt L$ of odd order. Expanding proves (2).

Let $a_0\in\{0,1\}$ be the parity of $\binom{o/k}{2}$, which
is also that of $\binom{o/k}{3}$ since $o/k$ is odd. From
$V=\mu/(1-\pi\mu)$ we obtain
$$
 V\equiv B+(a_0 l+1)\pi^2+((1+a_0)l+a_0)\pi^3\pmod{\pi^4}.   \tag{3}
$$
For detail, the coefficient of $\pi$ before reducing is
$L(o/k)+B^2=(o/k-3)L$, contributing $(a_0+1)\pi^3$ since
$2=V\pi^2$, $b_0l=1$ and $(o/k-1)/2\equiv a_0\bmod2$.
The coefficients at degrees 2 and 3 before this
contribution reduce respectively to $a_0 l+b_0^3$ and
$a_0 l+l^2+b_0^2l+b_0^4$, by expanding
$\mu+\pi\mu^2+\pi^2\mu^3+\pi^3\mu^4$. This gives (3).

If $u$ were a square, so would be
$$
          D=V\frac{1+z^2}{(1+z)^2}
            = V-\pi^2 V^2\frac{z}{(1+z)^2}.
$$
Here $z/(1+z)^2\equiv1+\pi\bmod\pi^2$, since $z\equiv
\omega(1+\pi)\bmod\pi^2$ and the residue of $\omega$ has order 3.
By (2) we have $B\equiv[b_0]+\pi^2\bmod\pi^4$, since
$V\equiv B\bmod\pi^2$ and $b_0\sqrt{b_0}=1$. Thus
$$
             D\equiv[b_0]+(1+a_0)l\pi^2+a_0 b_0\pi^3
                                           \pmod{\pi^4}.
$$
But a square with residue $b_0$ must have, modulo $\pi^4$, the form
$$
  ([\sqrt{b_0}]+d\pi)^2
     \equiv[b_0]+d^2\pi^2+d\pi^3 ,
$$
since $b_0\sqrt{b_0}=1$. Terms of order at least 2 in the square
root have no effect. This would require $d^2=(1+a_0)l$ and
$d=a_0 b_0$ in the residue field, impossible for either parity.

## 4. Excluding $i$ when $e=2$ and $b_0^3+b_0+1=0$

Here the residue field is $\mathbb F_8$. Indeed $b_0$ generates
$\mathbb F_8$, $l=b_0+1$ has order 7 and $\omega$ has this same order
by coprimality. Suppose $i\in F$, so that $F=F_0(i)$ and $t=i-1$
is a uniformizer. Write
$$
       \pi\equiv C t+d t^2\pmod{t^3},\qquad
       C=[c_0],\qquad c_0^2=1/b_0 .
$$
The value of $c_0$ follows from $2=-t^2/(1+t)$ and $V\equiv b_0$
in the residue field. In fact $c_0=b_0^3=b_0+1=l$.

Using $\mu(\pi^2+2\pi)=2$, we have
$$
                \big((1+t)(\pi/t)^2-\pi\big)\mu+1=0 .
$$
Expand modulo $t^3$, with $a_0$ the parity used in §3. The constant
term $BC^2+1$ contributes $1+c_0$ to the coefficient of $t^2$ by
(2) and $2/t^2\equiv1\bmod t$. The linear term has coefficient
in $2\mathcal O_{F_0}$ since it vanishes in the residue field.
Using $\mu\equiv B+L\pi+a_0 L\pi^2\bmod t^3$, the coefficient
at $t^2$ must therefore satisfy
$$
  b_0d^2+(b_0+l c_0^2)d+
       1+c_0+l(c_0^3+c_0^2+a_0 c_0^4)=0
                   \quad\text{in }\mathbb F_8 .
$$
Substitution of $c_0=b_0^3$ gives
$$
              b_0d^2+(b_0^2+b_0)d+1+a_0 b_0=0 .
$$
Since $(b_0^2+b_0)^2=b_0$, setting $x=(b_0^2+b_0)d$ gives
$x^2+x=1+a_0b_0$. The right side has trace 1 because $b_0$ has
trace 0. This is impossible and completes the proof.
