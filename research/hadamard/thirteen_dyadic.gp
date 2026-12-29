\\ Vertex thirteen, full two-descent. Run in a fresh PARI/GP session.
\\ Square classes in the linear algebra are over F_2.
default(nbthreads, 1);
ensure(ok) = if(!ok,error("certificate failed"));

\\ The nontrivial automorphism of H/F negates sqrt(365) and fixes i.
autF(z) = subst(lift(z), x, ii+compo[4]*(bb-aa));
partner(j) = {
  my(P=places[j], gen=autF(nfbasistoalg(field,P[2])), hits);
  hits=select(k -> places[k].p==P.p && nfeltval(field,gen,places[k])>0,
              vector(#places,k,k));
  ensure(#hits==1);
  hits[1]
};
supported(z) = {
  my(n=abs(norm(z)));
  for(j=1,#rationalprimes,n/=rationalprimes[j]^valuation(n,rationalprimes[j]));
  n==1
};
unitrep(z) = nfbasistoalg(field,nffactorback(field,matconcat([z[,1],lift(Mod(z[,2],2))])));

\\ Each prime has its own coordinates for the local square classes.
localbits(j,z) = {
  my(P=places[j], u, v=nfeltval(field,z,P,&u));
  if(P.p==2,
    return(concat([v%2],Vec(lift(Mod(ideallog(field,z/(1+ii)^v,dyadic[j]),2))))));
  [v%2,1-issquare(nfmodpr(field,u,P))]
};
bits(j,z) = if(partners[j]==j,localbits(j,z),concat(localbits(j,z),localbits(partners[j],z)));

\\ At split places F_v is identified with H_j. At nonsplit places
\\ H_j/F_v is totally ramified quadratic and p is uniformizing in F_v.
localsquare(j,z) = {
  my(P=places[j],v=nfeltval(field,z,P));
  if(partners[j]!=j,return(vecsum(localbits(j,z))==0));
  ensure(autF(z)==z);
  !(v%4) && issquare(nfmodpr(field,z/P.p^(v/2),P))
};

\\ At a split place the point (R,0) contributes the derivative at R
\\ in the first component and R-R' in the second, transported by sigma.
rootbits(j,R,R2) = concat(localbits(j,R*(R-R2)),localbits(partners[j],R2-R));
rows(V) = Mod(Mat(apply(z -> z~,Vec(V)))~,2);
samples(j,R,R2) = {
  my(P=places[j], p=P.p, split=partners[j]!=j);
  my(w=if(p==2,1+ii,if(p==53,bb,p)), g=if(p==53,ii,(1+bb)/2));
  my(goal=if(p==2,6,if(split,2,1)), B=List(), Y2, X, u, XP);
  listput(B,bits(j,-R));
  if(split,listput(B,rootbits(j,R,R2)));
  if(matrank(rows(B))==goal,return(rows(B)));
  my(Xs=if(split,[0,R,R2],[0]), k=if(p==2,255,min(p,19)-1));
  for(v=if(p==2,-2,0),12, for(t=0,if(p==2,0,4), for(n=0,k,
    if(p==2,
      u=sum(b=0,3, ((n>>(2*b))%4)*[1,ii,g,g*ii][b+1]),u=n+t*g);
    if(u==0 || nfeltval(field,u,P)!=0,next);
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

checktwist(twist) = {
  my(R=twist*(pp-autF(qq))*(238*ii-qq)/4,R2=autF(R));
  my(t0=if(twist==1,0,-60/119^2));
  my(X0=twist*(pp-qq)*(pp-autF(qq))*(1-238*ii*t0)/(4*(1-pp*t0)));
  ensure(X0!=0 && autF(X0)==X0 && supported(R*R2) && supported(R-R2));
  my(B=matrix(0,#units), D1, V, A, W, H);
  for(k=1,#representatives,
    my(j=representatives[k]);
    V=Mod(Mat(apply(z -> bits(j,z)~,units)),2);
    if(places[j].p==2,D1=V);
    A=samples(j,R,R2);
    W=matker(A);
    ensure(W~*bits(j,X0-R)~==0);
    if(matsize(W)[2], B=matconcat([B;W~*V]))
  );
  H=matker(B);
  my(S=D1*H,T=Mod(Mat([bits(1,-R)~,rootbits(1,R,R2)~]),2));
  my(Y=Mod(bits(1,1+4*R2)~,2));
  my(ranks=[matsize(H)[2],matrank(S),matrank(T),matrank(concat(S,T)),
            matrank(concat(concat(S,T),Y))]);
  ensure(ranks==[2,2,2,3,4]);
  ensure(matrank(concat(S,Mod(bits(1,-R)~,2)))==2);
  print("twist ",twist,", dimensions ",ranks)
};

verify() = {
  \\ H = Q(i, sqrt(365), sqrt(53)), F = Q(i, sqrt(53)).
  compo=polcompositum(x^4-836*x^2+312^2,x^2+1,1)[1];
  field=bnfinit(compo[1],1);
  rr=compo[2]; ii=compo[3];
  aa=(rr+312/rr)/2; bb=(rr-312/rr)/2;
  ensure(aa^2==365 && bb^2==53 && ii^2==-1);
  ensure(poldegree(compo[1])==8 && Mod(x,compo[1])==ii+compo[4]*rr);
  ensure(autF(aa)==-aa && autF(bb)==bb && autF(ii)==ii);
  pp=409+65*bb; qq=71+13*aa;
  rationalprimes=[2,5,7,13,17,53,73];
  places=concat(apply(p -> idealprimedec(field,p),rationalprimes));

  \\ Verify generation of the class group and form S-unit representatives.
  classes=Mat(apply(P -> bnfisprincipal(field,P,0),places));
  ensure(field.no==1920);
  ensure(mathnf(concat(matdiagonal(field.cyc),classes))==matid(#field.cyc));
  units=apply(unitrep,bnfunits(field,places)[1]);
  ensure(#places==30 && #units==34);

  partners=vector(#places,j,partner(j));
  representatives=select(j -> j<=partners[j],vector(#places,j,j));
  ensure(#representatives==17 && partners[1]==2);
  for(j=1,#places,
    ensure(partners[partners[j]]==j);
    ensure((partners[j]==j)==(places[j].p==5 || places[j].p==73));
    if(partners[j]==j,ensure(places[j].e==2 && places[j].f==2))
  );
  dyadic=vector(2,j,idealstar(field,idealpow(field,places[j],5),2));
  for(j=1,2,ensure(places[j].p==2 && places[j].e==2 && places[j].f==2 &&
                   dyadic[j].cyc==[24,4,2,2,2]));
  checktwist(1);
  checktwist(-1547);
  ensure(bnfcertify(field)==1);
  print("Certified.")
};
verify();
