\\ Degree-eight descent for the second representation at 85.
default(nbthreads,1);
default(factor_proven,1);
default(recover,0);
minus85=[1, -7, 5811/68, -169177/20, -12377/85, -1101293/340, -259503/85, 60652/85, 838384/85, 7557173/85, 2600877/340, -7873689/340, -100742692/85; 0, 0, 2525/68, -176537/20, 6887/17, 2321083/340, -945349/170, 27548/17, 5364519/340, 54193063/340, 1997443/340, 16333618/85, -226527149/170; 0, 0, -16299/68, 122817/20, -23186/85, 11835669/340, -108011/85, -92744/85, -901557/85, -16925003/170, -1435461/340, -8318863/68, 80333237/85; 0, 0, -6887/68, 6887/4, -6887/85, 2940749/340, -6887/170, -27548/85, -1026163/340, -8491671/340, -571621/340, -6053673/170, 8836021/34; 1, -8, 51263/170, 17313/10, -6238/85, 1101293/340, 0, -36663/85, 4568167/340, 4910237/170, -15566/85, 10334367/340, 49858099/85; 0, 0, 62327/85, 30073/10, -6887/17, -2321083/340, 0, -41322/17, 1356849/170, 63965799/340, -553691/170, -3220798/85, 48761022/85; 0, 0, -48897/170, 6887/10, 23186/85, -11835669/340, 0, 139116/85, 96879/340, -14875167/170, -212121/85, 17401479/340, -38186696/85; 0, 0, -20661/170, 0, 6887/85, -2940749/340, 0, 41322/85, -13774/85, -2114309/68, 41322/85, 984841/85, -10082568/85];
ensure(test)=if(!test,error("certificate failed"));
or85(P,z)=nfeltval(H,z,P);
autF(z)=subst(lift(z),x,-ii+cp[4]*rr);
pfset(v)=Set(factor(abs(v))[,1]);
allS(z)={my(A=idealfactor(H,z));for(j=1,matsize(A)[1],if(!setsearch(supp,A[j,1].p),return(0)));z!=0};
combine(v)=sum(k=1,8,cbasis[k]*v[k]);
checksupport(z)={
  ensure(z!=0);
  my(A=idealfactor(H,z));
  for(j=1,matsize(A)[1],ensure(setsearch(supp,A[j,1].p)||A[j,2]%2==0));
};
localbits(j,z)={
  my(P=qq[j],t,v=nfeltval(H,z,P,&t));
  if(P.p==2,return(concat([v%2],Vec(lift(ideallog(H,z/pih^v,dyadic))))));
  [v%2,1-issquare(nfmodpr(H,t,P))]
};
bits(j,z)=if(opp[j]==j,localbits(j,z),concat(localbits(j,z),localbits(opp[j],z)));
globalbits(z)=Mod(concat(vector(#qq,j,localbits(j,z)))~,2);
partner(P)={
 my(I=idealhnf(H,P),G=nfgaloisapply(H,autF(Mod(x,H.pol)),I));
 my(hits=select(j->qq[j].p==P.p && idealhnf(H,qq[j])==G,vector(#qq,j,j)));
 ensure(#hits==1);hits[1]
};
makefield()={
 J=6887;h=-11593;d=44861;
 my(P=x^4-2*h*x^3-6*J^2*x^2+2*h*J^2*x+J^4,Q=polredbest(P,1));
 ensure(polisirreducible(P)&&issquarefree(d));
 cp=polcompositum(Q[1],x^2+1,1)[1];
 ensure(poldegree(cp[1])==8 && polisirreducible(cp[1]));
 H=nfinit(cp[1]);
 ensure(nfcertify(H)==[]);
 ii=cp[3];rr=cp[2];aa=subst(lift(Q[2]),x,rr)/J;bb=(1+aa)/(1-aa);
 ensure(subst(P,x,J*aa)==0&&ii^2==-1&&autF(aa)==aa&&autF(ii)==-ii);
 cbasis=concat(vector(4,j,aa^(j-1)),vector(4,j,ii*aa^(j-1)));
 pih=aa-1;om=(1+(J*(aa-1/aa)-h)/85)/2;
 ensure(om^2-om==(d-1)/4);
 supp=pfset(2*85*J*d);
 ensure(pfset(H.disc)==pfset(2*85*d));
 qq=concat(apply(p->idealprimedec(H,p),supp));
 ensure(#qq==25&&qq[1].p==2&&qq[1].e==2&&qq[1].f==4&&or85(qq[1],pih)==1);
 dyadic=idealstar(H,idealpow(H,qq[1],5),1,2);
 ensure(dyadic.cyc==vector(9,j,2));
 opp=apply(partner,qq);
 reps=select(j->j<=opp[j],vector(#qq,j,j));
 ensure(#reps==15&&opp[1]==1);
 for(j=1,#qq,ensure(opp[opp[j]]==j));
 ensure(matrank(Mat(apply(globalbits,[2,5,17,113])))==4);
 my(gens=apply(combine,Vec(minus85)),au=Vec(nfgaloisconj(H)));
 ensure(#au==8);
 foreach(gens,g,checksupport(g));
 my(pool=concat(apply(g->apply(t->subst(lift(g),x,Mod(t,H.pol)),au),gens)));
 my(B=Mat(apply(globalbits,pool)),idx=Vec(matindexrank(B)[2]));
 ensure(#idx==29);
 G=apply(j->pool[j],idx)
};
localunit85(k)=sum(i=0,3, ((k>>(2*i))%4)*[1,pih,om,pih*om][i+1]);
checkdyadic(z)={
 my(P=qq[1]);ensure(autF(z)==z&&z!=0);
 my(v=or85(P,z));ensure(v%2==0);
 my(w=z/pih^v);
 ensure(sum(k=0,255,or85(P,w-localunit85(k)^2)>=5)>0)
};
localimage(j,R,aligned)={
 my(P=qq[j],R2=autF(R),V=Mat(bits(j,-R)~),v=or85(P,R),split=(opp[j]!=j));
 if(P.p==2,
   foreach(if(aligned,[180,203,221,233],[90,203,210,221]),t,
      my(X=localunit85(t));checkdyadic(X*(X-R)*(X-R2));
      V=matconcat([V,bits(j,X-R)~])),
   ensure(v==or85(P,R2)&&v==or85(P,R-R2));
   if(v%2,
     if(split,V=matconcat([V,concat(localbits(j,R*(R-R2)),localbits(opp[j],R2-R))~])),
     V=if(split,[0,0;1,0;0,0;0,1],Mat([0,1]~)))
 );
 V=Mod(V,2);
 ensure(matrank(V)==if(P.p==2,5,if(split,2,1)));
 V
};
descent85(aligned)={

 my(m=if(aligned,13,1),l=if(aligned,84,0),twist=(l-m*aa)*(l-m*bb));
 U=twist*(bb-aa)/pih^2;R=U*(1+ii);
 ensure(autF(U)==U && allS(R) && allS(R-autF(R)));
 S=Mod(matid(#G),2);
 foreach(reps,j,
   my(V=localimage(j,R,aligned),A=Mod(Mat(apply(z->bits(j,z)~,G)),2));
   if(j==1,dyimage=A);
   S=S*matker(matker(V~)~*A*S)
 );
 ensure(#S==if(aligned,2,4)&&matrank(dyimage*S)==2);
 print(if(aligned,"aligned","mixed"),", global ",#S,", dyadic ",matrank(dyimage*S))
};
makefield();
descent85(1);
descent85(0);

\\ The common classes and the rational dual curves.
ordpart85(z,p)=z/p^valuation(z,p);
bit85(a,p)=if(a%p,(1-kronecker(a,p))/2,error("zero character"));
paired85()={
  my(A=13,B=84,n=85,J=B^2-A^2,hp=-4*A*B+n^2,hm=-4*A*B-n^2);
  my(P=[5,17,71,97,61,449,113,397],V=matrix(11,8),p);
  ensure(n^2==A^2+B^2&&J==71*97&&hp==2857&&hm==-11593);
  ensure(hp^2+4*J^2==n^2*61*449&&hm^2+4*J^2==n^2*113*397);
  foreach(P,p,ensure(isprime(p)));
  for(i=1,4,
    p=P[i];V[i,i]=bit85(if(i<=2,2,3),p));
  for(i=5,8,
    p=P[i];
    for(j=1,4,V[i,j]=V[j,i]=bit85(P[j],p));
    my(k=if(i%2,i+1,i-1));
    V[i,k]=V[i,i]=bit85(P[k],p));
  for(i=1,3,
    p=P[if(i==3,4,i)];
    for(j=1,6,
      V[i+8,j]=bit85(if(P[j]!=p,P[j],if(i==3,2*(J/p)*hp,(n/p)*(B+A))),p)));
  ensure(matrank(Mod(V,2))==5);
  ensure(matrank(Mod(matrix(2,2,i,j,bit85(P[j+2],P[i])),2))==2);
  print("paired nullity 3, vertex kernel 0")
};
dual85(h,d)={
  my(C=6887^2*85^2*d,P=pfset(C),T=Set());
  ensure(h^2+4*6887^2==85^2*d);
  foreach(divisors(prod(j=1,#P,P[j])),u,
    my(ok=1);
    foreach(P,p,
      my(v=valuation(C,p),c=ordpart85(C,p),s=(u%p==0),t=ordpart85(u,p));
      if(v==1,
        if(kronecker(t*c^s,p)!=1,ok=0),
        ensure(v==2&&kronecker(c,p)==1);
        if(s,
          if(p%4==3 || kronecker(t,p)%p!=lift(Mod(-c,p)^((p-1)/4)),ok=0),
          if(kronecker(t,p)!=1,ok=0))));
    if(ok,T=setunion(T,[u])));
  ensure(T==[1,d]);
  print("dual image ",T)
};
paired85();
dual85(-11593,44861);


\\ The Cassels tangents. Input beta is defined over F, point over H=F(i).
integral85(a)=if(denominator(nfalgtobasis(H,a))!=1,error("integrality"));
oddroot85(P,a)={
  my(v=or85(P,a),u=nfbasistoalg(H,P[2]));
  ensure(v%2==0 && or85(P,u)==1);
  u=u^(v/2);
  my(t=nfmodpr(H,a/u^2,P));
  ensure(issquare(t));
  my(s=u*nfbasistoalg(H,nfmodprlift(H,sqrt(t),P)));
  ensure(or85(P,s^2-a)>v);
  while(or85(P,s^2-a)<v+8,s=(s+a/s)/2);
  s
};
\\ Tangent product at a local lift over O or T.
eval85(P,d,t,s,s2,split)={
  my(vd=or85(P,d),vu=or85(P,U),c,g,a,b);
  if(vd%2,
    a=or85(P,s^2+R/d)-or85(P,s);
    b=or85(P,s2^2+autF(R)/d)-or85(P,s2);
    c=d*(s-s2)/(2*ii)-U*(s+s2)/4+U;
    g=-d*t[2]*s-R*t[3];
    ensure(or85(P,c)<min(a,b)+min(vd,vu) && or85(P,g)<a+vd+or85(P,t[2])),
    a=or85(P,s^2-d)-or85(P,s);
    c=if(split || or85(P,s-autF(s))>or85(P,s),-U/(2*s),s/ii);
    g=t[1]-s*t[2];
    ensure(or85(P,g)<a+or85(P,t[2])));
  c*g
};
odd85(d,t,etas)={
  ensure(d==autF(d) && t[1]^2-d*t[2]^2==R*t[3]^2 && t[3]!=0);
  integral85(d);foreach(t,v,integral85(v));
  my(I=idealadd(H,t[1],idealadd(H,t[2],t[3])),
     P=Set(concat([supp,pfset(norm(d)),pfset(idealnorm(H,I))])),
     V=vector(#etas,j,1));
  foreach(P,p,
    if(p==2,next);
    my(L=idealprimedec(H,p));
    for(k=1,#L,
      my(Q=L[k],vd=or85(Q,d),vu=or85(Q,U));
      if(vu%2==0,
        ensure(vd%2==0);
        my(M0=min(vd/2,vu-vd/2),M1=vecmin([or85(Q,t[1]),or85(Q,t[2])+vd/2,or85(Q,t[3])+vu/2]));
        for(i=1,#etas,
          my(u,w=nfeltval(H,autF(etas[i]),Q,&u));ensure(w%2==0);
          if((M0+M1)%2 && !issquare(nfmodpr(H,u,Q)),V[i]=-V[i])),
        ensure(setsearch(supp,p));
        my(Q2=nfgaloisapply(H,autF(Mod(x,H.pol)),idealhnf(H,Q)));
        my(idx=select(j->idealhnf(H,L[j])==Q2,vector(#L,j,j)));
        ensure(#idx==1);
        my(j=idx[1]);if(j<k,next);
        my(rt=if(vd%2,-R/d,d),s=oddroot85(Q,rt),
           s2=if(vd%2,autF(if(j==k,s,oddroot85(L[j],rt))),s));
        my(f=eval85(Q,d,t,s,s2,j!=k));
        for(i=1,#etas,V[i]*=nfhilbert(H,autF(etas[i]),f,Q));
        if(j!=k,
          f=eval85(L[j],d,t,autF(s2),autF(s),1);
          for(i=1,#etas,V[i]*=nfhilbert(H,autF(etas[i]),f,L[j])))));
  );
  V
};
testsminus=[524831/170, 6650783/85; 13393123/170, 4811324/85; -5750809/170, -4562152/85; -1935247/170, -778231/85; 0, 0; 0, 0; 0, 0; 0, 0];
pointone=[-691877641791696577/340, 898860963026455/68, 38452051398985491/340; -47685565600377489/34, 5412159179429383/340, 14639451264946607/340; 464286445869915639/340, -952378564178357/340, -3672573898080555/68; 54559425390787279/170, -311473893861683/340, -3583006113733081/340; -11964932549745011/20, 236448524989295/34, 64983002745629/170; -221315089384189599/170, -111959004880947/170, -10887342111093537/170; 297493537762519131/340, -65517461084203/5, 271807506662683/34; 21491416199236579/85, -478739272084183/170, 387707066930068/85];
pointrelax=[-6170447010889310209/340, 23712945810568499/340, -75006067830799201/340; -3884872443642425963/340, 1456367573187119/340, -19368811554531199/34; 729376806600239947/68, -18969585612262789/340, 74573799015454177/340; 828353371734276699/340, -46365114571487/4, 5922061966284516/85; 585831426855112602/85, 636498687159514/85, 7631896463700195/68; 3620878444127531038/85, -45617778081222249/170, -247372686784251769/170; -200923040076564781/10, 204538571044183/34, 152908435180892427/340; -560592554970972121/85, 2396255509951947/170, 30489101742408669/170];
\\ The two test classes are unrestricted at two.
testclass85(z)={
  ensure(z==autF(z));checksupport(z);
  ensure(#matinverseimage(Mat(apply(globalbits,G)),globalbits(z))==#G);
  foreach(reps,j,
    if(j==1,next);
    my(V=localimage(j,R,0));
    ensure(#matinverseimage(V,Mod(bits(j,z)~,2))==#V));
};
response85()={
  my(tests=apply(combine,Vec(testsminus)),
     points=apply(t->apply(combine,Vec(t)),[pointone,pointrelax]),
     t=pih/(aa*bb),Y=1+autF(R)*t^2-R*autF(R)*t^4,
     B=S*matker(dyimage*S));
  ensure(#B==2);
  my(hidden=vector(#B,i,prod(j=1,#G,if(B[j,i],G[j],1))));
  foreach(tests,z,testclass85(z));
  my(x0=bb^2*(aa^2+1)/pih^2,y0=(aa^2+1)*(bb-aa)*bb^2/pih^3,known=[-R,x0-R]);
  ensure(y0^2==x0*(x0-R)*(x0-autF(R)));
  ensure(matrank(Mat(apply(z->Mod(localbits(1,z)~,2),known)))==2);
  ensure(matrank(matconcat([dyimage*S,Mod(localbits(1,Y)~,2)]))==3);
  foreach(tests,z,foreach(concat(known,[Y]),u,ensure(nfhilbert(H,z,u,qq[1])==1)));
  my(M=vector(2,i,odd85(tests[i],points[i],hidden)));
  ensure(matrank(Mod(matrix(2,2,i,j,(1-M[i][j])/2),2))==2);
  print("target outside the localization, half characters ",M);
};
response85();
