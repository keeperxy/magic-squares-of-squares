# Two simultaneous quartics and the exclusion of denominator five

**Proposed computer-assisted proof, 2026-12-29. AI-generated research, unrefereed.**

**Theorem.** For coprime integers $m,l$ the two quartics
$$
 49(m^2-l^2)^2+14hml(m^2-l^2)-196m^2l^2,
 \qquad h=23,73,
$$
are simultaneously nonzero squares exactly for
$$
             l/m\in\{0,\infty,-4/3,3/4\}.
$$
Equivalently the rational circle points $C+\mathrm iD$ for which
$7\{7(C^2-D^2)+hCD\}$ is a nonzero square for both $h$ are
$$
              \pm1,\qquad \pm(-7-24\mathrm i)/25 .
$$

**Grid consequence.** A primitive magic square of nine distinct
positive squares has no [vertex](common-parts.md#1-statement) of
least denominator five. No assumption on the multiplicity of
five or on the other center primes is needed.

We use [the two real quadratic classes](five-classes.md#square-classes-on-the-rational-circle)
for arbitrary rational circle points. The calculation below is a
descent over a biquadratic field. At its first dyadic place,
a local test detects global divisibility by two. At its second
dyadic place, the same test gives an obstruction.

## 1. Two points and their signs

Set
$$
 A=\sqrt{29},\quad B=\sqrt{221},\quad
 F=\mathbf Q(A,B),\quad H=F(\mathrm i),\quad
 p=23+5A,\quad q=73+5B,\quad P=p/2,\quad Q=q/2 .
$$
Use $r=l/m$ from the real quadratic calculation, with $4\mid l$
and $m$ odd. Write
$$
 t=-\frac{r}{7(1-r^2)},\qquad
 g(t)=(1+196t^2)(1-pt)(1-qt).
$$
Choose a reference value $r_0$ and let $t_0$ be its corresponding
parameter.

| Case | $j$ | $r_0$ | $t_0$ |
|---|---:|---:|---:|
| $5\nmid m+2l$ | 1 | 0 | 0 |
| $5\mid m+2l$ | 13 | $-4/3$ | $-12/49$ |

For $w=p,q$ put
$$
       f_w(r)=(1-r^2)(1-wt)=1-r^2+wr/7 .
$$
The classes of $7f_p,7f_q$ are $7,7$ for $j=1$ and
$-5,-65$ for $j=13$, in their respective quadratic
fields. This also holds at $r_0$. Indeed for $(m,l)=(-3,4)$ the
two factors $7m^2 f_w$ are
$-5(6+A)^2$ and $-65(3+2B/13)^2$.
As $1+196t^2=(1+r^2)^2/(1-r^2)^2$, both $jg(t)$ and $jg(t_0)$
are squares in $F$.

Define
$$
 d=j(PQ+49),\quad c=7j(P-Q),\quad M=d^2+c^2,\quad u=j(P^2+49).
$$
Use the elliptic curve over $F$
$$
 E_j:\quad y^2=x((x-d)^2+c^2).
$$
In the notation of [the common cover](five-classes.md#a-common-elliptic-cover)
these coordinates are $x=X/4, y=Y/8$, with $t=1/s$ when $t\ne0$.
The formulas extend through $t=0$ and give a point $R(t)$ by
$$
 x(t)=u\frac{1-qt}{1-pt},\qquad
 y(t)=\frac{u(P-Q)\sqrt{jg(t)}}{(1-pt)^2}.                        \tag{1}
$$
This follows by substitution. Write $R_0=R(t_0)$.

There are two places $v_1,v_2$ of $F$ over two. Both completions
are the unramified quadratic extension of $\mathbf Q_2$.
Indeed $\omega=(1+A)/2$ satisfies $\omega^2=\omega+7$ and
$221/29\equiv1\bmod64$. Take the signs of $B/A$ at these places
to be $+1,-1$ modulo 32 respectively. In either completion,
$P=9+5\omega$ and $u$ is a unit. Modulo 16 the two values of
$Q$ are $34+5\omega$ and $39-5\omega$. Thus the orders of
$(d,c)$ at $v_1,v_2$ are $(1,0),(0,1)$, with $v_k(2)=1$.

We may choose the sign in (1) so that
$$
               y(t)/y(t_0)\equiv1\pmod4                         \tag{2}
$$
**simultaneously** at both places. In fact, for each $w=p,q$
there is $\eta_w\in\mathbf Q(w)$ with
$\eta_w^2=f_w(r)/f_w(r_0)$. The right hand side is $1\bmod8$
since $r,r_0,t,t_0\in4\mathbf Z_2$ and $w$ is even.
Two is inert in each of these quadratic fields. At its unique
dyadic place, $\eta_w$ is $\pm1\bmod4$ by factoring
$\eta_w^2-1$. Taking $\eta_w\equiv1\bmod4$ there gives this
congruence at both places of $F$. Now the ordinate ratio can be
chosen to be
$$
     \frac{1+r^2}{1+r_0^2}\frac{\eta_q}{\eta_p^3},
$$
proving (2).

## 2. A finite divisibility test

The one computer-assisted input is
$$
 E_j(F)/2E_j(F)\ \longrightarrow E_j(F_{v_1})/2E_j(F_{v_1})\quad\text{is injective for }j=1,13.     \tag{3}
$$
We use the Kummer class
$$
         \delta(S)=[x(S)-d-\mathrm i c],\qquad \delta(O)=1
$$
in $H^\times/H^{\times2}$ or its local counterpart.
Where $\mathrm i$ is absent from the base field, this class has
kernel $2E_j$. Its norm is $[x(S)]$ for $x(S)\ne0$, and $[M]$
at $T=(0,0)$. Where $\mathrm i$ is present, take the pair of
classes for both conjugate roots. At a root where a factor
vanishes, its value is the class of the derivative of the cubic.

For clarity, the chord identity proves multiplicativity by
evaluating the cubic minus the squared line at each root.
For a line through the root, divide out the corresponding
linear factor first. For the kernel assertion over a nonsplit
field, take conjugate square roots $b_1,b_2$ of the two nonreal
factors when $\delta(S)=1$, and $b_0=-y(S)/(b_1 b_2)$.
Then $b_0^2=x(S)$. If $\sigma_1,\sigma_2$ are their first two
elementary symmetric functions, the point
$(x(S)+\sigma_2,-y(S)-\sigma_1\sigma_2)$ doubles to $S$
by the tangent formula. This applies also at $T$.

Run [the certificate](five_dyadic.gp) in a fresh PARI/GP session
(tested with 2.17.3 and 2.19.1) from the repository root with
`gp -fq -s 64M research/hadamard/five_dyadic.gp`.
Check for the final `Certified.` line and no errors. Both twists
should give dimension three and rank three at the first dyadic
place. An [independent certificate](five-injection.md) uses only
the Python standard library for the finite arithmetic. Either
verification suffices for (3).

The GP script runs the following checks.

1. Let $\mathcal S$ be the 22 primes of $H$ above $2,5,7,13,17,29$.
   The script checks that these cover all prime factors of $cM$.
   Away from $\mathcal S$, the order of $x-d-\mathrm i c$ is even.
   At a pole this follows from the curve equation. At a zero
   the other two factors are units since the three roots are
   distinct modulo that prime. The same conclusion holds at $T$.
2. The class number of $H$ is 2304. The primes of $\mathcal S$
   generate the class group, checked by adjoining their class
   vectors to the diagonal relations and taking Hermite normal
   form. Thus a class of even orders outside $\mathcal S$ has
   an $\mathcal S$-unit representative. Use the 26 generators
   from `bnfunits`, reducing exponents in their factorizations
   modulo two. The script runs `bnfcertify` to certify the
   class group and units.
3. At the 14 places of $F$ below $\mathcal S$, compute local
   square classes above the place using valuation parity and
   the quadratic character of the unit part at odd primes.
   At two use valuation parity and the unit group modulo
   $(1+\mathrm i)^5$, with cyclic orders $24,4,2,2,2$.
   This precision suffices by Hensel's lemma.
4. Sample local points until their Kummer images span the
   full local image. Indeed $\dim_{\mathbf F_2} E_j(F_v)/2E_j(F_v)$
   is the dimension of $E_j(F_v)[2]$ plus $[F_v:\mathbf Q_2]$
   at dyadic places, with just the torsion term elsewhere.
   This follows by taking a finite-index open subgroup isomorphic
   to the additive group of the local ring of integers.
   Thus the dimensions are three above two, one above seven,
   and two at the other places, where $\mathrm i$ is present.
   The script reaches each of these dimensions. For the tests
   on ordinates above two it checks unit squares modulo eight in
   $F_v$. Above seven the unit residue lies in $\mathbf F_7$
   and its cube must be one. The script samples on the unscaled
   equation, which changes Kummer representatives by the square four.
5. For each place let $V$ be the matrix of the local images of
   the 26 generators, as columns. If $W$ spans the right kernel
   of the matrix of sampled classes written as rows, impose
   $W^{\mathsf T}Vb=0$ for the coefficient vector $b$. Stack all
   these constraints and take their common kernel.
   In both cases the kernel has dimension three and its image
   at $v_1$ has rank three. Thus a global class trivial at
   $v_1$ is trivial, proving (3).

## 3. Opposite local conclusions on a single formal disk

At each dyadic place use the formal parameter $z=-x/y$ at the
identity, writing $E_n$ for $z\in 2^n\mathcal O$, $n\ge1$.
Doubling gives a bijection $E_n\to E_{n+1}$ and takes $z$ to
$2z\bmod2^{n+2}$. Indeed the integral series is $2z+O(z^3)$
since negation takes $z$ to $-z$. Successive lifting gives the
bijection.

Suppose $S$ has $z\equiv2\bmod4$. From
$x=z^{-2}+2d+O(z^2)$ we obtain
$$
             (x-d-\mathrm i c)z^2\equiv 1+4(d-\mathrm i c)
                  \pmod 8 .                                    \tag{4}
$$
In the dyadic extension containing $\mathrm i$, a unit $1+4w$
is square exactly when the trace of the residue of $w$ from
$\mathbf F_4$ to $\mathbf F_2$ is zero. Indeed any square root
must be $1+2t$ with $t$ integral by comparing the orders of its
sum and difference with one. Then solve $t^2+t=w$ by reduction
and Hensel lifting. The residues of $d-\mathrm i c$ are
$1$ and $1+\omega$ at $v_1,v_2$. Hence $S$ is divisible by two
at $v_1$ and has nontrivial Kummer class at $v_2$.

At $v_2$ this class remains nontrivial even after adding any
local point of two-power order. Here are details accounting for
the possible higher torsion. We have

| $j$ | $d\bmod16$ | $c\bmod16$ | $M\bmod16$ | Square root of $-d-\mathrm i c\bmod8$ |
|---|---|---|---|---|
| 1 | $13\omega+1$ | $6\omega+14$ | $15\omega$ | $1+\omega+\mathrm i$ |
| 13 | $9\omega+13$ | $14\omega+6$ | $7\omega$ | $3+\omega+\mathrm i(1+2\omega)$ |

Thus $\delta(T)=1$ by Hensel lifting. The only other point of
order dividing two is $O$. The cubes of the displayed $M$
are respectively $9+8\omega,1+8\omega\bmod16$.
Consequently $M$ is not a fourth power in $F_{v_2}$.
Indeed the cube of any unit has the form $1+2t$, and
$(1+2t)^4\equiv1+8(t+t^2)\bmod16$ with
$t+t^2\bmod2\in\mathbf F_2$.

For a point of order four the doubling formula gives $x^2=M$,
so its Kummer norm $[x]$ is nontrivial. This also excludes
points of order eight. By contrast $xz^2\equiv1\bmod8$ for
our $S$, so its Kummer norm is trivial. This proves the claimed
obstruction even modulo local two-power torsion.

## 4. Comparing the two places

If $t\ne t_0$, let $h=v_2(t-t_0)\ge2$ in $\mathbf Q$.
The point $G=R(t)-R_0$ has
$$
                 z(G)\equiv 2^h\pmod{2^{h+1}}
$$
at **both** places. Indeed the abscissa difference in (1) is
$2u(P-Q)(t-t_0)/((1-pt)(1-pt_0))$.
By (2) the ordinate sum divided by $2u(P-Q)$ has residue one
since $jg(t_0)\equiv1\bmod2$. The slope $\lambda$ therefore
has $2^h\lambda\equiv1\bmod2$. The input coordinates are
integral, so the chord formulas give $z(G)\lambda\equiv1\bmod2$.

At $v_1$ halve $G$ successively $h-1$ times inside the formal
group. Each step is also possible globally by (3), and the
global half can be made to agree with the desired local half
by adding $T$ if necessary, since $E_j(F_{v_1})[2]=\{O,T\}$.
The last point has $z\equiv2\bmod4$, so it admits one more
global halving by (4) and (3). Thus $G\in 2^h E_j(F)$.

At $v_2$ the unique formal half through $h-1$ such steps has
$z\equiv2\bmod4$. Any other preimage under $[2^{h-1}]$
differs by a local point of two-power order. Section 3 excludes
a further halving of any of them, a contradiction. Hence $t=t_0$.

## 5. The rational points and the grid consequence

For $j=1$ this gives $r=0$. For $j=13$ it gives $r=-4/3$ or
$3/4$, with the second impossible under $4\mid l$, $m$ odd.
Restoring the symmetry $(m,l)\mapsto(-l,m)$ proves the claimed
list, whose entries work by direct substitution. The equivalent
circle statement uses $C+\mathrm iD=(m+\mathrm il)/(m-\mathrm il)$.

Now suppose there is a vertex of denominator five, chosen as
$U=U_s=(-3+4\mathrm i)/5$ by reversing all signs if necessary.
Let $V$ be the vertex with both edge signs reversed.
The [common divisor theorem](common-parts.md#1-statement)
gives $L=7$ since $K_s=-7$ and three is a nonsquare modulo seven.
Following [Schwarz's reduction](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8198429124),
take $C+\mathrm iD=Z_c^{s_c}Z_d^{s_d}$, so that
$U/V=(C+\mathrm iD)^2$. The
[aligned square classes](../aligned-curve/areas.md#1-removing-the-denominators)
give
$$
    \Re(UV)\pm\tfrac12\Im(U/V)
      =\frac{-7(C^2-D^2)-(48\mp25)CD}{25}
      \in-7\mathbf Q^{\times2}.
$$
Thus the circle statement applies. The values $\pm1$ force equal
absolute edge offsets. The remaining values give, in the notation
of [the two conics](common-parts.md#2-denominators-and-a-norm-identity),
$$
      X=\Re(UV)=-7/25,\qquad Y=\Re(U/V)=-527/625 .
$$
The second conic is
$$
  2((1+s_cs_dY)a^2+(1-s_cs_dY)b^2)=1-Y^2 .
$$
Swapping $a,b$ if necessary, take $s_cs_d=1$ in this equation,
since the first conic is symmetric in $a,b$. Put $v=s_as_b\,b/a$.
Eliminating $a^2$ gives
$$
 (1-Y^2)(1+2Xv+v^2)-2(1-X^2)((1+Y)+(1-Y)v^2)
 =-\frac{2304}{9765625}v(13175v+686)=0.
$$
The first root forces $b=0$. The other gives
$a^2=12648^2/179112529$, impossible since the denominator lies
strictly between $13383^2$ and $13384^2$. This finishes the proof.
