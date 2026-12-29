\\ Both classes for denominator 89. Run from the repository root.
read("research/prime-vertices/descent.gp");
read("research/prime-vertices/adjacent.gp");
initfield(-4879,20401,64565,89);
require(ps==[2,5,7,17,37,41,89,349] && #G==22,"square classes");
elt89(v)=v[1]+radK*v[2]+r*(v[3]+radK*v[4]);
ord89(P,t)=nfeltval(K,t,P);
val89(P,t)={
 my(y,h=nfeltval(K,t,P,&y));[h%2,1-issquare(nfmodpr(K,y,P))]
};
square89(P,t)=val89(P,t)==[0,0];

\\ Two test classes on E, followed by two on its isogenous partner.
c1=elt89([-20366,15,11641,-35]);
d1=-elt89([-658955/2,-4585/2,-441430,950]);
c2=elt89([10250130,35422,-414227,3165]);
d2=c2*elt89([293232,715,-79023,-91]);

\\ As in adjacent.gp, adding one more dyadic abscissa.
dyadic89(L,U,pi,om,x0)={
 my(A=-2*U,B=2*U^2,Z=[pi,pi*om],X,Y,V,W);
 X=concat([x0],apply(t->1/t^2-A-B*t^2,Z));
 foreach(X,xv,
  Y=xv*(xv^2+A*xv+B);
  require(Y!=0 && image(K,L,Y)==0,"dyadic ordinate"));
 V=classes(K,L,concat([B],X));
 foreach([om+pi+pi^2+om*pi^3,om+om*pi^2,om+(1+om)*pi+om*pi^2,
          1+om+(1+om)*pi+pi^2+pi^4],xv,
  Y=xv*(xv^2+A*xv+B);
  if(Y!=0 && image(K,L,Y)==0,V=matconcat([V,image(K,L,xv)])));
 W=Mat(image(K,L,-4*U^2));
 require(matrank(V)==5 && matrank(W)==1,"dyadic images");
 [V,W]
};

\\ pull back each pair of local images and verify the opposite tests
bound89(t0)={
 my(a=embed(alpha)+r,b=(1+a)/(1-a),pi=a-1,om=embed((1+w)/2),
    j=denominator(t0)^2*(t0-a)*(t0-b),U=j*(b-a)/pi^2,
    x0=j*(a^2+1)*(t0-b)/(pi^2*(t0-a)),A=[stack(negative,positive),matrix(0,#G)]);
 require(sunit(K,U) && nfeltissquare(K,x0*(x0^2-2*U*x0+2*U^2)),"reference point");
 require(nfeltsign(K,c1)==[-1,-1,-1,-1],"real lift");
 foreach([c2,d2],e,require(nfeltsign(K,e)==[1,1,1,1],"real classes"));
 foreach(if(t0,[c1,d1,c2,d2],[dm]),e,
  my(D=idealfactor(K,e));
  for(i=1,matsize(D)[1],require(setsearch(ps,D[i,1].p)||D[i,2]%2==0,"support")));
 for(i=1,#PK,
  my(P=PK[i],L=localdata(K,P),V=classes(K,L,G),T);
  if(P.p==2,
   require(P.e==2 && P.f==2 && ord89(P,pi)==1,"quartic uniformizer");
   require(ord89(P,U)==-1 && ord89(P,x0)==0 &&
     ord89(P,3*x0^2-4*U*x0+2*U^2)==0,"reference slope");
   T=dyadic89(L,U,pi,om,x0);
   require(!matrank(classes(K,L,if(t0,[d1,d2],[dm]))),"dyadic test"),
   T=oddimages(L,U);
   require(matrank(T[1])+matrank(T[2])==2,"local dimensions"));
  for(k=1,2,
   if(matrank(T[k])==matsize(V)[1],next);
   my(Z=matker(T[k]~)~);
   if(t0,require(!matrank(Z*classes(K,L,if(k==1,[c2,d2],[c1,d1]))),"opposite images"),
     if(k==2,require(!matrank(Z*classes(K,L,[dm])),"mixed test")));
   A[k]=stack(A[k],Z*V)));
 my(dims=apply(B->#G-matrank(B),A));
 require(dims==if(t0,[4,3],[3,2]),"initial bound");
 print("Abscissa dimensions ",dims);U
};

\\ Lift a square root by one residue digit at a time.
root89(P,v)={
 my(g=nfbasistoalg(K,P[2]),n=ord89(P,v),a=v/g^n,t);
 require(n%2==0 && ord89(P,g)==1 && square89(P,v),"odd square root");
 t=nfbasistoalg(K,nfmodprlift(K,sqrt(nfmodpr(K,a,P)),P));
 for(j=1,7,t-=g^j*nfbasistoalg(K,nfmodprlift(K,nfmodpr(K,(t^2-a)/(2*t*g^j),P),P)));
 require(ord89(P,t^2-a)>=8,"residual");
 g^(n/2)*t
};
eval89(P,V)={
 my(t=vecsum(V));
 require(ord89(P,t)-vecmin(apply(y->ord89(P,y),V))<8,"relative precision");
 t
};

\\ Tangents at an odd place of the cyclic quartic.
local89(P,c,d,a,b,U,D)={
 if(square89(P,d),return(1));
 my(t=if(D==-1,1,-1),n=1-D,m=if(D==-1,1,2),z0,l,v,w0,s);
 if(square89(P,c),
  z0=1/c;l=root89(P,1/c);v=0;w0=0,
 if(square89(P,D*c),
  z0=1/c;l=0;v=root89(P,1/(D*c));w0=0,
  s=t+root89(P,n);
  if(!square89(P,-m*U/(2*c*s)),s=2*t-s);
  v=root89(P,-m*U/(2*c*s));
  l=s*v;w0=1;z0=0));
 my(T0=eval89(P,[2*c*v,-m*U*l,2*m*U*w0]),Tw=eval89(P,[a*l,-(t*a+n)*v,-c*b*z0]));
 nfhilbert(K,d,T0*Tw,P)
};

\\ At odd places of unit U only the parity of the normalized tangent content matters.
exterior89(c,d,a,b,U,D)={
 my(t=if(D==-1,1,-1),h=1,seen=Map());
 foreach([c,a,t*a+1-D,b],v,
  foreach(Vec(idealfactor(K,v)[,1]),P,
   my(I=idealhnf(K,P),s=ord89(P,c)/2);
   if(P.p==2||ord89(P,U)!=0||mapisdefined(seen,I),next);
   mapput(seen,I,1);
   if(vecmin([ord89(P,a),ord89(P,t*a+1-D),ord89(P,b)+s])%2,
    require(val89(P,d)[1]==0,"unramified test");
    if(!square89(P,d),h=-h))));
 h
};
pair89(c,d,U,D,P)={
 my(a=P[1]/P[3],b=P[2]/P[3],q=1,h);
 require(a^2-c*b^2==1-D,"conic");
 foreach(PK,Q,if(Q.p==2,next);if(ord89(Q,U)!=0,q*=local89(Q,c,d,a,b,U,D),require(ord89(Q,c)%2==0 && ord89(Q,d)%2==0,"even orders")));
 h=exterior89(c,d,a,b,U,D);
 print("D=",D,", odd at U ",q,", exterior ",h,", pairing ",q*h);
 require(q*h==-1,"pure pairing")
};

t89=80/39;
require(nfeltissquare(F,-80332735*(1-t89^2+2*t89*alpha)),"reference class");
U89=bound89(t89);
{pair89(c1,d1,U89,-1,apply(elt89,[
 [-103994778,-92864156,-2808117928,36877218],
 [-184033396,205352,-298355439,947627],
 [-149014850,-43601050,-17727500732,95491020]]));}
{pair89(c2,d2,U89,2,apply(elt89,[
 [200097360295,-65061925,-510696269197,1685829741],
 [-32327537710,125756574,-29965608918,117480678],
 [137173491695,7041535783,1627837755199,-4537751539]]));}


\\ Mixed class, with first Selmer coordinate C+Ei and pure second coordinate dm.
dm=elt89([1120397/2,1669/2,-89873,945]);
Um=bound89(0);
Cm=elt89([155141/4,429/4,12255,8]);
Em=elt89([-77145/2,-275/2,-52977/4,-31/4]);
{Qm0=apply(elt89,[
 [-3517198457655600012,-29585360131128962005,-11582153630287015390893,80440527072751054614],
 [87630300414758818,-7467442097488172,-2428651494259332951/2,12522463086954695/2],
 [55638460545647826097,1720233397091057689,148609518313070199187,-885481632899572491]]);}
{Qmw=apply(elt89,[
 [-2562371651625001700566,-612616747663627650617,1418343055679802615232555/2,7439905158101501566999/2],
 [-60744244674122858517/2,53693572802105275/2,22484678430593898272,-45341543364802985],
 [5153234542149108114,18160308761357918,-1339936237897594425,-3215609232737571]]);}

mixed2(C,E,N,U)={
 my(pi=embed(alpha)+r-1,om=embed((1+w)/2),P=idealprimedec(K,2)[1],
    x0=1/pi^2+2*U-2*U^2*pi^2,L=localdata(K,P));
 require(image(K,L,-1)!=0 && image(K,L,x0*(x0^2-2*U*x0+2*U^2))==0,"dyadic point");
 my(A=pi^2*((x0-U)*C-U*E)/N,B=pi^2*(-U*C-(x0-U)*E)/N,
    V=1+om+(1+om)*pi-(1+pi*om)*(1+pi^2)/pi^2,W=(1+pi^2)/pi^2);
 require(ord89(P,A^2+B^2)==0 && ord89(P,(V^2+W^2))==0,"unit root");
 require(ord89(P,(A-V^2+W^2)^2+(B-2*V*W)^2)>8,"dyadic square")
};

\\ Verify a mixed local point via the square root of A+Bi.
mixedtry(P,C,E,N,U,z0,w0)={
 my(x=N*z0^2-U*w0^2,y=-U*w0^2,A=(x*C+y*E)/N,B=(y*C-x*E)/N,t=A^2+B^2);
 if(!B||!t||!square89(P,t),return([]));
 my(s=root89(P,t),v=if(ord89(P,A+s)<=ord89(P,A-s),s,-s),h=(A+v)/2);
 require(ord89(P,h)==min(ord89(P,A),ord89(P,v)),"unit accuracy");
 if(!square89(P,h),h=-B^2/(4*h));
 if(!square89(P,h),return([]));
 my(l=root89(P,h));
 [l,B/(2*l),z0,w0]
};
mixedodd(P,C,E,N,U,d,L,T)={
 if(P.p==37 || P.p==349,
  require(square89(P,d),"trivial partner");
  my(i=root89(P,-1),R=U*(1+i),S=U*(1-i),h=eval89(P,[C,i*E]),j=eval89(P,[C,-i*E]));
  my(B=bits(Mat([concat(val89(P,-R),val89(P,-S))~,concat(val89(P,R*(R-S)),val89(P,R-S))~])));
  require(matrank(concat(B,bits(concat(val89(P,h),val89(P,j))~)))==matrank(B),"torsion lift");
  return(1));
 my(V=mixedtry(P,C,E,N,U,1,0));
 if(!#V,V=mixedtry(P,C,E,N,U,0,1));
 if(!#V,
  my(g=nfbasistoalg(K,P[2]),k=(ord89(P,U)-ord89(P,N))\2);
  require(ord89(P,g)==1,"uniformizer");
  for(j=1,40,V=mixedtry(P,C,E,N,U,j*g^k,1);if(#V,break)));
 require(#V==4,"mixed lift");
 if(square89(P,d),return(1));
 my(l=eval89(P,vector(4,j,V[j]*L[j])),m=eval89(P,vector(4,j,V[j]*T[j])));
 nfhilbert(K,d,l*m,P)
};
mixed89(C,E,U,d,X,Y)={
 my(N=C^2+E^2,L,T,S=Map(),A=1,B=1);
 require(X[1]^2-N*X[2]^2==-E*U*X[3]^2 && X[3]!=0,"first conic");
 require(Y[1]^2-2*N*Y[2]^2==(C-E)*N*Y[3]^2 && Y[3]!=0,"second conic");
 L=[X[1],(C*X[1]-N*X[2])/E,0,U*X[3]];
 T=[Y[1],(-(C+E)*Y[1]-2*N*Y[2])/(C-E),-N*Y[3],0];
 require(nfeltsign(K,d)==[1,1,1,1],"real pairing");
 mixed2(C,E,N,U);
 foreach([2,U,C,E,N],v,
  foreach(Vec(idealfactor(K,v)[,1]),P,
   my(I=idealhnf(K,P));if(mapisdefined(S,I),next);mapput(S,I,1);
   if(P.p!=2,A*=mixedodd(P,C,E,N,U,d,L,T))));
 foreach([L,T],V,
  my(I=idealhnf(K,V[1]));
  for(j=2,4,if(V[j],I=idealadd(K,I,V[j])));
  my(D=idealfactor(K,I));
  for(j=1,matsize(D)[1],
   my(P=D[j,1]);
   if(D[j,2]%2==0||mapisdefined(S,idealhnf(K,P)),next);
   require(ord89(P,d)%2==0,"unramified test");
   if(!square89(P,d),B=-B)));
 print("Mixed finite set ",A,", exterior ",B,", pairing ",A*B);
 require(A*B==-1,"mixed pairing")
};
mixed89(Cm,Em,Um,dm,Qm0,Qmw);
print("denominator 89 rank bounds verified");
