# The opposite fiber at a zero of the slope

Use the notation of the [function-field argument](family.md).
Suppose $b_0=v(\rho)>0$, that $q$ is finite at this place and
that $\lambda=q/\rho$ has a pole. Assume also that $q$ is
not identically $1$ or $-1$. We prove that
$\operatorname{rank}\Lambda\ge3$, where
$\Lambda=\langle P_\pm,S_\pm\rangle$.

## 1. Two nearby branches

Suppose first that $q\to q_0\notin\{0,\pm1\}$. Set $z=\rho^2$.
For $Q=\tau q$, the abscissa of $S_{-\tau}$ is
$Q+(1-Q)z$. Choose the sign making $V_\tau=S_{-\tau}-P_\tau$
formal. Its logarithm is the integral of
$dx/(2\sqrt{(x-1)(x^2-z)})$ from $Q$ to $Q+(1-Q)z$,
on the branch limiting to $y=Q\sqrt{Q-1}$.
In particular
$$
 \log V_\tau=
 \frac{(1-Q)z}{2Q\sqrt{Q-1}}
 \left[1+\left(\frac34+\frac{1}{2Q^2}-\frac{1}{2Q}\right)z
 +O(z^2)\right].                                                \tag{1}
$$
This expansion is in $z$ with $Q$ allowed to vary.
For fixed $q$ the logarithm ratio has nonzero linear coefficient
because the two expressions in parentheses differ by $-1/q$.

On the smooth locus of the nodal cubic $y^2=x^2(x-1)$ put
$s=y/x$ and $u=(s-\mathrm i)/(s+\mathrm i)$.
As in the [nodal group calculation](../slope-obstruction/paired.md#3-a-fixed-unit-at-the-diagonal-primes),
this gives the multiplicative group law, with
$u+u^{-1}=2-4/x$. The two traces for $P_\pm$ are
$2\mp4/q_0$. They cannot both come from roots of unity,
since two real numbers in $[-2,2]$ summing to four must
both equal two.

If $\Lambda$ has rank at most two, $V_\pm$ must be dependent.
Their logarithms therefore have a constant nonzero rational
ratio. Squaring its leading term gives
$$
 (1-q_0)/(1+q_0)=j^2,\qquad j\in\mathbf Q^\times .
$$
Thus $q_0$ is real, rational and $0<|q_0|<1$. The nodal images
of $P_\pm$ must be multiplicatively dependent modulo roots
of unity, since at least one rank is already formal.
We may replace $q$ by $-q$ and assume $q_0>0$.

Both images are real, and after inversion we can take them
of absolute value less than one. Their absolute values are
different by the traces. If $4/q_0$ is nonintegral, take a
prime where it has negative valuation. At any place above it
the two images have equal nonzero absolute valuations, by their
traces and the reciprocal pairs of roots. Multiplicative
dependence would then require the two exponents to have equal
absolute values, impossible at the real place.
Therefore $4/q_0$ is integral. Writing $|j|=m/n$ in lowest
terms gives $n^2-m^2\mid 4(n^2+m^2)$ and hence
$n^2-m^2\mid8$. The only choice with $n>m>0$ is $(n,m)=(3,1)$.
Thus $q_0=4/5$.

## 2. The exceptional value $4/5$

Choose $\sqrt{q_0-1}=\mathrm i/\sqrt5$ and
$\sqrt{-q_0-1}=3\mathrm i/\sqrt5$ in §1.
The leading terms force $3\log V_++\log V_-=0$.
After division by $z$ the equation has nonzero derivative in
$q$ at $q_0$ by (1), so $q$ is an ordinary series in $z$ by
the implicit function theorem. Write
$q=4/5+a_1z+a_2z^2+O(z^3)$.

The nodal parameters of $P_+$ and $P_-$ are
$-(3-\sqrt5)/2$ and $(3-\sqrt5)/(3+\sqrt5)$.
The second is the square of the first. Thus $Z=2P_+-P_-$
is formal. If the rank is at most two, its logarithm must be
a rational constant times $\log V_+$, since $P_+$ has
nontorsion specialization.

Here are details of the series test. Normalize all logarithms
by the common factor $\mathrm i/\sqrt5$, writing $L$ for
the normalized logarithm. For an integral from $x_1$ to
$x_2$ with both limits tending to $c=\pm4/5$, put $h=x-c$
and integrate the series
$$
 \frac{1}{2c r_c}\left(1+\frac h{c-1}\right)^{-1/2}
 \left(\left(1+\frac hc\right)^2-\frac z{c^2}\right)^{-1/2}
 \,dh,\qquad r_{4/5}=1,\quad r_{-4/5}=3 .
$$
Terms of total degree at most two suffice. For $V_\tau$ use
the limits of §1, and for $Z$ use $-q$ and
$$
 x(2P_+)=\frac{(q^2+z)^2+4z(1-2q)}{4(q-1)(q^2-z)} .
$$
The expansion gives
$$
\begin{aligned}
 3L(V_+)+L(V_-)
 &=\left(-\frac{25}{24}a_1-\frac{15}{32}\right)z^2\\
 &\quad+\left(\frac{125}{864}a_1^2+\frac{25}{256}a_1
 -\frac{25}{24}a_2-\frac{1925}{1024}\right)z^3+O(z^4).
\end{aligned}
$$
It follows that $a_1=-9/20$ and $a_2=-291/160$. With these values
$$
 \frac{L(Z)}{L(V_+)}
   =-\frac{85}{16}-\frac{8825}{2048}z+O(z^2),
$$
contradicting constancy.

## 3. The remaining limits

If $q_0=\pm1$, one of $Q=\pm q$ tends to one. Its difference
$V_\tau$ in §1 has depth $2b_0+v(1-Q)/2$, by substituting
$x=Q+(1-Q)z h$ in the integral. The other has depth $2b_0$.
Here $q$ cannot be identically $\pm1$ in the grid application.
The two depths give independence, and the point with limiting
abscissa $-1$ has nodal trace six and nontorsion specialization.

Finally suppose $a_0=v(q)>0$. By the pole of $\lambda$,
$0<a_0<b_0$. The two differences $V_\tau$ are again formal
of depth $2b_0-a_0$. To check the ratio in this regime use
the chord for subtraction with abscissa difference $(1-Q)z$.
Relative to $Q-1$ this has order $2b_0$ and relative to
$Q\pm\rho$ order $2b_0-a_0$. Choosing matching ordinates
makes the inverse squared chord slope
$$
 \frac{(1-Q)^2 z^2}{4(Q-1)(Q^2-z)}
    (1+O(\pi^{2b_0-a_0})),
$$
where $O(\pi^d)$ denotes order at least $d$.
This is also the squared formal logarithm to that relative
precision. Thus the squared ratio differs from one at exact
order $a_0$ because its leading expression is $(1-q)/(1+q)$.
The differences are independent.

A third formal point of depth $a_0$ is $P_++\eta P_--T$
for one sign $\eta$. The squared ordinates differ by
$2q(q^2-z)$ of order $3a_0$, and each ordinate has order
$a_0$. Choose the sign giving ordinate difference of order
$2a_0$. The chord slope has order $a_0$ and the abscissa
of the sum equals one plus its square. Translation by $T$
gives the asserted depth, strictly smaller than $2b_0-a_0$.
Since adding torsion does not change rank, this concludes the proof.
