\\ A lift through 2 times the dual isogeny for the non-pure class.
U=Ua; c0=elt41(c41);
[I1,eI,qI]=octic41(205);
[I2,eJ,qJ]=octic41(410);
emb1(t)=inc41(eI,t);
emb2(t)=inc41(eJ,t);
{testpair41()=
  my(h=testsH[2],v=fromH(h),a=v[1],b=v[2],n=normH(h),
     x0=elt41(xy41[1]),y0=elt41(xy41[2]),m=elt41([5083/2,-865/2,-345205/82,13475/82]));
  require(x0^2-205*y0^2==n && n!=0 && x0+a!=0,"norm witness");
  require((n+a*x0)^2-410*b^2*y0^2==n*(x0+a)^2,"second norm");
  G1=[emb1(x0)+qI*emb1(y0)];
  G2=[emb2(2*(n+a*x0)/n)-qJ*emb2(2*b*y0/n)];
  require(205*m^2==N,"compatible radicals");
  r1=qI*emb1(m); r2=qJ*emb2(m)
}
testpair41();

\\ The coefficients of each parametrization are ordered as x^2, y^2, 2xy.
forms=[[E,C,N,-U,Xa],[C-E,-C-E,2*N,N,Ya]];
{para(f,x0,y0)=
 my(A=f[1],B=f[2],M=f[3],m=f[4],Q=f[5],X=Q[1],Y=Q[2],Z=Q[3],
    s=(x0^2+M*y0^2)/2,r=x0*y0,Y1=(X*s-M*Y*r)/(m*Z^2),v=(Y*s-X*r)/(m*Z^2),
    u=(Y1-B*v)/A,s0=(M*y0^2-x0^2)/(2*m*Z));
 require(A*(u^2-v^2)+2*B*u*v==m*s0^2,"parametrization");
 require(X*u+(B*X-M*Y)/A*v-m*Z*s0==x0^2,"tangent");
 require(Y*(A*u+B*v)-X*v==A*x0*y0,"inverse parametrization");
 [u,v,s0]
}
quadform(f)=[para(f,1,0),para(f,0,1),(para(f,1,1)-para(f,1,0)-para(f,0,1))/2]
qs=apply(quadform,forms);

\\ Check a linear equation of the tangent plane on each singular cone.
\\ The rank-three ternary form has blocks k and -c*[P,Q;Q,R].
{cone41(j,em,r0,T)=
  my(f=forms[j],A=em(f[1]),B=em(f[2]),l=[A,B-r0],c=em(if(j==1,c0,1/c0)),
     sub=v->l*apply(em,v[1..2])~,q=apply(sub,qs[j]),s=apply(sub,qs[3-j]),
     k=q[1],P=s[1],R0=s[2],Q=s[3],D=P*R0-Q^2);
  require(r0^2==em(f[3]) && q==[k,k*r0^2,k*r0],"singular substitution");
  require(k*D*c*T[1]!=0 && T[2]==r0*T[1],"cone rank and vertex");
  require(c*D*T[1]^2==k*(R0*T[3]^2-2*Q*T[3]*T[4]+P*T[4]^2),"tangent plane");
  if(j==1,T,vecextract(T,[3,4,1,2]))
}
T1=cone41(1,emb1,r1,apply(v->elt8(eI,qI,v),tangent141));
T2=cone41(2,emb2,r2,apply(v->elt8(eJ,qJ,v),tangent241));

\\ At all other odd places both parametrizations and inverses are integral,
\\ their branch pairs disjoint, and the test classes unramified.
{suppD()=
  my(S=Map(),Y);
  foreach([2,C,E,C-E,N,U,c0],v,
    foreach(Vec(idealfactor(K,v)[,1]),P,mapput(S,idealhnf(K,P),P)));
  for(j=1,2,
    my(B=Mat(apply(v->v~,qs[j])),M=if(j==1,I1,I2),G0=if(j==1,G1,G2),em=if(j==1,emb1,emb2));
    foreach(concat(Vec(concat(B,B^-1))),v,
      if(v,foreach(Vec(idealfactor(K,idealnumden(K,v)[2])[,1]),P,mapput(S,idealhnf(K,P),P))));
    foreach(G0,v,
      my(A=idealfactor(M,v));
      for(k=1,matsize(A)[1],if(A[k,2]%2,
        my(Q=A[k,1],P=select(r0->nfeltval(M,em(nfbasistoalg(K,r0[2])),Q)>0,idealprimedec(K,Q.p)));
        require(#P==1,"prime below");mapput(S,idealhnf(K,P[1]),P[1])))));
  Y=Vec(Mat(S)[,2]);
  print("Intermediate cover at ",#Y," places above ",Set(apply(P->P.p,Y)));
  Y
}

\\ The following search supplies approximations only. hensD certifies
\\ the two defining quadrics and also the fiber over O at the dyadic place.
{rmd(P,x0,prec)=
 if(!x0,return(0));
 my(I=idealpow(K,P,prec),D=idealnumden(K,x0)[2],m=nfbasistoalg(K,idealaddtoone(K,D,I)[1]));
 nfbasistoalg(K,nfeltreduce(K,m*x0,I))
}
{sqd(P,v,prec)=
 if(!v,return(0));
 my(g=nfbasistoalg(K,P[2]),n=ord41(P,v),a=v/g^n,t,e=ord41(P,2));
 require(n%2==0,"even root");
 if(e,
  for(k=0,255,t=rep41(k);if(ord41(P,t^2-a)>=5,break));
  require(ord41(P,t^2-a)>4,"dyadic start"),
  t=nfbasistoalg(K,nfmodprlift(K,sqrt(nfmodpr(K,a,P)),P)));
 for(j=1,10,if(ord41(P,t^2-a)>=prec+e,break);
  t=rmd(P,(t+a/t)/2,prec+e+1));
 require(ord41(P,t^2-a)>=prec+e,"Hensel");t*g^(n/2)
}
chk(P,v)=if(!v,1,if(P.p==2,image(K,localdata(K,P),v)==0,square41(P,v)))
{tryd(P,z0,w0,pr)=
 my(x=N*z0^2-U*w0^2,y=-U*w0^2,A=(x*C+y*E)/N,B=(y*C-x*E)/N,t=A^2+B^2);
 if(!B||!t||!chk(P,t),return([]));
 my(s=sqd(P,t,pr),v=if(ord41(P,A+s)<=ord41(P,A-s),s,-s),h=(A+v)/2);
 if(!chk(P,h),h=-B^2/(4*h));
 if(!chk(P,h),return([]));
 my(l=sqd(P,h,pr));
 [l,B/(2*l),z0,w0]
}
{ts(f,T,L)=
 my(A=f[1],B=f[2],X=f[5][1],Y=f[5][2]);
 (Y*(A*T[1]+B*T[2])-X*T[2])/(A*L)
}
{pointD(P,T,pr)=
 if(!#T,return([]));
 my(i0=if(P.p!=2 && chk(P,-1),sqd(P,-1,pr),0));
 for(k=0,if(i0,1,0),for(j=0,1,for(l=0,1,
   my(V=[if(k,-i0*T[2],T[1]),if(k,i0*T[1],T[2]),(-1)^j*T[3],(-1)^l*T[4]],
      lt=L0*V~,lw=Lw*V~);
   if(!lt||!lw, next);
   if(!chk(P,lw/(c0*lt)),next);
   my(a=sqd(P,lw/(c0*lt),pr));
   return([1,ts(forms[1],V,lt),a,a*ts(forms[2],V,lw)]))));
 []
}
{qmat()=
 my(YY=vector(3,i,matrix(4,4)));
 for(j=1,2,for(i=1,3,
   my(k=2*(j-1),s=if(i==3,if(j==1,1,0),if(j==1,1,-c0)));
   YY[i][k+1,k+1]=s*qs[j][1][i];
   YY[i][k+2,k+2]=s*qs[j][2][i];
   YY[i][k+1,k+2]=YY[i][k+2,k+1]=s*qs[j][3][i]));
 YY
}
matD=qmat();
{hensD(P,x0,pr)=
 my(g=nfbasistoalg(K,P[2]),J=matrix(0,4),v0=+oo,m=if(P.p==2,3,2),q,acc=+oo);
 require(ord41(P,g)==1,"local uniformizer");
 x0=apply(v->rmd(P,v,pr),x0/g^vecmin(apply(t->ord41(P,t),x0)));
 require(vecmin(apply(t->ord41(P,t),x0))==0,"primitive local lift");
 for(i=1,m,
  my(q=matD[i]/g^vecmin(apply(v->ord41(P,v),concat(Vec(matD[i])))),
    v=x0*q);
  require(vecmin(apply(t->ord41(P,t),concat(Vec(q))))==0,"integral quadratic");
  J=stack(J,Mat(2*v));v0=min(v0,ord41(P,v*x0~)));
 \\ Keep the smallest valuation among the maximal minors.
 forperm(4,p,acc=min(acc,ord41(P,matdet(Mat(vector(m,i,J[,p[i]]))))));
 require(v0>2*acc+8,"nonsingular lift");
 [x0,v0-acc]
}
{pntD(P,pr=40)=
 my(V=pointD(P,tryd(P,1,0,pr),pr));
 if(!#V && P.p!=2,V=pointD(P,tryd(P,0,1,pr),pr));
 if(!#V && P.p!=2,
   my(g=nfbasistoalg(K,P[2]),k=(ord41(P,U)-ord41(P,N))\2);
   foreach([0,-1,1,-2,2],b,
     for(i=1,80,if(i%P.p==0,next);
      V=pointD(P,tryd(P,g^(b+k)*i,1,pr),pr);
      if(#V,break(2)))));
 if(!#V,error("no local lift ",P.p," ",idealhnf(K,P)));
 hensD(P,V,pr)
}

\\ For each real embedding use x=1, the same y above each base
\\ embedding, and choose z with L_2/c positive. After multiplication
\\ by z' the sign has the form V0+V1*sqrt(q)+U0*sqrt(a+b*sqrt(q)).
{realB(H,em,T)=
  my(R=vector(8,j,0),W=sign41(radK),D=sign41(r));
  for(j=1,8,
    my(sg=a->if(a==0,0,signR(H,a)[j]),
       sq=(a,b,q)->my(u=sg(a),v=sg(b));if(!u,v,if(!v||u==v,u,u*sg(a^2-b^2*q))));
    my(idx=select(t->W[t]==sg(em(radK)) && D[t]==sg(em(r)),[1,2,3,4]));
    require(#idx==1,"base embedding");
    my(y=realY41[idx[1]],P=para(forms[1],1,y),u0=P[1],v0=P[2],
       q=em(((C-E)*(u0^2-v0^2)-2*(C+E)*u0*v0)/N));
    require(sg(q)>0,"real lift to the first covering");
    my(a=em((Lw[1]*u0+Lw[2]*v0)/c0),b=em(Lw[3]/c0),
       c=em((Ya[2]*((C-E)*u0-(C+E)*v0)-Ya[1]*v0)/((C-E)*c0)));
    if(sq(a,b,q)<=0,b=-b);
    require(sq(a,b,q)>0,"real lift to the intermediate covering");
    my(U0=T[1]+T[2]*y,V0=T[3]*a+T[4]*c,V1=T[3]*b,g=sg(U0),h=sq(V0,V1,q));
    R[j]=if(g==h||!g,h,if(!h,g,g*sq(U0^2*a-V0^2-V1^2*q,U0^2*b-2*V0*V1,q)));
    require(R[j]!=0,"nonzero real tangent"));
  R
}

\\ A linear form is determined up to an error of absolute valuation
\\ at least its content order plus the transported coordinate precision.
{finiteB(H,em,T,G,S,V)=
 my(odd=vector(#G,i,1),dyad=odd,out=odd,ex=Map(),A=idealfactor(H,idealadd(H,idealadd(H,T[1],T[2]),idealadd(H,T[3],T[4]))));
 for(k=1,#S,
   my(P=S[k],g=em(nfbasistoalg(K,P[2])),Y=apply(em,V[k][1]),z0=T*Y~,n=0);
   foreach(idealprimedec(H,P.p),Q,
      my(e=nfeltval(H,g,Q));
      if(e<=0,next);
      require(e==Q.e/P.e,"ramification");
      n+=e*Q.f/P.f;
      my(ord=t->nfeltval(H,t,Q),v=ord(z0),w=vecmin(apply(ord,T)));
      require(v+2*ord(2)<w+e*V[k][2],"linear precision");
      for(i=1,#G,
        my(c=nfhilbert(H,G[i],z0,Q));
        if(P.p==2,dyad[i]*=c,odd[i]*=c));
      mapput(ex,idealhnf(H,Q),1));
   require(n==2,"places above"));
 for(k=1,matsize(A)[1],
  my(Q=A[k,1],t);
  if(A[k,2]%2==0||mapisdefined(ex,idealhnf(H,Q)),next);
  for(i=1,#G,
    require(nfeltval(H,G[i],Q,&t)%2==0,"outside test");
    if(!issquare(nfmodpr(H,t,Q)),out[i]*=-1)));
 print("Intermediate products [odd, dyadic, outside] ",[odd[1],dyad[1],out[1]]);
 vector(#G,i,odd[i]*dyad[i]*out[i])
}
{pairB(H,em,T,G,S,V)=
 my(R=realB(H,em,T),A=finiteB(H,em,T,G,S,V));
 for(i=1,#G,my(P=signR(H,G[i]));for(j=1,8,if(P[j]<0,A[i]*=R[j])));
 print("Value with real places ",A[1]);A
}

{intermediate41()=
  my(S=suppD(),V=vector(#S,i,pntD(S[i])),a,b);
  require(#S==21 && vecmin(apply(p->p[2],V))>=12,"exceptional places and precision");
  a=pairB(I1,emb1,T1,G1,S,V);
  b=pairB(I2,emb2,T2,G2,S,V);
  require(a[1]*b[1]==-1,"intermediate pairing");
  print("Intermediate value ",a[1]*b[1],".")
}
intermediate41();
