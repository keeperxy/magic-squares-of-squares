\\ Exact binomial estimates and row tests for weighted-height.md.
default(realprecision,60);
default(nbthreads,1);
check(z,msg)={if(!z,error(msg))};
reversepoly(P,d)=simplify(x^d*subst(P,x,1/x));
partialpoly(P,k)=truncate(P+O(x^k));
row(n,i)={
  my(d=(7*n+2)/4,M=d-n,h=2*n-d,g=3*n-d-1,A,Q,S,V,R,B,J,c,k0);
  S=(1+x+O(x^(3*n+1)))^(-1/2);
  Q=binomial(t-d-1,g)*binomial(2*n-1-2*t,2*h)*binomial(t,i);
  check(4^h*binomial(t-M,h)*binomial(n-1/2-t,h)==(-1)^h*binomial(2*h,h)*binomial(2*n-1-2*t,2*h),"binomial identity");
  A=0;V=0;
  for(k=0,d,
    c=binomial(2*d,d)*binomial(d,k)/binomial(2*d-2*k,d-k);
    check(c==4^k*binomial(d-1/2,k) && denominator(c)==1,"central identity");
    c*=(-1)^d*4^(2*n+1-k);
    A+=c*subst(Q,t,k)*x^k;
    V+=c*subst(Q,t,d-1/2-k)*x^k;
  );
  for(k=0,d,
    c=4^(2*n+1)*(d+1)^3*binomial(d,k)*binomial(3*n-k,g)*(if(2*n-2*k>=2*h,binomial(2*n-2*k,2*h))+if(2*k-2*M>=2*h,binomial(2*k-2*M,2*h)));
    check(abs(polcoef(A,k))<=c && abs(polcoef(V,d-k))<=c,"coefficient bound")
  );
  B=partialpoly(A/S,d+1);
  check(V==partialpoly(reversepoly(B,d)*S,d+1),"reflection");
  R=reversepoly(partialpoly(V,M),d);
  J=partialpoly(A,M);
  check(denominator([A,B,R,J])==1,"integrality");
  check(valuation(S*B-A,x)>=3*n && valuation(S*B-J,x)>=n && valuation(S*reversepoly(B,d)-reversepoly(R,d),x)>=n,"orders");
  [B,A,J,R]
};
test(n)={
  my(M=Mat(vector(4,i,row(n,i-1)~)),D=matdet(M));
  check(D!=0 && D==polcoef(D,5*n+1)*x^(5*n+1),"determinant")
};
weights(w,c,z,v)={
  forstep(e=-1,1,2,
    my(u=if(e==1,2,-3/2),D=1+w*(1+z)^(-2*e)/(1+c));
    check((1+c)^60*(1+z)^(20*u)*D^35<2^(20*v)*c^25*z^10,"row exponent");
    check(c^3*z^2*D<=32^2,"row prefactor")
  )
};
main()={
  my(n=4998,d=10^4,R=10^8,t=R/2-2,m=8000,a0=14/5,up,lo,r1,r2,C,L,V,D);
  weights(1/36,3/4,1/3,23/5);
  weights(36,7,1/2,56/5);
  check(2^200*(2*n)^40<2^n && (1+1/n)^40<2,"norm exponent");
  check((416*240*(d+1))^2*5632^(2*d)<2^(25*d) && (5632*(d+2)/(d+1))^2<2^25,"discriminant");
  check((3*(R+1)+2)*32768*log(2)+18<2*exp(30),"moderate slope");
  up=(1+1/m)*(1+3/(R*a0))+(m+1)*(2+7/a0)/R;
  lo=(1-(m+1)*(2+7/a0)/R)/(1+1/m)-3/(R*a0);
  check(lo>1999/2000 && up<2001/2000,"recurrence");
  check(1+1/R<102/100*1999/2000,"corner");
  check(R/3-5>(2*R/3+3)*499/1000 && 25/2*(R/3+1)<6251/1000*(2*R/3+3),"b lower");
  r1=R/(R/2+2);r2=R/t;
  check(1999*r1>3996 && 2001*r2<4004,"sigma bound");
  check(min(2*r1,min(4,8-r2))-7/2-1/t>499/1000 && 1/t<1/1000,"gap");
  check((499+495)*29>24000 && 499*71>24000,"first b upper");
  check((4499*499-1503*1000)*141/2>24*10^6+4499*6251,"second a upper");
  check(4499*29>24000+1503*141/2,"second b upper");
  check((71*log(2)+log(3+2*sqrt(2)))/2<26 && 100*log(2)+log(12)<72,"heights");
  V=101/100*6*10^16*2^29/(29*log(2))*26*72*89/100;
  check(2*2^15/15<101/100*2^29/29 && V<28*10^26,"constant");
  D=10^29*log(10);
  check(log(4*D)<70 && 28*10^26*70<D,"conclusion");
  print("weighted height inequalities verified");
  forstep(i=2,42,4,test(i));
  print("weighted rows verified for n=2,6,...,42")
};
main();
quit;
