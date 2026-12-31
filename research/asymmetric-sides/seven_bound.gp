\\ Exact modular row ranks and coefficient estimates for seven-bound.md.
\\ Run with gp -fq -s256M seven_bound.gp
P0=65537;
L0=32768;
bits(n)=logint(n,2)+1;
verify(test,msg)={if(!test,error(msg))};
ranktest(M,msg)={
  my(n=matsize(M)[1]);
  verify(n<2^14 && matrank(M*Mod(1,P0))==n,msg);
  count++;
  largest=max(largest,n);
};
common(R,width)={
  my(g=ceil(R/12),h=R-g,D=3*h,l=D\2+1,H=l+D-R+1,lim=2*H-D-g,c,S,B,M);
  verify(H> D && D>=2*R && H>=h+R+width+g,"common parameters");
  c=H+sum(i=D+1,H-1,i)+sum(i=0,R-1,D-i)+l*(4+bits(l));
  verify(if(R<8,5,3)*c<g*L0 && 2*(c+3*D+40)<g*L0,"common height");
  S=lift(Vec((1+Mod(1,P0)*x^2+O(x^H))^(-1/2),H));
  B=matrix(H,l,i,j,if(i>=j,S[i-j+1])+if(i+j>=D+2,S[i+j-D-1]));
  M=matrix(l,l,i,j,if(i<=l-R,B[D+1+i,j],my(k=i-(l-R)-1);B[k+1,j]+if(k,3*B[k,j])+if(k>=2,B[k-1,j])-B[D-k+1,j]));
  ranktest(M,"common rank");
  lim
};
onecoef(V,i,k,b,l,j)={
  if(!b,return((i==l)&&(k==j)));
  if(i<l||k<j,0,V[i-l+1][k-j+1])
};
oneplace(r,step,N,lim,single)={
  my(H=floor(N*r-1/2),orders=vector(N+1,i,if(i==1,H+1,ceil(H+1/2-r*(i-1)))),t=vecsum(orders));
  my(d=ceil((2*t-N-1)/(2*N+1)),c=0,g,H0,theta,margin,s,v0,V,rr,cc,M,idx=0);
  verify(orders[N+1]==0 && vecmin(orders)>=0,"order list");
  for(i=0,N,my(h=orders[i+1]);c+=h*(h-1+2*i+6*N+2*N*bits(H+N+1)+bits(t)+2));
  g=(c\L0+1)\2+1;
  H0=H-g+1;
  verify(H0>=0 && c<(2*g-1)*L0,"one-place gap");
  theta=if(single,3/10,vecmin(vector(16,m,((1+1/m)*(r+step+3/L0)+(m+1)*(1+7/L0))/(lim-m-1))));
  margin=2*H0-d-N*(r+step)-theta*if(single,N,d);
  verify(margin*L0>c+6*d+6*N+16+bits(t),"one-place height");
  s=if(single,-1,1);
  v0=sqrt(1+s*Mod(1,P0)*x+O(x^(H+1)));
  V=vector(N+1);
  V[1]=v0;
  for(i=1,N,
    V[i+1]=(if(i==1,-s+6*x-s*x^2,if(i==2,x*(s+x)))-sum(j=1,i-1,V[j+1]*V[i-j+1]))/(2*v0)
  );
  V=vector(N+1,i,vector(H+1,k,lift(polcoef(V[i],k-1))));
  rr=vector(t);
  for(i=0,N,for(k=0,orders[i+1]-1,idx++;rr[idx]=[i,k]));
  cc=List();
  for(b=0,1,for(l=0,N-b,for(j=0,d-b,
    if(2*l<N-b || (2*l==N-b && 2*j<=d-b),listput(cc,[b,l,j]))
  )));
  M=matrix(t,#cc,i,j,my(a=rr[i],u=cc[j],b=u[1],l=u[2],k=u[3]);onecoef(V,a[1],a[2],b,l,k)+(-1)^b*onecoef(V,a[1],a[2],b,N-b-l,d-b-k));
  ranktest(M,"one-place rank");
};
jetrows(r,H)={my(L=List());for(j=0,H\r,for(i=0,H-r*j,listput(L,[i,j])));Vec(L)};
smallcoef(V,i,j,k)=if(i<0||j<0,0,V[k+1,j+1][i+1]);
smallbox(r,s,t,D,N,M)={
  my(h=ceil((D+N*(r+1)+1)/2),k=ceil((D+M*t+1)/2));
  my(A=jetrows(r,h),B=jetrows(s,k),n=#A+#B,c,V,deg=max(h,k),width=max(h\r,k\s),m=max(N,M),v0,cols,mat);
  c=sum(i=1,#A,3*vecsum(A[i])+M+2+bits(n))+sum(i=1,#B,3*vecsum(B[i])+N+2+bits(n));
  verify(2*(c+3*(D+N+M)+16)<L0 && n<2^14,"box height");
  v0=(1+Mod(1,P0)*x^2+O(x^(deg+1)))^(-1/2);
  V=matrix(m+1,width+1);
  V[1,1]=1; V[2,1]=v0;
  for(j=1,width,
    V[2,j+1]=v0/2*(6*x*V[2,j]-(1+x^2)*((j==2)+sum(a=1,j-1,V[2,a+1]*V[2,j-a+1]))+x^2*sum(a=0,j-2,V[2,a+1]*V[2,j-1-a]))
  );
  for(i=2,m,for(j=0,width,V[i+1,j+1]=sum(a=0,j,V[i,a+1]*V[2,j-a+1])));
  V=matrix(m+1,width+1,i,j,vector(deg+1,a,lift(polcoef(V[i,j],a-1))));
  cols=List();
  for(i=0,D,for(j=0,N,for(l=0,M,
    if(2*((i*(N+1)+j)*(M+1)+l)<(D+1)*(N+1)*(M+1),listput(cols,[i,j,l]))
  )));
  mat=matrix(n,#cols,i,j,my(w=cols[j],a=w[1],b=w[2],l=w[3],u);
    if(i<=#A,u=A[i];smallcoef(V,u[1]-a,u[2]-b,l)+smallcoef(V,u[1]-D+a,u[2]-N+b,M-l),
      u=B[i-#A];smallcoef(V,u[1]-a,u[2]-l,b)+smallcoef(V,u[1]-D+a,u[2]-M+l,N-b)));
  ranktest(mat,"box rank");
};
smallcases()={
  my(boxes=[[2,4,7,13,6,2],[2,7,12,15,6,2],[2,12,20,19,6,1],[2,20,30,17,8,1],[2,30,39,18,7,1],[3,9,17,17,5,1],[3,17,39,23,6,1],[4,12,39,24,7,1],[5,17,39,23,5,1],[6,20,39,25,4,1],[7,25,39,21,4,1],[8,28,39,22,3,1],[9,33,39,21,3,1],[10,36,39,27,2,1]]);
  for(i=1,#boxes,my(v=boxes[i]);smallbox(v[1],v[2],v[3],v[4],v[5],v[6]));
  for(R=2,10,
    my(lim=if(R==2,4,common(R,1)));
    for(s=lim,38,verify(sum(i=1,#boxes,my(v=boxes[i]);v[1]==R && v[2]<=s && s+1<=v[3]),"box coverage"))
  );
};
main()={
  my(R=2,width,lim,N,m);
  count=0;largest=0;
  verify(isprime(P0),"modulus");
  smallcases();
  print("small rectangles checked");
  for(r=2,19,
    N=if(r==2,4,if(r<=4,3,2));m=if(r==2,8,if(r==3,4,if(r<=5,2,1)));
    for(i=0,m-1,oneplace(r+i/m,1/m,N,0,1))
  );
  print("one change checked");
  while(R<256,
    width=max(1,R\24);
    lim=if(R==2,4,common(R,width));
    verify(R<=10 || lim>=39,"intermediate intervals");
    lim=max(39,lim);
    verify(lim>(3/2)*(R+width+3/L0)+3*(2+7/L0),"slope ordering");
    N=if(R==2,4,if(R==6 || R>=16,2,3));
    m=if(R<=4 || R==6 || (R>=16 && R<20),4,if(R<16,2,1));
    for(i=0,m-1,oneplace(R+width*i/m,width/m,N,lim,0));
    R+=width
  );
  print("verified ",count," matrices, largest row count ",largest)
};
main();
quit;
