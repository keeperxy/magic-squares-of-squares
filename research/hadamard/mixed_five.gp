\\ Exact interpolation over Q(i). Run gp -q -f -s 256M mixed_five.gp.
default(nbthreads, 1);

\\ Evaluate x^16 F(1/x,t), with v = -7 - 24*i.
reverseF(x,t,v) = {
  my(g=x+x^2*t-2*t, h=1+x*t-2*t^2, j=2*t^2-1-x^2*t^2);
  my(a=j+2*t*g, b=j+2*h);
  (v*a^2*g^2-(-14-v)*b^2*x^2*h^2)^2 - 625*((a^2+b^2)/2)^2*j^2*(j^2-4*g*x*h)
};

\\ Compute the root with specified constant term through degree 17.
branch(f) = {
  my(y=real(f)^2+imag(f)^2);
  if(!polisirreducible(y), error("reducible branch field"));
  my(r=Mod(t,y), j=-Mod(real(f),y)/imag(f), v=-7-24*j);
  if(j^2!=-1 || reverseF(0,r,v), error("wrong initial root"));
  my(d=subst(deriv(reverseF(0,z,v),z),z,r));
  for(n=1,17,
    my(w=reverseF(x,r+O(x^(n+1)),v));
    r-=x^n*polcoef(w,n,x)/d
  );
  r+=O(x^18);
  if(reverseF(x,r,v)!=0, error("series check failed"));
  [r,j]
};

\\ Columns are x^16 times each Hermitian monomial pair at (1/x,r).
columns(r,j) = {
  my(L=List(), p=vector(17,k,r^(k-1)));
  for(a=0,16,forstep(b=a,16,2,
    my(u=x^(16-a)*p[b+1], w=x^(16-b)*p[a+1]);
    if(a==b, listput(L,u), listput(L,u+w); listput(L,j*(u-w)))
  ));
  Vec(L)
};

check(f) = {
  my(V=branch(f), C=columns(V[1],V[2]));
  if(#C!=145, error("incorrect basis"));
  my(M=matrix(288,#C,r,c,
    polcoef(lift(polcoef(C[c],(r-1)\16,x)),(r-1)%16,t)
  ));
  \\ Row 274 is the coefficient of x^17 times the original branch root.
  my(K=matker(vecextract(M,concat([1..273],[275..288]),"..")));
  for(n=1,matsize(K)[2],
    my(A=K[,n]*denominator(K[,n]), J=M*A, b=J[274]);
    if(!b, next);
    J[274]=0;
    if(J!=0 || vecmax(abs(A))>=10^324 || valuation(b,5)!=3,
        error("interpolation bounds"));
    print("basis size ",#C,", coefficient digits ",#digits(vecmax(abs(A))),
          ", leading order at 5 ",valuation(b,5));
    return(1)
  );
  error("missing leading coefficient")
};

verify() = {
  my(f=400*t^8+(-512-384*I)*t^6+(88-384*I)*t^4+(-128-96*I)*t^2+25);
  my(g=400*t^8+(-288+384*I)*t^6+(312+384*I)*t^4+(-72+96*I)*t^2+25);
  my(v=-7-24*I, P=reverseF(x,t,v));
  if(polcoef(P,0,x)!=-f*g, error("boundary factorization"));
  forstep(e=-1,1,2,
    my(H=5^(4-8*e)*reverseF(5^e*x,5^e*t,v));
    if(denominator(H)!=1, error("nonintegral scaled polynomial"));
    my(h=polcoef(H,0,x));
    if(subst(real(h)+3*imag(h),t,t*Mod(1,5))!=
        (1-t^4)*if(e==1,-1,t^12)*Mod(1,5),error("wrong reduction"))
  );
  check(f);
  check(g);
};
verify();
