\\ Exact finite part of the proportional-column descent. See descent.md.
default(nbthreads, 1);

require(ok, msg) = if(!ok, error(msg));

\\ Argument 1/y is the original sine. For two odd indices the
\\ Chebyshev polynomials incorporate the signs of the multiples.
odd_polynomial(n,m,sign,den) = {
  y^n - y^n*(polchebyshev(n,1,1/y) + sign*polchebyshev(m,1,1/y))/den
};

\\ Half the numerator of sin(j theta) in the variable tan(theta/2).
sine_half(j) = sum(k=0,j-1,(-1)^k * (binomial(2*j,2*k+1)/2) * y^(2*k+1));
edge_polynomial(n,m) = (1+y^2)^n - sine_half(n) - sine_half(m)*(1+y^2)^(n-m);

\\ For a place v = [P, bid], record valuation parity and the
\\ local unit class modulo the square subgroup.
local_class(K,v,a) = {
  my(unit, w = nfeltval(K,a,v[1],&unit));
  concat([w%2],Vec(ideallog(K,unit,v[2])%2))
};

dyadic(K,V,a) = concat([local_class(K,v,a) | v <- V]);

\\ For a known local square, a finite approximation to a root.
\\ The caller checks the precision of the resulting coordinates.
local_root(K,P,a) = {
  my(e=P[3],w=nfeltval(K,a,P),pi=if(e==1,2,nfbasistoalg(K,P[2])));
  require(w%2==0 && nfeltval(K,pi,P)==1,"valuation or uniformizer");
  my(I=idealpow(K,P,6*e+3),H=idealstar(K,I,2));
  my(logs=ideallog(K,a/pi^w,H),u=1,k,g);
  for(j=1,#logs,
    k=logs[j];
    if(k%2,k+=H.cyc[j]);
    require(k%2==0,"no local root");
    k=k\2;
    g=H.gen[j];
    while(k,
      if(k%2,u=nfeltreduce(K,nfeltmul(K,u,g),I));
      k=k\2;
      if(k,g=nfeltreduce(K,nfeltmul(K,g,g),I))
    )
  );
  pi^(w\2)*nfbasistoalg(K,u)
};

\\ The three roots are 0, -A, -B. For a divisible point of
\\ order two choose a half. Otherwise retain the point itself.
torsion_pair(K,v,roots,j,halve) = {
  my(P=v[1],r=roots[j],d=prod(i=1,3,if(i==j,1,r-roots[i])));
  if(!halve,return(vector(2,i,if(i==j,d,r-roots[i]))));
  my(t=local_root(K,P,d),x=r+t,h=nfeltval(K,t^2-d,P));
  my(w=nfeltval(K,t,P),e=P[3]);
  if(t^2!=d,
    require(h>2*(w+e),"Hensel lift");
    for(i=1,2,
      require(x!=roots[i] && h-w-e>2*e+nfeltval(K,x-roots[i],P),"half-point precision")
    )
  );
  [x,x-roots[2]]
};

\\ Two generators modulo the locally divisible 2-torsion.
local_basis(K,v,A,B) = {
  my(R=[0,-A,-B]);
  my(D=[j | j <- [1,2,3], prod(i=1,3,
     if(i==j,1,local_class(K,v,R[j]-R[i])==0*local_class(K,v,1)))]);
  require(#D!=2,"subgroup of 2-torsion");
  my(i=if(#D==1,D[1],1),j=if(i==1,2,1));
  [torsion_pair(K,v,R,i,#D>0),torsion_pair(K,v,R,j,#D==3)]
};

\\ Class number one is certified separately. The independence
\\ calculation below certifies that these units suffice mod squares.
generators(K,S) = {
  my(U=concat([K.tu[2]],K.fu),a);
  require(#U==K.r1+K.r2,"unit count");
  for(j=1,#U,require(idealhnf(K,U[j])==matid(poldegree(K.pol)),"unit"));
  for(j=1,#S,
    a=nfbasistoalg(K,bnfisprincipal(K,S[j],3)[2]);
    require(idealhnf(K,a)==idealhnf(K,S[j]),"principal prime");
    U=concat(U,[a])
  );
  U
};

descent(f,A) = {
  require(pollead(f)==1 && denominator(f)==1 && polisirreducible(f),"root polynomial");
  my([k,r]=polredbest(f,1),K=bnfinit(k),B=if(A==1,-1/r^2,-r^2));
  require(polisirreducible(k) && subst(f,y,r)==0 && poldegree(k)==poldegree(f),"root field");
  require(K.no==1 && #nfcertify(K)==0,"maximal order and class group");
  require(bnfcertify(K,1)==1,"class number certification");

  my(idx,ratio=poldisc(f)/K.disc);
  require(denominator(ratio)==1 && issquare(ratio,&idx),"order index");
  idx=abs(idx)/2^valuation(idx,2);
  my(bad=factor(idx)[,1]);
  for(i=1,#bad,
    require(isprime(bad[i]) && (bad[i]%8==3 || bad[i]%8==5),"odd index prime")
  );
  my(primes=idealprimedec(K,2),g=#primes);
  my(V=[[P,idealstar(K,idealpow(K,P,2*P[3]+1),1,2)] | P <- primes]);
  my(S=Set(concat([primes,Vec(idealfactor(K,B)[,1]),Vec(idealfactor(K,A-B)[,1])])));
  for(i=1,g,require(nfeltval(K,B,primes[i])>=0,"dyadic integrality"));
  for(i=1,#S,require(S[i][1]==2 || nfeltval(K,B,S[i])==0,"odd unit"));

  my(U=generators(K,S),d=#U);
  my(C=Mod(Mat([dyadic(K,V,a)~ | a <- U]),2));
  require(matrank(C)==d,"global square classes");
  my(T=[local_basis(K,v,A,B) | v <- V]);
  my(L=vector(2,b,Mat(vector(2*g,j,
    concat(vector(g,i,local_class(K,V[i],if(i==(j+1)\2,T[i][2-j%2][b],1))))~
  ))));
  my(M=Mod(matconcat([C,0*C,L[1]; 0*C,C,L[2]]),2));
  for(i=1,#S,
    if(S[i][1]!=2,M=matconcat([M;vector(2*d+2*g,j,j==d-#S+i)]))
  );
  require(matrank(M)==2*d+2*g-2,"local torsion alignment");
  my(target=Mod(concat([dyadic(K,V,1+4*(A+B)),dyadic(K,V,1+4*B),
                 vector(matsize(M)[1]-2*matsize(C)[1])])~,2));
  require(!#matinverseimage(M,target),"last half");
  print("   degree ",poldegree(k),", odd index ",idx,", places ",g,", ranks ",d," ",matrank(M))
};
