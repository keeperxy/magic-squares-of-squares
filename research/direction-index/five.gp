\\ Exact small-index calculation for the occupied directions.
\\ Run with gp -fq research/direction-index/five.gp
check_five(z) = {
  my(a=real(z), b=imag(z), n=sqrtint(norm(z)));
  if(gcd(a,b)!=1 || a*b==0 || n^2!=norm(z), error("circle"));
  my(k=a^2-b^2, m=9*n^4+16*k^2, bad=2*k*m*n*a*b);
  my(f=t->(5*n^2+8*t^2-12*n*t)*(n+t)/(n-t));
  my(P=[f(a),2*k*f(a)/b], Q=[f(b),2*k*f(b)/a]);
  my(left=[0,1,2,3,4,5]);
  forprime(r=7,3000,
    if(bad%r==0,next);
    my(E=ellinit([0,-6*n^2,0,m,0],r), h=ellcard(E));
    if(h%5,next);
    my(U=ellmul(E,P,h/5), V=ellmul(E,Q,h/5));
    left=select(j->if(j==5,V==[0],elladd(E,U,ellmul(E,V,j))==[0]),left);
    if(#left==0,return(r))
  );
  error("unresolved mod 5 at ",z," for ",left)
}

proof() = {
  my(limit=4*10^11, count=0, last=0);
  forprime(q=13,sqrtnint(limit\125,4),
    if(q%4!=1 || ellcard(ellinit([64,0],q))%5,next);
    my(v=qfbsolve(Qfb(1,0,1),q), u=v[1]+I*v[2], bound=limit\(125*q^4));
    forstep(sign=-1,1,2,
      my(w=(2+I)^6*if(sign==1,u,conj(u))^8);
      for(a=1,sqrtint(bound),
        for(b=0,sqrtint(bound-a^2),
          my(z=w*(a+I*b)^2);
          if(gcd(real(z),imag(z))!=1,next);
          last=max(last,check_five(z));
          count++
        )
      )
    )
  );
  print("curves = ",count,", last auxiliary prime = ",last)
}
iferr(proof(),err,print(err);quit(1));
quit(0);
