\\ Exact tests for the four-row reciprocal block construction.
default(recover,0);
default(nbthreads,1);
default(parisizemax,1024*1024*1024);
default(parisize,128*1024*1024);
moment(n,k,i)={
  my(d=(7*n+2)/4,M=d-n,h=2*n-d,g=3*n-d-1);
  4^h*binomial(k-d-1,g)*binomial(k-M,h)*binomial(n-1/2-k,h)*binomial(k,i)
};
reversepoly(P,d)=simplify(x^d*subst(P,x,1/x));
partialpoly(P,k)=truncate(P+O(x^k));
row(n,i)={
  my(d=(7*n+2)/4,M=d-n,L=lcm(vector(2*d,i,i)),B,A,C,R,E,S,T,Ts,mr,cap);
  S=(1+x+O(x^(3*n+1)))^(-1/2);
  A=sum(k=0,d,(-1)^d*binomial(d,k)*4^(d-k)*L/binomial(2*d-2*k,d-k)*moment(n,k,i)*x^k);
  if(denominator(A)!=1,error("A",n,i));
  B=partialpoly(A/S,d+1);
  T=B*S; Ts=reversepoly(B,d)*S;
  C=partialpoly(T,M);
  R=reversepoly(partialpoly(Ts,M),d);
  if(valuation(T-A,x)<3*n||valuation(T-C,x)<n||valuation(Ts-reversepoly(R,d),x)<n,error("jets",n,i));
  mr=vector(d+1,k,(-1)^d*binomial(d,k-1)*4^(d-k+1)*L/binomial(2*d-2*k+2,d-k+1)*moment(n,d-1/2-(k-1),i));
  if(sum(k=0,d,mr[k+1]*x^k)!=partialpoly(Ts,d+1),error("reflection",n,i));
  E=4^(2*d)*[B,A,C,R];
  if(denominator(E)!=1,error("integrality",n,i));
  for(j=1,4,if(vecsum(abs(Vec(E[j])))>2^(40*n),error("height",n,i)));
  if(denominator(B)!=1,error("integral b",n,i));
  E=4^(2*n-d+1)*[B,A,C,R];
  if(denominator(E)!=1,error("smaller denominator",n,i));
  for(j=1,4,if(vecsum(abs(Vec(E[j])))>2^(15*n+4)*(2*d+1)*(d+1)^6,error("refined height",n,i)));
  E
};
test(n)={
  my(M=Mat(vector(4,i,row(n,i-1)~)),D=matdet(M));
  if(D==0||D!=polcoef(D,5*n+1)*x^(5*n+1),error("determinant",n));
  print(n," ",(7*n+2)/4," ",5*n+1," verified")
};
forstep(n=2,42,4,test(n));
quit;
