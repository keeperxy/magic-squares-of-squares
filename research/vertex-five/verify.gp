\\ Mixed projection for a vertex of denominator 5. See README.md.
\\ Run with gp -fq -s 256M research/vertex-five/verify.gp
default(recover,0);
default(nbthreads,1);
setrand(151);
require(ok,msg)=if(!ok,error(msg));
require(lex(version()[1..3],[2,17,3])>=0,"use PARI/GP >= 2.17.3");
bits(X)=Mod(X,2);
stack(A,B)=matconcat([A;B]);
joincols(A,B)=matconcat([A,B]);
above(H,ps)=concat(apply(p->idealprimedec(H,p),ps));
val(H,P,a)=nfeltval(H,a,P);
{supported(m,ps)=
  require(type(m)=="t_INT" && m>0,"positive integer expected");
  for(j=1,#ps,m/=ps[j]^valuation(m,ps[j]));
  m==1
}
{integralaway(H,a,ps)=
  supported(denominator(nfalgtobasis(H,a)),ps)
}
{isunitaway(H,a,ps)=
  a!=0 && integralaway(H,a,ps) && integralaway(H,1/a,ps)
}
{localdata(H,P)=
  my(u=nfbasistoalg(H,P[2]),m=2*val(H,P,2)+1,
     bid=idealstar(H,idealpow(H,P,m),1,2));
  require(val(H,P,u)==1,"uniformizer");
  require(bid.cyc==vector(1+if(P.p==2,P.e*P.f,0),j,2),"square-class group");
  [P,u,bid]
}
{classbits(H,loc,a)=
  my(v=val(H,loc[1],a));
  bits(concat([v]~,ideallog(H,a/loc[2]^v,loc[3])))
}
{classes(H,loc,G)=
  Mat(apply(a->classbits(H,loc,a),G))
}
{basis(H,ps,dim)=
  \\ bnf gives candidates only. Check support and linear independence.
  my(pr=above(H,ps),G=apply(a->nfbasistoalg(H,nffactorback(H,a)),bnfunits(H,pr)[1]),M);
  require(#G==dim,"candidate count");
  for(j=1,#G,require(isunitaway(H,G[j],ps),"candidate support"));
  M=matconcat(Mat(apply(P->classes(H,localdata(H,P),G),pr))~);
  require(matrank(M)==dim,"independent square classes");
  G
}
{bound(H,G,D,ps,rank)=
  my(pr=above(H,ps),M=matrix(#pr,#G,i,j,(1-nfhilbert(H,G[j],D,pr[i]))/2));
  require(isunitaway(H,D,ps) && !nfeltissquare(H,D),"quadratic extension");
  require(matrank(bits(M))==rank,"Hilbert rank");
  2*#G-1-rank
}

\\ J = Q(i), F = J(t), K = F(r). The chosen embeddings are checked below.
baseprimes=[2,3,5,7,13,17,29];
J=nfinit(z^2+1);
ij=Mod(z,J.pol);
GJ=[ij,1+ij,3,2+ij,2-ij,7,3+2*ij,3-2*ij,4+ij,4-ij,5+2*ij,5-2*ij];
Fpol=z^4-2*z^3-23*z^2-36*z+452;
Kpol=z^8-4*z^7+8*z^6+110*z^5+4713*z^4-9654*z^3+6962*z^2-86376*z+535824;
require(polisirreducible(Fpol)&&polisirreducible(Kpol),"irreducibility");
F=bnfinit(Fpol,1);
K=bnfinit(Kpol,1);
require(nfcertify(J)==[]&&nfcertify(F)==[]&&nfcertify(K)==[],"integral bases");
fi=Mod((z^3+6*z^2-17*z-130)/84,Fpol);
ft=1/Mod((-13*z^3+84*z^2+191*z+322)/2040,Fpol);
f(i0,a)=((11-27*i0)*a^2+(25+30*i0)*a-29-3*i0)/7;
disc(i0)=((25+30*i0)/(11-27*i0))^2+4*(29+3*i0)/(11-27*i0);
require(fi^2==-1 && f(-fi,1/ft)==0,"quartic root");
zz=nfroots(K,subst(Fpol,z,x))[1];
emb(a)=subst(lift(a),z,zz);
ii=emb(fi);
t=emb(ft);
[r,s]=nfroots(K,f(ii,x));
autroot=select(a->subst(lift(zz),z,a)==zz&&subst(lift(r),z,a)==s,apply(a->Mod(a,Kpol),nfgaloisconj(K)))[1];
aut(a)=subst(lift(a),z,autroot);
require(aut(s)==r && aut(t)==t && ii^2==-1 && r!=s && (r-s)^2==disc(ii),"field action");
require(bound(J,GJ,disc(-ij),baseprimes,6)==17,"quartic square-class bound");
GF=basis(F,baseprimes,17);
require(bound(F,GF,disc(fi),baseprimes,5)==28,"octic square-class bound");
print("Verified square-class bounds 12, 17, 28.");

\\ For the ratio (T-t)/(T0-t) impose dyadic, 3-adic and 7-adic
\\ squareness, parity equality at 5, and even order at other S-primes.
{ratio()=
  my(pr=above(F,baseprimes),M=matrix(0,#GF),row5=vector(#GF),P,L,V);
  require(isunitaway(F,ft,baseprimes) && isunitaway(F,1-ft,baseprimes),"t support");
  for(j=1,#pr,
    P=pr[j]; L=localdata(F,P); V=classes(F,L,GF);
    if(P.p==2,
      require(val(F,P,1-ft)<=0,"dyadic t"));
    if(P.p==3,require(val(F,P,1-ft^2)==0,"t modulo 3"));
    if(P.p==5,
      require(P.e==1 && P.f==2 && abs(val(F,P,ft))==1,"t at 5");
      row5+=V[1,];next);
    if(P.p==7,require(P.e==1 && P.f==2,"7 splits over J"));
    if(P.p==2||P.p==3||P.p==7,M=stack(M,V),M=stack(M,Mat(V[1,]))));
  require(#idealprimedec(F,7)==2 && vecmin(apply(p->val(F,p,1-ft),idealprimedec(F,7)))==0,"7 unit branch");
  require(matrank(stack(M,Mat(row5)))==17,"ratio must be square");
}
ratio();
print("Verified the quartic square-class restriction.");

\\ Kummer map for y^2 = product_j (x-E[j]). At a split place take
\\ the first two coordinates. Collect enough actual images to attain
\\ the known local dimension. The search order does not affect the proof.
cb(L,a)=classbits(K,L,a);
cv(L,G)=classes(K,L,G);
v0(P,a)=val(K,P,a);
{torsion(L,E)=
  Mat(vector(2,m,concat(vector(2,j,cb(L,if(j==m,
    (E[m]-E[m%3+1])*(E[m]-E[(m+1)%3+1]),E[m]-E[j]))))))
}
{splitimage(L,E)=
  my(P=L[1],dim=2+if(P.p==2,P.e*P.f,0),V=torsion(L,E),u=L[2],
     lo,hi,a,Y,W,vals=vector(3,j,v0(P,E[j]-E[j%3+1])));
  lo=vecmin(vals); hi=vecmax(vals);
  if(P.p!=2 && lo==hi && lo%2==0,return(bits([0,0;1,0;0,0;0,1])));
  V=matimage(V);
  for(k=1,20000,
    if(#V==dim,break);
    a=nfbasistoalg(K,vector(8,j,random(if(P.p==2,20,P.p)))~);
    if(a==0,next);
    a=E[k%3+1]+a*u^(lo+random(hi-lo+2*(P.e)+1)-v0(P,a));
    Y=prod(j=1,3,a-E[j]);
    if(Y==0 || cb(L,Y)!=0,next);
    W=joincols(V,concat(cb(L,a-E[1]),cb(L,a-E[2])));
    if(matrank(W)>#V,V=W));
  require(#V==dim,"split image dimension");
  V
}
{nonsplitimage(P,E)=
  my(a=v0(P,E[1]-E[3]),b=v0(P,E[1]-E[2]),lower=idealprimedec(F,P.p));
  require(P.p!=2 && a==v0(P,E[2]-E[3]) && a%2==0 && b>=a,"nonsplit differences");
  if(b>a,
    require(a%4==0 && vecmax(apply(q->v0(P,emb(nfbasistoalg(F,q[2]))),lower))==2,
      "nonsplit ramification"));
  Mat(bits([0,1]~))
}

\\ Each row supplies four elements of F in ascending powers of z.
\\ Only the norm identity and denominator support are used.
{normdata=[
  [[276507/7225000, -67921/2890000, 1813/722500, 231/1806250],
   [286531/21675000, -69251/10837500, -40117/28900000, 43421/86700000],
   [1047379/3468000, -555907/8670000, 578601/23120000, -959/69360000],
   [-5812243/17340000, -31319/4335000, 120439/23120000, 21503/13872000]],
  [[-132190667/180625000, -80596187/361250000, 15098461/361250000, 123501/90312500],
   [62601749/108375000, -1043/1734000, -45899/14450000, -439187/108375000],
   [1772581/505750, 282609/404600, -60553/404600, -24041/1011500],
   [7524383/4696250, 172337/3757000, -73279/3757000, -34822/2348125]],
  [[111463961/2709375000, 468776/338671875, 23389443/3612500000, -405622/338671875],
   [-37701181/2709375000, -9023/67734375, 1521793/722500000, -39319/338671875],
   [1213699/1190000, -116413/892500, -174177/4760000, -8111/14280000],
   [-2196149/20230000, 201657/5057500, 514117/242760000, -580967/242760000]],
  [[-736719125072170569/19556334045576250000, -89578454366813097/19556334045576250000, -384758279828294911/78225336182305000000, 67476421378638251/78225336182305000000],
   [-18887225508864081719/1701401061965133750000, 1633492615526996987/1701401061965133750000, 2358386212547069257/2268534749286845000000, -44486449093730147/1361120849572107000000],
   [-69244173863047753/38652519054786000, -20792559685747081/77305038109572000, 2132776292106141/25768346036524000, 898421378810017/38652519054786000],
   [-1699692748659360809/5604615262943970000, -161170839763870901/11209230525887940000, 31349931019020891/3736410175295980000, 450649925101127/140115381573599250]]
]};
{tangent(k,h,d,ps)=
  my(a,b,c,l,U,V);
  [a,b,c,l]=apply(v->subst(Polrev(v,z),z,zz),normdata[k]);
  U=((d+a)*c-h*b*l)/(c^2-h*l^2);
  V=(b*c-(d+a)*l)/(c^2-h*l^2);
  require(U^2-h*V^2==d,"tangent norm");
  require(integralaway(K,U,ps)&&integralaway(K,V,ps),"tangent support");
  [U,V,aut(U),aut(V)]
}

\\ Each approximate square root is checked by the strict Hensel
\\ inequality. The returned exponent bounds the error from below.
{rootnear(L,x0)=
  my(P=L[1],u=L[2],m=v0(P,x0),a=x0/u^m,y0,y1,b);
  require(m%2==0,"even valuation for root");
  if(P.p==2,
    y0=if(v0(P,a-1)>4,1,ii),
    y0=nfbasistoalg(K,nfmodprlift(K,sqrt(nfmodpr(K,a,P)),P)));
  for(j=1,if(P.p==2,5,4),y0=(y0+a/y0)/2);
  y1=y0*u^(m/2);
  b=v0(P,y1^2-x0)-v0(P,2*y1);
  require(b>v0(P,2*y1),"strict Hensel inequality");
  [y1,b]
}
{tangentbits(L,E,h,uv,sp)=
  my(P=L[1],d=E[2]-E[3],g=E[1]-E[3],lo=min(v0(P,d),v0(P,g)),
     a=uv[1],b=uv[2],c=uv[3],l=uv[4],w0,u3,x1,x2,u1,u2,p1,p2,q1,q2,q3,
     margin=2*v0(P,2));
  for(j=1,2000,
    if(sp && cb(L,h)==0,
      w0=0; u3=1;
      [u1,p1]=rootnear(L,1/h);u2=-u1;p2=p1,
      require(P.p!=2,"expected local lift at infinity");
      w0=1;
      u3=nfbasistoalg(K,vector(8,m,random(P.p))~);
      if(!sp,u3+=aut(u3));
      if(u3==0,next);
      if(sp,
        u3*=L[2]^(floor(lo/2)+random(4)-2-v0(P,u3)),
        u3*=P.p^(floor(lo/(2*P.e))+random(3)-1));
      x1=(u3^2-g)/h; x2=(u3^2-d)/h;
      if(x1==0||x2==0||cb(L,x1)!=0||cb(L,x2)!=0,next);
      [u1,p1]=rootnear(L,x1);
      if(sp,[u2,p2]=rootnear(L,x2),u2=aut(u1);p2=p1));
    q1=a*u3-b*h*u2-d*w0; q2=c*u3-l*h*u1-g*w0;
    q3=(u1-u2)/(E[1]-E[2]);
    if(q1==0||q2==0||q3==0,next);
    if(p2+v0(P,b*h)<=v0(P,q1)+margin ||
       p1+v0(P,l*h)<=v0(P,q2)+margin ||
       min(p1,p2)<=v0(P,u1-u2)+margin,next);
    return(if(sp,concat(cb(L,q2*q3),cb(L,q1*q3)),cb(L,q2*q3))));
  error("no certified local lift")
}

\\ Residue of the divided formal point. The two triples of valuations
\\ of w, e3-e1, e3-e2 may occur in either order, with e1,e2 exchanged.
{direction(L,E,w,x0)=
  my(P=L[1],a=v0(P,w),b=v0(P,E[3]-E[1]),c=v0(P,E[3]-E[2]),z4=bits(vector(4)~));
  require(P.e==2 && P.f==1 && vecmax(apply(q->v0(P,x0-q),[r,s,t]))<=0,
    "dyadic base point");
  require((a==-2 && Set([b,c])==[-3,-2]) || (a==-1 && Set([b,c])==[-2,1]),
    "dyadic root orders");
  concat(if(c==2*a,cb(L,5),z4),if(b==2*a,cb(L,5),z4))
}
{checkcase(k)=
  my(plus=k==1,ph=(4+3*ii)/5,x0=if(plus,1,-ph^4),w=(1-r)*(1-s)*(x0-t),
     E=w*[r,s,t],hh=if(plus,[-1+8*ii],[1+8*ii,17+0*ii,49-8*ii]),
     h=hh[max(1,k-1)],known=concat([E[3]-E[1],w*x0-E[1]],hh),
     extra=[[397],[61,397,711757],[61,257,1742413],[61,33773,19771126573614029]][k],
     ps=concat(baseprimes,extra),pr=above(K,ps),n=#pr+4,G,GG,uv,
     A,B,L,P,PP,sp,V,R,off,D,Tm,W,rank=if(plus,3,4),m=0,
     M=matrix(0,n+1),H=matrix(0,#known),N=matrix(0,n+1),Y=matrix(0,#known),
     tors=matrix(16,0),dir=vector(0)~,localall=matrix(0,#known));
  for(j=1,#extra,require(isprime(extra[j]),"extra prime"));
  require(f(ii,1)==1 && f(ii,x0)!=0 && nfeltissquare(F,f(fi,if(plus,1,-((4+3*fi)/5)^4))),
    "square at base point");
  for(j=1,3,require(isunitaway(K,E[j]-E[j%3+1],ps),"root differences"));
  for(j=1,#known,require(isunitaway(K,known[j],ps),"candidate classes"));
  G=basis(K,ps,n); GG=apply(aut,G);
  uv=tangent(k,h,E[2]-E[3],ps);
  for(j=1,#pr,
    P=pr[j]; PP=nfgaloisapply(K,lift(autroot),idealhnf(K,P));
    if(lex(Vec(PP),Vec(idealhnf(K,P)))>0,next);
    sp=PP!=idealhnf(K,P);
    L=localdata(K,P);
    A=cv(L,G); B=cv(L,known);
    if(sp,
      A=stack(A,cv(L,GG)); B=stack(B,cv(L,apply(aut,known)));
      V=splitimage(L,E),
      V=nonsplitimage(P,E));
    off=tangentbits(L,E,h,uv,sp);
    A=joincols(A,off);
    R=matker(V~)~;
    M=stack(M,R*A); H=stack(H,R*B); localall=stack(localall,B);
    if(P.p==2,
      m++; require(sp && m<=2,"two split dyadic places");
      N=stack(N,A); Y=stack(Y,B);
      Tm=torsion(L,E);
      tors=joincols(tors,if(m==1,stack(Tm,0*Tm),stack(0*Tm,Tm)));
      dir=concat(dir,direction(L,E,w,x0))));
  require(m==2 && matrank(tors)==4,"dyadic torsion");
  require(matrank(Y)==2 && Y[,3..#known]==0 && matrank(joincols(tors,Y))==5,
    "visible base point and hidden classes");
  require(matrank(joincols(joincols(tors,Y),concat(Y[1..8,2],0*Y[9..16,2])))==6,
    "one local component of the base point");
  require(n-matrank(M[,1..n])==rank,"first descent bound");
  require(H==0 && matrank(localall)==rank && matrank(localall[,1..rank])==rank,
    "first descent generators");
  if(!plus,
    require(localall[,3]+localall[,4]==localall[,5],"third hidden class"));
  D=matker(M);
  require(#D==rank+plus,"tangent constraint");
  require((D[n+1,]!=0)==plus,"affine tangent solutions");
  W=joincols(tors,N*D);
  require(matrank(W)==5+plus && matrank(joincols(W,dir))==6+plus,"formal direction");
  print("Case ",k,". First dimension ",rank,", augmented kernel ",#D,
        ", dyadic span ",matrank(W),", with direction ",matrank(joincols(W,dir)),".");
}
for(k=1,4,checkcase(k));
print("Verified both signs.");
