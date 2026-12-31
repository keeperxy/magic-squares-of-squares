\\ Finite check for README.md, section 4.
\\
\\ On y^2 = x^3 - x write R_k(s) for the abscissa of [k]P as a rational
\\ function of s = x(P).  For every set {a,b,c} of three distinct indices
\\ in 1..5 and every choice of the middle index b, list the rational
\\ roots s of  R_a(s) + R_c(s) = 2 R_b(s).
\\
\\ Expected: 30 equations, and the only rational roots are s = -1, 0, 1,
\\ the abscissas of the points of order two.
\\
\\ Run:  gp -q check.gp

w = 4*(s^3 - s);

\\ psi_k = g_k for odd k and psi_k = 2*y*g_k for even k.
g = vector(6);
g[1] = 1; g[2] = 1;
g[3] = 3*s^4 - 6*s^2 - 1;
g[4] = 2*(s^6 - 5*s^4 - 5*s^2 + 1);
\\ psi_5 = psi_4 psi_2^3 - psi_1 psi_3^3
g[5] = w^2*g[4]*g[2]^3 - g[1]*g[3]^3;
\\ 2y psi_6 = psi_3 (psi_5 psi_2^2 - psi_1 psi_4^2)
g[6] = g[3]*(g[5]*g[2]^2 - g[1]*g[4]^2);

\\ x([k]P) = x - psi_{k-1} psi_{k+1} / psi_k^2
R = vector(5);
R[1] = s;
{
for (k = 2, 5,
  if (k % 2,
    R[k] = s - w*g[k-1]*g[k+1]/g[k]^2,
    R[k] = s - g[k-1]*g[k+1]/(w*g[k]^2)));
}

\\ Compare with PARI's group law on the twist d*y^2 = x^3 - x through
\\ (s0, 1), at 60 rational points.  Both sides are rational functions
\\ of degree at most 25, so agreement at more than 50 points where
\\ both are finite proves the five identities.
ok = 1; pts = 0;
{
for (j = 1, 60,
  my(s0 = 2 + j/7, d0 = s0^3 - s0, E0 = ellinit([-d0^2, 0]), P = [d0*s0, d0^2]);
  pts++;
  for (k = 1, 5,
    my(Q = ellmul(E0, P, k));
    if (#Q != 2 || Q[1]/d0 != subst(R[k], s, s0), ok = 0; print("MISMATCH at k = ", k, ", s = ", s0))));
}
for (k = 1, 5, if (poldegree(numerator(R[k])) != k^2, ok = 0; print("unexpected degree at k = ", k)));
print("multiplication maps R_1..R_5 agree with the group law at ", pts, " points");

count = 0; other = 0;
{
for (a = 1, 5, for (c = a+1, 5, for (b = 1, 5,
  if (b == a || b == c, next);
  my(F = numerator(R[a] + R[c] - 2*R[b]), rts);
  F = F/content(F);
  rts = Vec(nfroots(, F));
  count++;
  for (i = 1, #rts, if (rts[i] != 0 && rts[i] != 1 && rts[i] != -1, other++));
  print("indices ", [a, b, c], " (middle ", b, "): degree ", poldegree(F),
        ", rational roots ", rts))));
}
print(count, " equations, ", other, " rational roots outside {-1, 0, 1}");
print(if (ok && count == 30 && other == 0, "PASS", "FAIL"));
quit
