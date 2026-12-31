# A rank criterion for a prescribed pole

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

**Application.** In the [single partial side problem](README.md),
$$
                              G=p^g\ge71 .
$$
The [case $G=7$](seven.md) uses two variable Jacobi symbols
and an elliptic projection. Here the projection alone, combined
with fixed local conditions, excludes all $7<G\le49$. The
criterion in §1 applies independently of these bounds. In
particular, when the basis points have sufficiently deep poles,
classes modulo $p$ suffice for arbitrary $g$.

## 1. The criterion

Fix a prime $p\ge5$. Let $E/\mathbb Q$ be given by an integral
Weierstrass equation
minimal at $p$. For $h\ge1$ write $E_h$ for the subgroup of
$E(\mathbb Q_p)$ consisting of $O$ and the points with
$v_p(x)\le-2h$. The parameter $-x/y$ then lies in $p^h\mathbb Z_p$.
The [formal group law](https://websites.umich.edu/asnowden/teaching/2013/679/L08.html)
has linear term given by addition. Thus $pE_h\subseteq E_{h+1}$
and multiplication by an integer prime to $p$ preserves exact depth.

Fix $1\le e\le g$, $M=p^e$, $d=g+1-e$, and a positive integer
$s$ prime to $p$. Let $D_*$ be a rational comparison point with
$[s]D_*\in E_d\setminus E_{g+1}$. Suppose that

1. $E(\mathbb Q)$ has rank at most $r$ and no $p$-torsion.
2. There are $r$ rational points $P_i$ with $[s]P_i\in E_d$.
3. At each of a list of good primes $\rho\ne p$ use the map
   $\pi_\rho$ given by reduction followed by multiplication by
   $\#E(\mathbb F_\rho)/M$, an integer. The images of the $P_i$
   and $D_*$ have coordinates in a common cyclic group of order
   $M$ at each prime. Form the matrix $L$ of the $P_i$ coordinates,
   with one row per prime. Require an invertible $r$-row minor
   modulo $p$.
4. Let $b$ be the column for $D_*$. The solutions $w$ to
   $Lw=b$ with independent signs allowed on the entries of $b$
   give at most one pair $\pm w_*$ modulo $M$.

**Conclusion.** No rational point $D$ with $[s]D\in E_{g+1}$
can reduce to $\pm D_*$ at each listed prime, even with the
signs chosen independently.

**Proof.** The maps kill $ME(\mathbb Q)$. Any relation on
the $P_i$ modulo $pE(\mathbb Q)$, after multiplication by $M/p$,
therefore gives the same relation on the columns of $L$ modulo
$p$. The minor forces independence. By [Mordell–Weil](https://websites.umich.edu/asnowden/teaching/2013/679/L04.html)
and hypotheses 1 and 3, the $P_i$ give a basis modulo $M$.
Thus the signed condition implies $D\equiv\pm D_*\bmod ME(\mathbb Q)$.

Set $H=[s]E(\mathbb Q)$ and $J=H\cap E_d$. Hypothesis 2 and
generation modulo $p$ give $H=J+pH$. The finitely generated
group $H/J$ is therefore finite of order prime to $p$. Consequently
$$
       [s](D\mp D_*)\in J\cap MH=MJ\subseteq E_{d+e}=E_{g+1},
$$
contrary to the upper bound on the depth of $[s]D_*$. This proof needs no
condition on the order of the component group at $p$.

## 2. A uniform projection for each sign

Use $t=(u+v\sqrt2)/G$, $T=\tau^2$, $\epsilon$ and $U$ from the
[trace-zero calculation](README.md#1-a-trace-zero-square-root-supported-at-one-prime).
Write
$$
 T^2/t=R+S\sqrt2,\qquad A=GU/(2\sqrt2),\qquad X=2A^2.
$$
The following table gives an elliptic curve and a rational
point $D=(X,Y)$ on it for each sign.

$$
 E:\quad Y^2=X((X-c)^2-\Delta).
$$

| $\epsilon$ | $c$ | $\Delta$ | $X-c$ | $Y$ |
| ---: | --- | --- | --- | --- |
| $1$ | $2G^2-u^2$ | $G^2u^2$ | $GuR$ | $2GuAS$ |
| $-1$ | $G^2+u^2$ | $-2G^2v^2$ | $2GvS$ | $2GvAR$ |

Indeed the two conjugate terms in $U^2$ give $4uR/G$ or $8vS/G$,
respectively, as in the [height argument](height.md). The curve
equation then follows from $R^2-2S^2=1$. Here $p\nmid uv$,
so $c$ and $b=c^2-\Delta$ are $p$-units and $v_p(\Delta)=2g$.
The cubic is separable over $\mathbb Q$ since $b\Delta\ne0$.
The model is minimal at $p$ since its invariant $c_4=16(c^2+3\Delta)$
is a unit.

At the pole of $T$ the trace-zero identity gives $v_p(A)=g-2k$.
Thus $D$ has exact depth $2k-g>g$. In contrast, take the three
comparison points $D_0,D_+,D_-$ corresponding to
$$
       T_0=1,\qquad T_\pm=t^2\lambda^{\pm2},\qquad
       \lambda=1+\sqrt2 .
$$
At $T_0$ take $A=G$. At $T_j$ for $j=\pm1$ take
$A=G(j+\epsilon\Im T_j)$ with $\Im$ denoting the coefficient
of $\sqrt2$. These values satisfy the identity by substitution.
Both $D_\pm$ have exact depth $g$, since $\Im T_j$ has valuation
$-2g$. The point $D_0$ has $X=2G^2$ and $Y=\pm2Guv$, so
$$
               x(2D_0)=\frac{(X^2-b)^2}{4Y^2}
$$
has valuation $-2g$. All three comparisons therefore have
exact depth $g$ after the same even multiplier prime to $p$.

In particular, if the rank is at most two, there is no rational
$p$-torsion, and the rows for $D_0,D_+$ satisfy conditions 3 and 4
with $M=p$, take $s=2$. This applies to every $g$, including
nontrivial prime powers. For higher ranks an additional rational
point available throughout the negative sign family is
$$
         (2(G-v)^2,\ 6Gv(G-v)).
$$

## 3. The finite application

Use [classes.py](classes.py) with Python 3.9 or newer from the
repository root.

~~~sh
python3 -B research/single-side/classes.py
~~~

The code checks all split prime powers $7<G\le49$. It takes
$0<v<3G$, $u^2=G^2+2v^2$, $\gcd(u,v)=1$, and $u<3G$ for the
positive sign or $u<4G$ for the negative sign. These bounds follow
from the real inequalities in the main note. There are 25 models.

### Exponent classes

Take $\alpha=t$ for prime $G$. At $G=49$ the checker verifies
$t=\alpha^2\lambda^{2l}$ with $\alpha=(11\pm6\sqrt2)/7$.
Thus $T=\alpha^{2k}\lambda^{2m}$ with $m\in\mathbb Z$ by the
orders above $p$, the absence of other finite support and total
positivity. In both cases apply
[the two midpoint tests](rotations.md#1-fixed-residue-classes),
allowing the exceptional prime $q$ exactly as there. Start with
modulus one and take the stage factors from [rotations.py](rotations.py).
At each stage use every odd prime $\rho<3000$ other than $p$
for which $\rho-(2/\rho)$ first divides the new modulus.
Both periods are checked by powering. Retain every passing lift,
then reduce the classes modulo $N=5737172641200$.

For the good primes in each model's reduction matrix,
$\rho-(2/\rho)$ divides $N$. For each retained pair the checker
computes $X$ from the table in §2 modulo every listed prime.
It finds a common index $j\in\{0,+,-\}$ for which all these
abscissas agree with those of $D_j$. The ordinate may have either
sign independently. This use of abscissas also covers classes
that give the same projection via a different value of $T$.

### Rank upper bounds

Write $a=-2c$ and $b=c^2-\Delta$. For
$E:Y^2=X(X^2+aX+b)$ and its 2-isogenous partner with
coefficients $(-2a,a^2-4b)$ use the usual square-class maps
$\alpha_E,\alpha_{E'}$, given by the abscissa off infinity and
$(0,0)$, with values 1 and the corresponding constant coefficient
at these exceptions. The [2-isogeny rank formula](https://www.math.kent.edu/~yu/research/comp.pdf#page=3)
is
$$
         2^{\operatorname{rank}E+2}
           =|\operatorname{im}\alpha_E|\ |\operatorname{im}\alpha_{E'}|.
$$
For clarity, the two image sizes are the indices of the dual
isogenies on rational points. Their composite doubles, and
the factor from the order-two kernel of the second map is
$4/|E(\mathbb Q)[2]|$ since the first map takes rational
2-torsion onto a subgroup of that kernel of size $|E(\mathbb Q)[2]|/2$.

For either coefficient pair only squarefree divisors $d$ of $b$
up to sign are needed by the valuations. Negative abscissas require
$b<0$ or $a>0$ with $a^2>4b$. Writing $X=d h^2/l^2$ in lowest
parameter terms gives the necessary integer square
$$
                     dh^4+ah^2l^2+(b/d)l^4 .
$$
The two exceptional points also give this condition by taking
$l=0$ or $h=0$. At each prime up to 113 dividing $2b(a^2-4b)$
test it modulo 512 at 2 and modulo the prime squared otherwise.
Scale a unit coordinate to one and test the other, using the
second chart only when necessary. The two surviving counts bound
the rank by the number of columns specified next. A good prime
different from $p$ with group order prime to $p$ is checked for
each model to rule out rational $p$-torsion.

### The reduction matrices

Begin with $D_0,D_+$. Include the extra point of §2 for the
negative sign. Where indicated in the data table **ROWS**, use
one more point with the supplied abscissa. All ordinates are
reconstructed and verified by exact rational squaring. At rank two
the checker uses $M=p$ and $s=2$ as above. In all other cases
take $M=G$ and $s=4(p^2-1)$. The checker verifies by doubling
twice that $4P_i$ reduces to the smooth locus of
$Y^2=X(X-c)^2$ at $p$. Its group has order $p-(c/p)$, as follows
by parametrizing with $Y/(X-c)$ and omitting parameters with
square $c$. Thus $[s]P_i\in E_1$, as needed.

Group orders at the listed good primes are counted directly.
The checker tabulates the multiples of a projected point of
order $M$ and verifies membership for every column, including
the three comparisons. It inverts an $r$-row minor modulo $M$.
For each comparison, all $2^r$ sign choices on this minor are
solved and checked against the other rows. Only the prescribed
class and its negative survive. Section 1 therefore excludes each
model. In particular $(G,u,\epsilon)=(49,113,1)$ uses only
classes modulo 7, while the other four models of gcd 49 use 49.

Together with [the exclusion of seven](seven.md), this leaves
$G\ge71$, since 71 is the next split prime power above 49.
