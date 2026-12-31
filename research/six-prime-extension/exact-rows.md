# Exact singleton rows and two full slots in the moving six-prime families

**Proposed results, 2026-12-31. AI-generated and unrefereed.**
These are structural results about the two moving families of
[the six-prime description](../four-prime-curves/six.md#2-statement-for-moving-weights).
They **neither eliminate a family nor bound $e$ uniformly**. See
[the summary](README.md) for what remains open. The proofs are elementary
given the cited proposed results.

## 0. Conventions

Use the slot order, the vertices $s_\pm$, the repeated rows $q$, the
nonnegative normal $c$ with maximum entry one, and the tolerance
$0<\epsilon<1/10$ of the two models (1) and (2) in
[six.md §2](../four-prime-curves/six.md#2-statement-for-moving-weights).
Rows are oriented as in the model. A slot is **fully full** if its entry
has modulus one in all six actual rows. Physical slots are
$a,b$ (corners) and $c=a+b$, $d=a-b$ (edges), with integer offsets
$x_a,x_b,x_c,x_d$ in units where the center is $e^2$, so that every
$e^2\pm x_j$ is a square. For Gaussian integers we write
$X=X_r+\mathrm iX_i$.

Recall the following facts from the cited results. All of them hold above
effective bounds.

* (F1) Each singleton row is within $\epsilon$ of its vertex $s$ and has
  at least three entries of modulus one. Each repeated row has its three
  extreme entries exactly as in $q$, and its omitted entry is strictly
  inside $(-1,1)$. Indeed it is within $4\epsilon\min(t,1-t)$ of $1-2t$
  ([six.md §2](../four-prime-curves/six.md#2-statement-for-moving-weights)).
* (F2) Some singleton omits a **corner**, with odd actual gap
  ([progression theorem](../four-prime-curves/progressions.md)).
* (F3) The exact model normals are effectively bounded. These are the
  [paired weights](../paired-wide/) $c_1=c_2$, $c_3=c_4$ in (1) and the
  [three-weight equality](../four-prime-curves/equality-uniform.md)
  $c_4=0$, $c_1=c_2+c_3$ in (2).

## 1. The singleton rule

**Lemma 1.** Let $s$ be a singleton vertex, $r$ the actual row and
$S=c\cdot s$. Assume $c$ is not an exact model normal (F3). Then $r=s$
exactly when $S=0$. Otherwise $r$ differs from $s$ in exactly one slot
$o$, and
$$
   s_o=\operatorname{sgn}S,\qquad c_o>0,\qquad
   r_o=s_o-S/c_o,\qquad |S|<\epsilon c_o .                     \tag{1}
$$

*Proof.* An entry of modulus one within $\epsilon<2$ of $s_j=\pm1$
equals $s_j$. So $r=s$ outside at most one slot $o$, and
$0=c\cdot r=S+c_o(r_o-s_o)$. If $r_o=s_o$ then $S=0$. Otherwise
$|r_o|<1$ gives $\operatorname{sgn}(s_o-r_o)=s_o$ and
$0<|s_o-r_o|<\epsilon$. If $c_o>0$ this gives (1). If $c_o=0$ then
$S=0$. In the models a zero coefficient can only be $c_4=0$ in (2), and
there $S=0$ for either singleton means $c_1=c_2+c_3$, an exact model
normal. Conversely, if $S=0$ and $r\ne s$, (1) would give $S\ne0$. $\square$

So a singleton can omit only slots where its model sign equals
$\operatorname{sgn}(c\cdot s)$, and its normalized gap is
$|c\cdot s|/c_o$.

**Paired model (1).** Put $\delta_1=c_1-c_2$, $\delta_2=c_3-c_4$. Then
$c\cdot s_\pm=\delta_1\pm\delta_2$, and Lemma 1 gives

| sign | $s_+$ omits | $s_-$ omits |
|---|---|---|
| $>0$ | slot 1 (corner) or 3 (edge) | slot 1 (corner) or 4 (edge) |
| $=0$ | nothing (full) | nothing (full) |
| $<0$ | slot 2 (corner) or 4 (edge) | slot 2 (corner) or 3 (edge) |

Both full means $\delta_1=\delta_2=0$, which (F3) excludes.

**Three-weight model (2).** Here $c_1=1$. Put
$\sigma=c_1-c_2-c_3$. Then $c\cdot s_+=c_4-\sigma$ and
$c\cdot s_-=-\sigma-c_4$. Lemma 1 gives

| range | $s_+$ omits | $s_-$ omits |
|---|---|---|
| $\sigma>c_4$ | slot 1 | slot 1 |
| $\sigma=c_4$ | full | slot 1 |
| $-c_4<\sigma<c_4$ | slot 2 or 3; slot 4 if $\sigma>(1-\epsilon)c_4$ | slot 1; slot 4 if $\sigma<-(1-\epsilon)c_4$ |
| $\sigma=-c_4$ | slot 2 or 3 | full |
| $\sigma<-c_4$ | slot 2 or 3 | slot 2 or 3 |

With $c_4=0$ only the first and last rows occur, together with the
excluded case $\sigma=0$.

## 2. The three-weight family

In (2) the first slot is an edge $E$. The slots $2,3,4$ contain the two
corners and the other edge $E'$ in some order.

**Theorem 2.** Above an effective bound, every grid near model (2)
satisfies the following.

1. $c_1<c_2+c_3+c_4$. Equivalently $h_1<h_2+h_3+h_4$ for the primitive
   integral normal $h$. In particular **$s_+$ is never full**. It omits
   one of the slots $2,3,4$, with normalized gap
   $(c_2+c_3+c_4-c_1)/c_{o_+}$.
2. The pair of omissions $(o_+,o_-)$ is one of
   $$
   (2|3,\ 2|3),\quad(2|3,\ \text{full}),\quad(2|3,\ 1),\quad
   (2|3,\ 4),\quad(4,\ 1),
   $$
   with the ranges of $\sigma$ in the table. Here $2|3$ means
   slot 2 or slot 3, chosen independently in each position. The two
   singletons never both omit slot 4. If one is full the other omits
   slot 2 or 3.
3. Slot 1 is never fully full. The fully full slots are
   $\{2,3,4\}\setminus\{o_+,o_-\}$. There are **one or two** of them.
   If there are two, then $o_+$ is a corner, $o_-$ is full or $1$ or
   equal to $o_+$, and the two fully full slots are **the other corner
   $C'$ and the other edge $E'$**.

*Proof.* (1) If $\sigma\ge c_4$ the table shows that each singleton is
full or omits slot 1, which is an edge. This contradicts (F2).
(2) The remaining rows of the table give exactly this list. Slot 4 is
available to $s_+$ only for $\sigma>(1-\epsilon)c_4>0$, to $s_-$ only for
$\sigma<-(1-\epsilon)c_4<0$, and full $s_-$ means $\sigma=-c_4$.
(3) The repeated rows omit slot 1 by (F1), and their entries in slots
$2,3,4$ have modulus one. Thus a slot in $\{2,3,4\}$ fails to be fully
full only if a singleton omits it. Since $o_+\in\{2,3,4\}$ there are at
most two fully full slots, and at least one. Suppose there are two. Then
$o_-\in\{\text{full},1,o_+\}$, so only $o_+$ can be the corner of (F2).
The fully full slots are then the two slots of $\{2,3,4\}$ other than
the corner $o_+$, namely the other corner and $E'$. $\square$

Part 1 slightly extends the remark in
[arithmetic-outer §3](../four-prime-curves/arithmetic-outer.md#3-specialization-to-six-center-primes)
that only $s_-$ can be full. Part 1 also excludes $s_+$ omitting slot 1,
which was not stated before.

**Corollary (paired family).** In model (1) at most one slot is fully
full above the bound. Slots 3 and 4 are omitted by $q_1$ and $q_2$.
By (F2) some singleton omits slot 1 or slot 2. Hence the factorization
below never applies to the paired family.

## 3. Two fully full slots factor the offsets

This section uses no prime count and no rank assumption. It applies to
any primitive grid. Its center primes split, since a prime
$3\bmod4$ dividing $e$ would divide both roots of every pair
$u^2+v^2=2e^2$. Write $e=\prod p^{k_p}$.

**Theorem 3.** Suppose slots $j\ne l$ have entries of modulus one at
every prime of $e$. Then there are Gaussian integers $g,h$ and signs
$s_j,s_l\in\{\pm1\}$ with the following properties. Put $G=g^4$ and
$H=h^4$.
$$
\begin{aligned}
 s_jx_j+s_lx_l&=2\,G_i H_r,\qquad
 s_jx_j-s_lx_l=2\,G_r H_i,\\
 e&=N(g)N(h),\qquad \gcd(N(g),N(h))=1,\qquad e^2=|G|\,|H| .
\end{aligned}                                                    \tag{2}
$$
Moreover $\gcd(G_r,G_i)=\gcd(H_r,H_i)=1$. No prime of $N(g)$ divides
$G_rG_i$, and no prime of $N(h)$ divides $H_rH_i$. For a proper grid
(distinct entries) $N(g),N(h)>1$.

*Proof.* For an opposite pair $u^2,v^2$ in slot $j$ put
$\alpha_j=((u+v)+\mathrm i(u-v))/2$. Then $N(\alpha_j)=e^2$ and
$\alpha_j^2=uv+\mathrm i x_j$. All roots are odd, so $\alpha_j$ is a
Gaussian integer of odd norm. A modulus-one entry at $p^{k}\parallel e$
means that $\alpha_j$ is divisible by $\pi^{2k}$ and prime to
$\bar\pi$ for one of the two places $\pi,\bar\pi$ above $p$. Hence
$\alpha_j=\varepsilon_j\nu_j^2$ with $\varepsilon_j\in\mu_4$ and
$\nu_j=\prod_p\pi_p^{k_p}$ for suitably chosen places, so $N(\nu_j)=e$.
The same holds for $l$. Let $g$ be the product of the common factors
$\pi_p^{k_p}$ over the primes where $\nu_j,\nu_l$ use the same place,
and $h$ the product of the factors of $\nu_j$ at the other primes. Then
$\nu_j=gh$ and $\nu_l=g\bar h$. With $s_j=\varepsilon_j^2$ and
$s_l=\varepsilon_l^2$,
$$
 x_j=s_j\operatorname{Im}(GH),\qquad x_l=s_l\operatorname{Im}(G\bar H),
$$
and $\operatorname{Im}(GH)\pm\operatorname{Im}(G\bar H)$ expands to (2).
A rational prime dividing $G$ would need both places above one prime, or
a ramified or inert prime. Both are impossible, so $G$ is primitive and
$\gcd(G_r,G_i)=1$. If $\pi^{4k}\parallel G$ then
$2G_r=G+\bar G\equiv\bar G\not\equiv0$ modulo $\pi$, and likewise for
$G_i$. The same holds for $H$. If $N(g)=1$ then $G=1$ and (2) gives
$x_j=\pm x_l$. If $N(h)=1$ then $H=1$, with the same conclusion. Two
offsets equal up to sign give two equal entries $e^2\pm x$. $\square$

**Corollary 4.** In the three-weight family with two fully full slots
(Theorem 2.3), let $C^*=o_+$ be the omitted corner, $C'$ the other corner
and $E'$ the second edge. Then
$$
 \{\,|x_{C'}+x_{E'}|,\ |x_{C'}-x_{E'}|\,\}
   =\{\,2|G_iH_r|,\ 2|G_rH_i|\,\},
$$
and one of $x_{C'}\pm x_{E'}$ equals $\pm x_{C^*}$. Thus the offset of the
omitted corner is twice a product of one coordinate of $G$ and one of
$H$, with $N(g)N(h)=e$. Further, let $p^k\parallel e$ be a singleton
prime omitting $C^*$ with actual gap $\gamma$, an integer with
$0<\gamma<k$. Then $p^{2\gamma}\parallel x_{C^*}$. This whole power divides
the coordinate of $H$ in the product if $p\mid N(g)$, and the coordinate
of $G$ if $p\mid N(h)$.

*Proof.* Among $a,b,c=a+b,d=a-b$ the three slots $C^*,C',E'$ satisfy
$x_{C^*}=\pm x_{C'}\pm x_{E'}$ for one choice of signs. Explicitly,
$c-a=b$, $c-b=a$, $a-d=b$ and $b+d=a$. Now apply (2). At the singleton
prime, $\alpha_{C^*}$ has orders $2k-\gamma$ and $\gamma$ at the two
places. So $\alpha_{C^*}=p^\gamma\alpha'$ with $\alpha'$ prime to one
place and of order $2k-2\gamma$ at the other. Hence
$x_{C^*}=p^{2\gamma}\operatorname{Im}(\alpha'^2)$, and the last factor is
a unit at the first place. The location of the power follows from the
last assertion of Theorem 3. $\square$

## 4. What this does and does not give

* The singleton rule turns the approximate descriptions into a finite
  list of exact row patterns. In both families the normal and all six
  rows are rational functions of $c$, with gaps
  $|c\cdot s|/c_o$ and repeated omissions as in
  [six.md](../four-prime-curves/six.md#2-statement-for-moving-weights).
  This is the bookkeeping that any interpolation or descent argument
  for the moving problem must start from.
* Theorem 2 adds exact inequalities in the three-weight family:
  $c_1<c_2+c_3+c_4$ always, $c_1>c_2+c_3$ when $s_+$ omits slot 4, and
  $c_1<c_2+c_3$ when $s_-$ omits slot 2, 3 or 4. In particular it removes
  the range $\sigma>c_4$, where both singletons omit the edge in slot 1.
* Theorem 3 is a reformulation of the surface over the subgroup of
  squares. It does not lower the dimension. Substituting (2) into the
  remaining square conditions $e^2\pm x$ gives back a double-cover
  description of the same surface, now in two circle parameters that are
  fourth powers. By itself it gives **no height bound**. It is recorded
  because it makes the six-prime support explicit in the factors $G,H$,
  with $N(g)$ and $N(h)$ each close to $e^{1/2}$ in every placement of
  model (2).
