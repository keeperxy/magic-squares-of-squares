\\ Prime signed products, both aligned factors. See README.md.
\\ From the repository root run gp -fq -s 512M research/prime-vertices/verify.gp
default(recover,0);
read("research/prime-vertices/descent.gp");
read("research/prime-vertices/adjacent.gp");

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
{check(p,h,useAdjacent=0)=
  my(x,y,A,B,J,g,T,R,ks,k,X,rho);
  require(isprime(p) && p%4==1 && Mod(2,p)^((p-1)/4)!=1,"prime and fourth power");
  forstep(j=1,sqrtint(p),2,if(issquare(p-j^2,&y),x=j; break));
  A=x^2-y^2; B=2*x*y; J=A^2-B^2;
  require(A^2+B^2==p^2 && A%4==1 && B%4==0 && (h+4*A*B)^2==p^4,"circle");
  g=-8*A*B-h;
  kernel(p,A,B,J);
  T=candidates(p,J,h); R=candidates(p,J,g);
  ks=select(a->#select(b->compatible(a,b,p,J,h,g),R[3]),T[3]);
  require(#ks==2 && ks[1]==1,"paired twists");
  k=ks[2];
  print("p=",p,", h=",h,", d=",T[1],", f=",T[2],", individual counts ",[#T[3],#R[3]],", paired ",ks);
  initfield(J,h,T[1],T[2]);
  if(useAdjacent,
    adjacent(J,h,T[1],T[2],k,-B/A),
    descent(1,0);
    descent(k,-B/A));
  X=J/p^2;
  rho=(1-2*X^2)/(2*X^3);
  require(valuation(rho,p)==2 && !issquare((1-X^2)/(1+2*X*rho+rho^2)),"reference exclusions")
}

check(13,-409,1);
check(61,-1081,1);
check(1409,-1094881,1);
check(29,-2521);
check(37,3049);
check(101,18121);
check(109,9959);
check(173,-4391);
check(241,-42239);
check(349,93479);
check(401,-96961);
check(661,-1143721);
check(941,-2604601);
check(1021,3099001);
check(1061,-3261001);
check(1229,826681);
check(1237,1101431);
check(1373,-2693209);
check(1453,3419929);
print("All checks passed.");
quit(0);
