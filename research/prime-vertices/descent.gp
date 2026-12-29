\\ Shared real quadratic descent. Run either caller from the repository root.
\\ See research/prime-vertices/README.md and research/vertex-seventeen/README.md.
default(recover,0);
default(nbthreads,1);
default(factor_proven,1);
setrand(17);
require(ok,msg)=if(!ok,error(msg));
require(lex(version()[1..3],[2,17,3])>=0,"use PARI/GP >= 2.17.3");

over(H)=concat(apply(p->idealprimedec(H,p),ps));
bits(M)=Mod(M,2);
stack(A,B)=matconcat([A;B]);
{supported(H,x0)=
  my(d=denominator(nfalgtobasis(H,x0)));
  for(j=1,#ps,d/=ps[j]^valuation(d,ps[j]));
  d==1
}
sunit(H,x0)=x0!=0&&supported(H,x0)&&supported(H,1/x0);
{localdata(H,P)=
  my(u=nfbasistoalg(H,P[2]),m=2*nfeltval(H,2,P)+1,
     T=idealstar(H,idealpow(H,P,m),1,2));
  require(nfeltval(H,u,P)==1,"uniformizer");
  require(T.cyc==vector(1+if(P.p==2,P.e*P.f,0),j,2),"local unit classes");
  [P,u,T]
}
{image(H,L,a)=
  my(v=nfeltval(H,a,L[1]));
  bits(concat([v]~,ideallog(H,a/L[2]^v,L[3])))
}
classes(H,L,G)=Mat(apply(a->image(H,L,a),G));
{basis(H,dim)=
  my(P=over(H),G=bnfunits(H,P)[1],A,V);
  require(#G==dim,"candidate count");
  for(j=1,#G,
    A=G[j]; A[,2]=A[,2]%2;
    G[j]=nfbasistoalg(H,nffactorback(H,A));
    require(G[j]!=0,"nonzero class");
    A=idealfactor(H,G[j]);
    for(i=1,matsize(A)[1],
      require(isprime(A[i,1].p) && (setsearch(ps,A[i,1].p)||A[i,2]%2==0),"class support")));
  V=matconcat(Mat(apply(p->classes(H,localdata(H,p),G),P))~);
  require(matrank(V)==dim,"independence");
  G
}

embed(b)=subst(lift(b),z,radK);
conjK(b)=subst(lift(b),z,-u);

\\ At a real root in the interval I, determine each sign by rational
\\ bisection until its representing polynomial has no root in I.
{signrow(I)=
  my(l=I[1],h=I[2],m,a,v=vector(#G));
  require(polsturm(Kpol,I)==1,"real embedding");
  for(j=1,#G,
    a=lift(G[j]);
    while(subst(a,z,l)==0||subst(a,z,h)==0||polsturm(a,[l,h]),
      m=(l+h)/2;
      if(polsturm(Kpol,[l,m]),h=m,l=m));
    v[j]=(subst(a,z,l)<0));
  Mat(bits(v))
}

{initfield(J,h,d,f)=
  my(Qgens,HQ,HF,a=sqrtint(d*f^2\2),b=d*f^2);
  require(h^2+4*J^2==b && d%8==5 && issquarefree(d) && f%2,"field parameters");
  J0=J;
  ps=Set(factor(abs(2*J*d*f))[,1]);
  Fpol=z^2-d;
  Kpol=z^4-d*f^2*z^2+d*f^2*J^2;
  require(polisirreducible(Fpol)&&polisirreducible(Kpol),"field degrees");
  F=bnfinit(Fpol,1);
  K=bnfinit(Kpol,1);
  require(nfcertify(F)==[]&&nfcertify(K)==[],"integral bases");
  w=Mod(z,Fpol);
  alpha=(h+f*w)/(2*J);
  M=1+alpha^2;
  u=Mod(z,Kpol);
  r=u/J;
  radK=(2*u^2-f^2*d)/(f*h);
  require(radK^2==d&&embed(M)==r^2&&conjK(r)==-r,"embedding");
  require(sunit(F,M)&&sunit(K,r),"root differences");

  Qgens=concat([-1],ps);
  HQ=matrix(#ps,#Qgens,i,j,(1-hilbert(Qgens[j],d,ps[i]))/2);
  PF=over(F); PK=over(K);
  GF=basis(F,2*#Qgens-1-matrank(bits(HQ)));
  HF=matrix(#PF,#GF,i,j,(1-nfhilbert(F,GF[j],M,PF[i]))/2);
  G=basis(K,2*#GF-1-matrank(bits(HF)));
  H=apply(conjK,G);
  require(#idealprimedec(K,2)==1&&#idealprimedec(F,2)==1,"unique dyadic places");
  require(0<a&&a<b&&subst(Kpol,z,a)<0&&subst(Kpol,z,b)>0,"embedding intervals");
  negative=stack(signrow([-b,-a]),signrow([-a,0]));
  positive=stack(signrow([0,a]),signrow([a,b]));
  print("Hilbert ranks ",matrank(bits(HQ)),", ",matrank(bits(HF)),
        ". Square class dimensions ",#GF,", ",#G,".");
}

{descent(k,t)=
  my(ref=nfroots(F,x^2-k*(1-t^2+2*t*alpha)/(1+t^2)),q,realcond);
  require(#ref==2 && k%4==1 && valuation(t,2)>=2,"reference disk");
  q=ref[1];
  realcond=if(k*J0>0,negative,positive);
  my(b=k*r,C=(1-t^2)/(1+t^2),D=2*t/(1+t^2),x0=-q^2,y0=k*q*(alpha*C-D),
     A=realcond,L,P,I,J,V,U,N,W,R,B,dims,count=0);
  require(q^2==k*(C+alpha*D)&&y0^2==x0^3-k^2*M*x0,"reference");
  require(sunit(K,b),"twist support");
  for(j=1,#PK,
    P=PK[j];I=idealhnf(K,P);J=nfgaloisapply(K,-z,I);
    if(lex(Vec(I),Vec(J))<0,next);
    count++;
    L=localdata(K,P);
    V=classes(K,L,G);
    if(P.p==2,
      require(I==J&&P.e==2&&P.f==2,"dyadic field");
      N=V;
      W=image(K,L,1-4*b);
      B=classes(K,L,[-b,embed(x0)-b]);
      U=matconcat([B,W]);
      require(matrank(U)==3,"local basis"),
      if(I==J,
        U=Mat(image(K,L,-b));
        require(matrank(U)==1,"odd nonsplit image"),
        V=stack(V,classes(K,L,H));
        if(nfeltval(K,b,P)%2,
          U=matconcat([classes(K,L,[2*b^2,-2*b]);classes(K,L,[2*b,2*b^2])]),
          U=bits([0,0;1,0;0,0;0,1]));
        require(matrank(U)==2,"split image")));
    A=stack(A,matker(U~)~*V));
  require(count==#PF,"one condition per place");
  R=matker(A);
  dims=[#R,matrank(N*R),matrank(matconcat([N*R,B])),matrank(matconcat([N*R,W]))];
  require(dims==[2,2,2,3],"global, dyadic, with references, with formal class");
  print("k=",k,", t0=",t,", dimensions ",dims);
}
