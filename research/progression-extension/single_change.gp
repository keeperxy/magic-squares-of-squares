\\ Finite complement for a single relative sign agreement.
ensure(ok) = if(!ok,error("verification failed"));
seed(p) = {
  my(x);
  for(y=1,sqrtint(p\2),
    if(issquare(p+2*y^2,&x),return(x+y*r2))
  );
  error("missing split generator")
};
checkpart(n,A) = {
  my(F=factor(abs(n)),q);
  ensure(factorback(F)==abs(n));
  for(i=1,matsize(F)[1],
    q=F[i,1]; ensure(isprime(q));
    if(q%8==1 || q%8==7, ensure(5*q^(F[i,2]\2)<=2*A^4))
  )
};
audit() = {
  my(count=0, powers=0, indices=0, base,alpha,D,n,A,c,d,z,u,v);
  forprime(p=7,511,
    if(p%8!=1 && p%8!=7,next);
    base=seed(p); ensure(norm(base)==p);
    A=1;
    for(a=1,10,
      A*=p;
      if(A>=512,break);
      powers++;
      for(k=8*a,20*a,
        indices++;
        n=2*k-a; D=p^n; alpha=base^n;
        while(2*component(alpha,3)>component(alpha,2),alpha*=3-2*r2);
        ensure(2*abs(component(alpha,3))<component(alpha,2));
        for(i=-2,2,
          z=alpha*(1+r2)^i;
          c=component(z,2); d=component(z,3);
          ensure(c!=0 && d!=0 && abs(c^2-2*d^2)==D && gcd(c,d)==1);
          u=c^2+2*d^2; v=2*c*d;
          ensure(u^2-2*v^2==D^2);
          if(u<=D || u>=4*D,next);
          count++; checkpart(c,A); checkpart(d,A);
        )
      )
    )
  );
  print(powers," ",indices," ",count," 0")
};
r2=quadgen(8);
ensure(r2^2==2 && 7^16*2^23>64*5^23);
audit();
