\\ Exact arithmetic for the split aligned determinant.
\\ Use PARI/GP 2.19.1 with gp -fq -s 384M research/hadamard/aligned.gp
default(nbthreads, 1);
default(factor_proven, 1);
require(ok,msg) = if(!ok,error(msg));

\\ The sign is -1 in all nine certificates.
model(z,s) = {
  my(n=norm(z)^4, x=real(z^4), y=imag(z^4), a=real(z^8), b=imag(z^8));
  my(k=a^2-b^2, c=3*n-2*(a-s*b), d=5*n^2+8*s*a*b);
  my(E=ellinit([-4*k^2*d,0]), xp=-4*k^2/n, xq=-4*k*c*x^2/(x+s*y)^2);
  my(P=[xp, -xp*(4*a*b+s*n^2)/sqrtint(n)], Q=[xq,xq*k*sqrtint(n)/(x*(x+s*y))]);
  require(ellisoncurve(E,P) && ellisoncurve(E,Q), "point");
  for(mask=1,7,
    require(!issquare(prod(i=1,3,if(bittest(mask,i-1),[xp,xq,E.a4][i],1))), "class")
  );
  [E,P,Q]
}

\\ Discard possible relations modulo l E(Q) by reducing to good primes.
odd_index(E,P,Q,l) = {
  my(left=vector(l+1,j,j-1), skip=E.disc*denominator(P)*denominator(Q));
  forprime(q=5,400*l+1000,
    if(skip%q == 0,next);
    my(F=ellinit(E,q), m=ellcard(F));
    if(m%l,next);
    my(A=ellmul(F,P,m/l), B=ellmul(F,Q,m/l));
    left=select(j->if(j==l,B==[0],elladd(F,A,ellmul(F,B,j))==[0]),left);
    if(!#left,return(q))
  );
  error("index check incomplete for ",l)
}

certify(z,p) = {
  my(m=model(z,-1), E=m[1], P=m[2], Q=m[3], last=0);
  require(isprime(p) && norm(z)%p==0 && E.disc%p && E.disc%3,"good reduction");
  require(ellcard(E,3)==4 && denominator(P)%p==0, "torsion and first reduction");
  require(denominator(Q)%p && Q[2]%p==0, "second reduction");
  setrand(1);
  my(r=ellrank(E,0,[P,Q]));
  require(r[2]==2,"rank bound");
  my(order=ellcard(E,p), primes=factor(order)[,1]);
  for(i=1,#primes,
    if(primes[i]!=2,last=max(last,odd_index(E,P,Q,primes[i])))
  );
  print("B = ",norm(z),", p = ",p,", rank <= 2, order = ",order,", last auxiliary prime = ",last);
}

run() = {
  require(lex(version(),[2,19,1])>=0,"use PARI/GP 2.19.1 or later");
  my(Z=[49+40*I,39+56*I,63+40*I,75+8*I,67+40*I,79+56*I,81+56*I,59+16*I,51+64*I]);
  for(i=1,#Z,
    my(z=Z[i], f=factor(norm(z)));
    require(imag(z)%8==0 && gcd(real(z),imag(z))==1, "Gaussian block");
    certify(z,f[1,1])
  );
  print("Certified ",#Z," aligned obstructions.");
}

iferr(run(),err,print(err);quit(1));
quit(0);
