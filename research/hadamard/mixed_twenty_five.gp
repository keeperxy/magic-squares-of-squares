\\ Mixed vertex of denominator 25. Run in a fresh PARI/GP session.
default(nbthreads,1);
ensure(test)=if(!test,error("certificate failed"));
ord(z,P)=nfeltval(H,z,P);
bits(z,P)={
  my(u,v=nfeltval(H,z,P,&u));
  if(P.p==2,return(concat([v%2],Vec(lift(Mod(ideallog(H,z/pi2^v,dyadic),2))))));
  [v%2,1-issquare(nfmodpr(H,u,P))]
};
checksupport(z)={
  my(L=idealfactor(H,z));
  for(j=1,matsize(L)[1],ensure(isprime(L[j,1].p));
    if(!setsearch(support,L[j,1].p),ensure(L[j,2]%2==0)))
};
setup()={
  my(J=527,h=47,P=x^4-2*h*x^3-6*J^2*x^2+2*h*J^2*x+J^4,Q=polredbest(P,1));
  my(cp=polcompositum(Q[1],x^2+1,1)[1]);
  H=nfinit(cp[1]);
  ii=cp[3]; aa=subst(lift(Q[2]),x,cp[2])/J;
  ensure(polisirreducible(P) && poldegree(cp[1])==8 && ii^2==-1);
  ensure(subst(P,x,J*aa)==0 && H.disc==2^8*13^6*137^6);
  al=(1+ii*aa)/(1-ii*aa);
  ensure(al^4==(h-2*J*ii)/(h+2*J*ii));
  A=(1-al)*(1-ii*al)*(1+al);R=A*[al,ii*al,-al];
  d0=(R[2]-R[1])/4;g0=(R[3]-R[1])/4;a0=(A-R[1])/4;
  support=[2,5,13,17,31,137];
  places=concat(apply(p->idealprimedec(H,p),support));
  ensure(#places==25 && #idealprimedec(H,2)==1 && #idealprimedec(H,5)==8);
  pp=places[1];pi2=1+ii;
  ensure(pp.e==2 && pp.f==4 && ord(pi2,pp)==1);
  ensure(apply(z->ord(z,pp),[A,d0,g0,a0])==[3,0,1,0]);
  dyadic=idealstar(H,idealpow(H,pp,5),2);
  ensure(dyadic.cyc==[120,8,8,4,2,2,2,2,2]);
  for(i=1,3,
    my(L=idealfactor(H,R[i]-R[i%3+1]));
    for(j=1,matsize(L)[1],ensure(setsearch(support,L[j,1].p))));
  my(om=(1+(J*(aa-1/aa)-h)/25)/2);
  w2=(aa-1-pi2*om)/pi2^2;
  ensure(ord(w2,pp)==0 && fforder(nfmodpr(H,w2,pp))==5);
  dyrep=vector(16,k,sum(j=0,3,bittest(k-1,j)*w2^j));
};

\\ Columns are the three classes and a point on each auxiliary conic.
\\ Basis 1, alpha, alpha^2, alpha^3, i, i alpha, i alpha^2, i alpha^3.
elem(V)=sum(j=1,8,V[j]*al^((j-1)%4)*ii^((j-1)\4));
constants()={
  my(M=[    233/4, 5653/4, 79/4, 582804, -6951, -337779/4, -2687392, -56735559/4, -1559896;
    14339/20, -19437/20, -69, 4002067/10, -3608163/5, -48609168/5, -50129904, -897631119/20, 624165903/10;
    4553/20, 9769/100, -431/20, 29522703/50, 1630243/25, 1447913039/100, -446749814/25, 203817859/100, 393355702/25;
    -134943/500, 138973/100, -4644/25, 33651283/125, 238684118/125, 841705588/125, 8875268504/125, -5075089709/100, -1491601/25;
    -251/2, -137/2, 151/2, 976019/2, 534300, 168168, 35177993/2, 110937071/4, -46807163/4;
    1287/5, -13317/10, 63/4, 7702169/10, -879866/5, -104063679/20, 111964429/2, -730143233/20, 544108067/20;
    -526/5, 42927/25, -48/5, -9964027/25, 17801726/25, 39046549/50, 952235829/50, 50702213/100, -239262069/100;
    107906/125, -52207/50, -13957/100, 44711006/125, 62408851/125, -91881311/500, 13669991081/250, 4539487337/100, -2928146153/100]);
  my(B=vector(9,j,elem(M[,j])));
  D=B[1..3];U=[B[4..6],0,B[7..9]];
  witness=elem([-871,-6851/5,1222/25,6851/5,0,611/10,27404/25,-611/10]);
  ensure(abs(norm(witness))==5^4*13^8*17^4*31^4);
  for(j=1,3,checksupport(D[j]);ensure(denominator(nfalgtobasis(H,D[j]))==1));
  ensure(denominator(nfalgtobasis(H,witness))==1);
  ensure(#nfroots(H,varhigher("Y",x)^2-prod(j=1,3,D[j]))==2);
  forstep(j=1,3,2,
    my(a=j%3+1,b=(j+1)%3+1,u=U[j]);
    for(k=1,3,ensure(denominator(nfalgtobasis(H,u[k]))==1));
    ensure(D[a]*u[1]^2-D[b]*u[2]^2==(R[b]-R[a])*u[3]^2))
};

torsion(j,P)=concat(vector(2,i,bits(if(i==j,prod(k=1,3,if(k==i,1,R[i]-R[k])),R[j]-R[i]),P)));
formal(t)=concat(bits(1+(d0+g0)*t^2,pp),bits(1+g0*t^2,pp));
localX(u)={
  ensure(!vecsum(bits(u*(u-d0)*(u-g0),pp)));
  concat(bits(u,pp),bits(u-d0,pp))
};
localimage(P)={
  my(M=Mod(Mat([torsion(1,P)~,torsion(2,P)~]),2));
  if(P.p!=2,
    if(ord(R[1]-R[2],P)%2==0,return(Mod([0,0;1,0;0,0;0,1],2)));
    ensure(matrank(M)==2);return(M));
  M=concat(M,Mat(vector(8,j,formal(pi2^(1+(j-1)\4)*w2^((j-1)%4))~)));
  M=concat(M,Mat([localX(a0)~,localX(d0+w2^2+pi2*w2^8)~,
                  localX(g0+w2+pi2*w2^9)~]));
  ensure(matrank(M)==10);
  M
};
\\ Unconditionally verified candidate square classes from eight seeds and their conjugates.
classbasis()={
  my(e=elem([-53,-2,-2823/50,-7383/125,215/4,389/4,-8197/100,24551/500]));
  my(f=elem([-535/4,411/10,-105/4,-19331/250,-135/2,2329/20,-115,56641/500]));
  my(seeds=[e,f,D[1],D[2],al,1-al,1+ii,2+ii],aut=nfgaloisconj(H),G=List(),L=matrix(58,0));
  for(i=1,#seeds,for(j=1,#aut,
    my(q=subst(lift(seeds[i]),x,Mod(aut[j],H.pol)));
    my(c=Mod(concat(apply(P->bits(q,P),places))~,2));
    if(matrank(concat(L,c))>#L,L=concat(L,c);listput(G,q))));
  Vec(G)
};
descent()={
  my(G=classbasis(),n=#G,L=matrix(0,n),B=Mod(matid(2*n),2),V0);
  ensure(n==29);
  for(j=1,n,checksupport(G[j]));
  for(j=1,#places,
    my(P=places[j],M=Mod(Mat(apply(z->bits(z,P)~,G)),2));
    L=matconcat([L;M]);
    my(Z=M*0,V=matconcat([M,Z;Z,M]),W=matker(localimage(P)~));
    if(P.p==2,V0=V);
    if(matsize(W)[2],B=B*matker(W~*V*B)));
  ensure(matsize(L)==[58,29] && matrank(L)==29 && #B==4 && matrank(V0*B)==4);
  my(t=4*ii/A,K=Mod(concat(bits(D[1],pp),bits(D[2],pp))~,2));
  for(j=0,1,
    my(q=32*ii*(3*a0^2-2*(g0+d0)*a0+d0*g0)/A^3);
    ensure(Mod(formal(t*(1+j*q))~,2)==K));
  my(d1=Mod(concat(apply(P->bits(D[1],P),places))~,2));
  my(d2=Mod(concat(apply(P->bits(D[2],P),places))~,2));
  my(c=concat(matinverseimage(L,d1),matinverseimage(L,d2)));
  ensure(#c==2*n && matrank(concat(B,c))==4 && V0*c==K);
  print("Global classes 29, surviving Kummer dimension 4, dyadic rank 4")
};
\\ Tangent calculation. Return a small integral representative modulo P^n.
resmod(z,P,n)={
  my(a=idealpow(H,P,n),b=idealnumden(H,z)[2],u=nfbasistoalg(H,idealaddtoone(H,b,a)[1]));
  nfbasistoalg(H,nfeltreduce(H,z*u,a))
};
sqroot(z,P,m=20)={
  if(z==0,return(0));
  my(v=ord(z,P),e=ord(2,P),pi=nfbasistoalg(H,P[2]),u=z/pi^v);
  my(t=nfbasistoalg(H,nfmodprlift(H,sqrt(nfmodpr(H,u,P)),P)));
  ensure(v%2==0);
  if(e,
    my(t1=nfbasistoalg(H,nfmodprlift(H,sqrt(nfmodpr(H,(u-t^2)/pi^2,P)),P)));
    t+=pi*t1;
    for(a=1,16,my(q=t+pi^2*dyrep[a]);if(ord(u-q^2,P)>4,t=q;break));
    ensure(ord(u-t^2,P)>4));
  my(n=m+e-v/2);
  for(j=1,9,if(ord(t^2-u,P)>=n,break);t=resmod((t+u/t)/2,P,n+e));
  ensure(ord(t^2-u,P)>=n && n>2*e);
  t*pi^(v/2)
};
pair(z,P)=nfhilbert(H,witness,z,P);
evalboth(P,s,rho=20)={
  my(out=1);
  forstep(j=1,3,2,
    my(a=j%3+1,b=(j+1)%3+1,u=U[j],c=u[1]*D[a],d=u[2]*D[b]);
    my(z=c*s[a]-d*s[b]-u[3]*(R[b]-R[a])*s[4]);
    ensure(rho+min(ord(c,P),ord(d,P))>ord(z,P)+2*ord(2,P));
    out*=z);
  pair(out,P)
};
testlift(P,x0,w)={
  my(r=vector(3,k,sqroot(if(w,x0-R[k],1)/D[k],P)),v);
  for(a=0,7,
    my(s=concat(vector(3,k,r[k]*(-1)^bittest(a,k-1)),[w]),u=evalboth(P,s));
    if(a==0,v=u,ensure(v==u)));
  v
};

\\ Outside the original support only the order of the tangent matters.
extras()={
  my(I=prod(k=1,3,D[k]),acc=1);
  forstep(j=1,3,2,my(u=U[j],g=idealadd(H,u[1],idealadd(H,u[2],u[3])));
    I=idealmul(H,I,g));
  my(L=idealfactor(H,I));
  for(j=1,matsize(L)[1],
    my(P=L[j,1]);
    ensure(isprime(P.p));
    if(setsearch(support,P.p),next);
    my(v=apply(t->ord(t,P),D),k=0);
    ensure(!sum(i=1,3,v[i]%2) && ord(witness,P)==0);
    forstep(q=1,3,2,
      my(a=q%3+1,b=(q+1)%3+1,z=U[q]);
      k+=vecmin([ord(z[1],P)+v[a]/2,ord(z[2],P)+v[b]/2,ord(z[3],P)]));
    if(k%2 && !issquare(nfmodpr(H,witness,P)),acc=-acc));
  acc
};
oddproduct()={
  my(acc=extras(),n=0);
  for(j=2,#places,
    my(P=places[j]);
    if(!vecsum(bits(witness,P)),next);
    n++;
    ensure((P.p==17 || P.p==31) && ord(witness,P)%2);
    for(k=1,3,ensure(ord(R[k]-R[k%3+1],P)%2));
    ensure(pair(R[1]-R[2],P)==1 && pair(R[3]-R[2],P)==1);
    my(v=apply(t->ord(t,P)%2,D));
    ensure(vecsum(v)==2);
    my(t=select(i->!v[i],[1,2,3])[1]);
    acc*=testlift(P,R[t],1));
  ensure(n==6);
  acc
};
target(h,rho)={
  my(q=8*ii*(3*a0^2-2*(g0+d0)*a0+d0*g0)*2^h*rho/A^3);
  my(s=4*ii*rho/(A*(1+q-q^2)),t=s-(d0+g0)*s^3);
  ensure(ord(t,pp)==1);
  t=resmod(t,pp,9);
  my(X=1/t^2+d0+g0-t^2*d0*g0);
  ensure(ord(t^2*(X-d0-g0+d0*g0/X)-1,pp)>=6);
  testlift(pp,4*X+R[1],1)
};
verify()={
  setup();constants();descent();
  my(sgn=oddproduct());
  print("Odd Hilbert product ",sgn);
  ensure(pair(D[2],pp)==1 && pair(R[1]-R[2],pp)==1 && pair(R[3]-R[2],pp)==1);
  for(h=2,4,forstep(rho=-1,1,2,ensure(sgn*target(h,rho)==-1)));
  print("All six dyadic cases give global Hilbert product -1")
};
verify();
