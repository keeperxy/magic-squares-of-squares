\\ Denominator 17, reciprocal mixed projection for both relative signs.
\\ From the repository root run gp -fq -s 256M research/vertex-seventeen/mixed.gp
\\ Descent and local square-class routines adapted from ../vertex-five/verify.gp.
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

\\ Work modulo squares with the factored generators of the octic field.
\\ Verify the resulting classes directly, including every outside valuation.
{octicbasis(ps,n)=
  my(pr=above(K,ps),G=bnfunits(K,pr)[1],A,M);
  require(#G==n,"octic candidate count");
  for(j=1,n,
    A=G[j]; A[,2]=A[,2]%2;
    G[j]=nfbasistoalg(K,nffactorback(K,A));
    A=idealfactor(K,G[j]);
    for(k=1,matsize(A)[1],
      require(isprime(A[k,1].p) && (setsearch(Set(ps),A[k,1].p)||A[k,2]%2==0),"octic support")));
  M=matconcat(Mat(apply(P->classes(K,localdata(K,P),G),pr))~);
  require(matrank(M)==n,"independent octic classes");
  G
}

baseprimes=[2,3,5,7,13,17,23,37,97,257];
J=bnfinit(z^2+1,1);
ij=Mod(z,J.pol);
Fpol=z^4-177*z^2-510*z+72946;
Kpol=z^8-4*z^7+8*z^6+2030*z^5+1098321*z^4-2200710*z^3+2076722*z^2-65248608*z+1025024256;
require(polisirreducible(Fpol)&&polisirreducible(Kpol),"irreducibility");
F=bnfinit(Fpol,1);
K=bnfinit(Kpol,1);
require(nfcertify(J)==[]&&nfcertify(F)==[]&&nfcertify(K)==[],"integral bases");
fi=Mod((-z^3-255*z^2+88*z+22950)/64936,Fpol);
ft=Mod((-24735*z^3-528121*z^2-22174320*z+470588930)/567410768,Fpol);
f(i0,a)=((361+135*i0)*a^2-(289+510*i0)*a+89+375*i0)/161;
disc(i0)=poldisc(161*f(i0,x));
require(fi^2==-1 && f(-fi,1/ft)==0 && f(fi,1)==1,"quartic root");
require(disc(ij)==-102595-294780*ij,"discriminant");
GJ=basis(J,baseprimes,17);
require(#above(J,baseprimes)==16 && bound(J,GJ,disc(-ij),baseprimes,5)==28,"quartic bound");
GF=basis(F,baseprimes,28);
require(#above(F,baseprimes)==26 && bound(F,GF,disc(fi),baseprimes,7)==48,"octic bound");
require(#above(K,baseprimes)==44,"octic places");
print("Verified square-class bounds 17, 28, 48.");

{ratio()=
  my(pr=above(F,baseprimes),M=matrix(0,#GF),P,L,V,C,places17=0);
  require(isunitaway(F,ft,baseprimes) && isunitaway(F,1-ft,baseprimes),"t support");
  for(j=1,#pr,
    P=pr[j]; L=localdata(F,P); V=classes(F,L,GF);
    if(P.p==17,
      require(P.e==1 && P.f==1 && abs(val(F,P,ft))==1,"t over 17");
      if(places17==0,C=V[1,],M=stack(M,Mat(C+V[1,])));
      places17++;next);
    if(P.p==2,require(val(F,P,1-ft)<=0,"t at two"));
    if(P.p==3||P.p==5,require(val(F,P,1-ft^2)==0,"t at three or five"));
    if(setsearch([2,3,5,7,23],P.p),M=stack(M,V),M=stack(M,Mat(V[1,]))));
  for(j=1,2,
    L=idealprimedec(F,[7,23][j]);
    require(#L==2 && vecmin(apply(p->val(F,p,1-ft),L))==0,"unit branch"));
  require(Set(apply(p->val(F,p,ft),idealprimedec(F,2)))==[-1,1],"dyadic branches");
  require(places17==4 && matrank(M)==28,"trivial ratio class")
}
ratio();
print("Verified the quartic square-class restriction.");

\\ Tangent coefficients in ascending powers of the root of Kpol.
{uv0=[Mod(Polrev([
  -48138428901638361308151116634962574745578528,1350393171287661222297857704066822467376854,
  990897174430144274685605214771221734781326,153098924258093018788401948445415829562867,
  265388914933622472864278274232847256970,-240721607577082882842067097824692904,
  633347476646127079775511302988082260,136929942957343671499144350193426051],z)
  /88675741615209537490337519989242651388788480,Kpol),
  Mod(Polrev([
  -36649369469591147035815822058235684635108512,-65462681942394295150547939432565568249807218,
  347466913465167355729779831090537305705254,3604101609639955265515240895058997654254319,
  6881663718167757365399899678478758676818,-57468177793667231643661354233375502792,
  -6232756114013473320538041664698395676,3269523891213786547088717096459965375],z)
  /16405012198813764435712441198009890506925868800,Kpol)]};
{uv1=[Mod(Polrev([
  -8504954197844990927809308844663354302917329596118128,
  1087451012802118394667162688267797518958853257792174,
  -65717437737700405788405121616242253339285813605234,
  -75514894722824970104639219589792999445843907180281,
  -151768703560341504118511724044466562175761639498,
  742768459689530757730091957946351880042229932,
  75865573904786095782355235302596821118891624,
  -68203379646631395089441380849020297277414861],z)
  /34555485583206343466148890087522403215965810020953280,Kpol),
  Mod(Polrev([
  -73323042001243043688835441858010281964122782453818736,
  -62719639946896180570336581497950131834960620996872950,
  1601103401839800590508468081373146559611165668054138,
  788033412124695706185830863259383417598396633560229,
  1503178562273138937862188100732771440856564286546,
  -59012232943817495950351481267569532769775145852,
  266247957012637167804318775982114154980817576,
  714085027181870697435382755864049872426957497],z)
  /6392764832893173541237544666191644594953674853876356800,Kpol)]};
emb(a)=subst(lift(a),z,zz);
{chooseembedding()=
  my(roots=nfroots(K,subst(Fpol,z,x)),rs,d=uv0[1]^2-185*uv0[2]^2);
  for(j=1,#roots,
    zz=roots[j]; ii=emb(fi); t=emb(ft); rs=nfroots(K,f(ii,x));
    for(k=1,2,
      r=rs[k];s=rs[3-k];
      if((1-r)*(1-s)*(1-t)*(s-t)==d,return(1))));
  error("no compatible embedding")
}
chooseembedding();
autroot=select(a->subst(lift(zz),z,a)==zz&&subst(lift(r),z,a)==s,apply(a->Mod(a,Kpol),nfgaloisconj(K)))[1];
aut(a)=subst(lift(a),z,autroot);
require(aut(s)==r && aut(t)==t && ii^2==-1 && r!=s && f(ii,r)==0 && f(ii,s)==0,"field action");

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
\\ The nonsplit local image has dimension one. Find one nonzero class.
\\ Test the cubic for squareness in F_v, not just in K above v.
downmatrix=matrix(8,4,i,j,nfalgtobasis(K,zz^(j-1))[i]);
down(a)=Mod(Polrev(matinverseimage(downmatrix,nfalgtobasis(K,a)),z),Fpol);
{nonsplitimage(L,E)=
  my(P=L[1],Q,H,V=cb(L,E[3]-E[1]),a,y,b);
  require(P.p!=2,"nonsplit dyadic prime");
  if(V!=0,return(Mat(V)));
  Q=select(q->v0(P,emb(nfbasistoalg(F,q[2])))>0,idealprimedec(F,P.p))[1];
  H=localdata(F,Q);
  for(k=1,2000,
    b=nfbasistoalg(F,vector(4,j,random(P.p))~);
    if(b==0,next);
    a=if(k%2,E[3],(E[1]+E[2])/2)+emb(b*H[2]^(random(4)-1-val(F,Q,b)));
    y=prod(j=1,3,a-E[j]);
    if(y==0||cb(L,a-E[1])==0,next);
    require(emb(down(y))==y,"cubic in base field");
    if(classbits(F,H,down(y))==0,return(Mat(cb(L,a-E[1])))));
  error("missing local Kummer generator")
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

\\ Local Hilbert form in classbits coordinates. At odd places -1 is a square.
{hilbertmatrix(L)=
  my(P=L[1],u=[1+ii,ii,1+2*ii,5],C);
  if(P.p!=2,return(bits([0,1;1,0])));
  C=cv(L,u);
  require(matrank(C)==4,"dyadic Hilbert basis");
  C=C^(-1);
  C~*bits(matrix(4,4,i,j,(1-nfhilbert(K,u[i],u[j],P))/2))*C
}
{pairrow(L,sp,A,off)=
  my(b=hilbertmatrix(L),d=#b);
  if(!sp,return(off~*b*A));
  off[1..d]~*b*A[d+1..2*d,]+off[d+1..2*d]~*b*A[1..d,]
}
\\ Mismatched square-root signs at the two dyadic completions.
{mismatch(P,Tm,B)=
  my(k=if(v0(P,r)>0,1,2));
  require(Set([v0(P,r),v0(P,s)])==[-1,1] && abs(v0(P,t))==1,"root orders");
  if(v0(P,t)>0,Tm[,k]+B[,2],Tm[,3-k])
}
U(i0)=(-15+8*i0)/17;
require(f(ij,-1/U(ij)^4)==((750+9937*ij)/4913)^2,"second base value");
{checkcase(plus)=
  my(x0=if(plus,1,-1/U(ii)^4),w=(1-r)*(1-s)*(x0-t),E=w*[r,s,t],h=185+0*ii,
     known=[E[3]-E[1],w*x0-E[1],h],extra=if(plus,[41,3176956296037361],[29,41,1007944544502867833293]),
     ps=concat(baseprimes,extra),pr=above(K,ps),n=#pr+4,G,GG,uv,
     A,B,L,P,PP,sp,V,R,off,D,Tm,W,m=0,rank=if(plus,3,5),
     M=matrix(0,n+1),H=matrix(0,#known),N=matrix(0,n+1),Y=matrix(0,#known),
     tors=matrix(16,0),dir=vector(0)~,localall=matrix(0,#known),
     pairing=bits(vector(n)),mism=vector(0)~,allclasses=matrix(0,n),coords,vis);
  for(j=1,#extra,require(isprime(extra[j]),"extra prime"));
  require(n==if(plus,64,72),"enlarged octic bound");
  for(j=1,3,require(isunitaway(K,E[j]-E[j%3+1],ps),"root differences"));
  for(j=1,#known,require(isunitaway(K,known[j],ps),"candidate classes"));
  G=octicbasis(ps,n); GG=apply(aut,G);
  uv=if(plus,uv0,uv1);
  uv=concat(uv,apply(aut,uv));
  require(uv[1]^2-h*uv[2]^2==E[2]-E[3],"tangent norm");
  for(j=1,4,require(integralaway(K,uv[j],ps),"tangent support"));
  for(j=1,#pr,
    P=pr[j]; PP=nfgaloisapply(K,lift(autroot),idealhnf(K,P));
    if(lex(Vec(PP),Vec(idealhnf(K,P)))>0,next);
    sp=PP!=idealhnf(K,P);
    L=localdata(K,P);
    A=cv(L,G); B=cv(L,known);
    if(sp,
      A=stack(A,cv(L,GG)); B=stack(B,cv(L,apply(aut,known)));
      V=splitimage(L,E),
      V=nonsplitimage(L,E));
    off=tangentbits(L,E,h,uv,sp);
    if(!plus,pairing+=pairrow(L,sp,A,off));
    allclasses=stack(allclasses,A);
    A=joincols(A,off);
    R=matker(V~)~;
    M=stack(M,R*A); H=stack(H,R*B); localall=stack(localall,B);
    if(P.p==2,
      m++; require(sp && m<=2,"two split dyadic places");
      N=stack(N,A); Y=stack(Y,B);
      Tm=torsion(L,E);
      tors=joincols(tors,if(m==1,stack(Tm,0*Tm),stack(0*Tm,Tm)));
      mism=concat(mism,mismatch(P,Tm,B));
      dir=concat(dir,direction(L,E,w,x0))));
  require(m==2 && matrank(tors)==4,"dyadic torsion");
  require(matrank(Y)==2 && Y[,3..#known]==0 && matrank(joincols(tors,Y))==5,
    "visible base point and hidden classes");
  require(matrank(joincols(joincols(tors,Y),concat(Y[1..8,2],0*Y[9..16,2])))==6,
    "one local component of the base point");
  require(n-matrank(M[,1..n])==rank && H==0 && matrank(localall)==3,"first descent");
  require(matrank(N[,1..n]*matker(M[,1..n]))==rank-1,"first dyadic image");
  require(matrank(allclasses)==n,"all places represented");
  coords=matinverseimage(allclasses,localall);
  require(allclasses*coords==localall,"coordinates of known classes");
  D=matker(M);
  require(#D==rank+plus && (D[n+1,]!=0)==plus,"affine tangent solutions");
  print("Base ",if(plus,"1","-U^(-4)"),". First dimension ",rank,", augmented kernel ",#D,".");
  if(plus,
    W=joincols(tors,N*D),
    require(pairing*coords==0,"pairing with known classes");
    D=matker(stack(M[,1..n],Mat(pairing)));
    vis=N[,1..n]*D;
    require(#D==4 && matrank(vis)==3,"reciprocity restriction and dyadic image");
    require(matrank(joincols(vis,mism))==4,"incompatible local signs");
    W=joincols(tors,vis);
    print("After reciprocity 4, dyadic image 3, with opposite signs 4."));
  require(matrank(W)==6 && matrank(joincols(W,dir))==7,"formal direction");
  print("Dyadic span 6, with formal direction 7.")
}
checkcase(1);
checkcase(0);

\\ In (2), put u=b/a. The other root gives odd order at 73.
{finish()=
  my(X=-31679/83521,Y=-161/289,a=1+2*X*(1+x)+(1+x)^2,
     b=x^2+2*Y*x*(1-x)+(1-x)^2,g=a*(1-Y^2)-b*(1-X^2),u=123280276/69178031);
  require(X==real(U(I)^4) && Y==-real(U(I)^2),"base cosines");
  require(poldegree(g)==2 && subst(g,x,0)==0 && subst(g,x,u)==0,"offset ratios");
  require(valuation((1-X^2)/subst(a,x,u),73)==-1,"nonsquare offset");
  print("Verified both mixed cases.")
}
finish();
