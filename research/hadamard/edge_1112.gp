\\ The edge coefficient of magnitude two in a relation of type 1112.
\\ PARI/GP with nfinit only. No analytic ranks or class group assumptions.
require1112(u)=if(!u,error("edge 1112 check failed"));
pol=y^3-y^2+y+2;
N=nfinit(pol);
a=Mod(y,pol);
b=-a^2+7*a+5;
require1112(N.disc==-139 && poldisc(pol)==-139);
require1112(b^3-23*b^2+160*b+256==0);
require1112(poldisc(x^3-23*x^2+160*x+256)==-139*2^16);
places=concat(idealprimedec(N,2),idealprimedec(N,3));
require1112(apply(q->[q[1],q[3],q[4]],places)==[[2,1,1],[2,1,2],[3,1,1],[3,1,2]]);
S=[-1,-a-1,a,a^2-a+1,1-a,a^2+1];
require1112(apply(z->abs(nfeltnorm(N,z)),S)==[1,1,2,4,3,9]);
require1112(idealval(N,b,places[1])==0 && idealval(N,b,places[2])==4);
require1112(nfeltnorm(N,b)==-256 && nfeltnorm(N,3*b-16)==-2^14);
\\ A basis of each local square-class space, verified by Hilbert symbols.
candidates1112=[-1,2,3,a,a+1,a-1,a^2+1,a^2+a,2*a+1,4*a+1,1+3*a,a^2+3];
bit1112(q,u,v)=(1-nfhilbert(N,u,v,q))/2;
localtests1112(q)={
  my(C=candidates1112,D=2+if(q[1]==2,q[4],0));
  my(M=Mod(matrix(#C,#C,i,j,bit1112(q,C[i],C[j])),2));
  my(I=Vec(matindexrank(M)[1]));
  require1112(#I==D);
  apply(j->C[j],I)
};
tests=apply(localtests1112,places);
loc1112(j,z)=Mod(apply(t->bit1112(places[j],z,t),tests[j])~,2);
G=vector(4,j,Mat(apply(t->loc1112(j,t),S)));
require1112(matrank(matconcat([G[1];G[2]]))==6);
print("Combined dyadic rank 6");
\\ Kummer map projected to the first two factors.
kum1112(j,z,R)={
  my(U=vector(3,i,if(z==R[i],(z-R[i%3+1])*(z-R[(i+1)%3+1]),z-R[i])));
  my(T=apply(t->loc1112(j,t),U));
  require1112(T[1]+T[2]+T[3]==0);
  concat(T[1],T[2])
};
rank1112(R,extra,bound)={
  my(M=matrix(0,12));
  for(j=1,4,
    my(Z=concat(R,extra[j]),L=Mat(apply(z->kum1112(j,z,R),Z)));
    my(A=matconcat([G[j],0;0,G[j]]));
    require1112(matrank(L)==#tests[j]);
    my(W=matker(L~)~*A);
    if(j==1,M=W,M=matconcat([M;W])));
  my(V=apply(t->if(nfeltnorm(N,t)<0,1,0),S));
  M=matconcat([M;Mod(concat(V,V),2)]);
  require1112(12-matrank(M)==bound+2);
  print("Finite local dimensions [3,4,2,2], global dimension ",bound+2,", rank bound ",bound)
};
rank1112([0,48,9*b],[[a/2-1],[4*a-8,16,16*a-32],[],[]],1);
rank1112([0,3,16/b],[[3*a/8-1/2],[a/4-1/2,1,a-2],[],[-a-1]],0);
\\ Formal comparison in the first case, over the quadratic place at 2.
E=ellinit([0,-48-9*b,0,432*b,0]);
P0=[27*b/4,(-1053*a^2+459*a+1377)/8];
require1112(ellisoncurve(E,P0));
P4=ellmul(E,P0,4);
v1112(z)=idealval(N,z,places[2]);
t4=-4*P4[1]/P4[2];
require1112(v1112(P4[1]/16)==-6 && v1112(t4)==3);
distances=vector(8,j,v1112(t4/8-(2*j-1)));
require1112(vecmax(distances)==3);
print("Distance orders from odd residues modulo 16 are ",distances);
