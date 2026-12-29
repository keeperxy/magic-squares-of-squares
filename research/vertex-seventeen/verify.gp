\\ The real quadratic descent at denominator 17. See README.md.
\\ Run with gp -fq -s 256M research/vertex-seventeen/verify.gp
default(recover,0);
default(nbthreads,1);
setrand(17);
require(ok,msg)=if(!ok,error(msg));
require(lex(version()[1..3],[2,17,3])>=0,"use PARI/GP >= 2.17.3");

ps=[2,5,7,13,17,23,37];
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
  \\ Only candidates come from the number field class group computation.
  my(P=over(H),G=apply(a->nfbasistoalg(H,nffactorback(H,a)),bnfunits(H,P)[1]),V);
  require(#G==dim,"candidate count");
  for(j=1,#G,require(sunit(H,G[j]),"support"));
  V=matconcat(Mat(apply(p->classes(H,localdata(H,p),G),P))~);
  require(matrank(V)==dim,"independence");
  G
}

Fpol=z^2-2405;
Kpol=z^4-289*2405*z^2+289*2405*161^2;
require(polisirreducible(Fpol)&&polisirreducible(Kpol),"field degrees");
F=bnfinit(Fpol,1);
K=bnfinit(Kpol,1);
require(nfcertify(F)==[]&&nfcertify(K)==[],"integral bases");
w=Mod(z,Fpol);
alpha=(769+17*w)/322;
M=1+alpha^2;
u=Mod(z,Kpol);
r=u/161;
radK=(2*u^2-289*2405)/(17*769);
embed(b)=subst(lift(b),z,radK);
conjK(b)=subst(lift(b),z,-u);
require(radK^2==2405&&embed(M)==r^2&&conjK(r)==-r,"embedding");
require(sunit(F,M)&&sunit(K,r),"root differences");

Qgens=concat([-1],ps);
HQ=matrix(#ps,#Qgens,i,j,(1-hilbert(Qgens[j],2405,ps[i]))/2);
require(matrank(bits(HQ))==3,"first Hilbert rank");
GF=basis(F,2*#Qgens-1-3);
PF=over(F);
HF=matrix(#PF,#GF,i,j,(1-nfhilbert(F,GF[j],M,PF[i]))/2);
require(matrank(bits(HF))==5,"second Hilbert rank");
G=basis(K,2*#GF-1-5);
H=apply(conjK,G);
PK=over(K);
require(#PF==10&&#PK==14&&#G==18,"place and generator counts");
print("Hilbert ranks 3, 5. Square class dimensions ",#GF,", ",#G,".");

\\ At a real root in the interval I, determine each sign by rational
\\ bisection until its representing polynomial has no root in I.
{signrow(I)=
  my(l=I[1],h=I[2],m,a,v=vector(#G));
  require(h<0&&polsturm(Kpol,I)==1,"negative real embedding");
  for(j=1,#G,
    a=lift(G[j]);
    while(subst(a,z,l)==0||subst(a,z,h)==0||polsturm(a,[l,h]),
      m=(l+h)/2;
      if(polsturm(Kpol,[l,m]),h=m,l=m));
    v[j]=(subst(a,z,l)<0));
  Mat(bits(v))
}
realcond=stack(signrow([-1000,-500]),signrow([-500,-1]));

{descent(k,t,q)=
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
descent(1,0,1);
descent(177905,8/15,325+12*w);
print("All checks passed.");
quit(0);
