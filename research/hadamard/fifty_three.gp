\\ Denominator 53. Run from the repository root.
read("research/prime-vertices/descent.gp");
initfield(1241,-7849,965,265);
require(ps==[2,5,17,53,73,193] && #G==17,"square classes");
elt(v)=v[1]+radK*v[2]+r*(v[3]+radK*v[4]);
ord(P,a)=nfeltval(K,a,P);

\\ An upper bound from the local images, plus two explicit classes.
sel53(k,t,c,d)={
 my(C=(1-t^2)/(1+t^2),D=2*t/(1+t^2),roots=nfroots(F,x^2-k*(C+alpha*D)));
 require(#roots==2 && valuation(t,2)>=2 && k%4==1,"reference point");
 my(q=roots[1],x0=-q^2,y0=k*q*(alpha*C-D),b=k*r);
 require(y0^2==x0^3-k^2*M*x0 && sunit(K,b) && sunit(K,c),"point and support");
 my(df=idealfactor(K,d));
 for(i=1,matsize(df)[1],require(setsearch(ps,df[i,1].p)||df[i,2]%2==0,"test support"));
 require(nfeltsign(K,c)==[1,1,1,1] && nfeltsign(K,d)==[1,1,1,1],"real signs");
 my(A=negative,Z=concat(G,[c,d]),Zbar=apply(conjK,Z),L,P,I,J,V,U,count=0);
 for(j=1,#PK,
  P=PK[j];I=idealhnf(K,P);J=nfgaloisapply(K,-z,I);
  if(lex(Vec(I),Vec(J))<0,next);
  count++;
  L=localdata(K,P);V=classes(K,L,Z);
  if(P.p==2,
   require(I==J && P.e==2 && P.f==2,"dyadic field");
   U=classes(K,L,[-b,embed(x0)-b,1-4*b]);
   require(matrank(U)==3 && !matrank(V[,18..19]),"dyadic classes"),
   if(I==J,
    U=Mat(image(K,L,-b));
    require(matrank(U)==1,"nonsplit image"),
    V=stack(V,classes(K,L,Zbar));
    U=if(ord(P,b)%2,matconcat([classes(K,L,[2*b^2,-2*b]);classes(K,L,[2*b,2*b^2])]),bits([0,0;1,0;0,0;0,1]));
    require(matrank(U)==2,"split image")));
  V=matker(U~)~*V;
  require(!matrank(V[,18..19]),"local images");
  A=stack(A,V[,1..17]));
 require(count==#PF && matrank(A)==13,"Selmer dimension four");
};

\\ Approximate one odd local square root with at least eight relative digits.
root53(P,a)={
 my(g=nfbasistoalg(K,P[2]),n=ord(P,a),b=a/g^n,t);
 require(ord(P,g)==1 && n%2==0,"odd valuations");
 t=nfbasistoalg(K,nfmodprlift(K,sqrt(nfmodpr(K,b,P)),P));
 while(ord(P,t^2-b)<8,t=(t+b/t)/2);
 t*g^(n/2)
};
lift53(P,split,c,b)={
 my(s,t);
 if(!matrank(Mat(image(K,localdata(K,P),c))),
  s=root53(P,1/c);t=if(split,s,conjK(s));
  return([s*t,s,t,0]));
 require(P.p==73 && split,"exceptional lift");
 [0,root53(P,-b/c),root53(P,b/c),1]
};
tangent53(P,L,v)={
 my(a=vector(4,j,L[j]*v[j]),t=vecsum(a));
 require(ord(P,t)-vecmin(apply(y->ord(P,y),a))<8,"relative precision");
 t
};
value53(P,v,L,N,d)={
 my(h=tangent53(P,L,v)*tangent53(P,N,v));
 nfhilbert(K,h,d,P)
};
outside53(N,d)={
 my(A=idealfactor(K,idealadd(K,idealadd(K,N[1],N[2]),N[4])),h=1,P,t);
 for(j=1,matsize(A)[1],
  P=A[j,1];
  if(setsearch(ps,P.p)||A[j,2]%2==0,next);
  require(nfeltval(K,d,P,&t)%2==0,"unramified test");
  if(!issquare(nfmodpr(K,t,P)),h=-h));
 h
};
certificate53(k,t,c,d,Q)={
 sel53(k,t,c,d);
 my(b=k*r,X=Q[1],Y=Q[2],Z=Q[3]);
 require(X^2-c*Y^2==b*Z^2 && Z!=0 && conjK(c)==c,"conic");
 my(L=[0,c/(2*b)-1/4,-c/(2*b)-1/4,1],N=[c*X,-c*Y,0,-b*Z]);
 my(P,I,J,v,a=1,o);
 d=conjK(d);o=outside53(N,d);
 for(j=1,#PK,
  P=PK[j];if(P.p==2,next);
  I=idealhnf(K,P);J=nfgaloisapply(K,-z,I);
  if(lex(Vec(I),Vec(J))<0,next);
  v=lift53(P,I!=J,c,b);
  a*=value53(P,v,L,N,d);
  if(I!=J,a*=value53(P,[v[1],v[3],v[2],v[4]],apply(conjK,L),apply(conjK,N),conjK(d))));
 print("k=",k,", odd at S ",a,", exterior ",o,", pairing ",a*o);
 require(a*o==-1,"Cassels-Tate obstruction")
};
{certificate53(1,0,(30687+901*radK)/2,elt([153435/2,371/2,14718,212]),[
 elt([-751739439/2,154625433/2,368643700,312207358/5]),
 elt([-9552902,257507,15420235,-2337287/5]),
 elt([271099187,65620731,798522858,193584912/5])]);}
{certificate53(328865,-28/45,65+2*radK,elt([71603/2,1855/2,-7820,-1088/5]),[
 elt([-71952745/2,-25595095/2,-740748593/2,-26060927/2]),
 elt([-58857725/2,6601249/2,-151930423/2,-2806625/2]),
 elt([-902079/2,-30573/2,2788909/2,89557/2])]);}
print("denominator 53 verified");
