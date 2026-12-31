\\ Interpolation in the degree-eight chart of the Jacobian modulo 19^2.
\\ The proof uses the checked reductions, not an assumed group order.
read("research/fifth-pair/model.gp");
p = 19;
k19 = Mod(1,p);
r19 = Mod(1,p^2);
F = r19*f;
N = 11359051376;
red19(t) = k19*lift(t);
monic19(t) = t/pollead(t);
coprime19(u,v) = poldegree(gcd(red19(u),red19(v)))==0;

requirefact(poldisc(f)%p!=0, "good reduction");
allowed = select(t->issquare(subst(f,x,k19*t)),[0..p-1]);
requirefact(allowed==[0,7,8,11,12], "finite residue classes");
requirefact(!#select(t->issquare(subst(f,x,2/(k19*t))),[7,8,11,12]), "reciprocal classes");

\\ A pair [u,v] represents the finite divisor u(x)=0, y=v(x).
{valid19(P) =
  my(u=P[1],v=P[2]);
  requirefact(pollead(u)==1 && poldegree(v)<poldegree(u), "chart degrees");
  requirefact((F-v^2)%u==0 && coprime19(u,v), "divisor or branch point");
  P
}

\\ Lift a polynomial inverse modulo u from 19 to 19^2.
{inverse19(t,u) =
  my(a=red19(t),b=red19(u),v);
  if(!coprime19(t,u),return([]));
  v=r19*lift(lift(1/Mod(a,b)));
  v=(v*(2-t*v))%u;
  requirefact((v*t-1)%u==0, "inverse");
  v
}

\\ Union of disjoint abscissa divisors, or doubling by first-order lifting.
{union19(P,Q) =
  my(u=P[1],v=P[2],t=Q[1],w=Q[2],a);
  if(P==Q,
    a=inverse19(2*v,u);
    requirefact(a!=[], "doubling at a branch");
    return(valid19([u^2,v+u*((((F-v^2)\u)*a)%u)]))
  );
  a=inverse19(u,t);
  if(a==[],return([]));
  valid19([u*t,v+u*(((w-v)*a)%t)])
}

\\ Residual intersection with w-b*y. The conjugate is the desired sum.
{residual19(u,v,b,w) =
  my(h=w^2-F*b^2,q,a);
  requirefact((w-b*v)%u==0 && h%u==0, "interpolation");
  q=h\u;
  if(poldegree(q)!=8 || red19(pollead(q))==0,return([]));
  q=monic19(q);
  if(!coprime19(b,u*q) || !coprime19(w,q),return([]));
  a=inverse19(b,q);
  valid19([q,(-w*a)%q])
}

\\ Add two degree-eight representatives. The three high coefficients
\\ give the 3-by-4 matrix whose signed maximal minors determine b.
{add19(P,Q) =
  my(T=union19(P,Q),u,v,m,b,w);
  if(T==[],return([]));
  [u,v]=T;
  m=matrix(3,4,i,j,polcoef((v*x^(j-1))%u,i+12));
  b=Polrev(vector(4,j,(-1)^j*r19*matdet(vecextract(lift(m),select(k->k!=j,[1..4])))));
  w=(v*b)%u;
  requirefact(poldegree(b)<=3 && poldegree(w)<=12, "pole bounds");
  residual19(u,v,b,w)
}

\\ Add a finite degree-two divisor minus H, or 2*infinity_plus-H.
{shift19(B,D) =
  my(T,u,v,w);
  if(D==[],
    [u,v]=B;
    w=v+(x+5-polcoef(u,7))*u;
    requirefact(polcoef(w,9)==1 && polcoef(w,8)==5, "infinity jet"),
    T=union19(B,D);
    requirefact(T!=[], "overlapping initial divisors");
    [u,v]=T;
    w=v
  );
  requirefact(poldegree(w)<=9, "initial pole bound");
  residual19(u,v,r19,w)
}

\\ Retry nearby splits when a divisor leaves this affine chart.
{multiple19(n) =
  my(P,Q,R,j,h=n\2);
  if(mapisdefined(cache19,n,&R),return(R));
  for(i=0,min(5,h-1),
    j=h-i;
    P=multiple19(j); if(P==[],next);
    Q=multiple19(n-j); if(Q==[],next);
    R=add19(P,Q);
    if(R!=[],mapput(cache19,n,R);return(R))
  );
  mapput(cache19,n,[]);
  []
}

\\ Direction of N times the class of P modulo 19^2.
{direction19(P) =
  my(u,v,R,du,w);
  requirefact(P!=[], "missing initial representative");
  u=red19(P[1]); v=red19(P[2]);
  requirefact(coprime19(u,deriv(u)), "separable support");
  cache19=Map();
  mapput(cache19,1,P);
  R=multiple19(N+1);
  requirefact(R!=[] && red19(R[1])==u && red19(R[2])==v, "reduction of the multiple");
  du=lift(R[1]-P[1])/p;
  requirefact(denominator(du)==1, "first-order displacement");
  w=lift(Mod(k19*du,u)/v);
  vector(8,j,polcoef((-x^(j-1)*w)%u,7))~
}

\\ A fixed auxiliary class over Z/361, subtracted after multiplication.
base19 = valid19([r19*(x^8+3*x^7+27*x^6+56*x^5+241*x^4+329*x^3+93*x^2+227*x+34),r19*(237*x^7+342*x^6+62*x^5+208*x^4+145*x^3+46*x^2+329*x+42)]);
{finite19(u,v) =
  requirefact((f-v^2)%u==0, "rational divisor identity");
  valid19([r19*u,(r19*v)%(r19*u)])
}
D0 = finite19(x^2,16+80*x);
D2 = finite19(x^2-2,4096*(1+x));
D3 = finite19(x^2-2/3,Z5*3*x/8);
D6 = finite19(x^2+6,4096*(1-x));
baseDirection = direction19(base19);
columns19 = Mat(apply(D->direction19(shift19(base19,D))-baseDirection,[D0,[],D2,D3,D6]));
full19 = concat(columns19,k19*vecextract(matid(8),[1,8]));
print("Five directions as rows over F_19:");
print(lift(columns19~));
print("Rank with the directions at 0 and infinity: ",matrank(full19));
requirefact(matrank(full19)==7, "rank obstruction");
