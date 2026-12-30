\\ Run from repository root with gp -fq -s512M research/hadamard/axial_full.gp
\\ Independent verification of a candidate [A,B,C,F] with P=A+By+CZ+FW.
default(recover,0);
y=varhigher("Y",x);
check(v)=if(!v,error("axial check failed"));
size1(f)=if(type(f)=="t_POL",sum(i=0,poldegree(f),size1(polcoef(f,i))),check(type(f)=="t_INT");abs(f));
verify(P,k,H,d,bound)={
  my(A=P[1],B=P[2],C=P[3],F=P[4],w=[0,4,3,5],l=[0,2,3,2]);
  my(D=(4*u^4+1)*x^4+6*u^2*x^2+u^4+4,L=2*u^2*x^5+2*u^3*x^4-x^3+5*u*x^2-u^2*x+u^3);
  my(Q=Mod(y,y^2-D),Z2=x*(L-(x-u)*Q)/2);
  my(V=u*x^3+1,R=Q-(x-u)^2);
  my(W2=4*u^5*x^3+4*u^4*x^4-2*u^3*x+10*u^2*x^2-2*u*x^3+2*u*x*Q+2*x^4-2*x^2*Q);
  my(WZ=u^4*x^2-u^3*x^3+u^2*x^4+u^2*x^2*Q-u*x^5+u*x^3*Q+2*u*x-2*x^2);
  check(V^2*W2==R^2*Z2 && V*WZ==R*Z2);
  for(i=1,4,check(2*poldegree(P[i],u)+w[i]<=H && poldegree(P[i],x)+l[i]<=d));
  d=vecmax(vector(4,i,poldegree(P[i],x)+l[i]));
  my(E=lift((A+B*Q)^2-C^2*Z2-2*C*F*WZ-F^2*W2));
  check(poldegree(polcoef(E,0,y),x)<=d-k && poldegree(polcoef(E,1,y),x)<=d-k-2);
  my(a=polcoef(A,d,x),b=polcoef(B,d-2,x),c=polcoef(C,d-3,x),f=polcoef(F,d-2,x));
  check(a+u*c-f==0 && b+f==0 && (a!=0 || b!=0));
  check(subst(subst(A,x,1),u,1)%2);
  my(s=[1,4,4,7]*apply(size1,P)~);
  print("Order ",k,", weight ",H,", degree ",d,", bound ",s);
  check(s<bound)
};
{small=[
 688*u-16*u^5+(256-34*u^4)*x+471*u^3*x^2+1388*u^2*x^3+48*u*x^4+256*x^5,
 97*u^3+276*u^2*x-48*u*x^2-256*x^3,
 -992*u-512*x,
 -21*u^3-204*u^2*x-80*u*x^2+256*x^3];}
verify(small,1,11,5,2^14);

\\ Construct candidates. This section need only succeed in passing verify().
\\ Let t=u/x, a=u^-4, Y=y/x^2. Expand S=Z/(ux^3) and W/x^2 in t.
seriesfull(N)={
  my(S=vector(N,i,[0,0]),W=S,a='a,B=[[1,0],[1,0],[-a/2,-a/2],[5*a/2,a/2],[-a/2,0],[a/2,0]]);
  S[1]=[1,0];
  for(n=0,N-1,
    if(n,
      my(q=if(n<#B,B[n+1],[0,0]));
      for(i=1,n-1,
        my(h=S[i+1],g=S[n-i+1],z=h[2]*g[2]);
        q-=[h[1]*g[1]+z+4*(z\a),h[1]*g[2]+h[2]*g[1]]);
      for(i=1,n-3,q[1]-=6*S[i+1][2]*S[n-i-1][2]);
      for(i=1,n-5,q[1]-=(1+4*a)*S[i+1][2]*S[n-i-3][2]);
      S[n+1]=q/2);
    my(s=S[n+1]);
    W[n+1]=[s[2]+4*(s[2]\a),s[1]]-s;
    if(n>=1,W[n+1]+=2*S[n]);
    if(n>=2,W[n+1]+=[6*S[n-1][2],0]-S[n-1]);
    if(n>=3,W[n+1]-=a*W[n-2]);
    if(n>=4,W[n+1][1]+=(1+4*a)*S[n-3][2])
  );
  [S,W]
};

build(k,H,d,res)={
  my(V=seriesfull(k+d),a='a,c=List(),indices=Map(),good=List(),bad=List(),values=List(),N=0,J=0);
  for(j=2,d,for(b=0,min(1,j-2),
    forstep(i=(res-j-b)%4,(H-5+2*b)\2,4,
      listput(c,[4-b,i,j-2-b]);J++;
      for(n=0,j+k-1,for(g=0,1,
        my(E=V[2-b][n+1][g+1]);
        for(h=0,poldegree(E,a),
          my(v=polcoef(E,h,a),p=i+b+n-4*h,m=j-n-2*g,row);
          if(!v,next);
          my(key=[1+g,p,m]);
          if(!mapisdefined(indices,key,&row),
            N++;row=N;mapput(indices,key,row);
            if(m>=0 && p>=0 && 2*p+4*g<=H,listput(good,[row,key]),listput(bad,row)));listput(values,[row,J,v])
        ))
      )
    )
  ));
  my(M=matrix(N,J));foreach(values,r,M[r[1],r[2]]=r[3]);
  \\ Sixteen entries select one member of the nullspace. Three primes
  \\ suffice to recover this candidate. Only verify() certifies the result.
  my(I=[137, 15, 53, 76, 114, 153, 68, 31, 23, 92, 129, 45, 7, 84, 106, 38],V=[
    8525980572367686326001208177300,
    1085783571501853361636205282265754,
    2241572202513377284538397341051244,
    3761773608076977993584079719559410,
    -6173314118238365370780713737131624,
    6394799002660421227609694810694200,
    18260767749777094098779711794749620,
    87378742081778034755342523378645462,
    -270548704921735424126643737631436164,
    1511846478734691598589440980960241722,
    -3594468772017503225857921389349502204,
    14990246478520956085449658669891822146,
    19202968908091162139556338631381442566,
    -54044832728708387268702110877406785444,
    94586104976037562477355357718510505566,
    -104696278450838758250193363547311093016]~);
  my(B=vecextract(M~,Vec(bad))~,p=2^57,T=0);
  for(j=1,3,
    p=nextprime(p+1);
    my(K=matker(Mod(B,p)),z=K*(vecextract(K~,I)~)^(-1)*V);
    T=if(j==1,z,chinese(T,z)));
  T=centerlift(T);
  check(B*T==0);T=concat(T,-vecextract(M~,apply(z->z[1],Vec(good)))~*T);
  my(A=concat(Vec(c),apply(z->z[2],Vec(good))));
  my(R=vector(4));
  for(i=1,#A,my(v=A[i]);R[v[1]]+=T[i]*u^v[2]*x^v[3]);R
};
verify(build(9,63,31,0),9,63,31,2^162);
