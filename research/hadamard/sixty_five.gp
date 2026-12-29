\\ The cyclic quartic cover at denominator 65. Run in a fresh GP session.
default(nbthreads,1); default(recover,0);
ensure(t)=if(!t,error("certificate failed"));
conjF(z)=subst(lift(z),x,-ii+cp[4]*rr);
elt(v)=sum(j=1,8,v[j]*aa^((j-1)%4)*ii^((j-1)\4));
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
bits(j,z)={
  my(P=places[j],u,v=nfeltval(H,z,P,&u));
  if(P.p==2,return(concat([v%2],Vec(lift(Mod(ideallog(H,z/pi^v,dyadic),2))))));
  [v%2,1-issquare(nfmodpr(H,u,P))]
};
globalbits(z)=Mod(concat(vector(#places,j,bits(j,z)))~,2);

\\ Each vector is relative to the powers 1,a,a^2,a^3 followed by their
\\ multiples by i. The seeds and their conjugates give the global basis.
basis(M)={
  my(seeds=if(M==33,[
    elt([-328836,-686411,-4005492,-1123803,339428,530593,3554006,894539])/260,
    elt([-928,10235,-6334,-2047,-7782,-10235,6334,2047])/130,
    elt([2322,10235,-6334,-2047,-21988,10235,-6334,-2047])/130,
    elt([-19804,-122820,76008,24564,8930,-51175,31670,10235])/130,
    aa-1,
    elt([0,0,0,0,-365938,5521,106520,22517])/130,
    elt([-1180147,-1294435,968599,329567,-2063999,-1950645,704583,178089])/260],[
    elt([5843330,6104422,-10358133,-2112697,33844887,30479418,-25395456,-5521231])/2210,
    elt([-19890,0,0,0,27042,18565,-16514,-3713])/2210,
    elt([22622,18565,-16514,-3713,-2210,0,0,0])/2210,
    elt([-125378384,-85770423,95489150,19987079,-65671390,-49612163,58771702,12182353])/4420,
    elt([-983754,3759814,7362982,1203012,-1384268,5697891,12842342,2179531])/2210,
    1+ii,
    elt([-700180,-112769,-325294,-63121,-1940743,71466,853247,155946])/4420,
    elt([5133955,-46397357,21429583,5528657,0,0,0,0])/2210,
    elt([522725,3379885,-1267015,-798295,-5540849,-391105,2346403,323031])/4420]));
  my(G=List(),L=matrix(2*#places+8,0),aut=nfgaloisconj(H));
  for(k=1,#seeds,for(j=1,#aut,
    my(z=subst(lift(seeds[k]),x,Mod(aut[j],H.pol)),c=globalbits(z));
    if(matrank(concat(L,c))>#L,
      support(z,1);L=concat(L,c);listput(G,z))));
  ensure(#L==#places+4 && matrank(L)==#L);
  Vec(G)
};

\\ Test in the base completion, where v(2)=2 and pi is a uniformizer.
square2(y)={
  ensure(conjF(y)==y);
  my(P=places[1],v=nfeltval(H,y,P));if(v%2,return(0));
  my(u=y/pi^v);
  for(j=1,#sq4,if(nfeltval(H,u-sq4[j],P)>=5,return(1)));
  0
};
samples2(R,R2)={
  my(P=places[1],B=Mat(Mod(bits(1,-R),2)));
  for(v=-1,6,for(k=0,255,
    my(u=sum(j=0,3, ((k>>(2*j))%4)*[1,pi,om,om*pi][j+1]));
    if(nfeltval(H,u,P)!=0,next);
    my(X=pi^v*u);
    if(square2(X*(X-R)*(X-R2)),
      B=matconcat([B;Mod(bits(1,X-R),2)]);
      if(matrank(B)==5,return(B)))));
  error("insufficient dyadic samples")
};
samples(j,R,R2)={
  if(j==1,return(samples2(R,R2)));
  my(P=places[j],s=partner[j],v=nfeltval(H,R,P));
  ensure(nfeltval(H,R2,P)==v && nfeltval(H,R-R2,P)==v);
  if(v%2==0,return(Mod(if(s==j,Mat([0,1]),[0,1,0,0;0,0,0,1]),2)));
  if(s==j,return(Mod(Mat(bits(j,-R)),2)));
  my(t=concat(bits(j,-R),bits(s,-R)));
  my(u=concat(bits(j,R*(R-R2)),bits(s,R2-R)));
  Mod(Mat([t~,u~])~,2)
};

\\ For the second orientation, the class beta is a square at all
\\ places of H above 2,5,13,17,47,79,101. At an odd place lift its root.
rootbeta(j)={
  my(P=places[j],v=nfeltval(H,beta,P));ensure(v%2==0);
  my(u=nfbasistoalg(H,P[2])^(v/2));
  my(s=u*nfbasistoalg(H,nfmodprlift(H,sqrt(nfmodpr(H,beta/u^2,P)),P)));
  while(nfeltval(H,s^2-beta,P)<v+6,s=(s+beta/s)/2);
  s
};
tangentvalue(j,U,s,t)={
  my(P=places[j],v=nfeltval(H,s,P),n=nfeltval(H,s^2-beta,P)-v);
  my(l0=if(j==partner[j] && nfeltval(H,s-conjF(s),P)==v,s/ii,-U/(2*s)));
  my(l2=t[1]-s*t[2]);
  ensure(nfeltval(H,l2,P)<n+nfeltval(H,t[2],P));
  l0*l2
};
pairtest(U,R,G,K)={
  my(t=[
    elt([89317905262973,4853770813833,-45586002813303,-7133371693775,14672909187307,543927308805893,-117955206283481,-39452689379731])/4420,
    elt([-4572072392509,-9096706924235,7005795055943,1519237059861,-12312191435003,24252488396613,3909487562109,-250718271711])/4420,
    elt([-8927247961419,-19245086723262,12028794776711,2755101680148,8019386666493,31718287236128,-17338844543223,-4170986148580])/2210]);
  ensure(t[1]^2-beta*t[2]^2==R*t[3]^2 && t[3]!=0);
  my(B=Mat(apply(z->globalbits(z),G)));
  ensure(#matinverseimage(B*K,globalbits(beta))>0);
  my(C=apply(z->conjF(z),G),V=Mod(vector(#G,i,0),2));
  my(I=idealadd(H,t[1],idealadd(H,t[2],t[3])),P=idealfactor(H,I));
  for(j=1,matsize(P)[1],
    my(Q=P[j,1]);ensure(isprime(Q.p));
    if(!setsearch(bad,Q.p) && P[j,2]%2,
      V+=Mod(apply(z->my(u);nfeltval(H,z,Q,&u);1-issquare(nfmodpr(H,u,Q)),C),2)));
  for(j=1,#places,
    my(Q=places[j],k=partner[j]);
    if(!setsearch(bad,Q.p),next);
    ensure(vecsum(bits(j,beta))==0);
    if(j==1 || k<j,next);
    my(s=rootbeta(j));
    for(l=1,if(j==k,1,2),
      my(a=if(l==1,j,k),f=tangentvalue(a,U,if(l==1,s,conjF(s)),t));
      V+=Mod(apply(z->(1-nfhilbert(H,z,f,places[a]))/2,C),2)));
  ensure(V*K!=0);
  print("Nonzero Cassels pairing on the dyadic kernel")
};

verify(M,B,m,l)={
  my(J=B^2-M^2,h=65^2-4*M*B,d=5*65^2-8*M*B);
  my(f=x^4-2*h*x^3-6*J^2*x^2+2*h*J^2*x+J^4,Q=polredbest(f,1));
  cp=polcompositum(Q[1],x^2+1,1)[1];
  H=nfinit(cp[1]);ii=cp[3];rr=cp[2];
  aa=subst(lift(Q[2]),x,rr)/J; bb=(1+aa)/(1-aa);
  ensure(polisirreducible(f) && poldegree(H.pol)==8 && H.sign==[0,4]);
  ensure(subst(f,x,J*aa)==0 && subst(f,x,J*bb)==0);
  ensure(ii^2==-1 && conjF(ii)==-ii && conjF(aa)==aa);
  pi=aa-1;om=(1+(J*(aa-1/aa)-h)/65)/2;
  ensure((2*om-1)^2==d);
  bad=Vec(factor(2*65*abs(J)*d)[,1]);
  S=if(M==33,bad,Set(concat(bad,[31,137])));
  ensure(H.disc==if(M==33,2^8*65^4*6341^6,2^8*65^4*17^4*101^6));
  places=concat(apply(p->idealprimedec(H,p),S));
  partner=vector(#places,j,mate(j));
  ensure(#places==if(M==33,25,35));
  ensure(#idealprimedec(H,2)==1 && places[1].e==2 && nfeltval(H,pi,places[1])==1);
  dyadic=idealstar(H,idealpow(H,places[1],5),2);
  sq4=vector(256,k,sum(j=0,3, (((k-1)>>(2*j))%4)*[1,pi,om,om*pi][j+1])^2);
  ensure(matrank(Mat(apply(z->globalbits(z),[2,5,13,17])))==4);
  my(G=basis(M),U=(l-m*aa)*(l-m*bb)*(bb-aa)/pi^2);
  my(R=U*(1+ii),R2=U*(1-ii),K=Mod(matid(#G),2),L0);
  support(U,0);
  for(j=1,#places,
    my(P=places[j],k=partner[j]);
    ensure(partner[k]==j);
    if(!setsearch(bad,P.p),ensure(nfeltval(H,U,P)==0));
    if(k<j,next);
    my(V=Mod(Mat(apply(z->if(j==k,bits(j,z),concat(bits(j,z),bits(k,z)))~,G)),2));
    my(A=samples(j,R,R2),W=matker(A));
    ensure(matrank(A)==if(j==1,5,if(j==k,1,2)));
    if(j==1,L0=V);
    if(#W,K=K*matker(W~*V*K)));
  print("A=",M,", global basis ",#G,", Selmer dimension ",#K);
  ensure(#K==if(M==33,2,4) && matrank(L0*K)==2);
  if(M==-63,beta=221;pairtest(U,R,G,K*matker(L0*K)))
};
verify(33,56,33,56);
verify(-63,16,1,0);
