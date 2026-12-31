# Gaussian signs at center primes 5 mod 8

**Proposed proofs, 2026-12-31. AI-generated and unrefereed.** These
notes give one local rule valid for every primitive magic square of
nine distinct positive squares, and apply it to the two
[surviving cases with exactly three center primes](../three-prime-bound/).
The general existence problem and both three-prime cases remain open.

## Results

Write the center as $e^2$ and the four pairs of opposite entries as
$e^2\pm A_j$ with
$$
 (A_0,A_1,A_2,A_3)=(A,\ B,\ A+B,\ A-B).
$$
Slots 0 and 1 are the two pairs of opposite corners of the magic
square, slots 2 and 3 the two pairs of opposite side midpoints.
For each prime $p\mid e$ there is a row of four Gaussian indices
$c_{pj}$, defined in §1 with **all sign choices fixed**. At most one
slot is *exceptional* for $p$, meaning $p$ divides both roots of that
pair. Write $G_j$ for the gcd of the two roots in slot $j$.

* **Theorem A (sign rule, every primitive square).** Let
  $p\equiv5\bmod8$ divide $e$ and have an exceptional slot. That slot
  is a corner, and the signs $\epsilon_j$ of the three other indices
  of $p$ satisfy
  $$
  \begin{array}{c|ccc}
   \text{exceptional slot} & & & \\ \hline
   0 & \epsilon_1\epsilon_2=\left(\frac{G_1G_2}{p}\right) &
       \epsilon_1\epsilon_3=-\left(\frac{G_1G_3}{p}\right) &
       \epsilon_2\epsilon_3=-\left(\frac{G_2G_3}{p}\right)\\
   1 & \epsilon_0\epsilon_2=\left(\frac{G_0G_2}{p}\right) &
       \epsilon_0\epsilon_3=\left(\frac{G_0G_3}{p}\right) &
       \epsilon_2\epsilon_3=\left(\frac{G_2G_3}{p}\right)
  \end{array}
  $$
  with Legendre symbols. Thus the sign row of such a prime is
  determined, up to an overall sign and its exceptional entry, by
  quadratic characters of the other gcds. There is no hypothesis on
  the number of center primes, their exponents or the Gaussian rank.
* **Theorem B (two intermediate primes and a full prime).** In the
  case $e=p^{a_p}q^{a_q}\ell^{a_\ell}$ with $p,q$ strictly
  intermediate and $\ell$ full, suppose $p\equiv q\equiv5\bmod8$.
  Then **$p$ and $q$ have different exceptional corners.** The family
  with a common exceptional corner is excluded at every height. In
  the remaining placement the sign matrix is determined by two
  Legendre symbols and one sign, and the exceptional indices
  satisfy the parity conditions in §4.
* **Theorem C (three intermediate primes).** If two of the primes
  are $5\bmod8$ and share their exceptional corner, the third prime
  $r$ has a different exceptional slot, an **odd** gap exponent
  $v_r(G_j)$ in that slot, and
  is a quadratic residue modulo exactly one of the two. In particular
  three exceptions at one corner are impossible as soon as two of the
  primes are $5\bmod8$. If all three primes are $5\bmod8$, exactly
  two share a corner and the exponent of the third in $e$ is odd.
* **Theorem D (groups of primes).** In the grouped form of both
  cases, two strictly intermediate groups with the same exceptional
  slot cannot both contain a prime $5\bmod8$ when the third group is
  full, with any number of primes and any exponents. See §6 for
  three intermediate groups.

Theorems B, C and D use, from earlier notes, only the fact that the
three sign rows are pairwise orthogonal in these two cases. Theorem A
and the lemmas are independent of all earlier notes.

**Scope.** These are necessary conditions for residue classes of the
center primes. With at most one intermediate prime $5\bmod8$ we
have not derived further placement restrictions beyond Theorem A.
The cases in which all center primes are $1\bmod8$ are untouched.
See §7.

## 1. A frame without units

Take a primitive solution with integer roots. All nine roots are
odd, and every prime of $e$ is $1\bmod4$. Indeed for $p\mid e$ the
equations $X_j^2+Y_j^2=2e^2$ for the two roots of slot $j$ force
$p\mid X_j,Y_j$ in every slot if $p\equiv3\bmod4$ or $p=2$.

If $p\mid e$ divides one root of a slot it divides the other, and
then $p\mid A_j$. Two such slots would give $p\mid A,B$ and then
$p$ would divide all nine roots. So at most one slot is exceptional
for $p$. Call the other slots *ordinary* for $p$.

Choose the signs of all integer roots to be $1\bmod4$, with $e>0$.
Let $X_j^2=e^2+A_j$, $Y_j^2=e^2-A_j$ and
$$
 Z_j=\frac{(X_j+Y_j)+\mathrm i(X_j-Y_j)}{2e},\qquad
 W_j=Z_j^2=\frac{X_jY_j}{e^2}+\mathrm i\,\frac{A_j}{e^2}.
$$
Then $|Z_j|=1$. For each $p\mid e$ fix a Gaussian prime
$\pi_p=s+\mathrm it$ over $p$ with $s$ odd, $t$ even, and put
$$
 \Phi_p=\pi_p/\bar\pi_p,\qquad c_{pj}=\operatorname{ord}_{\pi_p}Z_j,
 \qquad a_p=v_p(e).
$$

**Lemma 1.** In this frame
$$
        Z_j=\prod_{p\mid e}\Phi_p^{c_{pj}},\qquad
        W_j=\prod_{p\mid e}\Phi_p^{2c_{pj}}
$$
with **no unit factor**. Moreover $|c_{pj}|=a_p$ if slot $j$ is
ordinary for $p$, and $|c_{pj}|=a_p-\gamma_p$ with
$\gamma_p=v_p(G_j)\ge1$ if it is exceptional.

*Proof.* The Gaussian integer $eZ_j$ has norm $e^2$, and $Z_j$ has
norm one. Hence $Z_j$ is a unit times the displayed product. Both
are $1\bmod4$ in $\mathbf Z_2[\mathrm i]$. For $Z_j$ write
$x=X_j/e$, $y=Y_j/e$, both $1\bmod4$. Since $X_j^2,Y_j^2,e^2$ are
$1\bmod8$ we get $8\mid A_j$, so $16\mid x^2-y^2$. As
$x+y\equiv2\bmod4$ this gives $8\mid x-y$, so $(x-y)/2\equiv0$ and
$(x+y)/2=y+(x-y)/2\equiv1\bmod4$. For
$\Phi_p=(s^2-t^2+2\mathrm ist)/p$ use $4\mid2st$ and
$s^2-t^2\equiv s^2+t^2=p\bmod8$. The only unit that is $1\bmod4$
is 1. Finally $p$ divides the Gaussian integer $eZ_j$ exactly when
$p\mid X_j,Y_j$, and then to the exact power $p^{\gamma_p}$. Since
the orders at $\pi_p,\bar\pi_p$ sum to $2a_p$, they are
$\{0,2a_p\}$ in an ordinary slot and
$\{\gamma_p,2a_p-\gamma_p\}$ in the exceptional one. $\square$

Changing the sign of one root inverts the corresponding column and
introduces a unit. Replacing $\pi_p$ by its conjugate negates the row
of $p$. Orthogonality of two sign rows does not depend on either
choice. The gcd $G_j$ is the product of $p^{\gamma_p}$ over the
primes whose exceptional slot is $j$, since a prime outside $e$
cannot divide both roots. These are the four central gcds of
[the progression note](../progression-descent/reciprocity.md), where
they are called $X,Y,U,V$.

## 2. The quartic rule

For a rational or Gaussian number $z$ that is a unit at $\pi_p$ put
$[z]_p=z^{(p-1)/4}\bmod\pi_p$, a fourth root of unity in
$\mathbf F_p$. It is multiplicative, $[-1]_p=(-1)^{(p-1)/4}$, and for
a prime $q\ne p$ of $e$
$$
 [\Phi_q^2]_p=[\pi_q^4q^{-2}]_p=q^{-(p-1)/2}=\left(\frac qp\right).
$$

**Lemma 2.** Let $p\mid e$ and let $j\ne j'$ be ordinary slots for
$p$, with $\epsilon_j,\epsilon_{j'}$ the signs of $c_{pj},c_{pj'}$.
Then
$$
 [-1]_p^{[\epsilon_j\ne\epsilon_{j'}]}\left(\frac{G_jG_{j'}}{p}\right)
     =\left[\frac{A_j}{A_{j'}}\right]_p .                       \tag{1}
$$
The right side is $A_j/A_{j'}$ raised to the power $(p-1)/4$ modulo
$p$. This uses only the two slots $j,j'$.

*Proof.* Since $\bar W_j=W_j^{-1}$ we have
$2\mathrm iA_j/e^2=W_j-W_j^{-1}$. Put
$V_j=-\epsilon_jW_j^{-\epsilon_j}$. Then
$$
 2\mathrm iA_j/e^2=V_j\big(1-W_j^{2\epsilon_j}\big),\qquad
 \operatorname{ord}_{\pi_p}W_j^{2\epsilon_j}=4a_p>0 .
$$
Both $V_j,V_{j'}$ have order $-2a_p$. Hence
$A_j/A_{j'}\equiv V_j/V_{j'}$ modulo $\pi_p$, and by Lemma 1
$$
 \frac{V_j}{V_{j'}}=\epsilon_j\epsilon_{j'}
   \prod_{q\ne p}\Phi_q^{2n_q},\qquad
   n_q=-\epsilon_jc_{qj}+\epsilon_{j'}c_{qj'} .
$$
The factor at $p$ cancels because both slots are ordinary. Modulo 2,
$c_{qj}\equiv a_q$ unless $j$ is the exceptional slot of $q$, where
$c_{qj}\equiv a_q-\gamma_q$. Thus $n_q\equiv\gamma_q$ if the
exceptional slot of $q$ is $j$ or $j'$, and $n_q$ is even otherwise.
Apply $[\ \cdot\ ]_p$. $\square$

The residues of the ordinary offsets follow from the vanishing of
the exceptional one modulo $p$.

| Exceptional slot | Ordinary slots | Their offsets modulo $p$, up to a common factor |
| --- | --- | --- |
| 0 | 1, 2, 3 | $1,\ 1,\ -1$ |
| 1 | 0, 2, 3 | $1,\ 1,\ 1$ |
| 2 | 0, 1, 3 | $1,\ -1,\ 2$ |
| 3 | 0, 1, 2 | $1,\ 1,\ 2$ |

*Proof of Theorem A.* Let $p\equiv5\bmod8$. Then $[-1]_p=-1$ and
$[2]_p$ is a primitive fourth root of unity. The left side of (1)
is $\pm1$, so an exceptional edge is impossible by the pairs
$(0,3)$ and $(0,2)$ in the last two rows. For a corner the right
side of (1) is $[\pm1]_p=\pm1$ with the sign in the table, which
gives the stated products. $\square$

For $p\equiv1\bmod8$ the signs drop out of (1). What remains are the
known conditions among the central gcds, for instance
$(G_0G_3/p)=[2]_p$ at an exceptional slot 2. For a single wide row
with squares elsewhere the rule $\epsilon_1=\epsilon_2=-\epsilon_3$
was used in [an earlier note](../one-wide-row/local.md). The new
points are the frame of Lemma 1, which makes the signs of different
primes comparable, and the Legendre symbols of the other gcds.

**Corollary.** In any primitive square let $p\ne q$ be center primes
$5\bmod8$ with the same exceptional corner $o$. If
$(G_jG_{j'}/p)=(G_jG_{j'}/q)$ for the ordinary pairs, for example if
the three central gcds other than $G_o$ are squares, then the index
rows of $p$ and $q$ have equal or opposite signs on **all three**
ordinary slots. Their sign rows are not orthogonal, whether the
exceptional indices are nonzero or zero.

## 3. A linear relation at 2

Put $b_p=st/(2p)\in\mathbf Z_2$ for $\pi_p=s+\mathrm it$, so that
$\operatorname{Im}\Phi_p=4b_p$. Then $b_p$ is odd exactly when
$p\equiv5\bmod8$, and $b_p\equiv2\bmod4$ exactly when
$t\equiv4\bmod8$. By a classical theorem of Gauss the latter means
that $p\equiv1\bmod8$ and 2 is not a fourth power modulo $p$. That
equivalence is used only to restate a condition in Theorem B.

**Lemma 3.** In the frame of §1,
$$
 \frac{A_j}{8e^2}\equiv\sum_{p\mid e}c_{pj}\,b_p\pmod 8 ,
$$
and consequently
$$
 \sum_p(c_{p0}+c_{p1}-c_{p2})\,b_p\equiv
 \sum_p(c_{p0}-c_{p1}-c_{p3})\,b_p\equiv0\pmod8.              \tag{2}
$$

*Proof.* Write $\Phi_p=1+4\beta$ with
$\beta=x+\mathrm ib_p$. By §1, $x$ is even. For every integer $c$
the binomial series gives
$\Phi_p^{2c}\equiv1+8c\beta+16c(2c-1)\beta^2\pmod{64}$. Since
$\operatorname{Im}\beta^2=2xb_p\equiv0\bmod4$, we get
$\Phi_p^{2c}=1+u$ with $u\equiv0\bmod8$,
$\operatorname{Re}u\equiv0\bmod16$ and
$\operatorname{Im}u\equiv8cb_p\bmod64$. In a product of such
factors every mixed term has imaginary part divisible by 128.
Lemma 1 gives the first formula. The offsets satisfy
$A_0+A_1=A_2$ and $A_0-A_1=A_3$. $\square$

Modulo 2 this is the known
[parity rule](../axial-mixed/intermediate.md). With $S_j$ the sum of
the indices $c_{pj}$ over the primes $p\equiv5\bmod8$, it reads
$S_2\equiv S_3\equiv S_0+S_1\bmod2$. Sum and difference of (2)
will be used in the form
$$
 \sum_p(2c_{p0}-c_{p2}-c_{p3})b_p\equiv
 \sum_p(2c_{p1}-c_{p2}+c_{p3})b_p\equiv0\pmod 8 .             \tag{3}
$$

## 4. Two intermediate primes and a full prime

Let $e=p^{a_p}q^{a_q}\ell^{a_\ell}$. Suppose $\ell$ is full, and
$p,q$ are strictly intermediate with gap exponents
$\gamma_p,\gamma_q$ and exceptional magnitudes
$m_p=a_p-\gamma_p>0$, $m_q=a_q-\gamma_q>0$. By the
[sign-pair theorem](../two-wide-full/) the three sign rows are
pairwise orthogonal.

**Theorem B.** Suppose $p\equiv q\equiv5\bmod8$.

1. The exceptional slots of $p$ and $q$ are the two different
   corners. Name the primes so that $p$ has exceptional slot 0 and
   $q$ has exceptional slot 1.
2. Put $\lambda=(q/p)^{\gamma_q}$ and $\mu=(p/q)^{\gamma_p}$. There
   is a sign $s$ such that, up to an overall sign of each row, the
   sign rows are
   $$
    p:\ (s,1,\lambda,-\lambda),\qquad
    q:\ (1,-s,\mu,\mu),\qquad
    \ell:\ (1,-s,-\mu,-\mu)\ \text{ or }\ (s,1,-\lambda,\lambda).
   $$
   Thus the full row agrees with one intermediate row on both corners
   and is opposite to it on both edges.
3. If the full row is the first alternative, $m_p$ is even and
   $m_q\equiv a_\ell b_\ell\bmod2$. For the second alternative
   exchange $p$ and $q$. Consequently:
   * if $\ell\equiv1\bmod8$, both $m_p,m_q$ are even;
   * if $\ell\equiv5\bmod8$, $m_pm_q$ is even and
     $m_p+m_q\equiv a_\ell\bmod2$.
4. Modulo 4, by the [finite check](verify.py):
   * if $\ell\equiv1\bmod8$, then $m_p+m_q\equiv0\bmod4$ unless
     $a_\ell$ is odd and $b_\ell\equiv2\bmod4$;
   * if $\ell\equiv5\bmod8$ and $a_\ell$ is even, then
     $a_\ell\equiv m_p+m_q\bmod4$.

*Proof.* The only central gcds above one are $p^{\gamma_p}$ and
$q^{\gamma_q}$. Exceptional slots are corners by Theorem A. If they
coincide, the three other gcds are 1 and the Corollary of §2
contradicts orthogonality. This proves part 1.

With the names of part 1, $G_0=p^{\gamma_p}$, $G_1=q^{\gamma_q}$ and
$G_2=G_3=1$. Theorem A gives the rows of $p$ and $q$ up to their
exceptional signs $s,s'$ and overall signs. Their inner product is
$s+s'+\lambda\mu-\lambda\mu$, so $s'=-s$. A sign vector $(u,v,w,z)$
orthogonal to both satisfies $su+v+\lambda(w-z)=0$ and
$u-sv+\mu(w+z)=0$. If $w=z$ then $v=-su$ and $w=-\mu u$. If $w=-z$
then $u=sv$ and $w=-\lambda v$. This proves part 2.

For part 3 take the first alternative. The actual index rows are
the sign rows times $a_p,a_q,a_\ell$, with $m_p,m_q$ in the
exceptional entries, up to overall signs. The quantity
$2c_0-c_2-c_3$ equals $\pm2m_p$, $\pm2a_q(1-\mu)$ and
$\pm2a_\ell(1+\mu)$ for $p,q,\ell$. The last two are divisible by
four and $b_p$ is odd, so the first relation in (3) gives $m_p$ even.
The quantity $2c_1-c_2+c_3$ equals $\pm2a_p(1-\lambda)$, $\pm2m_q$
and $\pm2a_\ell$, so the second relation gives
$m_q\equiv a_\ell b_\ell\bmod2$. The second alternative is the same
with the roles exchanged. Now use the parity of $b_\ell$.
Part 4 is the enumeration of §8. $\square$

For example, with center primes $5,13$ intermediate and any full
third prime, the two exceptional pairs must be the two different
diagonals of the magic square.

## 5. Three intermediate primes

Let $e$ have exactly three prime divisors, all strictly intermediate.
By [the repeated-direction argument](../repeated-directions/) the
three sign rows are pairwise orthogonal. Write $\gamma$ for gap
exponents, $m=a-\gamma>0$ for exceptional magnitudes.

**Theorem C.** Suppose $p\equiv q\equiv5\bmod8$ have the same
exceptional corner $o$, and let $r$ be the third prime.

1. The exceptional slot of $r$ is not $o$, the gap exponent
   $\gamma_r$ is odd, and $(r/p)=-(r/q)$.
2. If $r\equiv1\bmod8$, then $\gamma_p\gamma_q$ is even.
3. If $r\equiv5\bmod8$, its exceptional slot is the other corner,
   $m_r$ is even, $a_r$ is odd and $m_p\equiv m_q\bmod2$.

If all three primes are $5\bmod8$, two of them share a corner, so
part 3 always applies after renaming.

*Proof.* The central gcds are $G_o$, divisible by $p$ and $q$, and
$r^{\gamma_r}$ in the exceptional slot of $r$. For ordinary $j,j'$
of slot $o$ the symbol $(G_jG_{j'}/p)$ equals $(r/p)^{\gamma_r}$ if
the exceptional slot of $r$ is $j$ or $j'$, and 1 otherwise, and the
same holds at $q$. If the slot of $r$ is $o$, or $\gamma_r$ is even,
or $(r/p)=(r/q)$, the Corollary of §2 contradicts orthogonality.
This proves part 1.

For part 2 apply (1) at $r$ to the two corners if $r$ has an
exceptional edge, and to slot $o$ and either edge if it has the
other exceptional corner. The offsets are in ratio $\pm1$ and
$[\pm1]_r=1$. This gives
$(p/r)^{\gamma_p}(q/r)^{\gamma_q}=1$, impossible for
$\gamma_p,\gamma_q$ both odd by part 1 and reciprocity.

For part 3 let $o=0$. The other corner follows from Theorem A.
Put $\rho=(r/p)$ and $x=(p/r)^{\gamma_p}(q/r)^{\gamma_q}$. By
Theorem A and part 1 the sign rows are, up to overall signs,
$$
 p:\ (s_p,1,\rho,-\rho),\qquad q:\ (s_q,1,-\rho,\rho),\qquad
 r:\ (1,s_r,x,x).
$$
In the first relation of (3) the three contributions are
$\pm2m_pb_p$, $\pm2m_qb_q$ and $\pm2a_r(1-x)b_r$. All $b$ are odd,
so $m_p\equiv m_q\bmod2$. In the second they are
$\pm2a_p(1-\rho)b_p$, $\pm2a_q(1+\rho)b_q$ and $\pm2m_rb_r$,
so $m_r$ is even. Then $a_r=m_r+\gamma_r$ is odd. For $o=1$ the
rows are $(1,s_p,\rho,\rho)$, $(1,s_q,-\rho,-\rho)$ and
$(s_r,1,x,-x)$, and the two relations exchange roles. $\square$

## 6. Groups of primes

The placement statements extend to the grouped form of both cases
used in the earlier notes. There the center primes form three
nonempty groups. Inside a group all index rows agree up to sign after
division by their gcds, so a group has one sign row up to sign and
one exceptional slot. The sign rows of the three groups are pairwise
orthogonal by the same two cited theorems.

**Theorem D.** Let $\mathcal P,\mathcal Q$ be two strictly
intermediate groups with the same exceptional slot $o$.

1. With a full third group, **at most one of
   $\mathcal P,\mathcal Q$ contains a prime $5\bmod8$.** There is
   no condition on the number of primes or on any exponent.
2. With a strictly intermediate third group $\mathcal R$, suppose
   $p\in\mathcal P$ and $q\in\mathcal Q$ are both $5\bmod8$. Then
   the exceptional slot of $\mathcal R$ is not $o$, and its gap gcd
   $G_{\mathcal R}=\prod_{r\in\mathcal R}r^{\gamma_r}$ satisfies
   $(G_{\mathcal R}/p)=-(G_{\mathcal R}/q)$. In particular
   $G_{\mathcal R}$ is not a square, and three groups with one
   common exceptional slot contain primes $5\bmod8$ in at most one
   group.

*Proof.* If $o$ is an edge all primes of both groups are $1\bmod8$
by Theorem A. Let $o$ be a corner and $p,q$ as stated. The rows of
$p$ and $q$ are the orthogonal group rows up to sign. In part 1 the
three central gcds other than $G_o$ equal 1, so the Corollary of §2
gives a contradiction. In part 2 the only other central gcd above
one is $G_{\mathcal R}$. If it lies in slot $o$, or has the same
Legendre symbol at $p$ and $q$, then $(G_jG_{j'}/p)=(G_jG_{j'}/q)$
for all ordinary pairs and the Corollary applies again. $\square$

The parity statements of Theorems B and C are not claimed for
groups.

## 7. Limits and open points

* **Proved here, given the inputs.** Lemmas 1–3 and Theorem A are
  elementary and use no earlier note. Theorems B and C use
  orthogonality of the sign rows, which is a proposed result of the
  cited notes and has not been refereed. The same holds for
  Theorem D. Part 1 of Theorem B, part 1 of Theorem C and Theorem D
  need only orthogonality of the rows of $p$ and $q$.
* **Machine-assisted.** Part 4 of Theorem B is a finite enumeration.
  The program checks the finite sign conditions for Theorem B,
  parts 1–4, and Theorem C, parts 1–3. It uses Theorem A to omit
  exceptional edges at primes $5\bmod8$. For Theorem B, part 2,
  it checks agreement on corners and disagreement on edges.
* **Not proved.** No case is excluded for all primes. Different
  exceptional corners in Theorem B, and the configuration of part 3
  of Theorem C, pass every test here. With all three primes
  $1\bmod8$ the rule (1) contains no sign and gives only relations
  among Legendre symbols and fourth-power characters of 2. With one
  prime $5\bmod8$ it fixes that sign row, but orthogonality can
  still be satisfied.
* **Groups.** Theorems B and C are stated for single primes.
  Theorem D extends their placement statements to groups. For the
  sign matrices and parity statements the Legendre symbols at
  different primes of a group need not agree, and we claim no
  extension.
* **A possible continuation.** At a prime $p\equiv9\bmod16$ the
  eighth-power residue symbol of $-1$ is $-1$. Applying it to the
  same congruence $A_j/A_{j'}\equiv V_j/V_{j'}$ would bring in the
  signs at primes $1\bmod8$, together with quadratic symbols of the
  Gaussian primes and rational quartic symbols. This has not been
  worked out.

## 8. Reproduction

Run from the repository root with Python 3.8 or newer. Only the
standard library is used. The run takes under a minute.

~~~sh
python3 -B research/three-prime-next/verify.py
~~~

The finite calculation has two parts.

1. For Theorem B it enumerates the three orthogonal sign rows, the
   three Legendre symbols, the parities of the gap exponents and the
   exponents $a,\gamma$ modulo 4, imposing (1) at both intermediate
   primes and (2) modulo 4 with every admissible residue of the
   $b$'s. A common corner leaves nothing. Different corners leave
   192 of 1,024 exponent classes for $\ell\equiv1\bmod8$ and 320
   for $\ell\equiv5\bmod8$, all satisfying parts 2–4.
2. For Theorem C it checks part 1 and part 2 with (1) alone over all
   placements, and part 3 with (2) modulo 4. Each mixed placement of
   three primes $5\bmod8$ leaves 384 of 4,096 exponent classes.

The enumeration imposes necessary conditions only. In particular it
ignores the inequalities $0<\gamma<a$ and the known slope bounds, so
the surviving counts are upper bounds for what can occur.
