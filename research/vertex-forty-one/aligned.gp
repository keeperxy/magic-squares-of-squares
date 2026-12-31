\\ Aligned branch at t0=-40/9. Run through verify.gp.
read("research/vertex-forty-one/data.gp");
p2=PK[1];
xclass=1+a41^2;
last41=1+2*Ua*pi41^2-2*Ua^2*pi41^4;
{aligned41()=
  my(L=localdata(K,p2));
  require(da!=0 && N!=0 && nfeltissquare(K,N/205) && !nfeltissquare(K,N),"nontrivial norm");
  require(!nfeltissquare(K,da) && !nfeltissquare(K,-da),"nontrivial pure class");
  require(image(K,L,N)==0 && image(K,L,-1)!=0,"dyadic classes");
  require(matrank(classes(K,L,[2,xclass]))==2 &&
          matrank(classes(K,L,[2,xclass,last41]))==3,"last formal abscissa");
  require(valuation(-40/9,2)>=2 && ord41(p2,Ua)==-1,"formal data")
}
aligned41();

\\ Each extension uses an explicit embedding of K and a chosen square root.
{octic41(d)=
  my(Z=polcompositum(Kpol,z^2-d,1),p,T,H,e0,q0);
  require(#Z==1,"disjoint quadratic extension");
  p=Z[1]; T=polredbest(p[1],1); H=nfinit(T[1]);
  e0=subst(lift(p[2]),z,T[2]); q0=subst(lift(p[3]),z,T[2]);
  require(H.sign==[8,0] && nfcertify(H)==[] && subst(Kpol,z,e0)==0 && q0^2==d,"octic data");
  [H,e0,q0]
}
inc41(e0,t)=subst(lift(t),z,e0);
elt8(e0,q0,V)=inc41(e0,elt41(V[1..4]))+q0*inc41(e0,elt41(V[5..8]));

\\ The approximate roots only propose rational intervals.
boxes41=Map();
{signR(H,t)=
  if(t==0,return(vector(8,i,0)));
  my(p=H.pol,f=lift(t),V);
  if(!mapisdefined(boxes41,p,&V),
    my(a=apply(x0->floor(2^30*x0),polrootsreal(p)));
    require(#a==8,"real roots");
    V=vector(8,i,[a[i],a[i]+1]/2^30);
    for(i=1,8,
      require((i==1||a[i]>a[i-1]) && polsturm(p,V[i])==1,"isolating interval"));
    mapput(boxes41,p,V));
  vector(8,i,
    my(l=V[i][1],h=V[i][2],m);
    while(!subst(f,z,l)||!subst(f,z,h)||polsturm(f,[l,h]),
      m=(l+h)/2;
      if(polsturm(p,[l,m]),h=m,l=m));
    sign(subst(f,z,l)))
}
read("research/vertex-forty-one/dual.gp");
read("research/vertex-forty-one/intermediate.gp");
print("Both branches at denominator 41 verified.");
