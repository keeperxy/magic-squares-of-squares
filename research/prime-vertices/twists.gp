\\ Common support and class tests. Load descent.gp first.
star(n)=if(n%4==1,n,-n);
primefactors(n)=Set(factor(abs(n))[,1]);
oddorders(n)=select(q->valuation(n,q)%2,primefactors(n));

\\ Test every possible support of the class of J / ell.
{kernel(p,A,B,J)=
  my(Q=select(q->q%24==1||q%24==23,primefactors(J)),
     R=Set(concat([[p],oddorders(p^2+A^2),oddorders(p^2+B^2),
                             oddorders(5*p^2+8*A*B),oddorders(5*p^2-8*A*B)])));
  R=select(q->q!=2,R);
  require(gcd(prod(j=1,#Q,Q[j]),prod(i=1,#R,R[i]))==1,"disjoint kernel data");
  require(matrank(bits(matrix(#R,#Q,i,j,(1-kronecker(star(Q[j]),R[i]))/2)))==#Q,
          "vertex norm kernel")
}

\\ Test a representative of [J A_h] in the real quadratic field.
{allowed(k,J,h,d,f)=
  my(q,r);
  foreach(primefactors(d),q,
    if(kronecker(if(k%q,k,k*d/q^2),q)!=1,return(0)));
  foreach(primefactors(f),q,
    if(d%q==0,next);
    if(kronecker(d,q)==-1,if(k%q==0,return(0)); next);
    r=if(k%q,1,kronecker(-2*h*(f/q),q)*lift(Mod(d,q)^((q-1)/4)));
    if(kronecker(if(k%q,k,k/q),q)%q!=r%q,return(0)));
  foreach(oddorders(J),q,
    if(q%4==1,
      r=if(k%q,1,kronecker(2*h*(J/q^valuation(J,q)),q));
      if(kronecker(if(k%q,k,k/q),q)!=r,return(0))));
  1
}
{candidates(p,J,h)=
  my(d=core(h^2+4*J^2),f=sqrtint((h^2+4*J^2)/d),Q=primefactors(d),T,K);
  require(f^2*d==h^2+4*J^2 && d%8==5 && gcd(J,h)==1,"norm parameters");
  require(issquarefree(f) && f%p==0 && d%p!=0,"denominator in conductor");
  require(#select(q->q%4!=1,primefactors(f))==0,"conductor primes");
  T=Set(concat([oddorders(J),primefactors(d*f)]));
  K=apply(star,divisors(prod(i=1,#T,T[i])/Q[#Q]));
  [d,f,select(k->allowed(k,J,h,d,f),K)]
}

\\ The argument of the circle is shared, so the two classes must agree
\\ on their support at p and J, and their unit characters are related.
{compatible(k,l,p,J,h,g)=
  if(gcd(k,p*J)!=gcd(l,p*J),return(0));
  foreach(oddorders(J),q,
    if(kronecker(if(k%q,k*l,(k/q)*(l/q)*h*g),q)!=1,return(0)));
  1
}
