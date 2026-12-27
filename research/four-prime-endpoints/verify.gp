\\ Run with gp -fq -s 384M research/four-prime-endpoints/verify.gp
\\ Each input fixes a product of four half phases, up to conjugation
\\ and units. No other center primes are supplied to the computation.
default(factor_proven, 1);

\\ Reject the proposed certificate on any error, also in a batch run.
require(ok, msg) = if(!ok, error(msg));

\\ The two points and the curve in the note, for U = (a + i b)/n.
model(a, b, n) = {
  require(a^2+b^2 == n^2 && gcd(a,b) == 1 && a*b != 0, "circle point");
  my(k = a^2-b^2, m = 9*n^4+16*k^2);
  my(E = ellinit([0,-6*n^2,0,m,0]));
  my(f = t -> (5*n^2+8*t^2-12*n*t)*(n+t)/(n-t));
  my(P = [f(a),2*f(a)*k/b], Q = [f(b),2*f(b)*k/a]);
  require(ellisoncurve(E,P) && ellisoncurve(E,Q), "marked points");
  [E,P,Q]
}

\\ For the odd prime l, eliminate every projective coefficient pair
\\ (1:j) or (0:1) as the residue of a relation modulo l E(Q).
\\ At each good auxiliary prime r, multiplication by #E(F_r)/l
\\ kills l E(F_r). The search bound affects discovery only.
certify_index(E, P, Q, l) = {
  my(left = vector(l+1,j,j-1), bad = E.disc*denominator(P)*denominator(Q));
  forprime(r = 5, 400*l+1000,
    if(bad % r == 0, next);
    my(G = ellinit(E,r), order = ellcard(G));
    if(order % l, next);
    my(U = ellmul(G,P,order/l), V = ellmul(G,Q,order/l));
    left = select(j -> if(j == l, V == [0], elladd(G,U,ellmul(G,V,j)) == [0]), left);
    if(#left == 0, return(r))
  );
  error("incomplete index check at ",l)
}

gaussian_prime(p) = {
  require(isprime(p) && p%4 == 1, "split prime");
  my(t = qfbsolve(Qfb(1,0,1),p));
  abs(t[1])+abs(t[2])*I
}

\\ If z = product pi^(2j), its norm is n^2 and z/n is the desired
\\ product of powers of pi/bar(pi). The selected full prime is p.
certify(z, p) = {
  my(n = sqrtint(norm(z)), data = model(real(z),imag(z),n));
  my(E = data[1], P = data[2], Q = data[3]);
  require(n%p == 0 && E.disc%p != 0, "reduction hypothesis");
  setrand(1);
  my(bounds = ellrank(E,0,[P,Q]));
  require(bounds[2] == 2, "rank upper bound");
  my(order = ellcard(E,p), primes = factor(order)[,1], last = 0);
  for(i = 1, #primes,
    if(primes[i] != 2, last = max(last,certify_index(E,P,Q,primes[i])))
  );
  print("p = ",p,", n = ",n,", rank <= 2, #E(F_p) = ",order,", last auxiliary prime = ",last);
}

run_proof() = {
  my(single = [
    113,593,601,1033,1049,1289,1433,1481,1601,1753,2129,2441,2473,
    2657,2833,3121,3673,3833,4049,4177,4273,4289,4817,5081,5113,
    5233,5393,5737,5881,6449,6521,6761,6793,7121,7393,7577,7817,
    8369,8761,8969,9001,9209,9281,9473,9649
  ]);
  my(double = [29,37,157,197,229,241,277]);
  my(pairs = [[41,1],[197,1],[229,1],[313,1],[601,2],[1193,2],[1601,2],[1913,2],[157,3]]);
  \\ Two primes in one direction. The last two entries give the
  \\ Gaussian factor singled out by quartic matching.
  my(blocks = [
    [29,37,-7,32], [29,53,31,24], [29,101,-25,48],
    [37,109,63,-8], [53,101,-13,72], [29,269,85,-24],
    [53,157,65,64], [61,149,95,8], [53,173,87,40]
  ]);
  for(i = 1, #blocks,
    my(t = blocks[i], p = t[1], q = t[2], z = t[3]+I*t[4]);
    require(p<q && isprime(p) && isprime(q) && p%8 == 5 && q%8 == 5, "two primes");
    require(norm(z) == p*q && imag(z)%8 == 0, "oriented block");
    certify(z^8,p)
  );
  for(i = 1, #single, certify(gaussian_prime(single[i])^8,single[i]));
  for(i = 1, #double, certify(gaussian_prime(double[i])^16,double[i]));
  for(i = 1, #pairs,
    my(w = gaussian_prime(pairs[i][1])^(2*pairs[i][2]));
    certify(gaussian_prime(113)^8*w,113);
    certify(gaussian_prime(113)^8*conj(w),113)
  );
  print("Certified ",#single," single primes, ",#double," squared primes, ",#pairs," pairs in both orientations and ",#blocks," composite blocks.");
}

iferr(run_proof(), err, print(err); quit(1));
quit(0);
