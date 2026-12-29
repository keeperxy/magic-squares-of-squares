\\ The rational abscissa image at denominator 89. See eighty-nine-rational.md.
\\ Run from the repository root with gp -fq -s128M research/hadamard/eighty_nine_rational.gp
read("research/prime-vertices/twists.gp");
read("research/prime-vertices/adjacent.gp");
check89(b)=if(!b,error("89 rational verification failed"));

\\ Rational lift on the pure covering. The sign of z is prescribed
\\ even when both roots are possible. Use this same lift above p.
lift89(p,n,r)={
  my(D=c-4*(M/c)*n^4,z,e,m,L0,L1);
  check89(issquare(D+O(p^24),&z));
  z=lift(z); m=if(p==2,8,p^(1+valuation(z,p)));
  if((z-r)%m,z=-z);
  check89((z-r)%m==0);
  e=valuation(z^2-D,p)-valuation(2*z,p);
  check89(e>valuation(2*z,p));
  L0=-4*c*n^2-c+4*n*c;
  L1=a*c*z-c*b*(c+2*n^2*R)+2*n*c*R;
  check89(L0!=0);
  foreach(idealprimedec(K,p),P,
    check89(e*P.e+nfeltval(K,a*c,P)>nfeltval(K,L1,P)+2*nfeltval(K,2,P)));
  L0*L1
};

rational89()={
  my(h=20401,J=-4879,F=64565,locals,N,vals,I,fr,tot);
  M=J^2*(h^2+4*J^2);
  check89(M==(89*J)^2*F);
  c=25789;
  check89(select(l->dualclass(l,M),divisors(vecprod(primefactors(M))))==[1,c,F,1216265]);
  check89(core(c*F)==1216265);
  print("Rational abscissa candidates 1, ",c,", ",F,", 1216265.");
  K=nfinit(y^2+F);
  R=-89*J*Mod(y,K.pol);
  check89(R^2==-M);
  B0=-16376*c-11*R;
  check89(norm(B0)==c*8002257^2);
  a=(1711769967/85380262)*Mod(y,K.pol)+18628656118751/15624587946;
  b=(669224847/3159069694)*Mod(y,K.pol)+689306603797/15624587946;
  check89(a^2-c*b^2==-R);
  N=[2,5,7,17,37,41,89,349];
  check89(primefactors(2*M)==N);
  locals=[[1,3],[1,3],[1,1],[1,136],[4,5],[12,164],[1,35],[1,115]];
  vals=concat([B0,-1],N);
  tot=vector(#vals,j,1);
  for(j=1,#N,
    my(p=N[j],L=lift89(p,locals[j][1],locals[j][2]));
    foreach(idealprimedec(K,p),P,
      for(k=1,#vals,tot[k]*=nfhilbert(K,vals[k],L,P))));
  fr=idealfactor(K,B0);
  for(j=1,matsize(fr)[1],if(!setsearch(N,fr[j,1].p),check89(fr[j,2]%2==0)));
  I=idealfactor(K,idealadd(K,idealadd(K,a,b),1));
  for(j=1,matsize(I)[1],
    my(P=I[j,1],w);
    if(I[j,2]%2==0 || setsearch(N,P.p),next);
    for(k=1,#vals,
      check89(nfeltval(K,vals[k],P,&w)%2==0);
      if(!issquare(nfmodpr(K,w,P)),tot[k]*=-1)));
  check89(tot==concat([-1],vector(1+#N,j,1)));
  print("Products at B0, -1 and S are ",tot,".");
  print("Verified the abscissa image {1, ",F,"}.");
};
iferr(rational89(),E,print(E);quit(1));
quit(0);
