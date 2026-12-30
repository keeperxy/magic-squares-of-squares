# Reading a local half by omitting one place

**Proposed proof, 2026-12-29. AI-generated research, unrefereed.**

The following observation complements the ordinary Cassels pairing
test. It applies even when the class used for testing has no local
point at the distinguished place. In some cases this makes it
possible to work only with conics over quadratic extensions.

## 1. Statement

Let $E$ be an elliptic curve over a number field $F$, and fix a place
$w$. Use the Kummer map $\delta_m:E(F)\to H^1(F,E[m])$ and its
local versions. Denote the local cup pairing from the Weil pairing
on $E[m]$ by $\langle\ ,\ \rangle_{m,v}$, with values in
$\frac1m\mathbf Z/\mathbf Z$ via the local invariant. In the case
$m=2$ we also use the multiplicative convention
$(s,t)_v=(-1)^{2\langle s,t\rangle_{2,v}}$.

Take a class $h\in H^1(F,E[2])$ whose two-covering $C\to E$ has
a point $P_v$ at every $v\ne w$. Assume we have a two-covering
$\pi:D\to C$ defined over $F$, so its composition with $C\to E$
is a four-covering. Write $c_v=\delta_\pi(P_v)$ for the class of
the fiber in $H^1(F_v,E[2])$.

**Lemma.** Let $P\in E(F)$ satisfy $P=2Q$ over $F_w$, and write
$\eta=\delta_2(P)$. Then
$$
           (h_w,\delta_2(Q))_w
                     =\prod_{v\ne w}(c_v,\eta_v)_v .          \tag{1}
$$
This holds for any choice of $Q$. In particular the product on
the right can be used to test a proposed local half. Only the
two-covering of $h$ needs a further covering defined globally.

## 2. Proof

Let $H\in H^1(F,E[4])$ be the class of the four-covering.
Write $\iota:E[2]\to E[4]$ for inclusion and
$p:E[4]\to E[2]$ for multiplication by two. They are adjoint
for the Weil pairings, and $p_*H=h$. For $v\ne w$ write $X_v$
for the image of $P_v$ on $E$. We have
$$
           H_v=\delta_4(X_v)+\iota_*c_v .                     \tag{2}
$$
For example, trivialize the covering chain geometrically as
$E\xrightarrow{2} E\xrightarrow{2} E$ and choose a preimage of
$P_v$ in $D$. Its untwisted Galois differences represent
$\delta_4(X_v)$, and the Galois differences in the torsor represent
$c_v$. They differ by the twist $H_v$. Either sign for the
two-torsion term is the same. We use the sign convention that a
four-covering with a rational point over $X$ represents
$\delta_4(X)$.

Apply global reciprocity to the cup product of $H$ and
$\delta_4(P)$. Away from $w$, the first term of (2) contributes
zero by the isotropy of the local Kummer image under the Weil
cup pairing. The second contributes
$\langle c_v,\eta_v\rangle_{2,v}$ by adjointness. At $w$,
$\delta_4(P)=\iota_*\delta_2(Q)$, so the contribution is
$\langle h_w,\delta_2(Q)\rangle_{2,w}$. Their sum is zero.
This proves (1).

## 3. Evaluating the products

For the Hilbert symbol description use Fisher, Schaefer and Stoll,
[The Yoga of the Cassels–Tate Pairing, §4, Corollary 5.9 and Lemma 6.1](https://www.mathe2.uni-bayreuth.de/stoll/papers/yoga.pdf#page=5).
These local statements apply place by place. Equation (1) does
not apply their Theorem 6.3 to a class outside the Selmer group.

Here are details on the normalization of the tangent forms. Write
$E$ geometrically as $y^2=\prod_{i=0}^2(x-e_i)$. A two-covering
identified by a norm-one square class has coordinates
$z_0,z_1,z_2,t$ with $h_i z_i^2+e_i t^2$ independent of $i$.
The $e_i,h_i,z_i$ are permuted together by Galois. For each $i$
take a tangent $L_i$ at a rational point of the conic omitting
$z_i$ over $F(e_i)$, compatibly under Galois. In the notation
of §4 of the reference one may use
$$
              f_i=L_jL_k/L_*^2,\qquad \{i,j,k\}=\{0,1,2\},
$$
where $L_*$ is a common nonzero linear section over $F$.
Their product is a square. Modulo squares the $f_i$ equal the
$L_i$ multiplied by a common factor, which cancels against
a norm-one class in the product of Hilbert symbols.

Indeed the hyperplane of $L_j$ cuts twice a fiber $D_j$ of the
projection omitting $z_j$. This has the form $P+\iota_jP$ up to
linear equivalence, where $\iota_j$ negates $z_j$. The half-divisor
of $f_i$ thus has class $D_j-D_k$, corresponding to translation
by $T_i=(e_i,0)$ since $\iota_j\iota_k$ is this translation.
For the last fact, the deck transformations of the map to $E$
are the translations by two-torsion. On the untwisted doubling
cover a square root of $x(2P)-e_i$ is
$$
      \frac{u^2-c}{2y(P)},\qquad
      u=x(P)-e_i,\qquad c=(e_i-e_j)(e_i-e_k).
$$
It is fixed under translation by $T_i$, which sends
$(u,y)$ to $(c/u,-cy/u^2)$. The only nonidentity deck
transformation fixing that root flips the other two signs.
This proves the divisor condition. The square roots of these
three $f_i$, with their product prescribed, give the required
two-covering $D\to C$ by §4 of the reference.

In particular, for a hidden class $\eta$ with no convenient
global tangents of its own, one can test $\delta_2(Q)$ using
the tangents for $h$. In the other direction, if one has
tangents for $\eta$ instead, (2) applied to any global $P$ of
class $\eta$ shows directly that the product of all local
tangent evaluations against $h$ equals the left side of (1)
when the fiber at $w$ is taken over a point of the covering
mapping to the origin. Explicitly, the lifted class differs
from $\delta_4(P)$ by an included global two-class. Pair this
two-class with $h$ and apply reciprocity. Away from $w$ the
differences of the local halves pair trivially with $h_v$
since it is locally Kummer there.

For precision in this last argument, let $H_\eta=\delta_4(P)+\iota_*b$
and let $c_v$ now denote the fiber classes for $H_\eta$. Since
$\delta_2(X_v)=\delta_2(P)$, choose $Q_v$ with $2Q_v=X_v-P$.
Then $b_v-c_v-\delta_2(Q_v)\in\ker\iota_*$ by (2). The kernel
is the Kummer image of local rational two-torsion by the exact
sequence of $\iota,p$. Its pairing with $h_v$ is zero by
adjointness when $h$ has a lift as above. Even without that lift
the assertion holds if every local two-torsion point at $w$ is
global, by applying reciprocity to its two-Kummer class against
$h$. This justifies the comparison including the ambiguity of
local halves.
