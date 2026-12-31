\\ Paired rational points on the genus-four curve of the two-side case.
\\ Run from the repository root with gp -fq -s 160M research/third-pair/verify.gp
default(recover,0);
default(nbthreads,1);
default(factor_proven,1);
setrand(41);
require(t,msg)=if(!t,error(msg));

{f=x^10+6*x^9+41*x^8+208*x^7+688*x^6+1168*x^5
   +1336*x^4+832*x^3+368*x^2+96*x+16;}
{curve()=
  my(u=x^2+2,v=2*x,D=x^2-2,Z=u^3+6*u^2*v+6*u*v^2+4*v^3,
     H=3*u^5+12*u^4*v+36*u^3*v^2+80*u^2*v^3+108*u*v^4+48*v^5);
  require(u*H==2*D^6+Z^2 && H+D^5==4*f,"curve identity");
  require(H-D^5==x^10*subst(f,x,2/x)/8,"paired curve");
  require(polisirreducible(f) && poldisc(f)==-2^97*7615481 &&
          isprime(7615481),"odd discriminant support");
  require(vector(3,i,subst(f,x,i-1)%3)==[1,2,2],"residue disks")
}
curve();

\\ Work in the two completions above 2. After removing the valuation
\\ the unit quotient modulo the (2e+1)st power suffices by Hensel.
K=bnfinit(subst(f,x,z),1);
alpha=Mod(z,K.pol);
pr=idealprimedec(K,2);
require(K.sign==[0,5] && nfcertify(K)==[] && K.no==1 && bnfcertify(K)==1,"field certificate");
require(apply(P->[P.e,P.f],pr)==[[2,1],[8,1]],"dyadic fields");
stars=apply(P->idealstar(K,idealpow(K,P,1+2*P.e),1,2),pr);
{localpart(j,t)=
  my(P=pr[j],g=nfbasistoalg(K,P[2]),v=nfeltval(K,t,P));
  require(nfeltval(K,g,P)==1 && stars[j].cyc==vector(1+P.e,k,2),"unit quotient");
  Mod(concat([v]~,ideallog(K,t/g^v,stars[j])),2)
}
localclass(t)=concat(localpart(1,t),localpart(2,t));
classes(V)=Mat(apply(localclass,V));
{descent()=
  my(units=bnfunits(K,pr)[1],
     G=apply(t->nfbasistoalg(K,nffactorback(K,t[,1],t[,2]%2)),units),
     N=Mod(Mat(vector(#G,i,valuation(norm(G[i]),2))),2),
     V=matker(N),A=classes(G)*V,L=classes([-1,2,5]),M);
  require(#G==7 && #V==6 && matrank(A)==6,"global norm classes");
  require(localpart(1,-2)==0 && localpart(2,-2)!=0,"no common quadratic field");
  require(matrank(L)==3,"rational local classes");
  foreach([0,2,4],t,require(subst(f,x,t)%128==16,"rational local point"));

  \\ A conjugate pair above rho=-2+sqrt(-2). The normalized value
  \\ differs from the square of a unit by 8.
  my(r=Mod(x,x^2+2));
  require(subst(f,x,r-2)==1024*((1+r)^2-8),"quadratic local divisor");
  M=concat(L,classes([-alpha,2-alpha,4-alpha,(alpha+2)^2+2]));
  require(matrank(M)==7 && matrank(concat(A,M))==9,"dyadic intersection");
  print("Global norm dimension 6. Local and combined dimensions 7, 9. Rank bound 3.")
}
descent();

\\ Square roots of the equations at zero and infinity, computed modulo 9.
{rootseries(F,a,n)=
  my(c=vector(n+1,i,Mod(0,9)));
  c[1]=Mod(a,9);
  for(j=1,n,
    c[j+1]=(polcoef(F,j)-sum(i=1,j-1,c[i+1]*c[j-i+1]))/(2*c[1]));
  my(s=Polrev(c)+O(x^(n+1)));
  require(s^2-F==0,"local series");
  s
}
h=rootseries(Polrev(Vec(f)),1,248);
k=rootseries(f,4,248);

\\ g_j=x^j*y minus its polynomial part at infinity plus.
\\ The argument x of each power series is now a local parameter.
{expansion(inf,j)=
  if(inf,
    (h-sum(i=0,j+5,polcoef(h,i)*x^i))/x^(5+j),
    x^j*k-sum(i=0,j+5,polcoef(h,i)*x^(j+5-i)))
}
{leading(inf,n)=
  my(B=concat([Mod(1,9)],vector(n-4,j,expansion(inf,j-1))),
     M=Mod(matrix(n,#B,i,j,lift(polcoef(B[j],i-1))),3),
     V=matker(M));
  require(#V==1 && V[#B,1]!=0,"function with specified pole");
  my(c=lift(V[,1]/V[#B,1]),T=B*c,
     W=sum(i=0,n-1,lift(polcoef(T,i))/3*x^i),
     U=Mod(1,3)*lift((T-3*W)/x^n),q=Mod(1,3)*lift(if(inf,h,k)));
  require(denominator(W)==1 && valuation(U,x)==0 && serprec(U,x)>=n,"principal part");
  my(R=vector(4,j,lift(polcoef(if(inf,-x^(4-j),x^(j-1))*W/q/U,n-1))));
  print("Leading vector at ",if(inf,"infinity","zero")," for n=",n," is ",R);
  R
}
v0=leading(0,16);
vi=leading(1,80);
require(v0==[1,2,1,2] && vi==[1,1,1,2],"residue vectors");
require(matrank(Mod(Mat([v0~,vi~,[1,0,0,0]~,[0,0,0,1]~]),3))==4,"four independent directions");
print("No nonzero finite rational pair above t and 2/t.");
