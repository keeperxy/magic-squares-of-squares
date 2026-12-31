\\ Denominator 41, both branches. Run from the repository root.
default(recover,0);
read("research/prime-vertices/descent.gp");
read("research/prime-vertices/adjacent.gp");
read("research/prime-vertices/twists.gp");

{setup41()=
  my(p=41,A=9,B=40,J=A^2-B^2,h=p^2-4*A*B,g=-p^2-4*A*B,
     V=candidates(p,J,h),W=candidates(p,J,g),C=J^2*(h^2+4*J^2),
     L=primefactors(C),t=-B/A,X=J/p^2,rho=(1-2*X^2)/(2*X^3));
  require(isprime(p) && Mod(2,p)^10==-1 && J==-1519 && A^2+B^2==p^2,"circle");
  kernel(p,A,B,J);
  require(V==[221,205,[1,-1271]] && W==[11285,41,[1,41,-5735,-235135]],"candidates");
  require(select(l->compatible(1,l,p,J,h,g),W[3])==[1] &&
          select(l->compatible(-1271,l,p,J,h,g),W[3])==[-235135],"matched pairs");
  require(C%8==5 && select(c->dualclass(c,C),divisors(prod(i=1,#L,L[i])))==[1,221],"rational descent");
  initfield(J,h,221,205);
  require(ps==[2,5,7,13,17,31,41] && #GF==13 && #G==19,"square classes");
  a41=embed(alpha)+r; b41=(1+a41)/(1-a41); pi41=a41-1; om41=(1+radK)/2;
  require(J*(a41-1/a41)==h+205*radK && b41-1/b41==embed(2*h/J-2*alpha),"roots");
  require(issquare(1+t^2) && !nfeltissquare(F,-1271) &&
          nfeltissquare(F,-1271*(1-t^2+2*alpha*t)),"second reference");
  require(valuation(rho,p)==2 && !issquare((1-X^2)/(1+2*X*rho+rho^2)),"reference exclusions");
  print("Compatible pairs (1,1), (-1271,-235135). Rational dual classes 1,221.")
}
setup41();

elt41(v)=v[1]+v[2]*radK+r*(v[3]+v[4]*radK);
ord41(P,t)=nfeltval(K,t,P);
rep41(k)=sum(l=0,3,((k>>(2*l))%4)*[1,pi41,om41,om41*pi41][l+1]);

\\ Completeness follows from the dimension sum of the paired local images.
{bound41(t,d)=
  my(a=a41,b=b41,pi=pi41,j=denominator(t)^2*(t-a)*(t-b),U=j*(b-a)/pi^2,
     x0=j*(a^2+1)*(t-b)/(pi^2*(t-a)),A=[stack(negative,positive),matrix(0,#G)],
     D=idealfactor(K,d),M,N);
  require(sunit(K,U) && nfeltissquare(K,x0*(x0^2-2*U*x0+2*U^2)),"reference point");
  for(i=1,matsize(D)[1],require(setsearch(ps,D[i,1].p)||D[i,2]%2==0,"test support"));
  foreach(PK,P,
    my(L=localdata(K,P),V=classes(K,L,G),T);
    if(P.p==2,
      require(P.e==2 && P.f==2 && ord41(P,pi)==1 && ord41(P,U)==-1,"dyadic data");
      require(ord41(P,x0)==0 && ord41(P,3*x0^2-4*U*x0+2*U^2)==0,"reference slope");
      my(X=concat([x0],apply(rep41,[71,80,151])));
      foreach(X,xv,
        my(y2=xv*(xv^2-2*U*xv+2*U^2));
        require(y2!=0 && image(K,L,y2)==0,"dyadic point"));
      T=[classes(K,L,concat([2*U^2],X)),Mat(image(K,L,-4*U^2))];
      require(matrank(T[1])==5 && matrank(T[2])==1 && image(K,L,d)==0,"dyadic images"),
      T=oddimages(L,U);
      require(matrank(T[1])+matrank(T[2])==2,"odd images"));
    for(k=1,2,
      if(matrank(T[k])==matsize(V)[1],next);
      my(Z=matker(T[k]~)~);
      if(k==2,require(Z*image(K,L,d)==0,"opposite test"));
      A[k]=stack(A[k],Z*V)));
  my(dims=apply(M->#G-matrank(M),A));
  require(dims==[3,2],"abscissa bound");
  print("t0 = ",t,", abscissa dimensions ",dims);
  U
}

\\ Local square test for C + E*i. Certify an approximation to sqrt(N)
\\ sufficiently precise to recover the square class of (C + sqrt(N))/2.
{dyadic41(C,E,N)=
  my(P=idealprimedec(K,2)[1],L=localdata(K,P),n=ord41(P,N),v=N/pi41^n,s,loss);
  require(n%2==0 && image(K,L,-1)!=0,"local quadratic field");
  for(k=0,255,s=rep41(k);if(ord41(P,s^2-v)>4,break));
  require(ord41(P,s^2-v)>4,"Hensel start");
  for(k=1,3,s=(s+v/s)/2);
  s*=pi41^(n/2);
  loss=ord41(P,s^2-N)-ord41(P,2*s);
  require(loss>max(ord41(P,C+s),ord41(P,C-s))+4,"dyadic precision");
  require(image(K,L,(C+s)/2)==0 || image(K,L,(C-s)/2)==0,"dyadic lift")
}

\\ Exact signs at the four real embeddings using rational root isolation.
{sign41(v)=
  my(f=lift(v),B=221*205^2,A=sqrtint(B\2),I=[[-B,-A],[-A,0],[0,A],[A,B]]);
  require(v!=0,"nonzero real value");
  vector(4,i,
    my(l=I[i][1],h=I[i][2],m);
    require(polsturm(Kpol,[l,h])==1,"real embedding");
    while(!subst(f,z,l)||!subst(f,z,h)||polsturm(f,[l,h]),
      m=(l+h)/2;
      if(polsturm(Kpol,[l,m]),h=m,l=m));
    sign(subst(f,z,l)))
}
{real41(C,E,N,d,L,T)=
  my(S=sign41(d),R=1);
  foreach([L,T],p,
    my(q=p[1]*C-p[2]*E,D=sign41(q^2-N*p[1]^2),X=sign41(p[1]),Y=sign41(q));
    for(i=1,4,if(S[i]<0,R*=if(D[i]<0,X[i],Y[i]))));
  R
}

\\ Odd lifts as in research/hadamard/eighty_nine.gp, including at square d.
val41(P,t)={
 my(y,h=nfeltval(K,t,P,&y));[h%2,1-issquare(nfmodpr(K,y,P))]
};
square41(P,t)=val41(P,t)==[0,0];
root41(P,v)={
 my(g=nfbasistoalg(K,P[2]),n=ord41(P,v),a=v/g^n,t);
 require(n%2==0 && ord41(P,g)==1 && square41(P,v),"odd square root");
 t=nfbasistoalg(K,nfmodprlift(K,sqrt(nfmodpr(K,a,P)),P));
 for(j=1,7,t-=g^j*nfbasistoalg(K,nfmodprlift(K,nfmodpr(K,(t^2-a)/(2*t*g^j),P),P)));
 require(ord41(P,t^2-a)>=8,"residual");
 g^(n/2)*t
};
eval41(P,V)={
 my(t=vecsum(V));
 require(ord41(P,t)-vecmin(apply(y->ord41(P,y),V))<8,"relative precision");
 t
};

\\ Tangents at an odd place of the cyclic quartic.
mixedtry(P,C,E,N,U,z0,w0)={
 my(x=N*z0^2-U*w0^2,y=-U*w0^2,A=(x*C+y*E)/N,B=(y*C-x*E)/N,t=A^2+B^2);
 if(!B||!t||!square41(P,t),return([]));
 my(s=root41(P,t),v=if(ord41(P,A+s)<=ord41(P,A-s),s,-s),h=(A+v)/2);
 require(ord41(P,h)==min(ord41(P,A),ord41(P,v)),"unit accuracy");
 if(!square41(P,h),h=-B^2/(4*h));
 if(!square41(P,h),return([]));
 my(l=root41(P,h));
 [l,B/(2*l),z0,w0]
};
{odd41(P,C,E,N,U,d,L,T)=
  my(V=mixedtry(P,C,E,N,U,1,0));
  if(!#V,V=mixedtry(P,C,E,N,U,0,1));
  if(!#V,
    my(g=nfbasistoalg(K,P[2]),k=(ord41(P,U)-ord41(P,N))\2);
    require(ord41(P,g)==1,"uniformizer");
    for(j=1,50,V=mixedtry(P,C,E,N,U,j*g^k,1);if(#V,break)));
  require(#V==4,"odd lift");
  my(l=eval41(P,vector(4,j,V[j]*L[j])),m=eval41(P,vector(4,j,V[j]*T[j])));
  nfhilbert(K,d,l*m,P)
}
{mixed41(g,U,d,X,Y)=
  my(C=7*g,E=g*(5+radK)/2,N=C^2+E^2,L,T,S=Map(),A=1,B=1,R);
  X[2]/=g;Y[1]*=g;
  require(X[1]^2-N*X[2]^2==-E*U*X[3]^2 && X[3]!=0,"first conic");
  require(Y[1]^2-2*N*Y[2]^2==(C-E)*N*Y[3]^2 && Y[3]!=0,"second conic");
  L=[X[1],(C*X[1]-N*X[2])/E,0,U*X[3]];
  T=[Y[1],(-(C+E)*Y[1]-2*N*Y[2])/(C-E),-N*Y[3],0];
  R=real41(C,E,N,d,L,T);
  dyadic41(C,E,N);
  foreach([2,U,C,E,N],v,
    foreach(Vec(idealfactor(K,v)[,1]),P,
      my(I=idealhnf(K,P));if(mapisdefined(S,I),next);mapput(S,I,1);
      if(P.p!=2,A*=odd41(P,C,E,N,U,d,L,T))));
  foreach([L,T],V,
    my(I=idealhnf(K,V[1]));
    for(j=2,4,if(V[j],I=idealadd(K,I,V[j])));
    my(D=idealfactor(K,I));
    for(j=1,matsize(D)[1],
      my(P=D[j,1]);
      if(D[j,2]%2==0||mapisdefined(S,idealhnf(K,P)),next);
      require(ord41(P,d)%2==0,"unramified test");
      if(!square41(P,d),B=-B)));
  print("Exceptional odd places ",A,", exterior ",B,", real ",R,", pairing ",A*B*R);
  require(A*B*R==-1,"mixed pairing")
}

dm=elt41([-1804,0,2911,45]);
gm=elt41([-12075/2,1225/2,-7063,266]);
Um=bound41(0,dm);
{Xm=apply(elt41,[
  [6403509255/2,-61389585/2,4119350697/2,-115041255/2],
  [-575387615/2,19070845/2,-245985373,6237432],
  [5607654,-346092,-3919447,269409]]);}
{Ym=apply(elt41,[
  [102296480,37629,17711757/2,11689573/2],
  [-581367/2,1142565/2,5113238,-71685],
  [6647/2,-1589/2,-18357/2,261/2]]);}
mixed41(gm,Um,dm,Xm,Ym);
print("Mixed rank bound verified.");

da=elt41([-1804,0,-902,200]);
Ua=bound41(-40/9,da);

read("research/vertex-forty-one/aligned.gp");
