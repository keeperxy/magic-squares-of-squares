\\ The corner coefficient of magnitude two in a relation of type 1112.
\\ PARI/GP with nfinit only. No analytic ranks or class group assumptions.
requireC(u)=if(!u,error("corner 1112 check failed"));
pol=y^4-y^3+2*y^2-4*y+4;
N=nfinit(pol);
a=Mod(y,pol);
b=(-a^3-2*a^2-8*a+44)/16;
G=16*x^4-167*x^3+656*x^2-1152*x+768;
C=-2*(1-b);
requireC(N.disc==2292 && N.sign==[0,2] && poldisc(pol)==9168);
requireC(subst(G,x,b)==0 && poldisc(G)==2^16*3*191);
requireC(nfeltnorm(N,b)==48 && nfeltnorm(N,1-b)==121/16 && nfeltnorm(N,3-b)==3/16);
places=concat(idealprimedec(N,2),idealprimedec(N,3));
requireC(apply(q->[q[1],q[3],q[4]],places)==[[2,1,1],[2,3,1],[3,2,1],[3,1,2]]);
requireC(#idealprimedec(N,5)==1 && #idealprimedec(N,7)==1);
requireC(apply(q->idealval(N,C,q),idealprimedec(N,11))==[2,0]);
requireC(apply(q->idealval(N,b,q),places)==[-4,8,1,0]);
requireC(apply(q->idealval(N,1-b,q),places)==[-4,0,0,0]);
S=[-1,(-3*a^3-a^2-6*a+6)/2,a-1,(-a^3-a^2-2*a)/2,(a^3-a^2+2*a-2)/2,a^3+a-3];
requireC(apply(z->denominator(nfalgtobasis(N,z)),S)==[1,1,1,1,1,1]);
requireC(apply(z->nfeltnorm(N,z),S)==[1,1,2,2,3,9]);
requireC(idealval(N,S[3],places[1])==1 && idealval(N,S[4],places[2])==1);
\\ Independent Hilbert-symbol tests at every place in S.
candidatesC=[-1,2,3,a,a+1,a-1,a^2+1,a^2+a,2*a+1,4*a+1,1+3*a,a^2+3,a/2,1+a^3,1+2*a^2,1+4*a,1+2*a^3];
bitC(q,u,v)=(1-nfhilbert(N,u,v,q))/2;
localtestsC(q)={
  my(V=candidatesC,D=2+if(q[1]==2,q[3]*q[4],0));
  my(M=Mod(matrix(#V,#V,i,j,bitC(q,V[i],V[j])),2));
  my(I=Vec(matindexrank(M)[1]));
  requireC(#I==D);
  apply(j->V[j],I)
};
tests=apply(localtestsC,places);
locC(j,z)=Mod(apply(t->bitC(places[j],z,t),tests[j])~,2);
images=vector(4,j,Mat(apply(t->locC(j,t),S)));
requireC(matrank(matconcat([images[1];images[2]]))==6);
print("Combined dyadic rank 6");
R=[0,3*C,C*b];
kumC(j,z)={
  my(U=vector(3,i,if(z==R[i],(z-R[i%3+1])*(z-R[(i+1)%3+1]),z-R[i])));
  my(T=apply(t->locC(j,t),U));
  requireC(T[1]+T[2]+T[3]==0);
  concat(T[1],T[2])
};
rankC()={
  my(extra=[[(-a-5)/64],[-5,3*a-4,-a-3],[],[]],M=matrix(0,12));
  for(j=1,4,
    my(Z=concat(R,extra[j]),L=Mat(apply(z->kumC(j,z),Z)));
    my(A=matconcat([images[j],0;0,images[j]]));
    requireC(matrank(L)==#tests[j]);
    my(W=matker(L~)~*A);
    if(j==1,M=W,M=matconcat([M;W])));
  requireC(12-matrank(M)==3);
  print("Finite local dimensions [3,5,2,2], global dimension 3, rank bound 1")
};
rankC();
E=ellinit([0,-C*(3+b),0,3*b*C^2,0]);
P0=[C,C^2];
requireC(ellisoncurve(E,P0));
P8=ellmul(E,P0,8);
vC(z)=idealval(N,z,places[2]);
t8=-P8[1]/P8[2];
requireC(vC(P8[1])==-18 && vC(t8)==9);
requireC(vC(2*C*t8/32-11)==11);
print("Depth 9, normalized distance order 11 from the rational unit 11");
