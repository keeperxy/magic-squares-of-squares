\\ Aligned quartics at denominator five. See aligned.md for the argument.
\\ gp -fq -s 64M research/vertex-five/aligned.gp
default(recover,0);
default(nbthreads,1);
require(ok,msg)=if(!ok,error(msg));
bits(z)=Mod(z,2);
stack(M,N)=matconcat([M;N]);
require(lex(version()[1..3],[2,17,3])>=0,"use PARI/GP >= 2.17.3");

f=y^4-56*y^2+900;
K=bnfinit(f);
z=Mod(y,f);
ii=(z-30/z)/2;
w=z-ii;
u=(1+w)/2;
require(ii^2==-1 && w^2==29 && K.disc==13456,"field");
a=(23+5*w)/14;
b=73/7;
c=a^2-b*a-1;
d=-2*a*ii+b*(a+ii)+2;
e=-2-ii*b;
B0=c*e;
D0=d^2-4*B0;
require(D0==(a-ii)^2*25*221/49,"discriminant");
nu=((3+29*ii)*w-1-157*ii)/2;
b0=((14443-33977*ii)*w-78547+187329*ii)/4;
b1=((-38696+11725*ii)*w+209048-61971*ii)/20;
require(b0^2-B0*b1^2==nu,"norm lift");

badpr=[2,5,7,13,17,29];
places=concat(apply(p->idealprimedec(K,p),badpr));
integral(t)={
  my(n=denominator(nfalgtobasis(K,t)));
  for(j=1,#badpr,n/=badpr[j]^valuation(n,badpr[j]));
  n==1
}
sunit(t)=t!=0 && integral(t) && integral(1/t);
require(integral(b0) && integral(b1) && integral(d),"support");
require(vecmin(apply(t->sunit(t),[B0,D0,nu,c])),"S-unit");
cube(P)={
  my(J=idealpow(K,P,3),t=nfbasistoalg(K,bnfisprincipal(K,J)[2]));
  require(idealhnf(K,t)==idealhnf(K,J),"principal cube");
  t
}
\\ The Minkowski bound is <18. Only exact principal ideal witnesses are used.
forprime(p=2,17,foreach(idealprimedec(K,p),P,if(idealnorm(K,P)<18,cube(P))));
units=[ii,(5+w)/2];
require(vecmin(apply(t->idealhnf(K,t)==matid(4),units)),"units");
gens=concat(units,apply(P->cube(P),places));
n=#gens;
require(n==17,"S-unit dimension");

\\ The following helpers use the current place P, uniformizer pi0 and group bid.
initplace(place)={
  P=place;
  pi0=nfbasistoalg(K,P[2]);
  require(nfeltval(K,pi0,P)==1,"uniformizer");
  lim=2*nfeltval(K,2,P)+1;
  bid=idealstar(K,idealpow(K,P,lim),2,2);
  width=if(P.p==2,6,2);
  require(bid.cyc==vector(width-1,j,2),"local group");
}
ord(t)=nfeltval(K,t,P);
cl(t)={
  require(t!=0,"zero class");
  my(v=ord(t));
  bits(concat([v]~,ideallog(K,t/pi0^v,bid)))
}
square(t)=t==0 || cl(t)==0;
columns(G)=Mat(apply(t->cl(t),G));
\\ Extend an image by the class of an actual local point, if independent.
extend(H,X,A,B)={
  if(X==0,return(H));
  my(M=concat(H,cl(X)));
  if(matrank(M)>matrank(H) && square(X*(X^2+A*X+B)),M,H)
}
images(k)={
  my(A=k*d,B=k^2*B0,D=k^2*D0,L=[[A,B],[-2*A,D]],R=Mat(cl(B)),T=Mat(cl(D)));
  if(P.p==2,
    my(U=1+ii);
    my(xs=if(k==1,
      [U^2*(-1-u+ii*u),U^2*(-1+u+ii*u),(-ii+u+ii*u)/U^2-A/2,U^2*ii*(1+u)],
      [U^2*(-1+u+ii*u),(-ii-u)/U-A/2,(-ii+u+ii*u)/U^2-A/2,1+ii+u]));
    my(ys=[-2-u-2*ii*u,A+U^3*if(k==1,u-2*ii*u,-2-u)]);
    foreach(xs,X,R=extend(R,X,A,B));
    foreach(ys,X,T=extend(T,X,-2*A,D)),
    my(H=[R,T],X,t);
    for(j=1,2,
      my(Aj=L[j][1],Bj=L[j][2],h0=min(0,min(ord(Aj),ord(Bj)\2)));
      for(h=h0,h0+5,
        if(matrank(H[1])+matrank(H[2])==width,break);
        for(l=1,4*P.p,
          if(matrank(H[1])+matrank(H[2])==width,break);
          t=l%P.p+if(P.p==7,ii,u)*(l\P.p);
          if(t==0||ord(t)!=0,next);
          X=pi0^h*t;
          H[j]=extend(H[j],X,Aj,Bj);
          H[j]=extend(H[j],X-Aj/2,Aj,Bj)
        )
      )
    );
    [R,T]=H
  );
  require(matrank(R)+matrank(T)==width,Str("incomplete images at ",P));
  [R,T]
}

\\ Return an approximation to a local square root and a lower bound
\\ on the order of its error. The input must be a nonzero local square.
localroot(t)={
  my(v=ord(t),j0=ord(2),r=t/pi0^v,rt=0,br);
  require(v%2==0,"odd order");
  if(P.p==2,
    forvec(vv=vector(4,j,[0,3]),
      rt=nfbasistoalg(K,vv~);
      if(ord(rt^2-r)>=lim,break)
    ),
    br=nfmodprinit(K,P,'h);
    rt=nfbasistoalg(K,nfalgtobasis(K,nfmodprlift(K,sqrt(nfmodpr(K,r,br)),br)))
  );
  require(ord(rt^2-r)>=lim,"square root seed");
  while(ord(rt^2-r)<16,rt=(rt+r/rt)/2);
  [rt*pi0^(v\2),v\2+16-j0]
}
stable(t,err)={
  require(t!=0 && err>=ord(t)+lim,"insufficient precision");
  cl(t)
}
dyadic(k)={
  my(sb,err,A=k*d,sd,herr);
  [sb,err]=localroot(B0);
  [sd,herr]=localroot(k^2*D0);
  require(cl(nu)!=0 && cl(B0)==0,"torsion at two");
  require(stable(A+2*k*sb,err+ord(2*k))==cl(nu),"preimage of T");
  require(stable((-A+sd)/2,herr-ord(2))==cl(nu),"second root");
  require(ord(d)==0 && ord(B0)==2 && ord(a)==0,"integral model");
  cl(k*sb)+stable(b0-b1*sb,err+ord(b1))
}
\\ Choose a point Q with abscissa class nu. Return the local class of
\\ (X(Q)-A+2*k*sqrt(B0)) times conjugate(beta), modulo the first image.
liftclass(k)={
  if(P.p==2,return(dyadic(k)));
  my(A=k*d,D=k^2*D0,t0,rad,X,h1,rt,err,ok=0);
  if(square(nu),
    t0=b0; rad=nu,
    if(square(nu*D),
      t0=-A*b0-2*k*B0*b1; rad=nu*D,
      for(l=1,4*P.p,
        h1=l%P.p+u*(l\P.p);
        if(h1==0||ord(h1),next);
        X=nu*h1^2;
        rad=nu*(X^2-2*A*X+D);
        if(rad!=0 && square(rad),ok=1;break)
      );
      require(ok,Str("missing local lift at ",P));
      t0=b0*(X-A)-2*k*B0*b1
    )
  );
  [rt,err]=localroot(rad);
  if(ord(t0-rt)<ord(t0+rt),rt=-rt);
  cl(2)+stable(t0+rt,err)
}

\\ Global square classes inject into the product of the selected local
\\ groups. Extra columns are an independently checkable change of basis.
calculate(k)={
  my(G=Mod(matid(n),2),J=G,W=Mod(matid(n+1),2),H,M,T,U,L,C0,F0,R,Th,eta,V);
  my(allG=matrix(0,n),allEG=matrix(0,4));
  forstep(j=#places,1,-1,
    initplace(places[j]);
    H=images(k);
    M=columns(gens);
    allG=stack(allG,M);
    allEG=stack(allEG,columns([c,B0,D0,nu]));
    if(matrank(H[1])<width,
      U=matker(H[1]~)~;
      G=G*matker(U*M*G);
      T=concat(M,liftclass(k));
      W=W*matker(U*T*W)
    );
    if(matrank(H[2])<width,J=J*matker(matker(H[2]~)~*M*J))
  );
  require(matrank(allG)==n,"global generators");
  require(matrank(G)==2 && matrank(J)==2,"first descent");
  require(matrank(allEG[,1..2])==2 && matrank(allEG[,3..4])==2,"classes");
  require(matrank(concat(allG*G,allEG[,1..2]))==2,"first generators");
  require(matrank(concat(allG*J,allEG[,3..4]))==2,"dual generators");
  require(P.p==2 && matrank(W)==3 && W[n+1,]!=0,"lift dimension");
  C0=cl(c); V=cl(nu); eta=cl(1+4*k*d);
  F0=T*W;
  require(matrank(F0)==2 && matrank(concat(F0,C0))==2,"lift restriction");
  R=concat(F0,V);
  require(matrank(R)==3 && matrank(concat(R,eta))==4,"formal direction");
  print("k=",k,"   descent ",[matrank(G),matrank(J)],"   lift ",matrank(W),
        "   dyadic ranks ",[matrank(F0),matrank(R),matrank(concat(R,eta))])
}
calculate(1);
calculate(35);
print("Aligned checks passed.");
