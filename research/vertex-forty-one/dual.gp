\\ Dual covering. The local formulas follow hadamard/sixty_five_dual.gp.
[H,eH,ii]=octic41(2);
toH(t)=inc41(eH,t);
matHK=Mat(vector(8,j,nfalgtobasis(H,eH^((j-1)%4)*ii^((j-1)\4))))^-1;
{fromH(t)=
  my(V=matHK*nfalgtobasis(H,t));
  [sum(j=1,4,V[j]*u^(j-1)),sum(j=1,4,V[j+4]*u^(j-1))]
}
autF(t)=t-2*ii*toH(fromH(t)[2]);
normH(t)=my(V=fromH(t));V[1]^2-2*V[2]^2;
U=toH(Ua); R=2*U*(ii-1); Rbar=autF(R);
om=toH(om41); rr=eH;
Dp=elt8(eH,ii,dualD); e=-Dp/R; eb=autF(e); n0=e*eb;
testsH=apply(v->elt8(eH,ii,v),test41);
require(nfeltissquare(K,normH(e)/da),"theta norm");
require(#idealprimedec(H,2)==1 && idealprimedec(H,2)[1].e==4,"dual dyadic place");

qv(P,t)=nfeltval(H,t,P);
ensure(t)=require(t,"dual certificate");

partner(j)={
 my(I=idealhnf(H,qq[j]),G=nfgaloisapply(H,autF(Mod(z,H.pol)),I));
 my(hits=select(k->qq[k].p==qq[j].p && idealhnf(H,qq[k])==G,vector(#qq,k,k)));
 ensure(#hits==1);hits[1]
};
support41(z)={
 my(L=idealfactor(H,z));ensure(z!=0);
 for(j=1,matsize(L)[1],ensure(setsearch(ps,L[j,1].p)||(L[j,2]%2==0)))
};
locbit41(P,z)={
 my(t,v=nfeltval(H,z,P,&t));[v%2,1-issquare(nfmodpr(H,t,P))]
};

\\ Check the relaxed local conditions away from the dyadic place.
\\ For an odd valuation use the local two-torsion images as columns.
checktest41(z)={
 for(l=1,8,if(signR(H,R)[l]<0,ensure(signR(H,z)[l]==1)));
 for(i=2,#reps,my(j=reps[i],k=opp[j],P=qq[j],s=qv(P,R));
   ensure(s==qv(P,Rbar)&&s==qv(P,R-Rbar));
   if(s%2==0,
     ensure(qv(P,z)%2==0&&qv(qq[k],z)%2==0),
     my(B=Mat(Mod(locbit41(P,-R)~,2)),Y=Mod(locbit41(P,z)~,2));
     if(j!=k,
       B=Mod(Mat([concat(locbit41(P,-R),locbit41(qq[k],-R))~,concat(locbit41(P,R*(R-Rbar)),locbit41(qq[k],Rbar-R))~]),2);
       Y=Mod(concat(locbit41(P,z),locbit41(qq[k],z))~,2));
     ensure(matrank(concat(B,Y))==matrank(Mat(B))))
 );
};

\\ Work with normalized valuations. Root precisions are relative.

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
   s=tworoot(P,1/e,pr);t=autF(s);ensure(qv(P,s^2*e-1)>=26);
   return([s*t,s,t,0]));
 if(isloc(P,e) && isloc(P,eb),
   s=qroot(P,1/e,pr);t=if(sp,qroot(P,1/eb,pr),autF(s));
   return([s*t,s,t,0]));
 for(j=1,3,
  x=[0,R,Rbar][j];if(!sp && j>1,next);
  if(isloc(P,x/n0) && isloc(P,(x-R)/e) && isloc(P,(x-Rbar)/eb),
   s=qroot(P,(x-R)/e,pr);t=if(sp,qroot(P,(x-Rbar)/eb,pr),autF(s));z=qroot(P,x/n0,pr);
   return([z,s,t,1])));
 ensure(sp); Pf=idealprimedec(K,P.p);
 for(i=1,#Pf,g=toH(nfbasistoalg(K,Pf[i][2]));if(qv(P,g)==1,break));ensure(qv(P,g)==1);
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
 my(I=idealfactor(H,e),S=Set(concat(ps,apply(P->P.p,Vec(I[,1])))),p=concat(apply(t->idealprimedec(H,t),S)));
 qq=p;opp=vector(#qq,j,partner(j));for(j=1,#qq,ensure(opp[opp[j]]==j));reps=select(j->j<=opp[j],vector(#qq,j,j));
};

\\ Signs for real lifts over infinity use positive roots.
\\ sgnroot gives the sign of a+b*sqrt(c) by comparing squares.
sgnq(j,a)=if(a==0,0,signR(H,a)[j]);
sgnroot(j,a,b,c)={
 my(x=sgnq(j,a),y=sgnq(j,b));ensure(sgnq(j,c)>0);if(!x,return(y));if(!y||x==y,return(x));
 x*sgnq(j,a^2-b^2*c)
};
{sgndouble(j,a,b,c,d,e)=
 my(X=sgnroot(j,a,b,c),Y=sgnq(j,d));ensure(sgnq(j,e)>0);
 if(!X,return(Y));if(!Y||X==Y,return(X));
 X*sgnroot(j,a^2+b^2*c-d^2*e,2*a*b,c)
}
{realpair(v)=
 my(sA=1,k);
 for(j=1,8,
  if(sgnq(j,v)<0,
    my(l0,l2);
    if(sgnq(j,e)>0 && sgnq(j,eb)>0,
      l0=sgnroot(j,LB1,LB2,e/eb); l2=sgnroot(j,LA1,LA0,1/eb),
      l0=sgndouble(j,LBw,LB1,-R/e,LB2,-Rbar/eb);l2=sgnroot(j,LAw,LA1,-R/e));
    ensure(l0*l2!=0);sA*=l0*l2));
 sA
}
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
 ensure(T[3]!=0 && T[1]^2-Dp*T[2]^2==eb*T[3]^2);
 LA0=n0*T[3];LA1=-e*T[1];LAw=Dp*T[2];
 ensure(LA0^2/n0-LA1^2/e-LAw^2/R==0);
};

\\ Here L_2 omits z2. Pair L_0 L_2 with the conjugated test class.
evaluate(hh)={
 my(v=autF(hh),V=lifts,r=realpair(v),o=outside(v),w=twolocal(qq[1],v,V[1]),a=1);
 for(i=2,#V,my(j=reps[i],k=opp[j],t=V[i],u=oddlocal(qq[j],v,t));
   if(k!=j,u*=oddlocal(qq[k],v,apply(autF,[t[1],t[3],t[2],t[4]])));
   a*=u);
 print("Dual products [real, dyadic, outside, exceptional odd] ",[r,w,o,a]);
 r*o*w*a
};
{bind0(q0)=
 my(X0=apply(toH,q0),a=(e+eb)/2,b=(e-eb)/(2*ii),X=(X0[1]-a*X0[2])/b,Z=X0[2],W=X0[3]);
 require(W!=0 && b*(X^2+2*Z^2)+2*a*X*Z+2*U*W^2==0,"first conic");
 LB1=(b*X+a*Z+(a*X+2*b*Z)/ii)/2;
 LB2=autF(LB1);LBw=2*U*W;
}

{checkdual41()=
  makelist();
  require(qq[1].p==2 && reps[1]==1 && opp[1]==1,"dyadic index");
  require(sunit(H,R) && sunit(H,Rbar) && sunit(H,R-Rbar),"dual root support");
  foreach(concat([e],testsH),t,support41(t); checktest41(t));
  require(apply(t->nfhilbert(K,normH(t),last41,p2),testsH)==[1,1],"formal targets");

  bind0(apply(elt41,conic041));
  bindLA(apply(v->elt8(eH,ii,v),conic241));
  lifts=vector(#reps,i,
    my(j=reps[i],P=qq[j]);
    liftloc(P,j!=opp[j],if(j==1,29,9)));
  my(row=apply(evaluate,testsH));
  require(row==[-1,1],"dual pairing");
  print("Dual values ",row,", formal targets [1, 1].")
}
checkdual41();
