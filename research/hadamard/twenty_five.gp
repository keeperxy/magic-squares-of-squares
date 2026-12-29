\\ The cyclic quartic cover at 25. Run in a fresh PARI/GP session.
\\ All candidate supports and the rank of their localizations are verified below.
default(nbthreads,1);
ensure(test) = if(!test,error("certificate failed"));
autF(z) = subst(lift(z),x,-rt2+cp[4]*rr);
partner(j) = {
  my(P=places[j],gen=autF(nfbasistoalg(H,P[2])),hits);
  hits=select(k -> places[k].p==P.p && nfeltval(H,gen,places[k])>0,
              vector(#places,k,k));
  ensure(#hits==1);
  hits[1]
};
checksupport(z,parity) = {
  my(fac=idealfactor(H,z));
  for(k=1,matsize(fac)[1],
    ensure(isprime(fac[k,1].p));
    if(!setsearch(support,fac[k,1].p),ensure(parity && fac[k,2]%2==0)))
};
localbits(j,z) = {
  my(P=places[j],u,v=nfeltval(H,z,P,&u));
  if(P.p==2,
    return(concat([v%2],Vec(lift(Mod(ideallog(H,z/pih^v,dyadic),2))))));
  [v%2,1-issquare(nfmodpr(H,u,P))]
};
bits(j,z) = if(partners[j]==j,localbits(j,z),concat(localbits(j,z),localbits(partners[j],z)));

\\ H/F is ramified above two, unramified nonsplit above 109, and
\\ split at the other listed places. At a nonsplit place z lies in F.
localsquare(j,z) = {
  my(P=places[j],v=nfeltval(H,z,P),u);
  if(partners[j]!=j,return(vecsum(localbits(j,z))==0));
  ensure(autF(z)==z);
  if(P.p==2,
    if(v%4,return(0));
    u=z/pif^(v/2);
    for(l=1,#sq4,if(nfeltval(H,u-sq4[l],P)>=10,return(1)));
    return(0));
  ensure(P.p==109 && nfeltval(H,aa^2+1,P)==1);
  !(v%2) && nfmodpr(H,z/(aa^2+1)^v,P)^54==1
};

\\ In a split pair, transport the second class to the partner prime.
rootbits(j,R,R2) = concat(localbits(j,R*(R-R2)),localbits(partners[j],R2-R));
rows(V) = Mod(Mat(apply(z -> z~,Vec(V)))~,2);
samples(j,R,R2) = {
  my(P=places[j],p=P.p,split=partners[j]!=j);
  my(w=if(p==2,pif,if(P.e==4,aa^2+1,p)),g=if(p==2,omg,rr));
  my(goal=if(p==2,5,if(split,2,1)),B=List(),Y2,X,u,XP);
  listput(B,bits(j,-R));
  if(split,listput(B,rootbits(j,R,R2)));
  if(matrank(rows(B))==goal,return(rows(B)));
  my(Xs=if(split,[0,R,R2],[0]),k=if(p==2,255,min(p,19)-1));
  for(v=if(p==2,-1,nfeltval(H,R,P)-1),12, for(t=0,if(p==2,0,4), for(n=0,k,
    if(p==2,
      u=sum(b=0,3, ((n>>(2*b))%4)*[1,w,g,g*w][b+1]),u=n+t*g);
    if(u==0 || nfeltval(H,u,P)!=0,next);
    for(l=1,#Xs,
      X=Xs[l]+w^v*u;
      Y2=X*(X-R)*(X-R2);
      if(Y2!=0 && localsquare(j,Y2),
        XP=if(split,concat(localbits(j,X-R),localbits(partners[j],autF(X)-R)),
              localbits(j,X-R));
        listput(B,XP);
        if(matrank(rows(B))==goal,return(rows(B)))
      )
    )
  )));
  error("insufficient local samples")
};

\\ Seven orbit representatives. The eight coordinates in each elem() call
\\ are relative to 1,a,a^2,a^3 followed by their multiples by sqrt(2).
elem(V)=sum(j=1,8,V[j]*aa^((j-1)%4)*rt2^((j-1)\4));
classbasis()={
  my(seeds=[rt2,aa^2+1,3+5*rt2,
    elem([-5603/50, -284/25, -527/50, 0, 527/50, -4702/25, -3364/25, 1581/50]),
    elem([5526/25, -9404/25, 1054/25, 0, 36086/125, 72883/250, -290821/250, 24242/125]),
    elem([-723/2, 2966/25, 134607/50, -12121/25, 23806/125, -43407/250, -71941/250, 8432/125]),
    elem([-296033/125, 175913/125, 247244/125, -46376/125, 76031/50, -46578/25, -65863/50, 6851/25])]);
  my(aut=nfgaloisconj(H),G=List(),L=matrix(64,0));
  for(i=1,#seeds,for(j=1,#aut,
    my(q=subst(lift(seeds[i]),x,Mod(aut[j],H.pol)));
    my(c=Mod(concat(apply(z -> z<0,nfeltsign(H,q)),
                    concat(vector(#places,b,localbits(b,q))))~,2));
    if(matrank(concat(L,c))>#L,
      checksupport(q,1);L=concat(L,c);listput(G,q))));
  ensure(#G==32 && matrank(L)==32);
  Vec(G)
};

rankbound() = {
  my(j0=(-24-7*aa)*(-24-7*bb),U=j0*(bb-aa)/pif^2);
  my(R=2*U*(-1+rt2),R2=2*U*(-1-rt2));
  checksupport(R*R2,0); checksupport(R-R2,0);
  my(negative=select(t -> nfeltsign(H,R)[t]<0,vector(8,i,i)));
  ensure(#negative==4);
  my(B=matrix(4,#units,i,j,nfeltsign(H,units[j])[negative[i]]<0));
  for(k=1,#representatives,
    my(j=representatives[k],V=Mod(Mat(apply(z -> bits(j,z)~,units)),2));
    my(A=samples(j,R,R2),W=matker(A));
    if(matsize(W)[2],B=matconcat([B;W~*V]))
  );
  my(dim=#units-matrank(Mod(B,2)));
  ensure(dim==2);
  print("Surviving Kummer dimension ",dim)
};

verify() = {
  my(J=527,h=1297,P=x^4-2*h*x^3-6*J^2*x^2+2*h*J^2*x+J^4,Q=polredbest(P,1));
  cp=polcompositum(Q[1],x^2-2,1)[1];
  H=nfinit(cp[1]);
  rr=cp[2]; rt2=cp[3]; aa=subst(lift(Q[2]),x,rr)/J; bb=(aa+1)/(1-aa);
  ensure(polisirreducible(P) && poldegree(cp[1])==8 && Mod(x,cp[1])==rt2+cp[4]*rr);
  ensure(subst(P,x,J*aa)==0 && subst(P,x,J*bb)==0 && rt2^2==2);
  ensure(autF(aa)==aa && autF(bb)==bb && autF(rt2)==-rt2);
  ensure(H.sign==[8,0] && H.disc==2^16*41^6*109^6);
  omg=(1+(J*(aa-1/aa)-h)/25)/2;
  ensure((2*omg-1)^2==4469);
  pif=aa-1;
  support=[2,5,17,31,41,109];
  places=concat(apply(p -> idealprimedec(H,p),support));
  partners=vector(#places,j,partner(j));
  representatives=select(j -> j<=partners[j],vector(#places,j,j));
  ensure(#places==24 && #representatives==13);
  ensure(#idealprimedec(H,17)==8 && #idealprimedec(H,2)==1);
  ensure(places[1].e==4 && places[1].f==2 && nfeltval(H,pif,places[1])==2);
  for(j=1,#places,
    ensure(partners[partners[j]]==j);
    ensure((partners[j]==j)==(places[j].p==2 || places[j].p==109));
    if(places[j].p==109,ensure(places[j].e==4 && places[j].f==2))
  );
  pih=nfbasistoalg(H,places[1][2]);
  ensure(nfeltval(H,pih,places[1])==1);
  dyadic=idealstar(H,idealpow(H,places[1],9),2);
  ensure(dyadic.cyc==[48,8,4,4,2,2,2,2,2]);
  sq4=vector(256,n,sum(b=0,3, (((n-1)>>(2*b))%4)*[1,pif,omg,omg*pif][b+1])^2);

  units=classbasis();
  print("Independent global classes ",#units);
  rankbound()
};
verify();
