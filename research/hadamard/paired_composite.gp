\\ Composite denominators from the simultaneous aligned square classes.
\\ Run from the repository root in a fresh session.
read("research/prime-vertices/descent.gp");
pfactors(n)=Set(factor(abs(n))[,1]);
oddprimes(n)=select(p->valuation(n,p)%2,pfactors(n));
star(q)=if(q%4==1,q,-q);
leg(x,p)=if(x%p,(1-kronecker(x,p))/2,error("zero character"));
nullity(A)=matsize(A)[2]-matrank(bits(A));

\\ Use the row at thirteen and the edge denominator modulo sixteen.
gridtests(n,J)={
  my(Q=select(q->q%24==1||q%24==23,pfactors(J)),
     D=select(p->p%8==1,oddprimes(n)));
  require(n%13==0 && #Q==1 && leg(star(Q[1]),13)==1,"four norms");
  require(!#D || (#D==1 && D[1]%16==9),"edge class")
};

unitpart(t,p)=t/p^valuation(t,p);
pairedtest(A,B,n,J)={
  my(C=oddprimes(n*J),D=[5*n^2-8*A*B,5*n^2+8*A*B],P=apply(pfactors,D),
     width=#C+#P[1]+#P[2],V=matrix(width,width),offset=#C);
  require(#C>0,"nonempty common block");
  for(i=1,#C,V[i,i]=leg(if(n%C[i],3,2),C[i]));
  for(s=1,2,
    my(Bs=P[s],d=D[s]);require(issquarefree(d),"discriminant");
    for(i=1,#Bs,
      my(p=Bs[i],a=unitpart(d,p),r=offset+i);
      require(p%4==1,"discriminant prime");
      for(j=1,#C,V[j,r]=V[r,j]=leg(C[j],p));
      for(j=1,#Bs,if(i!=j,V[r,offset+j]=leg(Bs[j],p)));
      V[r,r]=leg(a,p));
    offset+=#Bs);
  for(i=1,#C,
    my(p=C[i],T=concat(C,P[1]),row=matrix(1,width));
    if(p%4!=1,next);
    for(j=1,#T,if(i!=j,row[1,j]=leg(T[j],p)));
    row[1,i]=leg(if(n%p,2*unitpart(J,p)*(n^2-4*A*B),unitpart(n,p)*(B+A)),p);
    V=stack(V,row));
  require(nullity(V)==3,"paired nullity")
};
twistcheck(M0,N0,ep0,ep1)={
  my(A=M0^2-N0^2,B=2*M0*N0,n=M0^2+N0^2,J=B^2-A^2);
  require(M0>0&&N0>0&&M0%2&&N0%2==0&&gcd(M0,N0)==1,"orientation");
  require(ep0^2==1 && ep1^2==1,"signs");
  gridtests(n,J);pairedtest(A,B,n,J);
  print("n=",n,", (A,B)=",[A,B],", signs ",[ep0,ep1]);
  for(i=0,1,
    my(ep=if(i,ep1,ep0),h=-4*A*B+ep*n^2,
       d=5*n^2-8*ep*A*B);
    require(n^2*d==h^2+4*J^2,"conductor");
    if(!i || ep0!=ep1,initfield(-J,h,d,n));
    if(i,
      descent(core(-J*n*((M0-2*ep*N0)^2+N0^2)),-B/A),
      descent(1,0)))
};
twistcheck(1,18,1,-1);
twistcheck(7,22,-1,-1);
print("Denominators 325 and 533 passed.");
