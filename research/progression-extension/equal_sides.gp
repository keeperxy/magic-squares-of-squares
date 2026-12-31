\\ Exact tests for equal exponents on two incident sides.
default(nbthreads,1);
require(test)=if(!test,error("check failed"));
s2=Mod(x,x^2-2);
lam=1+s2;
rational(z)=polcoef(lift(z),0,x);
pell(j)=rational(lam^(2*j));
difference(n,g,m)=pell(m)-(-1)^(n+g)*pell(g);
bound(n,g)={
  my(b=119^100);
  for(a=1,min(g,10),
    my(r=round(a*n/g),h=g-2*abs(a*n-r*g));
    if(h>0,b=min(b,sqrtnint(pell(a+2*r)+pell(a),h)))
  );
  b
};
large(g)={
  my(pairs=List(),sz=0,cc=0,dd=0);
  for(n=(5*g+1)\2,8*g-1,
    if(gcd(n,g)!=1,next);
    my(b=bound(n,g));
    if(b<119,next);
    my(terms=List());
    forstep(m=g%2,2*n+g-2,2,
      my(C=difference(n,g,m));if(C,listput(terms,abs(C)))
    );
    listput(pairs,[b,vecprod(Vec(terms)),Vec(terms)]);
    sz=max(sz,b)
  );
  if(!sz,return([0,0,0,0]));
  forstep(a=1,sqrtint(5*sz\4),2,
    for(b=1,sqrtint(5*sz\8),
      my(M=abs(a^2-2*b^2),j=a^2+2*b^2);
      if(M>sz || M<119 || 2*j>3*M || gcd(a,b)>1,next);
      cc++;
      my(t=(j+2*a*b*s2)^g);
      while(polcoef(lift(t/lam^2),1,x)>0,t/=lam^2);
      my(us=[rational(t),rational(t/lam^2)]);
      for(i=1,#pairs,if(M>pairs[i][1],next);
        for(k=1,2,
          my(u=us[k]);dd++;
          if(pairs[i][2]%u==0,
            for(h=1,#pairs[i][3],require(pairs[i][3][h]%u!=0))
          )
        )
      )
    )
  );
  [#pairs,sz,cc,dd]
};
small(g)={
  my(tot=vector(4));
  for(n=(5*g+1)\2,8*g-1,if(gcd(n,g)!=1,next);
    tot[1]++;
    forstep(m=g%2,2*n+g-2,2,
      my(C=abs(difference(n,g,m)));
      if(!C,next);
      my(f=factor(C),D=1);
      for(i=1,matsize(f)[1],
        my(p=f[i,1]);require(isprime(p));
        if(p%8==1 || p%8==3,D*=p^f[i,2])
      );
      fordiv(D,u,if(u<=119^g,next);
        my(S=qfbsolve(Qfb(1,0,2),u,1));
        require(#S>0);
        tot[2]++;
        for(k=1,#S,
          my(a=S[k][1],b=S[k][2],h=abs(a^2-2*b^2),M);
          tot[3]++;
          if(h<119^g || !ispower(h,g,&M),next);
          tot[4]++;
          forstep(signv=-1,1,2,
            my(t=(u+signv*2*a*b*s2)/h);
            my(c=rational(lam^(2*m)*t^(2*n)),roots=nfroots(,polchebyshev(g)-c));
            for(j=1,#roots,
              my(z=roots[j]);if(z<=1 || z>=3,next);
              my(H=(3+z)*M^(2*n)/(2*u));
              require(denominator(H)>1 || !issquare((H^2-M^(4*n-2*g))/2))
            )
          )
        )
      )
    )
  );
  tot
};

verify()={
  my(tot=vector(4));
  require(pell(51)+pell(3)<119^20);
  for(g=1,3,print(g," ",small(g)));
  for(g=4,39,
    my(v=large(g));
    if(g<=5,print(g," ",v),tot+=v;tot[2]=max(tot[2]-v[2],v[2]))
  );
  print("6-39 ",tot);
  print("all checks passed")
};
verify()
