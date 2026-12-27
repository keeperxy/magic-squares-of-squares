\\ Exact computations for the positive mixed placement with A,D on the corners.
default(recover,0);
default(nbthreads,1);
check(ok,msg)=if(!ok,error(msg));
check(lex(version()[1..3],[2,19,0]) >= 0,"PARI/GP 2.19.0 or later is required");

\\ The three variables x,y,z of the script stand for X,Z,W in the proof.
vars=[x,y,z];
A=z^2+x*y;
Q=x^2-8*x*y+7*y^2+2*z*(x+y);
F=4*z^2*(x+y)^2-A*Q;
grad=apply(v->deriv(F,v),vars);
evalat(H,P)=substvec(H,vars,P);
af(H)=subst(H,z,1);
f=t^6-8*t^4-2*t^3+18*t^2+8*t+1;
g=t^12-2*t^10-2*t^9+t^8+2*t^7+9*t^6+2*t^5+t^4-2*t^3-2*t^2+1;
D(v)=(2*v^2-4)^2-7;
{geometry() =
  my(dx=poldisc(af(F),y),dy=poldisc(af(F),x),p=3163,P=[762,1780,1],hess);
  check(gcd(poldisc(dx,x),poldisc(dy,y))==2^155*3^3*7^2*p, "possible bad primes");
  check(isprime(p),"last bad prime");
  dx*=Mod(1,p); dy*=Mod(1,p);
  check(poldegree(gcd(dx,deriv(dx,x)),x)==1 && poldegree(gcd(dy,deriv(dy,y)),y)==1,
        "unique singularity");
  hess=matrix(2,2,i,j,evalat(deriv(grad[i],vars[j]),P));
  check(valuation(evalat(F,P),p)==1 && evalat(grad,P)%p==[0,0,0] &&
        matdet(hess)%p!=0,"regular nodal fiber");
  check(polisirreducible(Mod(1,7)*f),"transitive action");
  check(Vec(apply(v->poldegree(v),factormod(f,11)[,1]))==[1,2,3],"no partition into pairs");
  check(poldisc(f)==-2^9*3^3*p && poldegree(gcd(f*Mod(1,p),deriv(f)*Mod(1,p)))==1,
        "one transposition");
  check(matdet([1,2*t^2-4,4*t+1;2*t^2-4,7,4*t+1;4*t+1,4*t+1,4*t^2])==-16*f,
        "singular conics");
  check(af(F)%x==-3*y^2-2*y && subst(af(F),y,0)==3*x^2-2*x,
        "coordinate lines");
  check(subst(af(F),y,x-2/3)==128*x*(x-2/3)/9,"line through the branch points");
  check(subst(af(F),y,-x)==16*x^2*(x^2-1),"sum line");
  check(evalat(F,[1,2,1])==-21 && evalat(grad[2],[1,2,1])==-61,"point over 7");
};
geometry();
print("Verified quartic geometry and the bad-prime calculation.");

\\ Use integral approximations with the indicated dyadic error bounds.
u=[1846,1101];
v=[-22,-21];
{seeds() =
  my(H,a,b);
  for(i=1,2,
    H=[u[i],v[i],1];
    a=valuation(evalat(F,H),2); b=valuation(evalat(grad[1],H),2);
    check(a==[14,18][i] && b==[1,4][i],"simple Hensel witnesses");
    check(valuation(u[i],2)<=2 && valuation(u[i]-v[i]-2/3,2)<=2,"dyadic ratios"));
};
seeds();

\\ Components of the local square class, using the full unit group
\\ modulo the (2e+1)-st power of the maximal ideal at each dyadic prime.
{local_bits(H,B,y0) =
  my(P=B[1],w=B[2],bid=B[3],a=nfeltval(H,y0,P));
  concat([a%2]~, ideallog(H,y0/w^a,bid)%2)
};
{basis(H,P) =
  my(w=nfbasistoalg(H,P[2]),bid=idealstar(H,idealpow(H,P,2*(P.e)+1),2));
  check(nfeltval(H,w,P)==1,"local uniformizer");
  check(!vecmax(bid.cyc%2),"even cyclic factors");
  [P,w,bid]
};
{field(H,primes,extra,expected) =
  my(P=concat(apply(p->idealprimedec(H,p),primes)),B,S,M,J);
  check(bnfcertify(H)==1 && H.no==1,"certified class number one");
  B=apply(R->basis(H,R),idealprimedec(H,2));
  S=concat(concat([H.tu[2]],H.fu),apply(v0->nfbasistoalg(H,v0),bnfsunit(H,P)[1]));
  M=Mat(apply(v0->concat(apply(L->local_bits(H,L,v0),B)),concat(S,extra)));
  J=vecextract(M,"..",[1..#S]);
  check([#S,matrank(Mod(1,2)*J),matrank(Mod(1,2)*M)]==expected,"S-unit ranks");
};
K=bnfinit(f,1);
E=bnfinit(g,1);
r=Mod(t,g);
th=-r^11+2*r^9+2*r^8-r^7-2*r^6-9*r^5-2*r^4-r^3+2*r^2+3*r;
d=-4*r^11+2*r^10+8*r^9+2*r^8-8*r^7-28*r^5+2*r^4-8*r^3+4*r+3;
a0=2*th^2-4;
b0=4*th+1;
e0=(a0-1)*b0/d;
line=x+(a0+d)*y+(b0+e0)*z;
line2=x+(a0-d)*y+(b0-e0)*z;
check(subst(f,t,th)==0 && d^2==D(th), "degree twelve field");
check(line*line2==Q+8*th*z*(x+y)+4*th^2*A,"line pair");
lambda(h,j)=evalat(line,[h,j,1])*h*j/(h-j-2/3);
{dyadic() =
  my(U=idealprimedec(K,2),V=idealprimedec(E,2),ft=lift(factorpadic(f,2,64)[1,1]),b);
  check(apply(P->[P.e,P.f],U)==[[2,1],[2,2]],"sextic decomposition at 2");
  check(apply(P->[P.e,P.f],V)==[[2,2],[2,4]],"line decomposition at 2");
  check(!nfislocalpower(K,U[1],D(Mod(t,f)),2),"the two conjugate lines");
  check(poldegree(ft)==2 && pollead(ft)==1 && valuation(f%ft,2)>=60 &&
        valuation(polresultant(ft,f\ft),2)<10,"quadratic local factor");
  b=polresultant(ft,D(t));
  check(valuation(b,2)==0 && b%8==1,"the two-root lift is invariant");
  b=-Mod(t,f)^5+8*Mod(t,f)^3+Mod(t,f)^2-18*Mod(t,f)-4;
  check(b^2==-2,"quadratic subfield");
  for(i=1,2,for(j=1,2,
    check(nfeltval(E,evalat(line,[u[i],v[i],1]),V[j])<=12,"stable line evaluation")));
};
dyadic();
field(K,[2,3],[],[9,9,9]);
field(E,[2,3,7],vector(2,i,lambda(u[i],v[i])/lambda(1,-1)),[14,12,14]);
print("Certified both number fields, the sextic injection and the two independent obstructions.");

\\ Chabauty calculation modulo 11. Coefficient order agrees with the proof.
centers=[[0,-2,3],[2,0,3],[1,-1,1],[-1,1,1],[0,0,1],[0,1,0],[1,0,0],[7,1,0],[1,1,0]];
cubics=[5*y*z^2+x*z^2+x*y*z+8*x*y^2+7*x^2*z+6*x^2*y+x^3,8*z^3+5*y*z^2+9*y^2*z+10*y^3+4*x*z^2+6*x*y*z+x*y^2+x^2*y];
orders=[[0,7,0,0,1,3,0,1,0],[5,0,1,2,0,0,2,2,0]];
{contribution(P,H,n) =
  my(k=if(P[3],3,if(P[2],2,1)),a=k%3+1,b=(k+1)%3+1,s=1,C=P/P[k],B,G,h,U,w='w);
  if(!lift(Mod(evalat(grad[b],C),11)),s=-1;[a,b]=[b,a]);
  B=evalat(grad[b],C);
  check(valuation(B,11)==0,"implicit parameter");
  C[a]+=w;
  for(j=1,2*n-1,C[b]-=w^j*polcoef(evalat(F,C),j,w)/B);
  G=evalat(H,C);
  h=sum(j=0,n-1,w^j*polcoef(G,j,w))/11;
  U=sum(j=0,n-1,w^j*polcoef(G,j+n,w));
  check(valuation(h,11)>=0 && valuation(polcoef(U,0,w),11)==0,"contact order");
  B=s*h/((U+O(w^n))*evalat(grad[b],C));
  vector(3,i,lift(Mod(polcoef(B*C[i],n-1,w),11)))
};
{chabauty() =
  my(L,S=[],N=[10,9,3],P);
  for(i=1,2,
    check(vecsum(orders[i])==12,"total intersection");
    L=[0,0,0];
    for(j=1,9,if(orders[i][j],L+=contribution(centers[j],cubics[i],orders[i][j])));
    check(L%11==[[4,2,10],[6,1,10]][i] && (L*N~)%11==0,"logarithms modulo 11"));
  for(i=1,9,
    P=centers[i];
    check(!evalat(F,P) && (P*N~)%11!=0,"regular residue disc"));
  for(i=0,10,for(j=0,10,
    if(evalat(F,[i,j,1])%11==0 && kronecker(1+i*j,11)>=0 && kronecker(i*j,11)>=0,
      S=concat(S,[[i,j]]))));
  check(S==[[0,0],[0,3],[8,0]],"admissible affine reductions");
};
chabauty();
print("Verified the two rational logarithms and every required residue disc.");
