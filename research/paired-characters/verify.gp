\\ PARI/GP >= 2.19.0. See README.md for the descent and the local arguments.
\\ gp -q -f -s 128M research/paired-characters/verify.gp
default(nbthreads, 1);

require(ok, msg) = if(!ok, error(msg));
columns(v) = Mod(matconcat(apply(z -> Col(z), v)), 2);

\\ Coordinates on the product of the square-class groups above p.
local_data(K, primes) = {
  vector(#primes, j,
    my(P = primes[j], pi0 = nfbasistoalg(K, P[2]));
    require(nfeltval(K, pi0, P) == 1, "uniformizer");
    my(id = idealstar(K, idealpow(K, P, 2*(P.e)+1), 1, 2));
    require(vecmax(id.cyc) == 2 && vecsum(id.cyc)-#id.cyc == 1+if(P.p == 2, P.e*P.f, 0), "unit quotient");
    [P, pi0, id])
};

residue(K, places, b) = {
  concat(vector(#places, j,
    my([P, pi0, id] = places[j], v = nfeltval(K, b, P));
    concat([v%2], Vec(ideallog(K, b/pi0^v, id)%2))))
};

\\ The S-class group is trivial except in one case. There its generator
\\ squared times the unique prime over 2 is principal.
global_basis(K, S) = {
  my(su = bnfsunit(K, S), cl = su[5]);
  require(K.tu[1] == 2, "roots of unity");
  my(U = concat([[-1], K.fu, su[1]]));
  if(cl[1] != 1,
    require(cl[1] == 2 && #S == 1, "unexpected S-class group");
    my(I = idealmul(K, idealpow(K, cl[3][1], 2), S[1]));
    my([ex, a] = bnfisprincipal(K, I, 3));
    require(ex == 0*ex && idealhnf(K, a) == idealhnf(K, I), "principal ideal");
    U = concat(U, [nfbasistoalg(K, a)]));
  apply(b -> Mod(b, K.pol), U)
};

\\ Sign of b at the unique root of H in the specified interval.
negative_at(H, b, interval) = {
  my([l, r] = interval, m);
  require(b != 0, "zero element");
  if(poldegree(b) > 0,
    while(!subst(b,x,l) || !subst(b,x,r) || polsturm(b,[l,r]),
      m = (l+r)/2;
      if(subst(H,x,l)*subst(H,x,m) < 0, r = m, l = m)));
  subst(b,x,l) < 0
};

\\ Ordered real roots of f. In the case f = xH, the class at 0 is
\\ determined by the norm. For an irreducible cubic impose square norm.
real_rows(K, alpha, H, intervals, b) = {
  my(p = lift(subst(lift(b), x, modreverse(alpha))));
  my(v = apply(i -> negative_at(H, p, i), intervals), extra = [0]);
  if(poldegree(H) == 3,
    my(n = nfeltnorm(K, b));
    extra = [n < 0, valuation(n,2)%2],
    my(nneg = sum(j=1,#intervals,intervals[j][2] < 0));
    v = concat([v[1..nneg], [vecsum(v)%2], v[nneg+1..#v]]));
  concat([extra, [v[1]], vector((#v-1)/2, j, v[2*j]+v[2*j+1])])
};

\\ A rational abscissa or the monic minimal polynomial of an abscissa.
\\ Each gives a local divisor. Check the ordinate in every completion.
point_class(f, alpha, p, a) = {
  if(type(a) == "t_INT",
    my(y2 = subst(f,x,a));
    if(y2,
      my(v = valuation(y2,p), u = y2/p^v);
      require(v%2 == 0 && if(p == 2, u%8 == 1, kronecker(u,p) == 1),
              "local ordinate"),
      require(a == 0, "unexpected branch point"));
    return(a-alpha));
  require(pollead(a) == 1 && polisirreducible(a), "point polynomial");
  my(L = nfinit(a), y2 = lift(Mod(f,a)));
  require(nfcertify(L) == [] && y2 != 0, "point field");
  my(primes = idealprimedec(L,p));
  for(j=1,#primes,
    require(nfislocalpower(L,primes[j],y2,2), "local extension ordinate"));
  (-1)^poldegree(a)*subst(a,x,alpha)
};

impose(K, f, alpha, places, p, points, M) = {
  my(L = columns(apply(a -> residue(K, places, point_class(f,alpha,p,a)), points)));
  my(g = (poldegree(f)-1)/2, r = #places - (poldegree(f) == 3));
  require(matrank(L) == r + if(p == 2, g, 0), "incomplete local image");
  mattranspose(matker(mattranspose(L)))*M
};

\\ Congruences for a factorization f = hk, optionally with
\\ u^2 = k b^2 - h c^2. The two diagonal Jacobian blocks give the
\\ valuation loss. The data are integers, including in the Hensel check.
torsion_class(K, alpha, places, f, data) = {
  my(n = data[1], h = data[2], k = divrem(f,h)[1]);
  my(loss = valuation(polresultant(h,k),2), a);
  require(pollead(h) == 1 && valuation(f-h*k,2) >= n, "local factor");
  if(#data == 2,
    require(poldegree(h)%2 == 0, "even branch subset");
    a = h-k,
    my([u,b,c] = data[3..5], g = (poldegree(f)-1)/2, e = poldegree(b));
    require(poldegree(h) == 2*e+1 && e < g && poldegree(u) == g &&
            pollead(u) == 1 && pollead(b) == 1 && poldegree(c) < g-e,
            "half degrees");
    require(valuation(u^2-k*b^2+h*c^2,2) >= n, "half equation");
    my(derivs = concat([vector(g,j,2*u*x^(j-1)),
                        vector(e,j,-2*k*b*x^(j-1)),
                        vector(g-e,j,2*h*c*x^(j-1))]));
    my(J = matconcat(apply(d -> Colrev(d,2*g), derivs)));
    loss += valuation(matdet(J),2);
    require(valuation(polresultant(f,u),2) < n-loss &&
            valuation(polresultant(b,u),2) < n-loss, "half coprimality");
    a = (-1)^g*u);
  require(n > 2*loss, "Hensel precision");
  my(z = subst(a,x,alpha));
  for(j=1,#places,
    my(P = places[j][1]);
    require(P.e*(n-loss) > nfeltval(K,z,P)+2*P.e, "square-class precision"));
  residue(K,places,z)
};

\\ The allowed global class space. An empty list skips a local restriction.
descent(name, H, intervals, points2, points5, bound, tors=[]) = {
  my(cubic = poldegree(H) == 3, f = if(cubic,H,x*H));
  require(pollead(H) == 1 && denominator(H) == 1 && polisirreducible(H),
          "monic irreducible integral factor");
  require(polsturm(H) == #intervals, "real root count");
  for(j=1,#intervals,
    my([l,r] = intervals[j]);
    require(l < r && l*r > 0 && (j == 1 || intervals[j-1][2] <= l) &&
            subst(H,x,l)*subst(H,x,r) < 0, "isolating intervals"));
  my([G, alpha] = polredabs(H,1), K = bnfinit(G,1));
  require(subst(H,x,alpha) == 0 && nfcertify(K) == [] && bnfcertify(K),
          "certified field, units and class group");
  my(ix2 = poldisc(f)/K.disc);
  require(issquare(ix2) && ix2 > 0, "order index");
  ix2 /= 2^valuation(ix2,2);
  if(#points5, ix2 /= 5^valuation(ix2,5));
  require(ix2 == 1, "support of the order index");
  my(P2 = idealprimedec(K,2), P5 = if(#points5,idealprimedec(K,5),[]));
  my(U = global_basis(K, concat(P2,P5)), places = local_data(K,P2));
  my(M = columns(apply(b -> residue(K,places,b), U)));
  my(R = columns(apply(b -> real_rows(K,alpha,H,intervals,b), U)));
  if(#points2, R = matconcat([R; impose(K,f,alpha,places,2,points2,M)]));
  if(#points5,
    my(Q = local_data(K,P5), N = columns(apply(b -> residue(K,Q,b), U)));
    R = matconcat([R; impose(K,f,alpha,Q,5,points5,N)]));
  my(C = matker(R), dim = matsize(C)[2]);
  require(dim == bound, "global dimension");
  if(!#tors,
    print(name, "  basis ", #U, "  allowed ", dim);
    return());

  my(W = M*C, T0 = residue(K,places,-alpha));
  my(T = columns(concat([T0], apply(t -> torsion_class(K,alpha,places,f,t), tors))));
  my(B = matconcat([W,T]), t = #P2);
  require(matrank(W) == dim && matrank(T) == t && vecsum(T0) > 0 &&
          matrank(B) == dim+t-1, "intersection with local torsion");
  my(trace0 = -polcoef(H,poldegree(H)-1));
  my(tangent = residue(K,places,1+4*(trace0-alpha)));
  require(matrank(matconcat([B,columns([tangent])])) == dim+t, "tangent class");
  if(#points5,
    require(subst(H,x,0) == 25 && denominator(subst(H,x,2*x-1)/2^8) == 1 &&
            polcoef(H,1)%2 == 0 && tangent == residue(K,places,1-100/alpha),
            "reciprocal chart"));
  print(name, "  basis ", #U, "  allowed ", dim, "  local torsion ", t,
        "  sum ", matrank(B), "  with tangent ", dim+t)
};

\\ Hensel data in the order n, h, then u, b, c for a half.
aligned_data() = {[
  [50, x + 383746614748351,
   x^2 + 124845184953720*x + 873971197602312,
   1, 34971316738052*x + 229701203268344]
]};

mixed_one_data() = {[
  [56, x^2 + 36887910005170954*x + 52781843425634073],
  [56, x^2 + 19682583174957974*x + 58133714773381273]
]};

mixed_three_data() = {[
  [128, x^3 + 219522630804171148430339837811520212534*x^2
            + 196178138416616864577532921572877384057*x,
   x^4 + 42655622811169249375226784154778492172*x^3
       + 38918341437373530155295939367097948950*x^2
       + 27547104532296492409598481581993033612*x
       + 312179541197999099434878131687118729729,
   x + 26008123249154081200195917891881246129,
   270774248070461124802314283110894145708*x^2
       + 103622711548014928242691816101369715992*x
       + 213386305920886125330832281719621221036]
]};

mixed(k, eps) = {
  my(a = eps*polchebyshev(4), b = polchebyshev(k));
  my(F = simplify(((1+a-b)^2+4*(1+a)*(1-b))/if(eps < 0,x^2,1)));
  my(d = poldegree(F));
  if(eps < 0 && k == 1,
    simplify(x^d*subst(F,x,1/(2*x)-1)),
    simplify((x+1)^d*subst(F,x,(x-1)/(x+1))))
};

check_cubic(k) = {
  my(H = x^3 - 4*k*x^2 + 8*(k+1)*x - 16);
  my(iv = if(k == 1, [[1,2]], [[1/2,1],[2,3],[8,9]]));
  descent(Str("Aligned 4,",k), H, iv, [-27], [], 0);
  require(gcd(poldisc(H),15) == 1, "good elliptic reduction");
  my(cards = [p+1+sum(j=0,p-1,kronecker(subst(H,x,j),p)) | p <- [3,5]]);
  require(gcd(cards) == 1, "elliptic torsion");
  print("  Reduction orders ", cards)
};

check_log(f) = {
  my(h = x^3-55*x^2+23*x-1, v = -366*x^2+156*x-6);
  require(poldisc(f)%3 && polisirreducible(Mod(1,3)*h) &&
          Mod(v^2-f,h) == 0 && valuation(v,3) >= 1, "cubic divisor");
  my(L = vector(3,j,trace(Mod(x^(j-1)*v/3,h)/Mod(deriv(f),h))%3));
  require(L == [2,1,1], "logarithm direction")
};

verify() = {
  require(lex(version()[1..3], [2,19,0]) >= 0, "PARI/GP 2.19.0 or newer required for bnfcertify");
  my(H, F = (1-8*x+8*x^2)^2-x/4);
  check_cubic(1);
  check_cubic(3);
  H = simplify(x^4*subst(F,x,4/x));
  descent("Aligned 1,4", H, [[4,5],[5,6],[21,22],[34,35]],
          [], [], 4, aligned_data());
  H = mixed(1,-1);
  descent("Mixed 1,-", H, [[-80,-79],[-2,-1]],
          [-3,4,5,x^2-11*x-5,x^2-10*x-3], [], 2);
  require(subst(x*H,x,1/4) == 1/128^2, "reference point");
  H = mixed(3,-1);
  descent("Mixed 3,-", H, [[-1,-1/2],[-1/4,-1/1000]],
          [1,4,x^2-6*x+1,x^3-21*x^2-125*x-423], [], 2);
  check_log(x*H);
  descent("Mixed 1,+", mixed(1,1), [], [], [-5,-10], 7, mixed_one_data());
  descent("Mixed 3,+", mixed(3,1), [[-135,-134],[-3,-2]],
          [], [0,-10,10,-22], 6, mixed_three_data());
  print("All paired-character calculations verified.")
};

iferr(verify(), err, print(err); quit(1));
