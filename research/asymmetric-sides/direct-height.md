# A height bound using one finite place

**Proposed proof, AI-generated and unrefereed.**

Under the hypotheses of [the seven-root bound](seven-bound.md),
$$
                          \boxed{x<10^{10^{33}}}.
$$
Here $x$ is the corner root. Each other root is less than $2x$
by the midpoint and corner identities. The proof uses a linear
form in three logarithms in the fixed
quadratic field. It needs no extension of that field and no
additional midpoint condition. The bound does not establish
nonexistence. A [weighted refinement](weighted-height.md) improves the
bound to $x<10^{10^{29}}$.

## 1. Sizes of the two prime powers

Use $A\ge B$ and the notation of [the seven-root bound](seven-bound.md).
All logarithms are natural except $a=\log_2 A$, $b=\log_2 B$.
Put $T=\log x=k\log p+\ell\log q$.
In both sign patterns
$$
             2T\le3(\rho+1)\log A+2\log B+18 .                 \tag{1}
$$
In fact
$$
       (1+X^2)u^2-1=v(6Xu-(1+X^2-X^2u^2)v)
$$
has orders $0,-2(\rho+1)g$ above $p$ and
$(1+\sigma)h,-2h$ above $q$. It is integral elsewhere
and its two real absolute values are below $e^9$. Take
the norm. When $\rho<10^6$, (1) and $a<32768$ from the
seven-root bound give $T<\exp(25)$.

Suppose now $\rho\ge10^6$. We refine the estimates in
[the numerical Padé argument](numerical.md).
For one change the discriminant estimate with
$d=\lfloor\rho/3\rfloor$ and $C_1=2^{14}$ gives
$(\rho/3-6)a\le14(\rho/3+1)$, hence $a<15$.
Also (1) gives $T<2(2k\log p)$.

For two changes we claim
$$
          a<98,\qquad b<42,\qquad T<1.01(2\ell\log q).        \tag{2}
$$
Take $m=800$ in (5) of the seven-root bound, in both
directions. Since $a\ge\log_2 7>2.8$, $a\ge b$, this gives
$\sigma b>0.995\rho a$, proving the last inequality in (2).
For the first two we can assume $a\ge42$, when the same
estimate gives
$$
                       0.997\rho a<\sigma b<1.003\rho a.
$$
The discriminant estimate for two changes gives
$$
 (\rho/3-5)a\le(2\rho/3+3)b+14(\rho/3+1),\qquad
                   b>0.499a-7.001 .
$$
Choose $n\equiv2\pmod4$ with $|n-\rho/2|\le2$.
Then $1.993a<\sigma b/n<2.007a$ and the function in the
[four-row argument](boundary.md) satisfies
$$
     f_n(\rho)>0.499n,\qquad
     f_n(\sigma)b/n>\min(0.485b,4.499b-2.007a).
$$
Indeed $2\sigma b/n-3.501b>3.986a-3.501b\ge0.485b$.
Using $f_n(\rho)a+f_n(\sigma)b<40n$ from §3 of the numerical
Padé argument gives either $0.499a+0.485b<40$ or
$4.499b<40+1.508a$. In the first case use $a\ge b$.
In the second case the lower bound on $b$ gives
$(4.499\cdot0.499-1.508)a<40+4.499\cdot7.001$,
so $a<98$, whence $b<42$. This proves (2).

## 2. A product at the opposite prime

Let $H$ denote absolute logarithmic height. In each case
we exhibit
$$
            \Lambda=\gamma y^2-1
$$
at a split place $\mathfrak l$ above a rational prime $l$,
where $y$ has finite support only above the other prime $r$.
We record bounds on $H(\gamma)$ and the order of $\Lambda$.

* For two changes take $l=q$, $r=p$, $y=u$ and
  $\gamma=1+X^2$. The order of $\Lambda$ at the chosen
  place is exactly $2\ell$ by §1. By (2),
  $\log r<68$, $l<2^{42}$, and
  $H(\gamma)\le2H(X)+\log 2\le\log(AB)+\log6+\log2<101$.
* For one change take $l=p$, $r=q$, $y=v$ and
  $\gamma=(1-u^2)^{-1}$. The surface equation gives
  $$
     v^2-(1-u^2)=6Xuv-X^2(u^2+v^2-u^2v^2).
  $$
  At the chosen place the orders of $X,u,v$ are
  $\rho g,g,0$. Since $p\nmid6$, the first term has
  strictly smaller order and $1-u^2$ is a unit.
  Thus $\Lambda$ has order exactly $2k$ there.
  We have $r\le B\le A<2^{15}$, $l<2^{15}$ and
  $H(\gamma)\le2H(u)+\log2\le\log A+\log8+\log2<14$.

In particular $\Lambda\ne0$ in both cases. Write
$\eta=(1+\sqrt2)^2$. Choose the positive norm-one element
$\pi$ with orders $1,-1$ above $r$, oriented like $y$, and
$1<\pi<\eta$. Indeed $\mathbf Z[\sqrt2]$ is norm Euclidean
by rounding both rational coordinates. Use the quotient of
a generator of the chosen split prime and its conjugate,
adjusting sign and multiplying by a power of $\eta$.
The positive norm-one units are precisely the powers of
$\eta$, by the elementary Pell equation. Thus
$$
        y=\pi^j\eta^t,\qquad
        0<j\le2T/\log7,\qquad |t|<j+2
$$
for integers $j,t$. The last bound follows from
$1/8<y<8$ and $1<\pi<\eta$.
In particular $\mathcal B=\max(3,2j,2|t|)<4T$.
Also
$$
        H(\pi)=(\log r+\log\pi)/2<35,\qquad
        H(\eta)=\log(1+\sqrt2)<0.89.
$$

## 3. The logarithm estimate

Use the finite-place estimate of Yu in the
[proof of Proposition 3.10 of Bérczes, Evertse and Győry, page 12](https://arxiv.org/pdf/1301.7168#page=12).
For clarity we use the sharper inequality for the order given
in that proof, before weakening its constant to (3.10).
Here $n=3$, $d=2$, the ramification index is one and
the residue norm is $l$. The factors are $\gamma,\pi,\eta$
with integer exponents $1,2j,2t$.
The minimum height parameter $m(2)=1/(\log6)^3$ is below
each upper bound in §2. Thus
$$
    \operatorname{ord}_{\mathfrak l}(\Lambda)\log l
      \le C\frac{l}{\log l}\,101\cdot35\cdot0.89\log(4T),
    \qquad C=(32e)^8 3^{3/2}(\log12)(\log4)<6\cdot10^{16}.
$$
For two changes multiply this by $1.01$ using (2). For
one change multiply by 2 using (1). In both cases the
resulting factor including $l/\log l$ is bounded by
$1.01\cdot2^{42}/\log(2^{42})<1.01\cdot4.4\cdot10^{12}/29$
since $y/\log y$ increases for $y\ge7$.
This yields
$$
                    T<2.9\cdot10^{31}\log(4T).
$$
But $T/\log(4T)$ is increasing for $T\ge2$, and at
$T_0=10^{33}\log10$ we have $\log(4T_0)<79$ and
$T_0>2.9\cdot10^{31}\cdot79$. Hence $T<T_0$, as claimed.

## 4. Checking the constants

After running [the rank verifier](seven_bound.gp), run
[the numerical check](direct_height.gp) with PARI/GP from this
directory.

~~~sh
gp -fq -s256M seven_bound.gp
gp -fq direct_height.gp
~~~

The second script checks the two polynomial identities and
the numerical margins in the proof. Rational comparisons are
exact. The logarithm and exponential comparisons use 60 decimal
digits and serve as reproducibility checks. The success line is
`direct height identities and bounds verified`.
