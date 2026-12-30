\\ The Gaussian cover for the mixed case A=33 at denominator 65. Run in a fresh GP session.
default(nbthreads,1); default(recover,0);
ensure(t)=if(!t,error("certificate failed"));
conjF(z)=subst(lift(z),x,ii+cp[4]*(bb-aa));
elt(v)=sum(j=1,8,v[j]*bb^bittest(j-1,0)*aa^bittest(j-1,1)*ii^bittest(j-1,2));
mate(j)={
  my(P=places[j],g=conjF(nfbasistoalg(H,P[2])));
  my(h=select(k->places[k].p==P.p && nfeltval(H,g,places[k])>0,
              vector(#places,k,k)));
  ensure(#h==1);h[1]
};
support(z,even)={
  my(B=idealfactor(H,z));
  for(j=1,matsize(B)[1],
    ensure(isprime(B[j,1].p));
    if(!setsearch(S,B[j,1].p),ensure(even && B[j,2]%2==0)))
};
localbits(j,z)={
  my(P=places[j],u,v=nfeltval(H,z,P,&u));
  if(P.p==2,return(concat([v%2],Vec(lift(Mod(ideallog(H,z/pi^v,dyadic[j]),2))))));
  [v%2,1-issquare(nfmodpr(H,u,P))]
};
globalbits(z)=Mod(concat(vector(#places,j,localbits(j,z)))~,2);

\\ Vectors use the basis 1, sqrt(35909), sqrt(6341), their product,
\\ and the multiples of these four elements by i.
basis()={
  my(seeds=[
    (elt([-14127, 0, 298, 1, -452, 28, -140, 0]))/2,
    (elt([-3022, 32, 131, -1, 14730, -49, -478, 3]))/2,
    (-1154+18*bb+4*aa-2384*ii+ii*bb+39*ii*aa)/2,
    (elt([10979, 75, 245, 1, 51333, 247, 445, 3]))/4,
    (-3167+65*aa+4094*ii)/2,
    (-11617+65*bb+4094*ii)/2,
    (44818-219*bb+532*aa-3*aa*bb)/2,
    (199-16*bb+35*aa-981*ii+13*ii*bb-24*ii*aa)/2,
    (3155+5*bb+436*ii+14*ii*bb)/2,
    (elt([46531, 237, -589, -3, 24332, 158, -308, -2]))/4,
    8450-65*bb+65*aa,
    (elt([41555, -155, 729, -1, 19993, 245, 117, 1]))/4]);
  my(G=List(),L=matrix(2*#places+8,0),aut=nfgaloisconj(H));
  for(k=1,#seeds,for(j=1,#aut,
    my(z=subst(lift(seeds[k]),x,Mod(aut[j],H.pol)),c=globalbits(z));
    if(matrank(concat(L,c))>#L,
      support(z,1);L=concat(L,c);listput(G,z))));
  ensure(#L==#places+4 && matrank(L)==#L);
  Vec(G)
};

bits(j,z) = if(partner[j]==j,localbits(j,z),concat(localbits(j,z),localbits(partner[j],z)));

\\ At split places F_v is identified with H_j. At nonsplit places
\\ divide by the ramification index and test in the F_v residue field.
localsquare(j,z) = {
  my(P=places[j],v=nfeltval(H,z,P));
  if(partner[j]!=j,return(vecsum(localbits(j,z))==0));
  ensure(conjF(z)==z);
  my(w=if(radB%P.p==0,bb,P.p),h=nfeltval(H,w,P),f=P.f*h/2);
  if(v%(2*h),return(0));
  nfmodpr(H,z/w^(v/h),P)^((P.p^f-1)/2)==1
};

\\ At a split place the point (R,0) contributes the derivative at R
\\ in the first component and R-R' in the second, transported by sigma.
rootbits(j,R,R2) = concat(localbits(j,R*(R-R2)),localbits(partner[j],R2-R));
rows(V) = Mod(Mat(apply(z -> z~,Vec(V)))~,2);
samples(j,R,R2) = {
  my(P=places[j], p=P.p, split=partner[j]!=j);
  my(w=if(p==2,1+ii,if(radB%p==0,bb,p)), g=if(radB%p==0 || p%4==3,ii,(1+bb)/2));
  my(goal=if(p==2,6,if(split,2,1)), B=List(), Y2, X, u, XP);
  listput(B,bits(j,-R));
  if(split,listput(B,rootbits(j,R,R2)));
  if(matrank(rows(B))==goal,return(rows(B)));
  my(Xs=if(split,[0,R,R2],[0]), k=if(p==2,255,min(p,19)-1));
  for(v=if(p==2,-2,0),12, for(t=0,if(p==2,0,4), for(n=0,k,
    if(p==2,
      u=sum(b=0,3, ((n>>(2*b))%4)*[1,ii,g,g*ii][b+1]),u=n+t*g);
    if(u==0 || nfeltval(H,u,P)!=0,next);
    for(l=1,#Xs,
      X=Xs[l]+w^v*u;
      Y2=X*(X-R)*(X-R2);
      if(Y2!=0 && localsquare(j,Y2),
        XP=if(split,concat(localbits(j,X-R),localbits(partner[j],conjF(X)-R)),
              localbits(j,X-R));
        listput(B,XP);
        if(matrank(rows(B))==goal,return(rows(B)))
      )
    )
  )));
  error("insufficient local samples at ",j," p ",p)
};

rootbeta(j)={
  my(P=places[j],v=nfeltval(H,beta,P));ensure(v%2==0);
  my(u=nfbasistoalg(H,P[2])^(v/2));
  my(s=u*nfbasistoalg(H,nfmodprlift(H,sqrt(nfmodpr(H,beta/u^2,P)),P)));
  while(nfeltval(H,s^2-beta,P)<v+6,s=(s+beta/s)/2);
  s
};
tangentvalue(j,U,s,t)={
  my(P=places[j],v=nfeltval(H,s,P),n=nfeltval(H,s^2-beta,P)-v);
  my(l0=if(j==partner[j] && nfeltval(H,s-conjF(s),P)==v,s/aa,-U/(2*s)));
  my(l2=t[1]-s*t[2]);
  ensure(nfeltval(H,l2,P)<n+nfeltval(H,t[2],P));
  l0*l2
};
pairtest(U,R,G,K)={
  my(t=[
    elt([-37517312253563,-2310300055953,-17573746243801,-3133095759251,-4920172484217,-4728771271599,4637850981261,-1282606327733])/4,
    elt([21913714197775,95636055281,-2527475602359,-11330223369,-30604708790083,-134088335597,-24569487274337,-103005950775])/4,
    elt([158945555992,297468657,-1928293052,-4851947,124392481856,-1208748498,2025176295,-13747325])/2]);
  ensure(t[1]^2-beta*t[2]^2==R*t[3]^2 && t[3]!=0);

  my(C=apply(z->conjF(z),G),V=Mod(vector(#G,i,0),2));
  my(I=idealadd(H,t[1],idealadd(H,t[2],t[3])),P=idealfactor(H,I));
  for(j=1,matsize(P)[1],
    my(Q=P[j,1]);ensure(isprime(Q.p));
    if(!setsearch(S,Q.p) && P[j,2]%2,
      V+=Mod(apply(z->my(u);nfeltval(H,z,Q,&u);1-issquare(nfmodpr(H,u,Q)),C),2)));
  for(j=3,#places,
    my(k=partner[j]);
    ensure(vecsum(localbits(j,beta))==0);
    if(k<j,next);
    my(s=rootbeta(j));
    for(l=1,if(j==k,1,2),
      my(a=if(l==1,j,k),f=tangentvalue(a,U,if(l==1,s,conjF(s)),t));
      V+=Mod(apply(z->(1-nfhilbert(H,z,f,places[a]))/2,C),2)));
  ensure(V*K!=0);
  print("Nonzero odd product on the dyadic kernel")
};

verify()={
  radA=6341;radB=35909;
  cp=polcompositum(x^4-2*(radA+radB)*x^2+(radA-radB)^2,x^2+1,1)[1];
  H=nfinit(cp[1]);ii=cp[3];rr=cp[2];
  aa=(rr+(radA-radB)/rr)/2;bb=rr-aa;
  ensure(aa^2==radA && bb^2==radB && ii^2==-1 && poldegree(H.pol)==8);
  ensure(conjF(aa)==-aa && conjF(bb)==bb && conjF(ii)==ii);
  S=[2,5,13,17,23,89,149,241,373];
  places=concat(apply(p->idealprimedec(H,p),S));
  partner=vector(#places,j,mate(j));
  ensure(#places==42 && partner[1]==2);
  pi=1+ii;
  dyadic=vector(2,j,idealstar(H,idealpow(H,places[j],5),2));
  for(j=1,2,ensure(places[j].p==2 && places[j].e==2 &&
    places[j].f==2 && dyadic[j].cyc==[24,4,2,2,2]));
  ensure(matrank(Mat(apply(z->globalbits(z),[2,17,149,1260+15037*ii])))==4);
  my(G=basis(),p=-11617+65*bb,q=-3167+65*aa,J=2047);
  my(R=(p-conjF(q))*(2*J*ii-q)/4,R2=conjF(R),K=Mod(matid(#G),2),L0);
  support(R,0);support(R-R2,0);
  beta=(bb-195)*(23+65*ii/2);support(beta,0);
  for(j=1,#places,
    my(k=partner[j]);ensure(partner[k]==j);
    if(k<j,next);
    my(V=Mod(Mat(apply(z->bits(j,z)~,G)),2));
    my(A=samples(j,R,R2),W=matker(A));
    ensure(matrank(A)==if(j==1,6,if(j==k,1,2)));
    if(j==1,L0=V;ensure(W~*bits(j,beta)~!=0));
    if(#W,K=K*matker(W~*V*K)));
  my(D=L0*K,T=Mod(Mat([bits(1,-R)~,rootbits(1,R,R2)~]),2));
  my(Y=Mod(bits(1,1+4*R2)~,2),DT=concat(D,T));
  my(ranks=[#K,matrank(D),matrank(T),matrank(DT),matrank(concat(DT,Y))]);
  print("Global basis ",#G,", ranks ",ranks);
  ensure(ranks==[4,3,2,4,5]);
  for(z=1,3,ensure(nfhilbert(H,beta,[R,R2,(1+4*R)*(1+4*R2)][z],places[1])==1));
  pairtest((R-R2)/(2*aa),R,G,K*matker(D))
};
verify();
