\\ Exact supplement to the proportional-column descent. See corners.md.
read("research/proportional-columns/fields.gp");

\\ After removing a linear factor, use the sign of the root that
\\ makes r-1 a unit at every odd prime.
shifted(n,m,c,d) = {
  my(f=y^n-y^n*(c*polchebyshev(n,1,1/y)+d*polchebyshev(m,1,1/y)));
  if(abs(c+d)==1,f=f/(y-(c+d)));
  require(pollead(f)==1 && denominator(f)==1 && polisirreducible(f),"root polynomial");
  my([k,r]=polredbest(f,1),K=bnfinit(k));
  require(polisirreducible(k) && subst(f,y,r)==0 && poldegree(k)==poldegree(f),"root field");
  require(K.no==1 && #nfcertify(K)==0,"maximal order and class group");
  require(bnfcertify(K,1)==1,"class number certification");

  my(idx,ratio=poldisc(f)/K.disc);
  require(denominator(ratio)==1 && issquare(ratio,&idx),"order index");
  require(abs(idx)==2^valuation(idx,2),"odd index");
  if(c==2,r=-r);
  my(A=2*r,B=r-1,primes=idealprimedec(K,2),g=#primes);
  require(abs(norm(r))==2^valuation(norm(r),2) && abs(norm(B))==1,"odd unit");
  for(j=1,g,require(nfeltval(K,r,primes[j])>0,"positive dyadic valuation"));
  my(V=[[P,idealstar(K,idealpow(K,P,2*P[3]+1),1,2)] | P <- primes]);
  my(S=Set(concat(primes,Vec(idealfactor(K,A-B)[,1]))));
  my(U=generators(K,S),h=#U,C=Mod(Mat([dyadic(K,V,a)~ | a <- U]),2));
  my(D=C,rows=0,signs=nfeltsign(K,r));
  my(sgn=Mat(vector(h,j,(vector(K.r1,t,1)-nfeltsign(K,U[j]))~/2)));
  my(M=Mod(matconcat([C,0*C;0*C,C]),2));
  for(j=1,#S,
    if(S[j][1]==2,next);
    my(q=vector(h,k,k==h-#S+j));
    D=matconcat([D;q]);
    M=matconcat([M;concat(q,vector(h))]);
    rows++
  );
  for(j=1,K.r1,
    if(signs[j]<0,D=matconcat([D;sgn[j,]]));
    M=matconcat([M;if(signs[j]<0,concat(sgn[j,],vector(h)),concat(vector(h),sgn[j,]))]);
    rows++
  );
  require(matrank(D)==h,"initial square class");

  my(T=[local_basis(K,v,A,B) | v <- V]);
  my(L=vector(2,b,Mat(vector(2*g,j,
    concat(vector(g,i,local_class(K,V[i],if(i==(j+1)\2,T[i][2-j%2][b],1))))~
  ))));
  my(Q=Mod(matconcat([M,matconcat([L[1];L[2];matrix(rows,2*g)])]),2));
  my(H=Mat(vector(g,j,
      concat([concat(vector(g,i,local_class(K,V[i],if(i==j,(-r)*(1-r),1)))),
              concat(vector(g,i,local_class(K,V[i],if(i==j,r*(1+r),1)))),vector(rows)])~
  )));
  my(N=Mod(matconcat([M,H]),2));
  require(matrank(Q)==2*h+2*g-2,"local torsion alignment");
  require(matrank(N)==2*h+g-1,"initial signs");
  my(target=Mod(concat([dyadic(K,V,1+4*(A+B)),dyadic(K,V,1+4*B),vector(rows)])~,2));

  if([n,m,c,d]==[13,11,1,-2],
    my(P=primes[1]);
    require(g==1 && P[3]==2 && P[4]==6 && nfeltval(K,r,P)==2,"special place");
    require(target==0*target,"intermediate classes");
    my(Z=nfmodprinit(K,P),z=ffprimroot(nfmodpr(K,1,Z))^21,l=nfmodprlift(K,z,Z));
    for(j=1,3,
      l=nfbasistoalg(K,nfeltreduce(K,l-(l^2-l-B/5)/(2*l-1),idealpow(K,P,8)))
    );
    require(nfeltval(K,l,P)==0 && nfeltval(K,l^2-l-B/5,P)>=6,"last root");
    my(xx=(5+A)*l);
    target=Mod(concat([dyadic(K,V,xx),dyadic(K,V,xx+A),vector(rows)])~,2),
    require(!#matinverseimage(N,target),"first half")
  );
  require(!#matinverseimage(Q,target),"last half");
  print("   degree ",poldegree(k),", places ",g,", ranks ",h," ",matrank(N)," ",matrank(Q))
};

corner_fields(low=11,high=19) = {
  my(count=0);
  require(lex(version()[1..3],[2,19,0])>=0,"PARI 2.19.0 or later required");
  my(moved=Set([[11,7,-1],[13,1,-1],[13,9,-1],[13,9,1],[15,11,1],[17,9,-1],
                [19,7,-1],[19,9,-1],[19,9,1],[19,15,-1]]));
  forstep(n=low,high,2,forstep(m=1,n-1,2,
    if(gcd(n,m)>1,next);
    forstep(s=-1,1,2,
      if(s==1 && (n*m)%3!=0,next);
      if(s==-1 && ([n,m]==[11,5] || [n,m]==[13,11]),
        print("Shifted ",n,"/",m,", coefficients 2 -1");
        shifted(n,m,2,-1);
        print("Shifted ",n,"/",m,", coefficients 1 -2");
        shifted(n,m,1,-2);
        count+=2;next
      );
      if(setsearch(moved,[n,m,s]),
        print("Shifted ",n,"/",m,", coefficients 1 ",s);
        shifted(n,m,1,s),
        print("Original ",n,"/",m,", sign ",s);
        descent(odd_polynomial(n,m,s,1),-1)
      );
      count++
    )
  ));
  print("Certified ",count," additional fields.")
};

corner_fields()
