\\ Exact finite part of the proof in README.md. PARI/GP >= 2.19.0.
\\ Default: k = 3. UNEQUAL_FAMILY=1 covers the full range, rank covers k in {2,3,5}.

default(nbthreads, 1);
certified = Map();

require(ok, msg) = if(!ok, error(msg));

\\ Certify the order and trivial class group. We check the square classes
\\ of the candidate units by an independent rank calculation below.
field_data(f) = {
  my(factors = factor(f)[,1], q = factors[1]);
  for(j = 2, #factors,
    if(poldegree(factors[j]) > poldegree(q), q = factors[j])
  );
  my([p, r] = polredbest(q, 1), K = bnfinit(p));
  require(polisirreducible(p) && subst(f, y, r) == 0, "root field");
  require(K.no == 1 && #nfcertify(K) == 0, "maximal order or class number");
  if(!mapisdefined(certified, p),
    require(bnfcertify(K, 1) == 1, "class group certification");
    mapput(certified, p, 1)
  );
  [K, (1+r)/(1-r)]
};

\\ g is the primitive minimal polynomial of lambda^2. The remaining
\\ factors give squares after passing to X^2 + lambda^2 Y^2.
norm_check(f, K, l) = {
  my(g = minpoly(l^2), h, rest, root, extra = []);
  g /= content(g);
  require(poldegree(g) == poldegree(K.pol) && poldegree(g) > 1, "degree drop");
  h = polresultant(f, (1+y)^2 - x*(1-y)^2, y);
  rest = h \ g;
  require(h == g*rest, "norm polynomial");
  rest /= pollead(rest);
  if(polcoef(rest, 0) == 0, rest = rest \ x);
  require(issquare(rest, &root) && root^2 == rest, "remaining factors");

  my(discr = poldisc(g)/K.disc, bad, common);
  require(discr > 0 && denominator(discr) == 1, "discriminant ratio");
  common = abs(gcd(pollead(g), polcoef(g, 0)));
  require(common == 2^valuation(common, 2), "leading and constant terms");
  bad = factor(discr)[,1];
  for(j = 1, #bad,
    my(p = bad[j]);
    if(p == 2, next);
    require(isprime(p) && pollead(g)%p, "exceptional odd prime");
    my(above = idealprimedec(K,p));
    for(t = 0, p-1,
      if(subst(g, x, -t^2)%p == 0,
        for(pr = 1, #above,
          my(P = above[pr]);
          if(nfeltval(K,l^2+t^2,P) > 0, extra = concat(extra,[P]))
        )
      )
    )
  );
  extra
};

\\ A square class is a valuation bit and a unit modulo squares.
\\ The second argument of nfeltval is stripped with a fixed local
\\ anti-uniformizer. The idealstar modulus is P^(2e+1).
local_class(K, place, a) = {
  my(unit, v = nfeltval(K, a, place[1], &unit));
  concat([v%2], Vec(ideallog(K, unit, place[2])%2))
};

dyadic(K, places, a) = concat([local_class(K, P, a) | P <- places]);

generators(K, S) = {
  my(U = concat([K.tu[2]], K.fu));
  require(#U == K.r1 + K.r2, "unit count");
  for(j = 1, #U, require(idealhnf(K, U[j]) == matid(poldegree(K.pol)), "unit"));
  for(j = 1, #S,
    my(a = nfbasistoalg(K, bnfisprincipal(K, S[j], 3)[2]));
    require(idealhnf(K, a) == idealhnf(K, S[j]), "prime generator");
    U = concat(U, [a])
  );
  U
};

\\ The first two blocks are global classes. Every dyadic place
\\ independently gets the two columns for (-1,0) and (l,l*(1+l)).
comparison(K, l, places, S) = {
  my(U = generators(K, S), d = #U, g = #places);
  my(A = Mod(Mat([dyadic(K, places, a)~ | a <- U]), 2));
  require(matrank(A) == d, "localization of square classes");
  my(T = [[-1,l], [1-l^2,1+l]]);
  my(L = vector(2, b, Mat(vector(2*g, j,
    concat(vector(g, i, local_class(K, places[i],
      if(i == (j+1)\2, T[b][2-j%2], 1))))~
  ))));
  my(M = Mod(matconcat([A,0*A,L[1]; 0*A,A,L[2]]), 2));
  \\ At an odd prime dividing l the second class has even valuation.
  for(j = 1, #S,
    if(S[j][1] != 2 && nfeltval(K, l, S[j]) > 0,
      M = matconcat([M; vector(2*d+2*g, t, t == 2*d-#S+j)])
    )
  );
  M = Mod(M,2);
  require(matrank(M) == 2*d+2*g-2, "independent torsion choices");
  M
};

target(M, a, b) = Mod(concat([a, b, vector(matsize(M)[1]-#a-#b)])~, 2);

\\ One further half, when lambda^2 = 1 mod 4 and the dyadic residue
\\ degrees are even. A^2 + A = 1 mod 8. Either root can be used.
last_pair(K, l, place) = {
  my(P = place[1], s = (l^2-1)/4);
  require(P[3] == 1 && P[4]%2 == 0 && nfeltval(K,s,P) >= 0, "last half");
  my(w = ffprimroot(nfmodpr(K, s, P))^((2^P[4]-1)/3));
  my(a = Mod(nfmodprlift(K, w, P), K.pol));
  for(j = 1, 2, a = 1-a^2);
  require(nfeltval(K, a^2+a-1, P) >= 3, "lift of residue root");
  [local_class(K, place, 1+4*s*a), local_class(K, place, (1+2*a+4*s)/a)]
};

descent(f) = {
  my([K,l] = field_data(f));
  my(extra = norm_check(f, K, l));
  my(primes = idealprimedec(K, 2));
  my(places = [[P, idealstar(K, idealpow(K, P, 2*P[3]+1), 1, 2)] | P <- primes]);
  my(S = Set(concat([primes, extra, Vec(idealfactor(K,l)[,1]), Vec(idealfactor(K,l^2-1)[,1])])));
  my(M = comparison(K, l, places, S));
  my(m = 2, c, a, b, d, pairs);
  for(j = 1, #primes,
    my(P = primes[j], v = nfeltval(K, l, P));
    require(v >= -P[3], "dyadic denominator");
    if(v < 0, m = 3)
  );
  if(m == 3,
    require(Mod(norm(1+16*l^2),8) != 1, "initial valuation two")
  );
  c = 4^(m-1);
  a = dyadic(K, places, 1+c*(1+l^2));
  b = dyadic(K, places, 1+c*l^2);
  d = target(M,a,b);
  if(!#matinverseimage(M,d), return(2));
  require(m == 2 && d == 0*d, "nonzero penultimate class");
  pairs = [last_pair(K,l,P) | P <- places];
  a = concat([q[1] | q <- pairs]);
  b = concat([q[2] | q <- pairs]);
  d = target(M,a,b);
  if(!#matinverseimage(M,d), return(3));

  \\ The only possible global pair, up to torsion, is (1,-1).
  my(realpair = target(M,dyadic(K,places,1),dyadic(K,places,-1)));
  my(cols = matsize(M)[2], H = M[,cols-2*#places+1..cols]);
  require(K.r1 > 0 && #matinverseimage(H,d-realpair), "real obstruction");
  4
};

one_k(k) = {
  my(n = k+1, counts = vector(4));
  for(j = 0, 3,
    forstep(a = -1, 1, 2, forstep(b = -1, 1, 2,
      my(u = a*(1+(j==1)), v = b*(1+(j==2)), w = 1+(j==3), t);
      if(u+v+w == 0,
        require((n*u+w)%32, "zero at one");
        t = 1,
        t = descent(u*y^n + w*y + v)
      );
      counts[t]++
    ))
  );
  require(vecsum(counts) == 16, "case count");
  print("k = ", k, "  direct / first half / next half / real  ", counts)
};

run_proof() = {
  require(lex(version()[1..3], [2,19,0]) >= 0, "PARI/GP 2.19.0 or newer required for bnfcertify");
  my(family = getenv("UNEQUAL_FAMILY"));
  if(family == "1", for(k = 2, 19, one_k(k)),
     family == "rank", foreach([2,3,5], k, one_k(k)),
     one_k(3));
  print("All requested exclusions verified.")
};

iferr(run_proof(), err, print(err); quit(1));
