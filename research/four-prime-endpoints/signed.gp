\\ Run with gp -fq -s 384M research/four-prime-endpoints/signed.gp
\\ Independent proof for the signed-coordinate curves in signed.md.
default(factor_proven, 1);
require(ok,msg) = if(!ok,error(msg));

\\ Build the three points and check their four classes, including T.
signed_model(a,b,n,d) = {
  require(a*b != 0 && gcd(a,b) == 1 && a^2+b^2 == n^2,"circle point");
  require(issquare(n) && issquare((n-a)/(d*n)) && issquare((n+a)/(d*n)),"half angles");
  my(D = n^2+a^2, A = 4*d^2*D, B = 4*d*(3*a*n-2*D), C = 5*n^2+8*a^2-12*a*n);
  my(E = ellinit([0,B,0,A*C,0]));
  my(xs = [A*(n-a)/(d*n), 2*d*D*n/(n+a), 2*d*(n-a)*(3*n-2*a+2*b)]);
  my(P = vector(3,i,[xs[i],ellordinate(E,xs[i])[1]]), classes = concat(xs,[A*C]));
  for(i = 1,3, require(ellisoncurve(E,P[i]),"marked point"));
  for(mask = 1,15,
    require(!issquare(prod(i = 1,4,if(bittest(mask,i-1),classes[i],1))),"square classes")
  );
  [E,P]
}

\\ All of E(Q)_tors injects at good odd primes. A gcd that is
\\ a power of two suffices since the index is already odd.
check_torsion(E) = {
  my(g = 0);
  forprime(q = 3,97,
    if(E.disc % q,
      g = gcd(g,ellcard(E,q));
      if(g == 2^valuation(g,2),return())
    )
  );
  error("torsion check incomplete")
}

\\ Delete projective triples whose linear combination is nonzero
\\ after reduction and multiplication by #E(F_q)/l. On the first
\\ informative reduction, generate only the surviving triples.
certify_index(E,P,l) = {
  my(bad = E.disc*denominator(P), first = 1, left);
  forprime(q = 5,400*l+1000,
    if(bad % q == 0,next);
    my(G = ellinit(E,q), h = ellcard(G));
    if(h % l,next);
    my(U = vector(3,i,ellmul(G,P[i],h/l)));
    if(U == [[0],[0],[0]],next);
    if(first,
      my(keep = List(), W = vector(l,k,ellmul(G,U[3],1-k)));
      for(j = 0,l-1,
        my(S = ellmul(G,U[2],j), V = elladd(G,U[1],S));
        for(k = 0,l-1, if(V == W[k+1],listput(keep,[1,j,k])))
      );
      for(k = 0,l-1, if(U[2] == W[k+1],listput(keep,[0,1,k])));
      if(U[3] == [0],listput(keep,[0,0,1]));
      left = Vec(keep);
      first = 0,
      left = select(c -> elladd(G,ellmul(G,U[1],c[1]),ellmul(G,U[2],c[2])) == ellmul(G,U[3],-c[3]),left)
    );
    if(#left == 0,return(q))
  );
  error("incomplete index check at ",l)
}

certify(p,d,j,z) = {
  require(isprime(p) && p%4 == 1 && (d == 1 || d == 2) && abs(j) == 1,"input");
  my(n = sqrtint(norm(z)));
  my(a = j*if(d == 1,imag(z),real(z)), b = if(d == 1,real(z),imag(z)));
  my(data = signed_model(a,b,n,d), E = data[1], P = data[2]);
  require(n%p == 0 && E.disc%p != 0,"reduction hypothesis");
  setrand(1);
  my(bounds = ellrank(E,0,P));
  require(bounds[2] == 3,"rank upper bound");
  check_torsion(E);
  my(order = ellcard(E,p), primes = factor(order)[,1], last = 0);
  for(i = 1,#primes,
    if(primes[i] != 2, last = max(last,certify_index(E,P,primes[i])))
  );
  print("p = ",p,", n = ",n,", d = ",d,", sign = ",j,", rank <= 3, #E(F_p) = ",order,", last auxiliary prime = ",last);
}

run_proof() = {
  my(inputs = [
    [257,2,-1],[577,1,-1],[617,1,-1],[937,1,-1],[1097,1,1],
    [1193,1,-1],[1201,2,1],[1553,2,-1],[1609,1,1],[1721,1,1],
    [1777,1,1],[1801,1,-1],[1889,1,1],[1913,1,-1],[2089,2,-1],
    [2273,1,-1],[2281,2,1],[2393,1,-1],[2689,2,1],[2857,1,-1],
    [2969,1,1],[3049,1,1],[3137,2,-1],[3217,1,-1],[3257,2,-1],
    [3313,1,-1],[3361,1,1],[3449,1,1],[3529,1,-1],[3761,1,1],
    [4057,2,-1],[4153,1,1],[4201,1,1],[4217,1,1],[4297,1,-1],
    [4409,1,-1],[4457,1,-1],[4481,2,-1],[4513,1,1],[4721,1,-1],
    [4801,1,-1],[4937,1,1],[5209,1,-1],[5297,2,-1],[6121,2,-1],
    [6353,2,-1],[6361,1,-1],[6481,1,-1],[6529,1,-1],[6553,1,-1],
    [6569,2,1],[6689,1,-1],[6841,1,-1],[6857,1,-1],[7129,1,-1],
    [7481,2,-1],[7489,2,-1],[7753,1,1],[7793,1,-1],[7841,1,-1],
    [7993,1,1],[8081,1,1],[8161,1,-1],[8209,1,-1],[8233,2,1],
    [8273,1,1],[8537,1,-1],[8609,1,1],[8713,1,1],[9137,2,-1],
    [9241,2,1],[9337,2,1],[9521,1,-1],[9601,1,-1],[9721,2,1],
    [9769,1,-1]
  ]);
  \\ Data for a two-prime block are [p,q,real,imaginary,d,sign].
  my(blocks = [
    [29,61,13,40,1,-1], [37,53,-19,40,2,-1], [37,61,41,-24,1,-1],
    [29,109,-5,56,1,-1], [53,61,-47,32,1,-1], [29,149,15,64,1,1],
    [29,157,67,-8,1,-1], [29,173,69,16,1,-1], [29,181,-65,32,2,1],
    [37,149,67,-32,2,1], [29,197,-23,72,2,1], [53,109,-41,64,1,-1],
    [61,101,55,56,1,-1], [37,173,-1,80,2,1], [29,229,71,40,1,-1],
    [37,197,85,8,1,1], [53,149,-69,56,1,-1], [29,277,17,88,1,-1],
    [29,293,89,24,1,1], [29,317,-83,48,1,1], [61,157,-19,96,1,-1],
    [53,181,43,88,2,-1], [37,269,47,88,2,-1]
  ]);
  for(i = 1,#blocks,
    my(t = blocks[i], p = t[1], q = t[2], z = t[3]+I*t[4]);
    require(p<q && isprime(q) && p%8 == 5 && q%8 == 5,"two primes");
    require(norm(z) == p*q && imag(z)%8 == 0,"oriented block");
    certify(p,t[5],t[6],z^8)
  );
  for(i = 1,#inputs,
    my(t = inputs[i], g = qfbsolve(Qfb(1,0,1),t[1]));
    my(a = abs(g[1]), b = abs(g[2]));
    certify(t[1],t[2],t[3],(max(a,b)+min(a,b)*I)^8)
  );
  print("Certified ",#inputs," additional single primes and ",#blocks," composite blocks.");
}

iferr(run_proof(), err, print(err); quit(1));
quit(0);
