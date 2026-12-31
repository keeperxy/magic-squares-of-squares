# Exact dyadic valuations in the two three-prime cases

**Proposed proofs, 2026-12-31. AI-generated and unrefereed.** This
note continues [the sign rule at center primes 5 mod 8](../three-prime-next/).
It proves the exact dyadic form of Lemma 3 there and determines or constrains
the valuations of the exceptional magnitudes truncated at five.
These necessary conditions refine Theorem B, parts 3 and 4, and
Theorem C, part 3. Both [three-prime cases](../three-prime-bound/)
remain open.

## Scope and assumptions

* A primitive magic square of nine distinct positive squares with
  center $e^2$. Notation, the sign frame and the index rows $c_{pj}$
  are as in §1 of [the previous note](../three-prime-next/README.md).
  Slots 0, 1 are the corner pairs, slots 2, 3 the edge pairs, with
  offsets $A_0=A$, $A_1=B$, $A_2=A+B$, $A_3=A-B$.
* Lemmas 4 and 5 hold for **every** such square, with any number of
  center primes. The halved form (4) needs that no prime has an
  exceptional edge. They use only Lemma 1 of the previous note, which is
  rechecked below.
* Theorems E and F use the sign matrices of Theorems B and C of the
  previous note. Those rest on the pairwise orthogonality of the
  three sign rows, a proposed and unrefereed result of
  [the sign-pair theorem](../two-wide-full/) and
  [the repeated-direction argument](../repeated-directions/).
* Only single primes are treated, not the grouped form.

## 1. The sign rule

* **Frame (Lemma 1).** $eZ_j=\tfrac12\big((X_j+Y_j)+\mathrm i(X_j-Y_j)\big)$
  is a Gaussian integer of norm $e^2$, so $Z_j$ is a unit times
  $\prod_p\Phi_p^{c_{pj}}$ with $c_{pj}=\operatorname{ord}_{\pi_p}Z_j$.
  With roots $1\bmod4$ we have $8\mid A_j$, hence $8\mid x-y$ for
  $x=X_j/e$, $y=Y_j/e$, and $Z_j\equiv1\bmod4$. Also
  $\Phi_p=(s^2-t^2+2\mathrm ist)/p\equiv1\bmod4$ because $t$ is even.
  The only unit $\equiv1\bmod4$ is $1$.
* **Quartic rule (Lemma 2).** The identity
  $2\mathrm iA_j/e^2=W_j-W_j^{-1}=V_j(1-W_j^{2\epsilon_j})$ with
  $V_j=-\epsilon_jW_j^{-\epsilon_j}$ holds for both signs. The factor
  $\Phi_p$ cancels in $V_j/V_{j'}$ for ordinary $j,j'$. Then
  $[\Phi_q^2]_p=[\pi_q^4]_p[q^{-2}]_p=(q/p)$ and the parity count of
  $n_q$ give $(G_jG_{j'}/p)$.
* **Table and Theorem A.** The ordinary offsets modulo $p$ are
  $(1,1,-1)$, $(1,1,1)$, $(1,-1,2)$, $(1,1,2)$ for exceptional slot
  $0,1,2,3$. For $p\equiv5\bmod8$ we have $[-1]_p=-1$ and $[2]_p=\pm\mathrm i$.
  That excludes exceptional edges and gives the stated products for
  corners.

## 2. The exact dyadic form

All series below are 2-adic. Write $v$ for the 2-adic valuation.

**Lemma 4.** For $p\mid e$ with $\pi_p=s_p+\mathrm it_p$ as in the
frame, there is a unique $\lambda_p\in\mathbf Z_2$ with
$\log\Phi_p=\mathrm i\lambda_p$. It satisfies
$$
 v(\lambda_p)=1+v(t_p),\qquad \lambda_p\equiv 2s_pt_p/p\pmod{32}.
$$
Put $\theta_j=2\sum_pc_{pj}\lambda_p\in8\mathbf Z_2$. Then
$$
 A_j/e^2=\sin\theta_j .
$$

*Proof.* Write $\Phi_p=1+u$. Then $\operatorname{Im}u=2s_pt_p/p$ has
valuation $1+v(t_p)\ge2$, and $\operatorname{Re}u=-2t_p^2/p$ has
larger valuation. For $v(u)\ge2$ the logarithm converges, and
$v(\log(1+u))=v(u)$ because $v(u^n/n)>v(u)$ for $n\ge2$. Also
$u^2/2$ has imaginary part $\operatorname{Re}u\cdot\operatorname{Im}u$,
of valuation at least $5$, and $v(u^n/n)\ge5$ for $n\ge3$. That gives
the congruence. Complex conjugation is continuous and
$\bar\Phi_p=\Phi_p^{-1}$, so $\overline{\log\Phi_p}=-\log\Phi_p$ and
the logarithm is purely imaginary. By Lemma 1 of the previous note
$W_j=Z_j^2=\prod_p\Phi_p^{2c_{pj}}$ with no unit. All factors lie in
$1+4\mathbf Z_2[\mathrm i]$, where $\exp$ and $\log$ are inverse
isomorphisms. Hence $W_j=\exp(\mathrm i\theta_j)=\cos\theta_j+\mathrm i\sin\theta_j$
with $\cos\theta_j,\sin\theta_j\in\mathbf Z_2$. Finally
$\operatorname{Im}W_j=A_j/e^2$. $\square$

Put $\beta_p=\lambda_p/4$ and $T_j=\theta_j/8=\sum_pc_{pj}\beta_p$.
Then $\beta_p\equiv b_p\bmod8$ with $b_p$ as in §3 of the previous
note, and
$$
 \tau_p:=v(\beta_p)=v(t_p)-1 .
$$
Thus $\tau_p=0$ exactly when $p\equiv5\bmod8$, and $\tau_p=1$ exactly
when $p\equiv1\bmod8$ and 2 is not a fourth power modulo $p$.

**Lemma 5 (dyadic addition law).** In every primitive square,
$$
 \begin{aligned}
 T_2-T_0-T_1&\equiv\ \ 32\,T_0T_1(T_0+T_1)\pmod{512},\\
 T_3-T_0+T_1&\equiv-32\,T_0T_1(T_0-T_1)\pmod{512}.
 \end{aligned}
$$
In particular, since $T_0T_1(T_0\pm T_1)$ is always even,
$$
 \sum_p\tfrac12(c_{p2}+c_{p3}-2c_{p0})\,\beta_p\equiv
 \sum_p\tfrac12(c_{p2}-c_{p3}-2c_{p1})\,\beta_p\equiv0\pmod{32}. \tag{4}
$$
The halved coefficients are integers when no center prime has an
exceptional edge, since then $c_{p2}\equiv c_{p3}\bmod2$. This holds in
§§3–4. In general (4) holds after multiplying by 2, modulo 64.

*Proof.* By Lemma 4 and $A_2=A_0+A_1$ we get
$\sin\theta_2=\sin\theta_0+\sin\theta_1$. The identities below are
identities of power series in several variables, valid where all
series converge, so on $8\mathbf Z_2$. We have
$$
 \sin\theta_2-\sin(\theta_0+\theta_1)
   =2\sin\theta_0\sin^2\tfrac{\theta_1}2+2\sin\theta_1\sin^2\tfrac{\theta_0}2 .
$$
For $w\in4\mathbf Z_2$ we have $\sin w=w(1+O(2^{2v(w)-1}))$ and
$\cos w=1+O(2^{2v(w)-1})$. Write $\theta_k=8T_k$. Then
$\sin(4T)^2=16T^2(1+O(2^4))$ and $\sin(8T)=8T(1+O(2^5))$, so the
right side is $256\,T_0T_1(T_0+T_1)+O(2^{12})$. Its valuation is at
least 9. The left side is
$2\cos\frac{\theta_2+\theta_0+\theta_1}2\sin\frac D2=D\cdot w$ with
$D=\theta_2-\theta_0-\theta_1$ and $w\equiv1\bmod8$. Hence
$D\equiv256\,T_0T_1(T_0+T_1)\bmod2^{12}$. Divide by 8. The second
line is the same calculation with $A_3=A_0-A_1$. Adding and
subtracting the two lines gives
$T_2+T_3-2T_0\equiv64T_0T_1^2$ and $T_2-T_3-2T_1\equiv64T_0^2T_1$
modulo 512, hence (4). $\square$

Twice (4) is relation (3) of the previous note, which holds modulo 8
with the residues $b_p$. Here it holds modulo 64 with the exact
logarithms $\beta_p$. The cubic terms of Lemma 5 are what remains
modulo 512.

We use (4) only in the following form. Write
$\nu(x)=\min(v(x),5)$.

**Valuation principle.** If $\sum_kx_k\equiv0\bmod32$ for 2-adic
integers $x_k$, and the minimum $m$ of the $\nu(x_k)$ is below
five, then it is attained an even number of times. Divide the sum
by $2^m$ and reduce modulo two. With two terms this gives
$\nu(x_1)=\nu(x_2)$, including when both equal five.

## 3. Two intermediate primes 5 mod 8 and a full prime

Take the case of Theorem B of the previous note:
$e=p^{a_p}q^{a_q}\ell^{a_\ell}$, $p\equiv q\equiv5\bmod8$ strictly
intermediate, with exceptional corners 0 and 1 respectively, and
$\ell$ full. Let $m_p,m_q$ be the exceptional magnitudes,
$\kappa=(p/q)=(q/p)$, $\lambda=\kappa^{\gamma_q}$ and
$\mu=\kappa^{\gamma_p}$. Theorem B, part 2, gives the index rows up
to overall signs $\sigma$:
$$
 \begin{aligned}
 c_p&=\sigma_p(s\,m_p,\ a_p,\ \lambda a_p,\ -\lambda a_p),\\
 c_q&=\sigma_q(a_q,\ -s\,m_q,\ \mu a_q,\ \mu a_q),\\
 c_\ell&=\sigma_\ell\,a_\ell(1,\ -s,\ -\mu,\ -\mu)
 \quad\text{or}\quad \sigma_\ell\,a_\ell(s,\ 1,\ -\lambda,\ \lambda).
 \end{aligned}
$$
Here $\tau_p=\tau_q=0$, and $\tau_\ell$ is $0$ if $\ell\equiv5\bmod8$
and at least $1$ otherwise.

**Theorem E.** For the first alternative of the full row,
$$
 \begin{array}{c|l}
  \mu=1 & \nu(m_p)=\nu\!\left(2^{1+\tau_\ell}a_\ell\right)\\
  \mu=-1 & \nu(m_p)=\nu(2a_q)\\
  \lambda=1 & \nu(m_q)=\nu\!\left(2^{\tau_\ell}a_\ell\right)\\
  \lambda=-1 & \text{the minimum of }v(m_q),\ \tau_\ell+v(a_\ell),
     \ 1+v(a_p)\text{ is }\ge5\text{ or attained exactly twice.}
 \end{array}
$$
For the second alternative exchange $(p,\mu,m_p)$ with
$(q,\lambda,m_q)$.

In particular, if $p$ is a quadratic residue modulo $q$, the first
alternative gives
$$
 \nu(m_p)=\nu\!\left(2^{1+\tau_\ell}a_\ell\right),\qquad
 \nu(m_q)=\nu\!\left(2^{\tau_\ell}a_\ell\right),
$$
so $v(m_p)=v(m_q)+1$ whenever $\tau_\ell+v(a_\ell)\le3$. For example,
with $\ell\equiv5\bmod8$ and $a_\ell$ odd, $m_q$ is odd and
$m_p\equiv2\bmod4$.

*Proof.* Insert the rows into (4). In the first sum the coefficients
$\frac12(c_2+c_3-2c_0)$ are $-s\sigma_pm_p$, $\sigma_qa_q(\mu-1)$ and
$-\sigma_\ell a_\ell(1+\mu)$ for $p,q,\ell$. In the second sum the
coefficients $\frac12(c_2-c_3-2c_1)$ are $\sigma_pa_p(\lambda-1)$,
$s\sigma_qm_q$ and $s\sigma_\ell a_\ell$. Multiply by
$\beta_p,\beta_q,\beta_\ell$, of valuations $0,0,\tau_\ell$. When one
coefficient vanishes, two terms remain and the valuation principle
gives the stated equalities. When none vanishes it gives the
three-term statement. The second alternative has coefficients
$-s\sigma_pm_p$, $\sigma_qa_q(\mu-1)$, $-s\sigma_\ell a_\ell$ and
$\sigma_pa_p(\lambda-1)$, $s\sigma_qm_q$,
$-\sigma_\ell a_\ell(1+\lambda)$, which is the exchanged
statement. $\square$

**Comparison.** Theorem B, part 3, says that $m_p$ is even and
$m_q\equiv a_\ell b_\ell\bmod2$. Part 4 is a finite check modulo 4.
Theorem E agrees with both and determines the valuations up to $2^5$.
For instance, with $\kappa=1$ and $\ell\equiv1\bmod8$, part 4 says
$m_p+m_q\equiv0\bmod4$ unless $a_\ell$ is odd and $\tau_\ell=1$.
In either alternative Theorem E makes the two valuations exactly 1
and 2 in that exception, and both at least 2 otherwise.

## 4. Three intermediate primes 5 mod 8

Take the case of Theorem C, part 3, of the previous note with all
three primes $5\bmod8$. After renaming, $p$ and $q$ share the
exceptional corner $o$, and $r$ has the other corner. Put
$\rho=(r/p)$. By Theorem C, part 1, $(r/q)=-\rho$ and $\gamma_r$ is
odd. By quadratic reciprocity
$$
 x:=\left(\frac pr\right)^{\gamma_p}\left(\frac qr\right)^{\gamma_q}
   =\rho^{\gamma_p+\gamma_q}(-1)^{\gamma_q}.
$$
For $o=0$ the index rows are, up to overall signs,
$$
 c_p=\sigma_p(s\,m_p,a_p,\rho a_p,-\rho a_p),\quad
 c_q=\sigma_q(s\,m_q,a_q,-\rho a_q,\rho a_q),\quad
 c_r=\sigma_r(a_r,-s\,m_r,x a_r,x a_r).
$$
Orthogonality forces equal exceptional signs $s$ for $p$ and $q$
and $-s$ for $r$.

**Theorem F.** In this case $\tau_p=\tau_q=\tau_r=0$, and:

1. If $\rho=1$ then $\nu(m_r)=\nu(2a_q)$. If $\rho=-1$ then
   $\nu(m_r)=\nu(2a_p)$.
2. If $x=1$ then $\nu(m_p)=\nu(m_q)$. If $x=-1$ then either $m_p$
   and $m_q$ are both odd, or one is $2\bmod4$ and the other
   is divisible by four.

The same holds for $o=1$.

*Proof.* For $o=0$ the coefficients in the first sum of (4) are
$-s\sigma_pm_p$, $-s\sigma_qm_q$ and $\sigma_ra_r(x-1)$. In the
second they are $\sigma_pa_p(\rho-1)$, $-\sigma_qa_q(\rho+1)$ and
$s\sigma_rm_r$. Part 1 is the second sum, with one coefficient zero.
Part 2 is the first sum. For $x=-1$ the third term has valuation
exactly 1, because $a_r$ is odd by Theorem C, part 3. Since
$m_p\equiv m_q\bmod2$, the minimum is either 0, attained at $m_p$ and
$m_q$, or it is 1 and attained at the third term and at exactly one of
$m_p,m_q$. For $o=1$ the rows are
$\sigma_p(a_p,s\,m_p,\rho a_p,\rho a_p)$,
$\sigma_q(a_q,s\,m_q,-\rho a_q,-\rho a_q)$ and
$\sigma_r(-s\,m_r,a_r,x a_r,-x a_r)$. The two sums exchange their
roles and give the same statements. $\square$

Theorem C, part 3, gives $m_r$ even, $a_r$ odd and
$m_p\equiv m_q\bmod2$. Part 1 makes "$m_r$ even" exact: $v(m_r)$
equals one plus the valuation of $a_q$ or of $a_p$, as selected by
$\rho$, while that is below 5.

## 5. What did not give an obstruction

* **The full prime.** At a full prime $\ell$ all four slots are
  ordinary, so (1) of the previous note applies to all six pairs.
  It says that $A_1/A_0$, $1+A_1/A_0$ and $1-A_1/A_0$ are squares
  modulo $\ell$, with quartic characters prescribed by the gcds
  and the sign rule for both residue classes of $\ell$ modulo 8.
  By the Weil bound such residues exist for all
  large $\ell$, so this gives no contradiction by itself.
* **Higher congruences at an intermediate prime.** At $p$ with
  exceptional corner 0, the relation $A_0=A_2-A_1$ refines (1) to
  $\epsilon_1\epsilon_2W_1^{\epsilon_1}W_2^{-\epsilon_2}\equiv1\bmod\pi_p^{2\gamma_p}$
  for an $S$-unit supported on the other two primes. This is a
  height statement of the kind already used in the
  [gap bounds](../three-prime-bound/), not a congruence obstruction.
* **The prime 2.** In both cases, for fixed exponents and sign rows,
  Lemma 5 becomes two 2-adic analytic equations in the unknown
  logarithms $\beta$. In the two cases above every $\beta$ is a unit
  except possibly $\beta_\ell$. Its residue classes beyond the valuation
  are not fixed by any condition used here. Further consequences
  of (4) or of the higher terms of Lemma 5 remain possible.

## 6. Open points

* The obstruction asked for is still open in both cases. The
  configurations of Theorems E and F pass every condition here.
* The exact equations $\sin\theta_0\pm\sin\theta_1=\sin\theta_{2,3}$
  are two analytic conditions on the six exponents $a,m$, which enter
  $\theta_j$ linearly. Combined with 2-adic lower bounds for linear
  forms in logarithms they would give a 2-adic counterpart of the
  existing archimedean height bounds. This was not attempted.
* The groups version of Theorems E and F is not claimed.
