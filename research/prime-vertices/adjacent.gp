\\ Adjacent factors for negative J. See adjacent.md.
\\ Called by verify.gp after initfield builds the cyclic quartic K.

\\ Necessary conditions on the positive squarefree part of a rational
\\ abscissa of y^2 = x(x^2+C). Here C is positive and 5 modulo 8.
{dualclass(l,C)=
  my(v,c,z);
  if(l%4!=1,return(0));
  foreach(primefactors(C),p,
    v=valuation(C,p);
    c=C/p^v;
    if(v%4==0,if(l%p==0,return(0)); next);
    if(l%p,
      if(kronecker(l,p)==1 || (v%2==0 && kronecker(c*l,p)==1),next),
      if(v%2,
        if(kronecker(c*(l/p),p)==1,next),
        if(kronecker(-c,p)==1,
          z=lift(sqrt(Mod(-c,p)));
          if(kronecker(z*(l/p),p)==1 || kronecker(-z*(l/p),p)==1,next))));
    return(0));
  1
}

\\ The two local abscissa images for the isogenous pair over K.
\\ At odd places the classes below give upper bounds by valuation.
{oddimages(L,U)=
  my(P=L[1],p=P.p,f=P.f,t,ans=[Mat(image(K,L,2*U^2)),Mat(image(K,L,-4*U^2))],w0,z0,r0);
  if(nfeltval(K,U,P)%2==0,return([bits([0;1]),bits([0;1])]));
  for(i=1,2,
    w0=if(i==1,-1,2);
    if(kronecker(w0,p)==1,
      z0=sqrt(Mod(w0,p));
      r0=lift(if(i==1,1+z0,-2+2*z0));
      t=kronecker(r0,p)^f,
      if(f%2,next);
      t=kronecker(if(i==1,2,-4),p)^(f/2));
    require(abs(t)==1,"unit residue");
    ans[i]=matconcat([ans[i],image(K,L,U)+bits([0,(1-t)/2]~)]));
  ans
}

\\ At two, exhibit five independent classes on the first curve
\\ and one on the second. Their dimensions sum to six.
{twoimages(L,U,pi,om,x0)=
  my(A=-2*U,B=2*U^2,Z=[pi,pi*om],X,Y,V,W);
  X=concat([x0],apply(t->1/t^2-A-B*t^2,Z));
  foreach(X,xv,
    Y=xv*(xv^2+A*xv+B);
    require(Y!=0 && image(K,L,Y)==0,"dyadic ordinate"));
  V=classes(K,L,concat([B],X));
  foreach([om+pi+pi^2+om*pi^3,om+om*pi^2,om+(1+om)*pi+om*pi^2],xv,
    Y=xv*(xv^2+A*xv+B);
    if(Y!=0 && image(K,L,Y)==0,V=matconcat([V,image(K,L,xv)])));
  W=Mat(image(K,L,-4*U^2));
  require(matrank(V)==5 && matrank(W)==1,"dyadic images");
  [V,W]
}

{isogenies(t0,a,b,om)=
  my(pi=a-1,j=denominator(t0)^2*(t0-a)*(t0-b),U=j*(b-a)/pi^2,
     x0=j*(a^2+1)*(t0-b)/(pi^2*(t0-a)),
     A=[stack(negative,positive),matrix(0,#G)],V,T,L,P,dims);
  require(sunit(K,U),"quartic twist support");
  require(nfeltissquare(K,x0*(x0^2-2*U*x0+2*U^2)),"reference point");
  for(i=1,#PK,
    P=PK[i]; L=localdata(K,P); V=classes(K,L,G);
    if(P.p==2,
      require(P.e==2 && P.f==2 && nfeltval(K,pi,P)==1,"quartic uniformizer");
      require(nfeltval(K,U,P)==-1 && nfeltval(K,x0,P)==0 &&
              nfeltval(K,3*x0^2-4*U*x0+2*U^2,P)==0,"reference slope");
      T=twoimages(L,U,pi,om,x0),
      T=oddimages(L,U));
    for(k=1,2,
      if(matrank(T[k])<matsize(V)[1],A[k]=stack(A[k],matker(T[k]~)~*V))));
  dims=apply(E->#G-matrank(E),A);
  require(dims==[2,1],"isogeny bounds");
  print("t0=",t0,", abscissa dimensions ",dims);
}

{adjacent(J,h,d,f,k,t)=
  my(C=J^2*d*f^2,Q=primefactors(C),a=embed(alpha)+r,b=(a+1)/(1-a),om=embed((1+w)/2),
     x0=1-t^2+2*alpha*t);
  require(C%8==5 && C>0,"rational dual");
  require(select(l->dualclass(l,C),divisors(prod(i=1,#Q,Q[i])))==[1,d],"rational descent");
  require(J*(a-1/a)==h+f*embed(w) && subst(Kpol,z,J*(b+1/b)/2)==0,"adjacent roots");
  require(b-1/b==embed(2*h/J-2*alpha),"other quadratic factor");
  require(t!=0 && valuation(t,2)>=2 && issquare(1+t^2) &&
          nfeltissquare(F,k*x0) && !nfeltissquare(F,k),"second reference");
  isogenies(0,a,b,om);
  isogenies(t,a,b,om);
}
