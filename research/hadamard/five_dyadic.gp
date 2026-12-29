\\ Vertex five, full two-descent. Run with PARI/GP 2.17.3 or 2.19.1 in a fresh session.
\\ All vectors of square classes in the linear algebra are over F_2.
default(nbthreads, 1);
ensure(ok) = if (!ok, error("certificate failed"));

bar(z) = subst(lift(z), x, -ii+compo[4]*rr);
supported(z) = {my(n=abs(norm(z))); for(j=1,#rationalprimes, n /= rationalprimes[j]^valuation(n,rationalprimes[j])); n==1};
unitrep(z) = nfbasistoalg(field,nffactorback(field,matconcat([z[,1],lift(Mod(z[,2],2))])));
partner(j) = {
  my(P=places[j], gen=bar(nfbasistoalg(field,P[2])), hits);
  hits=select(k -> places[k].p==P.p && nfeltval(field,gen,places[k])>0, vector(#places,k,k));
  ensure(#hits==1);
  hits[1]
};
\\ Six local bits above 2, two per prime elsewhere. The first is
\\ valuation parity. At 2 take unit coordinates modulo (1+i)^5.
localbits(j,z) = {
  my(P=places[j], u, v=nfeltval(field,z,P,&u));
  if(P.p==2,
    return(concat([v%2],Vec(lift(Mod(ideallog(field,z/(1+ii)^v,dyadic[j]),2))))));
  [v%2,1-issquare(nfmodpr(field,u,P))]
};
bits(j,z) = if(partners[j]==j,localbits(j,z),concat(localbits(j,z),localbits(partners[j],z)));

\\ Test whether a nonzero element of F is square in the completion of F.
\\ At 7 its unit residue lies in F_7 inside F_49. At 2 test modulo 8
\\ in the unramified quadratic field, whose valuations double in H.
localsquare(j,z) = {
  my(P=places[j], v=nfeltval(field,z,P), u);
  if(P.p==2,
    if(v%4,return(0));
    u=z/2^(v/2);
    for(k=1,16, if(nfeltval(field,u-squares4[k],P)>=6,return(1)));
    return(0));
  if(P.p==7,return(!(v%2) && nfmodpr(field,z/7^v,P)^3==1));
  localbits(j,z)==[0,0]
};

\\ On the unscaled equation Y^2=X((X-D)^2+C^2), sample points whose
\\ independent Kummer classes already attain dim E(F_v)/2E(F_v).
rows(V) = Mod(Mat(apply(z -> z~,Vec(V)))~,2);
samples(j,D,C) = {
  my(P=places[j], p=P.p, w=if(p<=7,p,if(p==29,aa,bb)));
  my(g=if(p==29,(1+bb)/2,omg), k=if(p==2,8,if(p<=7,p^3,p)));
  my(h=if(p==2 || p>=17,k,1), goal=if(p==2,3,if(p==7,1,2)));
  my(X,Y2,B=List());
  listput(B,bits(j,-D-ii*C));
  if(matrank(rows(B))==goal,return(rows(B)));
  for(v=-2,14, for(u=0,k-1, for(t=0,h-1,
    if(u%p==0 && t%p==0,next);
    X=w^v*(u+t*g);
    Y2=X*((X-D)^2+C^2);
    if(Y2!=0 && localsquare(j,Y2),
      listput(B,bits(j,X-D-ii*C));
      if(matrank(rows(B))==goal,return(rows(B)))
    )
  )));
  error("insufficient local samples")
};

checktwist(twist) = {
  my(D=twist*(pp*qq+196), C=14*twist*(pp-qq));
  my(B=matrix(0,#units), D1, V, A, W, H);
  for(k=1,#representatives,
    my(j=representatives[k]);
    V=Mod(Mat(apply(z -> bits(j,z)~,units)),2);
    if(places[j].p==2 && nfeltval(field,D/4,places[j])==2,
      ensure(nfeltval(field,C/4,places[j])==0);
      D1=V);
    A=samples(j,D,C);
    W=matker(A);
    if(matsize(W)[2], B=matconcat([B;W~*V]))
  );
  H=matker(B);
  ensure(matsize(H)[2]==3 && matrank(D1*H)==3);
  print("twist ",twist,", surviving dimension ",matsize(H)[2],", rank at v1 ",matrank(D1*H))
};

verify() = {
  \\ H = Q(sqrt(29), sqrt(221), i). Complex conjugation fixes F.
  compo = polcompositum(x^4-500*x^2+192^2, x^2+1, 1)[1];
  field = bnfinit(compo[1], 1);
  rr = compo[2]; ii = compo[3];
  aa = (rr-192/rr)/2; bb = (rr+192/rr)/2;
  ensure(aa^2==29 && bb^2==221 && ii^2==-1);
  ensure(poldegree(compo[1])==8 && Mod(x,compo[1])==ii+compo[4]*rr);
  ensure(bar(aa)==aa && bar(bb)==bb && bar(ii)==-ii);
  pp = 23+5*aa; qq = 73+5*bb;
  omg = (1+aa)/2;
  rationalprimes = [2,5,7,13,17,29];
  places = concat(apply(p -> idealprimedec(field,p),rationalprimes));
  ensure(supported(pp-qq) && supported((pp^2+196)*(qq^2+196)));

  \\ The S-class group is trivial. Use representatives of the S-unit
  \\ generators formed by reducing exponents in their factorizations.
  classes = Mat(apply(P -> bnfisprincipal(field,P,0),places));
  ensure(field.no==2304);
  ensure(mathnf(concat(matdiagonal(field.cyc),classes))==matid(#field.cyc));
  units = apply(unitrep,bnfunits(field,places)[1]);
  ensure(#places==22 && #units==26);

  partners = vector(#places,j,partner(j));
  representatives = select(j -> j<=partners[j],vector(#places,j,j));
  ensure(#representatives==14);
  for(j=1,#places, ensure(partners[partners[j]]==j && (partners[j]==j)==(places[j].p==2 || places[j].p==7)));

  dyadic = vector(2,j,idealstar(field,idealpow(field,places[j],5),2));
  for(j=1,2, ensure(places[j].p==2 && places[j].e==2 && places[j].f==2 && dyadic[j].cyc==[24,4,2,2,2]));
  squares4 = vector(16,n,((n-1)%4+((n-1)\4)*omg)^2);
  checktwist(1);
  checktwist(13);
  ensure(bnfcertify(field)==1);
  print("Certified.");
};
verify();
