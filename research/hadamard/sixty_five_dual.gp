\\ A second half test on the dual cyclic curve.
default(nbthreads,1);default(recover,0);default(factor_proven,1);
ensure(t)=if(!t,error("certificate failed"));

\\ H is the real degree-eight field H-prime of the proof.
\\ ii is sqrt(2). Coordinates use 1,a,a^2,a^3 followed by their multiples by ii.
autF(z)=subst(lift(z),x,-ii+cp[4]*rr);
f2h(t)=subst(lift(t),x,rr);
ell65(v)=sum(j=1,8,v[j]*aa^((j-1)%4)*ii^((j-1)\4));
partner(j)={
 my(I=idealhnf(H,qq[j]),G=nfgaloisapply(H,autF(Mod(x,H.pol)),I));
 my(hits=select(k->qq[k].p==qq[j].p && idealhnf(H,qq[k])==G,vector(#qq,k,k)));
 ensure(#hits==1);hits[1]
};
support65(z,even)={
 my(L=idealfactor(H,z));ensure(z!=0);
 for(j=1,matsize(L)[1],ensure(setsearch(supp,L[j,1].p)||(even && L[j,2]%2==0)))
};
issqF(z)={
 ensure(z==autF(z));
 my(w=nfroots(H,varhigher("Y",x)^2-z));
 #w>0 && w[1]==autF(w[1])
};

\\ The quartic here is the monic polynomial for J*a.
setupdual65()={
 J=-3713;h=8257;
 my(P=x^4-2*h*x^3-6*J^2*x^2+2*h*J^2*x+J^4,Q=polredbest(P,1));
 F=nfinit(Q[1]);cp=polcompositum(F.pol,x^2-2,1)[1];
 H=nfinit(cp[1]);ensure(polisirreducible(P)&&poldegree(H.pol)==8&&H.sign==[8,0]&&nfcertify(H)==[]&&nfcertify(F)==[]);
 ii=cp[3];rr=cp[2];aa=subst(lift(Q[2]),x,rr)/J;bb=(1+aa)/(1-aa);
 ensure(subst(P,x,J*aa)==0&&autF(aa)==aa&&ii^2==2&&autF(ii)==-ii);
 om=(1+(J*(aa-1/aa)-h)/65)/2;
 supp=[2,5,13,17,47,79,101];
 U=(16+63*aa)*(16+63*bb)*(bb-aa)/(aa-1)^2;
 R=2*U*(ii-1);Rbar=autF(R);support65(U,0);
 my(P2=idealprimedec(H,2));
 ensure(#P2==1&&P2[1].e==4&&P2[1].f==2&&nfeltval(H,aa-1,P2[1])==2);
 ensure(nfeltval(H,om^2-om-1,P2[1])>0);
};

\\ e is theta. The first conic supplies L_0 = LB1*z1 + LB2*z2 + LBw*w.
binddata65(D,hh,B3,P0,P2)={
 e=-D/R;eb=autF(e);n0=e*eb;Dp=D;
 ensure(issqF(n0/221));ensure(issqF(-hh*autF(hh)/B3));
 h13=hh;support65(hh,1);support65(e,1);
 my(X=P0[1],Z=P0[2],W=P0[3],u=(e+eb)/2,v=(e-eb)/(2*ii));
 ensure(autF(X)==X&&autF(Z)==Z&&autF(W)==W);
 ensure(v*(X^2+2*Z^2)+2*u*X*Z+2*U*W^2==0);
 LB1=(v*X+u*Z+(u*X+2*v*Z)/ii)/2;
 LB2=autF(LB1);LBw=2*U*W;
 ensure(LBw!=0);
 bindLA(P2);
 ensure(LAw!=0);
};
locbit65(P,z)={
 my(t,v=nfeltval(H,z,P,&t));[v%2,1-issquare(nfmodpr(H,t,P))]
};

\\ Check the relaxed local conditions away from the dyadic place.
\\ For an odd valuation use the local two-torsion images as columns.
checktest65(z)={
 for(l=1,8,if(nfeltsign(H,R)[l]<0,ensure(nfeltsign(H,z)[l]==1)));
 for(i=2,#reps,my(j=reps[i],k=opp[j],P=qq[j],s=qv(P,R));
   ensure(s==qv(P,Rbar)&&s==qv(P,R-Rbar));
   if(s%2==0,
     ensure(qv(P,z)%2==0&&qv(qq[k],z)%2==0),
     my(B=Mat(Mod(locbit65(P,-R)~,2)),Y=Mod(locbit65(P,z)~,2));
     if(j!=k,
       B=Mod(Mat([concat(locbit65(P,-R),locbit65(qq[k],-R))~,concat(locbit65(P,R*(R-Rbar)),locbit65(qq[k],Rbar-R))~]),2);
       Y=Mod(concat(locbit65(P,z),locbit65(qq[k],z))~,2));
     ensure(matrank(concat(B,Y))==matrank(Mat(B))))
 );
};

\\ Work with normalized valuations. Root precisions are relative.
qv(P,z)=nfeltval(H,z,P);
isloc(P,z)={
 if(z==0,return(1));
 my(t,v=nfeltval(H,z,P,&t));v%2==0 && issquare(nfmodpr(H,t,P))
};
qroot(P,z,pr)={
 if(z==0,return(0));
 my(v=qv(P,z),g=nfbasistoalg(H,P[2]),w=z/g^v,t);
 ensure(v%2==0 && qv(P,g)==1 && P.p!=2);
 t=nfbasistoalg(H,nfmodprlift(H,sqrt(nfmodpr(H,w,P)),P));
 while(qv(P,t^2-w)<pr,t=(t+w/t)/2);
 t*g^(v/2)
};
tworoot(P,z,pr)={
 my(v=qv(P,z),g=nfbasistoalg(H,P[2]),w=z/g^v,t);
 ensure(v%2==0 && qv(P,g)==1 && P.p==2);
 for(m=1,1024,t=sum(j=0,4,g^j*[0,1,om,om+1][(m>>(2*j))%4+1]);if(qv(P,t^2-w)>=9,break));
 ensure(qv(P,t^2-w)>=9);
 while(qv(P,t^2-w)<pr,t=(t+w/t)/2);
 t*g^(v/2)
};

\\ A point [z0,z1,z2,w] on the covering of theta.
\\ At a nonsplit place z2 is the conjugate of z1. In a split pair
\\ choose roots in one component and transport them in evaluate().
liftloc(P,sp,pr)={
 my(s,t,x,z,g,Pf);
 if(P.p==2,
   ensure(!sp);
   s=tworoot(P,1/e,pr);t=autF(s);
   return([s*t,s,t,0]));
 if(isloc(P,e) && isloc(P,eb),
   s=qroot(P,1/e,pr);t=if(sp,qroot(P,1/eb,pr),autF(s));
   return([s*t,s,t,0]));
 for(j=1,3,
  x=[0,R,Rbar][j];if(!sp && j>1,next);
  if(isloc(P,x/n0) && isloc(P,(x-R)/e) && isloc(P,(x-Rbar)/eb),
   s=qroot(P,(x-R)/e,pr);t=if(sp,qroot(P,(x-Rbar)/eb,pr),autF(s));z=qroot(P,x/n0,pr);
   return([z,s,t,1])));
 ensure(sp); Pf=idealprimedec(F,P.p);
 for(i=1,#Pf,g=f2h(nfbasistoalg(F,Pf[i][2]));if(qv(P,g)==1,break));ensure(qv(P,g)==1);
 foreach([0,-1,-2,1,2,3,4,5],k,for(j=1,40,for(l=0,3,
  x=U*(j+l*rr)*g^k;
  if(isloc(P,x/n0) && isloc(P,(x-R)/e) && isloc(P,(x-Rbar)/eb),
   s=qroot(P,(x-R)/e,pr);t=if(sp,qroot(P,(x-Rbar)/eb,pr),autF(s));z=qroot(P,x/n0,pr);
   return([z,s,t,1]))
 )));
 error("lift ",P.p)
};

\\ Include every place dividing theta, even if a rational norm cancels.
makelist()={
 my(I=idealfactor(H,e),S=Set(concat(supp,apply(P->P.p,Vec(I[,1])))),p=concat(apply(t->idealprimedec(H,t),S)));
 ensure(S==[2,5,13,17,47,79,101,233,1663]);
 qq=p;opp=vector(#qq,j,partner(j));for(j=1,#qq,ensure(opp[opp[j]]==j));reps=select(j->j<=opp[j],vector(#qq,j,j));
};

\\ Signs for real lifts over infinity use positive roots.
\\ sgnroot gives the sign of a+b*sqrt(c) by comparing squares.
sgnq(j,a)=if(a==0,0,nfeltsign(H,a)[j]);
sgnroot(j,a,b,c)={
 my(x=sgnq(j,a),y=sgnq(j,b));ensure(sgnq(j,c)>0);if(!x,return(y));if(!y||x==y,return(x));
 x*sgnq(j,a^2-b^2*c)
};
realpair(v)={
 my(sA=1);ensure(vecmin(nfeltsign(H,e))==1);
 for(j=1,8,
  if(sgnq(j,v)<0,
    my(l0=sgnroot(j,LB1,LB2,e/eb),l2=sgnroot(j,LA1,LA0,1/eb));
    ensure(l0*l2!=0);sA*=l0*l2));
 sA
};

\\ Bound cancellation separately in each tangent before using a Hilbert symbol.
oddlocal(P,z,t,prec=9)={
 my(z0=LB1*t[2]+LB2*t[3]+LBw*t[4],z2=LA0*t[1]+LA1*t[2]+LAw*t[4]);
 my(b0=vecmin([qv(P,LB1*t[2]),qv(P,LB2*t[3]),qv(P,LBw*t[4])]),b2=vecmin([qv(P,LA0*t[1]),qv(P,LA1*t[2]),qv(P,LAw*t[4])]));
 if(qv(P,z0)-b0>=prec||qv(P,z2)-b2>=prec,error("precision ",P.p));
 nfhilbert(H,z,z0*z2,P)
};
twolocal(P,z,t,prec=22)={
 my(z0=LB1*t[2]+LB2*t[3],z2=LA0*t[1]+LA1*t[2]);
 my(b0=min(qv(P,LB1*t[2]),qv(P,LB2*t[3])),b2=min(qv(P,LA0*t[1]),qv(P,LA1*t[2])));
 if(qv(P,z0)-b0+8>=prec||qv(P,z2)-b2+8>=prec,error("precision 2"));
 nfhilbert(H,z,z0*z2,P)
};

\\ At all remaining primes only the parity of the tangent content matters.
outside(v)={
 my(pS=Set(apply(P->P.p,qq)),u=1);
 for(j=1,2,
   my(t=if(j==1,[LB1,LB2,LBw],[LA0,LA1,LAw]),A=idealfactor(H,idealadd(H,idealadd(H,t[1],t[2]),t[3])));
   for(j0=1,matsize(A)[1],my(P=A[j0,1],w);
    if(setsearch(pS,P.p)||A[j0,2]%2==0,next);
    ensure(nfeltval(H,v,P,&w)%2==0);
    if(!issquare(nfmodpr(H,w,P)),u=-u)));
 u
};

\\ The second conic supplies L_2 = LA0*z0 + LA1*z1 + LAw*w.
bindLA(T)={
 ensure(T[1]^2-Dp*T[2]^2==eb*T[3]^2);
 LA0=n0*T[3];LA1=-e*T[1];LAw=Dp*T[2];
 ensure(LA0^2/n0-LA1^2/e-LAw^2/R==0);
};

\\ Here L_2 omits z2. Pair L_0 L_2 with the conjugated test class.
evaluate(hh)={
 my(v=autF(hh),V=lifts,r=realpair(v),o=outside(v),w=twolocal(qq[1],v,V[1]),a=1);
 for(i=2,#V,my(j=reps[i],k=opp[j],t=V[i],u=oddlocal(qq[j],v,t));
   if(k!=j,u*=oddlocal(qq[k],v,apply(autF,[t[1],t[3],t[2],t[4]])));
   a*=u);
 print(" ∞=",r," 2=",w," outer=",o," odd=",a," final ",r*o*w*a);
 r*o*w*a
};

\\ Explicit data for the two projected conics and the relaxed class H65.
setupdual65();
D65=ell65([-2098777, -1679443, 1706706, 378726, -2477043, -2683332, 2174084, 493829])/1105;
H65=ell65([42334994, -16836222, 13859170, 3571906, -30456159, 10715787, -7370265, -1808231])/4420;
B365=ell65([826693,1015523,-837723,-204215,0,0,0,0])/2210;
{C065=[
  ell65([1544563949745564193610671, -7529564284559377735966551, -7581924605965218637003993, -1135143293457744031774703, 0, 0, 0, 0])/3734278480543025,
  ell65([-26553190212677802123938480, 101029284075305269113996589, 231696503209885215379897749, 39271642558218275089198731, 0, 0, 0, 0])/12696546833846285,
  ell65([128265364, -233676663, 118489639, 29904502, 0, 0, 0, 0])/1105];}
{C265=[
  ell65([7471007440655789, 10812804350890657, -8308503352438881, -1817188353633353, -5774889382576275, -4275061988603902, 4442613722141173, 865294025710792])/2210,
  ell65([265461230475229, 513328605445806, -354272901152837, -83502186674302, -40978904785969, 101526170115818, -37801561466204, -7505118419657])/2210,
  ell65([-93217841321141482, -102051710743041156, 78721200869010678, 16743982127410384, -55838751090946111, -55070388189228005, 46452655052901857, 9642176688544039])/4420];}
binddata65(D65,H65,B365,C065,C265);

makelist();
checktest65(h13);
lifts=vector(#reps,i,liftloc(qq[reps[i]],reps[i]!=opp[reps[i]],if(i==1,26,9)));

\\ The first three products are controls. The last is the obstruction.
print1("Torsion"); ensure(evaluate(-R)==1);
Xref=(aa^2+1)*(16+63*bb)^2/(aa-1)^2;
ensure(issqF(Xref*(Xref^2-2*U*Xref+2*U^2)));
print1("Reference"); ensure(evaluate(Xref)==1);
print1("Self"); ensure(evaluate(e)==1);
print1("Test"); ensure(evaluate(h13)==-1);
print("dual obstruction verified");
