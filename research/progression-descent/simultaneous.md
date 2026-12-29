# Reduction of simultaneous matches to two patterns

**2026-12-29. Proposed AI-generated proof, unrefereed.**
Use the [edge terminology](common-edge.md) in a primitive proper
grid. Write $x,a$ for the smaller corner roots, $b,c$ for the
larger ones, $x,c$ and $a,b$ opposite, $y$ for the midpoint root
of $x,a$, and $e$ for the center root.

**Theorem.** Suppose each smaller corner has two matching edges.
Then the three sides other than $b,c$ are primitive progressions.
At least one diagonal is primitive as well. In particular at one
smaller corner all three incident progressions are primitive.

More precisely, put
$$
 D_x=\gcd(x,c),\qquad D_a=\gcd(a,b),\qquad L=\gcd(b,c).
$$
These are the gcds of the corresponding progressions by oddness
and the midpoint equations. Write
$q=3+2\sqrt2$, $q^i=U_i+V_i\sqrt2$ and
$(1+\sqrt2)^i=A_i+B_i\sqrt2$.
After interchanging the small corners and their opposite corners
if necessary, the match at $a$ joins the two sides. With exponent
$n\ge2$ and a sign $\delta$ it gives
$$
                  c=\delta U_n x+2V_n y .
$$
At $x$ exactly one of the following must hold with $m\ge2$.

1. The two sides match, so $b=\epsilon U_m a+2V_m y$ for
   some sign $\epsilon$. In this case
   $$
     D_x^2\mid U_m,\qquad D_x\mid V_n,\qquad
     D_a^2\mid U_n,\qquad D_a\mid V_m .
   $$
   If $D_x>1$ then $v_2(n)>v_2(m)$, and if $D_a>1$ then
   $v_2(m)>v_2(n)$. Also $L\mid A_g$ for
   $g=\gcd(4m^2-1,4n^2-1)$.
2. The two edges to the large corners match, so
   $b=2V_m e-U_m c$. In this case
   $$
            D_x=1,\qquad D_a^2\mid U_n,\qquad D_a\mid U_m .
   $$
   If $D_a>1$ then $v_2(m)=v_2(n)$. Also $L\mid A_g$ for
   $g=\gcd(m,4n^2-1)$.

These are necessary conditions only. In either pattern $g=1$
forces $L=1$. The [line lifting argument](match-lifting.md)
uses the two patterns as input and excludes both.

## Proof

No corner can have all three edges matching by the
[one-orbit theorem](README.md). A match between the small side and
a diagonal prevents any match at the other small corner by the
[diagonal-match theorem](diagonal-match.md). The
[large-pair theorem](large-pair.md) excludes two matches of the
second kind. The displayed formulas then follow from the unit
relations as in [the common-edge argument](common-edge.md) and
[the large-pair argument](large-pair.md). All exponents exceed
one by the [one-step exclusion](one-step.md).

Matching edges have equal gcds because the unit action and
conjugation are invertible integral maps on the two coefficients.
Those gcds must be one, since a prime of both would divide
three corner roots and hence all roots. This proves the claims
on the three sides and $D_x=1$ in the second pattern.

For a match of sides at $a$, substitution gives
$$
  2a^2+b^2=c^2+x^2+a^2
   =U_n\big[U_n(x^2+2y^2)+4\delta V_n xy\big].
$$
The bracket is a unit at every $p\mid a$ since $x,y$ are
units there and $x^2\equiv2y^2\bmod p$. Indeed the bracket
reduces to $2x^2(U_n+2\delta V_n y/x)$, whose parenthesis
times its sign reversal on the second term is one modulo $p$.
Thus $D_a^2\mid U_n$, and likewise $D_x^2\mid U_m$ for the
first pattern. In that pattern reducing the endpoint formulas
modulo $D_x,D_a$ gives $D_x\mid V_n$, $D_a\mid V_m$.
In the second pattern $D_a\mid e,b$ and $\gcd(D_a,c)=1$,
giving $D_a\mid U_m$. The valuation claims now follow from
the [Pell gcd identities](prime-corner.md#3-removing-the-trace-factors).
In particular both diagonals cannot have gcd greater than one.

Finally $x^2\equiv a^2\equiv y^2\bmod L$, with all three roots
units modulo $L$. Squaring the equation for $c$ gives
$$
   L\mid U_n^2-4V_n^2=-A_{2n-1}A_{2n+1}.
$$
The two odd-index factors are coprime since their indices are
coprime and $A_j\mid V_j$ with $\gcd(V_{2n-1},V_{2n+1})=2$.
Both divide $A_{4n^2-1}$ by odd index multiplication. Thus
$L\mid A_{4n^2-1}$. In the first pattern the same holds with
$m$ replacing $n$. In the second $L\mid V_m$ directly since
$e$ is a unit modulo $L$. Hence $L\mid V_g=2A_g B_g$ in
either case. But $g$ is odd, $B_g\mid B_{4n^2-1}$ and the
latter is coprime to $A_{4n^2-1}$. This proves $L\mid A_g$.
