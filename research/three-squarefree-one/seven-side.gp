\\ Rank bounds over Q(sqrt(26)) and Q(zeta_8) used in the three notes on 7.
\\ Run with gp -q research/three-squarefree-one/seven-side.gp

K = bnfinit(y^2-26, 1);
s = Mod(y, K.pol);
dyadic = idealprimedec(K, 2)[1];
if (bnfcertify(K) != 1, error("uncertified number field"));
if (K.cyc != [2] || bnfisprincipal(K, dyadic, 0) != [1]~, error("class group"));

finite_class(z, P, pi, B) = {
  my(v = nfeltval(K, z, P));
  concat([v], Vec(ideallog(K, z / pi^v, B)))~ * Mod(1, 2)
}

real_class(z, sg) = {
  my(a = polcoef(lift(z), 0), b = sg * polcoef(lift(z), 1));
  [if (a^2 > 26*b^2, a < 0, b < 0)]~ * Mod(1, 2)
}

\\ Return the constraints on the two global classes at one place.
local_constraints(e, U, P) = {
  my(inf = type(P) == "t_INT", pi, B, d, loc, L, M, delta);
  if (inf,
    d = 1;
    loc = z -> real_class(z, P),
    pi = nfbasistoalg(K, idealappr(K, P));
    B = idealstar(K, idealpow(K, P, if(P.p == 2, 2*P[3]+1, 1)), 1, 2);
    d = if(P.p == 2, 2+P[3]*P[4], 2);
    if (#B.cyc+1 != d || nfeltval(K, pi, P) != 1, error("local coordinates"));
    loc = z -> finite_class(z, P, pi, B)
  );
  M = matconcat(apply(loc, U));
  M = matconcat([M, 0*M; 0*M, M]);
  L = matrix(2*d, 0);
  for (i = 1, 3,
    delta = vector(3, j, if (j == i,
      prod(k = 1, 3, if(k == i, 1, e[i]-e[k])), e[i]-e[j]));
    L = matconcat([L, concat(loc(delta[1]), loc(delta[2]))])
  );
  L = matimage(L);
  if (!inf && matsize(L)[2] < d,
    my(bounds = concat(vector(3, i, nfeltval(K, e[i]-e[(i%3)+1], P)), [0]));
    my(u, Z, L1, L2, L3);
    \\ Only witnesses are needed. Stop as soon as the local rank is attained.
    for (k = 0, 70,
      u = if(k < 16 && P.p == 2, 1+2*(k%4)+(k\4)*s, (k%9)+1+(k\9)*s);
      if (P.p == 2 && P[3] == 4, u = 1+sum(j = 1, 8, bittest(k, j-1)*pi^j));
      if (nfeltval(K, u, P), next);
      for (i = 1, 3,
        for (v = vecmin(bounds)-1, vecmax(bounds)+if(P.p == 2, 2*P[3]+1, 1),
          Z = e[i]+pi^v*u;
          if (setsearch(Set(e), Z), next);
          L1 = loc(Z-e[1]); L2 = loc(Z-e[2]); L3 = loc(Z-e[3]);
          if (L1+L2+L3 == 0,
            L = matimage(matconcat([L, concat(L1, L2)]));
            if (matsize(L)[2] >= d, break(3))
          )
        )
      )
    )
  );
  if (matsize(L)[2] != d, error("incomplete image at ", P));
  matker(L~)~ * M
}

rank_bound(r, z0, label, real_places, expected) = {
  my(D = prod(i = 1, 3, z0-r[i]), e = apply(t -> t/D, r), S = [dyadic]);
  my(U, M, bound);
  for (i = 1, 3,
    S = setunion(S, Set(Vec(idealfactor(K, e[i]-e[(i%3)+1])[,1])))
  );
  U = apply(z -> nfbasistoalg(K, nffactorback(K, z)), bnfunits(K, S)[1]);
  if (#U != #S+2, error("S-unit generators"));
  M = matconcat(apply(P -> local_constraints(e, U, P)~, concat(S, real_places)));
  bound = 2*#U-matrank(M)-2;
  print([label, #S, 2*#U, matrank(M), bound]);
  if (bound != expected, error("unexpected rank bound"))
}

rank_bound([-1/7, 22/21, 339/(161+28*s)], 1, 1, [-1, 1], 1);
rank_bound([-1/7, -11/14, 339/(161+28*s)], 1/25, 25, [-1, 1], 1);

\\ The mixed projection in seven-mixed.md.
K = bnfinit(y^4+1, 1);
s = Mod(y, K.pol);
dyadic = idealprimedec(K, 2)[1];
if (bnfcertify(K) != 1 || K.no != 1, error("quartic class number"));
h = s-s^3;
roots4 = [-h, -9-6*h, -9+6*h, -2*s^2/3];
r4 = vector(3, i, 1/(roots4[i+1]-roots4[1]));
rank_bound(r4, 1/(-1/2+h), "mixed", [], 2);
roots4 = [-h, -(3+2*h)/2, -(3-2*h)/2, -4*s^2];
r4 = vector(3, i, 1/(roots4[i+1]-roots4[1]));
rank_bound(r4, 1/(-3+h), "mixed9", [], 2);

\\ The denominator-49 projection in seven-pair.md.
roots4 = [-h, -(3+2*h)/5, -(3-2*h)/5, -10*s^2];
r4 = vector(3, i, 1/(roots4[i+1]-roots4[1]));
rank_bound(r4, 6/(11+6*h), "pair51", [], 3);
