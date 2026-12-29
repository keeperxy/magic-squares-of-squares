\\ Run after sixty_five.gp in the same PARI/GP session.
\\ The previous certificate ends with A = -63, B = 16.
default(nbthreads,1); default(recover,0);

witnesses()={
  my(b1=elt([1689125,2049081,-1462709,-323031,0,0,0,0])/2210);
  my(t1=[
    elt([986414385484216,667841035793537,-798716835265130,-157437477892131,815351073910487,408007993970444,-566063573140135,-106904941666932])/4420,
    elt([35646407732081,7659730899070,-22339480672517,-4182014270974,12479271549508,97542092111299,-56194645328962,-13889738240521])/4420,
    elt([-3788397531712,24820138205960,-11163488714181,-2826594578037,1831830360676,-4050602135050,1268885280523,447629318021])/2210]);
  my(b2=elt([3524585,5349957,40718577,7726753,0,0,0,0])/2210);
  my(t2=[
    elt([1995934465845529,269422599422986,-1434091500185457,-250369765164512,1155488192231029,12935262059211646,-3578670904268367,-1076752165399082])/4420,
    elt([143683853766530,146664112496463,-131089247813882,-28511840360113,-39558893757084,-154743390174505,104765505153758,24509100251781])/4420,
    elt([-50272059663435,-177199412406058,108353633195217,26164686624888,-49522443263046,-180309648632415,110474467663122,26543110412679])/4420]);
  my(b3=elt([826693,1015523,-837723,-204215,0,0,0,0])/2210);
  my(t3=[
    elt([-325475910055560,-474752676421148,314851333750372,69908372116618,155038118308913,73534501600246,-137149981973935,-26129691971188])/2210,
    elt([24245118594366,89075475734317,-41647881518370,-10699277270421,-13211496551191,-1024078468108,-9284898980231,-2026704907658])/4420,
    elt([-214535215534,2664051971902,-1526914615520,-144778565846,-2737067747107,34697077525709,-16163005998567,-4398062524001])/4420]);
  [[b1,t1],[b2,t2],[b3,t3]]
};
approxroot(j,z)={
  my(P=places[j],v=nfeltval(H,z,P));ensure(v%2==0);
  my(u=nfbasistoalg(H,P[2])^(v/2));
  my(s=u*nfbasistoalg(H,nfmodprlift(H,sqrt(nfmodpr(H,z/u^2,P)),P)));
  while(nfeltval(H,s^2-z,P)<v+10,s=(s+z/s)/2);
  s
};
zeroevaluation(j,U,R,b,t)={
  my(P=places[j],s=approxroot(j,-R/b),q=conjF(s));
  my(c=b/(2*ii)*(s-q)-U/4*(s+q)+U,f=-b*t[2]*s-R*t[3]);
  my(a=nfeltval(H,s,P)+10);
  ensure(nfeltval(H,c,P)<a+min(nfeltval(H,b,P),nfeltval(H,U,P)));
  ensure(nfeltval(H,f,P)<a+nfeltval(H,b*t[2],P));
  c*f
};
infinityevaluation(j,U,s,t)={
  my(P=places[j],v=nfeltval(H,s,P),f=t[1]-s*t[2]);
  my(c=if(j==partner[j] && nfeltval(H,s-conjF(s),P)==v,s/ii,-U/(2*s)));
  ensure(nfeltval(H,f,P)<10+v+nfeltval(H,t[2],P));
  c*f
};
oddproduct(U,R,G,b,t)={
  ensure(b==conjF(b) && t[3]!=0 && t[1]^2-b*t[2]^2==R*t[3]^2);
  my(C=apply(z->conjF(z),G),V=Mod(vector(#G,i,0),2));
  my(I=idealadd(H,t[1],idealadd(H,t[2],t[3])));
  my(Ps=Set(concat(apply(P->P.p,Vec(idealfactor(H,I)[,1])),
                   apply(P->P.p,Vec(idealfactor(H,b)[,1])))));
  for(l=1,#Ps,
    my(p=Ps[l]);ensure(isprime(p));
    if(setsearch(bad,p),next);
    my(qs=idealprimedec(H,p));
    for(k=1,#qs,
      my(P=qs[k],m=nfeltval(H,b,P)/2);ensure(denominator(m)==1);
      my(n=min(min(nfeltval(H,t[1],P),nfeltval(H,t[2],P)+m),
               nfeltval(H,t[3],P))-abs(m));
      if(n%2,V+=Mod(apply(z->my(u);ensure(nfeltval(H,z,P,&u)%2==0);
                              1-issquare(nfmodpr(H,u,P)),C),2))));
  for(j=2,#places,
    my(P=places[j],k=partner[j]);
    if(k<j || !setsearch(bad,P.p),next);
    if(vecsum(bits(j,b))==0,
      my(s=approxroot(j,b));
      for(l=1,if(k==j,1,2),
        my(a=if(l==1,j,k),f=infinityevaluation(a,U,if(l==1,s,conjF(s)),t));
        V+=Mod(apply(z->(1-nfhilbert(H,z,f,places[a]))/2,C),2)),
      ensure(k==j && (P.p==47 || P.p==79));
      my(f=zeroevaluation(j,U,R,b,t));
      V+=Mod(apply(z->(1-nfhilbert(H,z,f,P))/2,C),2)));
  V
};
\\ Pure F classes on the dual curve. Entries use powers 1,a,a^2,a^3.
fvalue(v)=subst(Polrev(v),x,af);
fbasis()={[
  2,
  fvalue([18202,18565,-16514,-3713])/2210,
  fvalue([-1688,18565,-16514,-3713])/2210,
  fvalue([522,18565,-16514,-3713])/2210,
  fvalue([4067671,-18397581,-18539603,-2788463])/2210,
  fvalue([-6108,18565,-16514,-3713])/2210,
  fvalue([-328,18565,-16514,-3713])/85,
  fvalue([3591631,-281691,-3907913,-709183])/2210,
  fvalue([-40910447,-43402635,27523781,6286109])/442,
  fvalue([18446,-129955,115598,25991])/2210,
  fvalue([206283,-807099,-1606915,-263623])/2210,
  fvalue([2866991,-2301170,-10709737,-1886204])/130,
  fvalue([-50776718,-43477398,44604068,9431020])/1105,
  fvalue([5046915,5043387,-6729473,-1388662])/1105,
  fvalue([-57130143,-56080589,46286727,10162481])/2210,
  fvalue([-6260397,8593079,5420483,753739])/2210,
  fvalue([7152,18565,-16514,-3713])/2210,
  fvalue([70183,-627214,289437,74260])/442,
  fvalue([15110,-64889,-53644,-3713])/442,
  -1]};
fbits(j,z)={
  my(q=fplaces[j],u,v=nfeltval(F,z,q,&u));
  if(j==1,return(concat([v%2],Vec(lift(Mod(ideallog(F,z/(af-1)^v,fstar),2))))));
  [v%2,1-issquare(nfmodpr(F,u,q))]
};
fsign(z)=apply(s->s<0,nfeltsign(F,z));
fglobal(z)=Mod(concat(fsign(z),concat(vector(#fplaces,j,fbits(j,z))))~,2);
fsupport(z)={
  my(B=idealfactor(F,z));
  for(j=1,matsize(B)[1],ensure(isprime(B[j,1].p));
    if(!setsearch(bad,B[j,1].p),ensure(B[j,2]%2==0)))
};
fnorm(z)={
  my(v=htoF*nfalgtobasis(H,z*conjF(z)));
  ensure(v[5..8]==0);fvalue(v[1..4])
};
dualtest(G,K)={
  my(J=-3713,h=8257,Q=polredbest(x^4-2*h*x^3-6*J^2*x^2+2*h*J^2*x+J^4,1));
  F=nfinit(Q[1]);af=Q[2]/J;ensure(subst(lift(af),x,rr)==aa);
  my(bf=(1+af)/(1-af),U=(16+63*af)*(16+63*bf)*(bf-af)/(af-1)^2);
  htoF=Mat(vector(8,j,nfalgtobasis(H,aa^((j-1)%4)*ii^((j-1)\4))))^-1;
  fplaces=concat(apply(p->idealprimedec(F,p),bad));
  ensure(#fplaces==16 && fplaces[1].p==2 && fplaces[1].e==2 && fplaces[1].f==2);
  fstar=idealstar(F,idealpow(F,fplaces[1],5),2);
  my(B=fbasis(),c=fvalue([2671596,-16149533,9258130,2201809])/2210);
  for(j=1,#B,fsupport(B[j]));fsupport(c);
  my(M=Mat(apply(fglobal,B)),L=matker(Mod(Mat(apply(z->fsign(z)~,B)),2)));
  ensure(matrank(M)==20);
  ensure(matrank(Mat(apply(fglobal,[2,5,13,17])))==4);
  for(j=1,#fplaces,
    my(q=fplaces[j],p=q.p,v=nfeltval(F,U,q),C=Mod(Mat(apply(z->fbits(j,z)~,B)),2),W);
    if(p==2,
      W=matker(Mod(Mat(fbits(j,2)),2)),
      if(v%2==0,W=Mat(Mod([1,0]~,2)),
        if(p==17,W=matker(Mod(Mat(fbits(j,-2*U*(6-1))),2)),
          if(p==47 || p==79,W=Mod(matid(2),2),
            ensure((p==5 || p==13 || p==101) && q.f==1);next))));
    if(#W,L=L*matker(W~*C*L)));
  my(A=Mat([fglobal(2),fglobal(c)]),N=Mat(apply(z->fglobal(fnorm(z)),G))*K);
  ensure(#L==2 && matrank(A)==2 && matrank(concat(M*L,A))==2);
  ensure(matrank(concat(A,N))==2 && matrank(concat(A[,1],N))==2);
  print("Dual base classes: dimension 2, generated by 2 and a cyclic hidden norm")
};

residual()={
  ensure(#places==35 && bad==[2,5,13,17,47,79,101]);
  my(G=basis(-63),L=Mat(apply(z->globalbits(z),G)));
  my(U=(16+63*aa)*(16+63*bb)*(bb-aa)/pi^2);
  my(R=U*(1+ii),R2=U*(1-ii),K=Mod(matid(#G),2));
  for(j=1,#places,
    my(k=partner[j]);if(k<j,next);
    my(V=Mod(Mat(apply(z->if(j==k,bits(j,z),concat(bits(j,z),bits(k,z)))~,G)),2));
    if(j==1,K=K*matker(V);next);
    my(A=samples(j,R,R2),W=matker(A));
    if(#W,K=K*matker(W~*V*K)));
  my(v=matinverseimage(L*K,globalbits(221)));
  ensure(#K==2 && #v==2 && v!=0);
  my(W=witnesses(),Y=1+R2*pi^2-R*R2*pi^4);
  for(k=0,15,
    my(z=pi+pi^2*((k%4)+(k\4)*om),Z=1+R2*z^2-R*R2*z^4);
    ensure(bits(1,Z)==bits(1,Y)));
  for(i=1,3,
    my(b=W[i][1],t=W[i][2],f=oddproduct(U,R,G,b,t)*K);
    ensure(nfhilbert(H,b,Y,places[1])==if(i==1,-1,1));
    ensure((f==0)==(i!=2) && f*v==0));
  dualtest(G,K);
  print("A=-63 aligned: only class 221 can stop repeated global halving")
};
residual();
