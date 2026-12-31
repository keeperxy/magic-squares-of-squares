\\ The remaining reciprocal fractions, using one coherent square root.
default(nbthreads,1);
default(recover,0);
check(ok,msg)=if(!ok,error(msg));
h=28;m=19;
D=x^2-2;t=Mod(y,y^2-2);
re(a)=polcoef(lift(a),0,y);

\\ The square root series is a polynomial modulo D^m.
rootlift(F,Z)={
  my(Q=lift(Mod(Z,D)));
  check((Q^2-F)%D==0,"initial root");
  for(i=1,m-1,Q+=D^i*lift(Mod((F-Q^2)/D^i,D)/(2*Mod(Q,D))));
  check(denominator(Q)==2^valuation(denominator(Q),2),"denominators");
  check((Q^2-F)%D^m==0,"lift");
  Q
};

\\ Return a small prime where the homogeneous norm quotient has no zero.
witness(N)={
  forprime(q=3,1000,
    if(polcoef(N,2*h-2*m)%q && vecmin(vector(q,j,subst(N,x,j-1)%q)),return(q))
  );
  0
};
certificate(F,d,Q)={
  my(B=vector(h-d+1,i,(Q*x^(i-1))%D^m),L,U,V,P,K,N,w,q);
  L=matrix(2*m,2*h-d+2,i,j,if(j<=h+1,i==j,polcoef(B[j-h-1],i-1)));
  U=matkerint(L*denominator(L));
  V=U*qflll(U,1);
  for(i=1,matsize(V)[2],
    P=Polrev(Vec(V[1..h+1,i]));
    K=Polrev(Vec(V[h+2..2*h-d+2,i]));
    check(denominator([P,K])==1 && poldegree(P)<=h && poldegree(K)<=h-d,"degrees");
    check((P+Q*K)%D^m==0,"vanishing");
    w=sum(j=0,h,(abs(polcoef(P,j))+2*abs(polcoef(K,j)))*2^((j+1)\2));
    if(w>=2^60,next);
    N=(P^2-F*K^2)/D^m;
    check(type(N)=="t_POL" && poldegree(N)<=2*h-2*m && denominator(N)==1,"norm");
    q=witness(N);
    if(q,return([w,q]))
  );
  error("no certificate")
};
small(R,d)={
  my(M,count=0,passed=0);
  forstep(r=1,sqrtint(8192),2,for(s=-64,64,
    if(!s || gcd(r,s)!=1,next);
    M=abs(r^2-2*s^2);
    if(M<119 || M>=4096 || r^2+2*s^2>=3*M,next);
    count++;
    if(issquare(s^(2*d)*subst(R,x,r/s)),passed++)
  ));
  check(count==2000 && passed==0,"small parameters");
  [count,passed]
};
verify(n)={
  my(d=2*n-1,C=re((1+t)*(x+t)^(2*n)));
  my(H=(3*D^(2*n)+re((1+t)^2*(x+t)^(4*n)))/(2*(x^2+2)));
  my(R=(H-D^d)/2,S=(H+D^d)/4);
  check(type(H)=="t_POL" && denominator([R,S])==1 && poldegree(H)==2*d,"model");
  print(n," ",certificate(R,d,rootlift(R,C/(2*x)))," ",certificate(S,d,rootlift(S,C/4))," ",small(R,d))
};
forstep(n=3,7,2,verify(n));
print("all checks passed")
