\\ Rank directions for S_7, using exact series before reduction.
default(nbthreads,1);
default(recover,0);
need(ok,msg)=if(!ok,error(msg));
d=13; g=d-1;
Z=real((1+quadgen(8))*(x^2+2+2*x*quadgen(8))^7);
f=(Z^2+(x^2-2)^13*(3*x^2-2))/(4*(x^2+2));
need(type(f)=="t_POL" && denominator(f)==1 && poldegree(f)==26 && pollead(f)==1 && poldisc(f)!=0,"model");
rev=Polrev(Vec(f));
need(subst(f,x,-1)%9==6 && subst(deriv(f),x,-1)%3==0,"unit obstruction");
need(!issquare(Mod(1,3)*f),"geometric integrality");

\\ The three quadratic divisors reducing to a doubled point.
need((f-(262144*(1+x))^2)%(x^2+6)==0 && (262144-64)%3==0,"zero disk");
need((rev-(161344+186304*x)^2)%(x^2-3/2)==0 && 161344%3==1,"first infinity disk");
need((rev-((1-2*x^2)^6*(1+x))^2)%(x^2+3/2)==0,"second infinity disk");

{branch(F,b,N)=
  my(c=vector(N+1));
  need(b^2==polcoef(F,0) && valuation(norm(b),3)==0,"branch value");
  c[1]=b;
  for(i=1,N,c[i+1]=(polcoef(F,i)-sum(j=1,i-1,c[j+1]*c[i-j+1]))/(2*b));
  Polrev(c)+O(x^(N+1))
}
H=branch(rev,1,264);
K=branch(f,64,120);
{disk(h,a,N)=
  my(r=Mod(z,h));
  need(poldisc(h)%3!=0 && subst(h,z,0)%3!=0,"distinct reductions");
  [x+r,branch(subst(f,x,x+r),subst(a,z,r),N)]
}
R2=disk(z^2-2,262144*(1+z),32);
R4=disk(z^4+12*z^2+4,(z^2-2)^6*(z-1),2);
need(polresultant(polcoef(R2[1],0).mod,polcoef(R4[1],0).mod)%3!=0,"disjoint disks");
coord=[x,1/x,R2[1],R4[1]];
roots=[K,H,R2[2],R4[2]];
degrees=[1,1,2,4];

\\ Local expansions of 1,G_0,...,G_(n-13).
{expansions(i,n)=
  my(T=coord[i],B=vector(n-d+2));
  B[1]=1;
  B[2]=roots[i]*if(i==2,T^d,1)-sum(j=0,d,polcoef(H,j)*T^(d-j));
  for(j=3,#B,B[j]=T*B[j-1]-polcoef(H,j+d-2));
  B
}
{conditions(i,L,B)=
  my(m=degrees[i]);
  Mod(matrix(L*m,#B,k,j,
    my(b=lift(polcoef(B[j],(k-1)\m)));
    if(m==1,b,polcoef(b,(k-1)%m,z))),3)
}
numeratorDX(i,j)=if(i==2,-x^(g-j),coord[i]^(j-1));
{residues(i,L,F)=
  need(serprec(F,x)>=2*L,"series precision");
  my(W=sum(k=0,L-1,polcoef(F,k)*x^k/3),U=(F-3*W+O(x^(2*L)))/x^L);
  need(valuation(norm(polcoef(U,0)),3)==0,"exact order");
  my(A=W/U/(roots[i]+O(x^L)));
  vector(g,j,
    my(b=polcoef(A*numeratorDX(i,j),L-1));
    if(i<=2,b,trace(polcoef(coord[i],0)^0*b)))
}
{direction(L)=
  my(n=L*degrees~,B=vector(4,i,if(L[i],expansions(i,n),[])),M=matrix(0,n-d+2));
  for(i=1,4,if(L[i],M=matconcat([M;conditions(i,L[i],B[i])])));
  my(V=matker(M));
  need(#V==1 && V[n-d+2,1]!=0,"pole normalization");
  my(c=lift(V[,1]/V[n-d+2,1]));
  Mod(vecsum(vector(4,i,if(L[i],residues(i,L[i],B[i]*c),vector(g)))),3)~
}
simple(i,m)=Mod(vector(g,j,polcoef(numeratorDX(i,j)/(roots[i]+O(x^m)),m-1)),3)~;
Llist=[[60,0,0,0],[48,72,0,0],[20,56,16,0],[1,5,8,1]];
known=Mat(concat(apply(direction,Llist),[simple(1,2),simple(2,2),simple(2,4)]));
allcols=concat(known,Mat([simple(1,1),simple(2,1)]));
print("Directions as rows over F_3");
print(lift(allcols~));
need(matrank(known)==7 && matrank(allcols)==9,"independence");
print("Ranks 7 and 9 verified.");
