\\ Composite oriented vertices. See composite-cm.md.
\\ Run in a fresh session with gp -fq -s 256M composite_cm.gp.
default(nbthreads,1);
default(recover,0);
default(factor_proven,1);
setrand(17);
require(ok,msg)=if(!ok,error(msg));
bits(V)=Mod(V,2);
pfactors(n)=Set(factor(abs(n))[,1]);
oddprimes(n)=select(p->valuation(n,p)%2,pfactors(n));
star(q)=if(q%4==1,q,-q);
leg(x,p)=if(x%p,(1-kronecker(x,p))/2,error("zero character"));
nullity(A)=matsize(A)[2]-matrank(bits(A));

\\ The common class [K/ell], edge denominator Z and aligned classes.
gridtests(A,B,n,J)={
  my(Q=select(q->q%24==1||q%24==23,pfactors(J)),
     R=Set(concat([pfactors(n),oddprimes(n^2+A^2),oddprimes(n^2+B^2),
                  oddprimes(5*n^2+8*A*B),oddprimes(5*n^2-8*A*B)])),
     T=oddprimes(J),D=select(p->p%8==1,oddprimes(n)),V);
  R=select(p->p!=2,R);
  require(nullity(matrix(#R,#Q,i,j,leg(star(Q[j]),R[i])))==0,"four norms");
  V=matrix(#D,#T,i,j,leg(T[j],D[i]));
  require(nullity(matconcat([V~;matrix(1,#D,i,j,D[j]%16==9);
                     matrix(1,#D,i,j,Mod(2,D[j])^((D[j]-1)/4)!=1)]))==0,"edge class")

};

\\ Restrict the aligned matrix to one sign, with squarefree d.
alignedtest(A,B,n,J,h,d,ep)={
  my(C=oddprimes(n*J),D=pfactors(d),Q=concat(C,D));
  require(#C>0 && issquarefree(d) && #select(q->q%4!=1,Q)==0,"aligned block hypotheses");
  my(V=matrix(#Q,#Q,i,j,if(i!=j,leg(Q[j],Q[i]),0)));
  for(i=1,#Q,
    my(p=Q[i]);
    V[i,i]=if(d%p==0,leg(d/p,p),
       if(n%p==0,leg(n/p^valuation(n,p)*(B+ep*A),p),
                 leg(2*(J/p^valuation(J,p))*h,p))));
  require(nullity(V)==2,"one-sign class matrix")
};

\\ Local square classes, with the order first and the unit part second.
localbits(P,t)={
  my(v=nfeltval(F,t,P),u=t/nfbasistoalg(F,P[2])^v);
  if(P.p==2,return(bits(concat([v]~,ideallog(F,u,dyadic)))));
  bits([v,1-issquare(nfmodpr(F,u,P))]~)
};

\\ Propose representatives, then verify both support and independence.
candidate(z)={
  my(t=nfbasistoalg(F,nffactorback(F,z[,1],lift(bits(z[,2])))));
  require(t!=0,"nonzero class");
  my(D=idealfactor(F,t));
  for(j=1,matsize(D)[1],require(setsearch(ps,D[j,1].p)||D[j,2]%2==0,"class support"));
  t
};
classes(P,U)=Mat(apply(t->localbits(P,t),U));
fieldbasis(D)={
  my(H=bits(matrix(#ps,#ps+1,i,j,(1-hilbert(if(j==1,-1,ps[j-1]),D,ps[i]))/2)));
  my(bound=2*#ps+1-matrank(H));
  places=concat(apply(p->idealprimedec(F,p),ps));
  foreach(places,P,require(nfeltval(F,nfbasistoalg(F,P[2]),P)==1,"uniformizer"));
  require(places[1].p==2&&places[1].e==1&&places[1].f==2,"dyadic field");
  dyadic=idealstar(F,idealpow(F,places[1],3),1,2);
  require(dyadic.cyc==[2,2,2],"dyadic units");
  my(U=apply(candidate,bnfunits(F,places)[1]));
  images=apply(P->classes(P,U),places);
  signs=bits(matrix(2,#U,i,j,nfeltsign(F,U[j])[i]<0));
  require(#U==bound && matrank(matconcat([signs;matconcat(Mat(images)~)]))==bound,"basis");
  bound
};

\\ Odd-place abscissa image for y^2=x^3+a*x.
oddimage(P,a)={
  my(v=nfeltval(F,a,P),u=a/nfbasistoalg(F,P[2])^v,r,M=Mat(localbits(P,a)));
  if(v%4==0,return(Mat(bits([0,1]~))));
  if(v%2||!issquare(nfmodpr(F,-u,P)),return(M));
  r=sqrt(nfmodpr(F,-u,P));
  matconcat([M,bits([1,1-issquare(r)]~)])
};
space(a,positive)={
  my(V=if(positive,signs,matrix(0,matsize(signs)[2])));
  for(j=1,#places,
    my(B=if(j==1,classes(places[j],[-1,G]),oddimage(places[j],a)));
    V=matconcat([V;matker(B~)~*images[j]]));
  nullity(V)
};
check(M,N,ep)={
  my(A=M^2-N^2,B=2*M*N,n=M^2+N^2,h=-4*A*B+ep*n^2,
     d=5*n^2-8*ep*A*B,J=B^2-A^2,D=core(d),f=sqrtint(d/D));
  require(M%2 && N%2==0 && M>0 && N>0 && gcd(M,N)==1 && ep^2==1,"orientation");
  require(D%8==5 && issquarefree(D) && d==D*f^2,"real field");
  gridtests(A,B,n,J);
  alignedtest(A,B,n,J,h,d,ep);
  F=bnfinit(x^2-D,1);
  require(nfcertify(F)==[],"integral basis");
  ps=pfactors(2*n*J*d);
  my(dim=fieldbasis(D),alpha=(h+n*f*Mod(x,F.pol))/2);
  G=J^2+alpha^2;
  require(norm(G)==J^2*n^2*d,"coefficient norm");
  foreach([J,-n*((M-2*ep*N)^2+N^2)],ell,
    my(a=-ell^2*G);
    require([space(a,0),space(-4*a,1)]==[2,1],"isogeny dimensions"));
  print([n,A,B,ep,D,dim])
};
check(9,2,1);
check(17,4,1);
check(17,6,-1);
check(23,2,-1);
check(29,8,1);
check(35,4,-1);
check(39,8,-1);
check(41,10,1);
check(43,6,1);
check(47,14,1);
check(59,12,-1);
check(59,18,-1);
check(63,16,-1);
check(71,22,1);
check(75,28,-1);
check(77,24,-1);
check(81,14,-1);
check(83,12,-1);
check(85,14,-1);
check(87,14,-1);
check(89,2,-1);
check(91,2,1);
check(91,10,-1);
check(93,14,-1);
check(93,16,-1);
check(93,26,-1);
check(91,36,1);
check(101,18,1);
check(103,16,-1);
check(101,32,-1);
check(105,38,1);
check(111,28,1);
check(115,18,1);
check(119,18,-1);
check(121,12,-1);
check(119,46,1);
check(123,46,1);
check(129,32,-1);
check(133,6,-1);
check(133,8,-1);
check(127,42,-1);
check(133,16,1);
print("All checks passed.");
quit(0);
