\\ Exact point search on conics over a tower of real quadratic extensions.
\\ Development utility. See norm-tower.md for assumptions and failure modes.
ensure(test)=if(!test,error("verification failed"));

\\ Build an integral lattice for a diagonal ternary form of square determinant.
dotQ(d,u,v)=sum(i=1,#d,d[i]*u[i]*v[i]);
lattice(K,d)={
 my(slot=0,visited=Map(),n=poldegree(K.pol),m=#d,V=matrix(m,n*m),sup=List(),sz=n*m,Z=matid(sz));
 for(i=1,m,
  my(fa=idealfactor(K,d[i]),M=idealhnf(K,idealfactorback(K,fa[,1],apply(t->-((t+1)\2),fa[,2]))));
  for(l=1,#fa[,1],if(fa[l,2]%2,listput(sup,fa[l,1])));
  for(j=1,n,V[i,(i-1)*n+j]=nfbasistoalg(K,M[,j])));
 foreach(Set(Vec(sup)),P,
   if(mapisdefined(visited,idealhnf(K,P)),next);mapput(visited,idealhnf(K,P),1);my(p=P.p,W=select(j->nfeltval(K,d[j],P)%2,vector(m,j,j)),g=nfbasistoalg(K,P[2]));
   if(#W!=2,error("expected 2 odd"));
   my(u=W[1],v=W[2],f=g^((nfeltval(K,d[u],P)+1)\2),h=g^((nfeltval(K,d[v],P)+1)\2),M=idealhnf(K,P));
   my(t=sqrt(nfmodpr(K,-d[v]*f^2/(d[u]*h^2),P)),w=nfbasistoalg(K,nfmodprlift(K,t,P)));
   if(type(towerRootMask)=="t_INT" && bittest(towerRootMask,slot),w=-w);slot++;
   my(A=Mat(vector(sz,j,nfalgtobasis(K,nfmodprlift(K,nfmodpr(K,f*V[u,j]-h*w*V[v,j],P),P)))));
   my(L=matker(Mod(p*M^-1*A*Z,p)));if(#L!=sz-P.f,error("bad p ",P.p," r ",sz-#L," g ",nfeltval(K,g,P)," p.f ",P.f," W ",W," count ",matsize(A)));
   Z=mathnf(Z*mathnfmodid(lift(L),p))
 );
 V=V*Z;
 my(M=matconcat(vector(m,j,matdiagonal(sqrt(abs(nfeltembed(K,d[j]))))*Mat(vector(sz,k,nfeltembed(K,V[j,k])~)))~));
 my(U=qflll(M*1.0));V=V*U;
 for(j=1,sz,ensure(denominator(nfalgtobasis(K,dotQ(d,V[,j],V[,j])))==1));
 V
};

mkEM(s)={my(m=2^(s-2));Mat(vector(2*m,j,Vecrev(lift(Kb[s]^((j-1)%m)*KV[s]^((j-1)\m)),2*m)~))^-1};

embed(s,t)=subst(lift(t),x,Kb[s])*Mod(1,Kset[s].pol);
down(s,t)={my(m=2^(s-2),L=Km[s]*Vecrev(lift(t),2*m)~);[Mod(Polrev(L[1..m]),Kset[s-1].pol),Mod(Polrev(L[m+1..2*m]),Kset[s-1].pol)]};
towerStart(fields,embeddings,roots)={
 Kset=fields;Kb=embeddings;KV=roots;
 my(n=#fields);
 ensure(n==#roots && n==#embeddings && Kset[1].pol==x);
 Km=vector(n,j,if(j>1,mkEM(j)));
 Kd=vector(n,j,if(j>1,down(j,KV[j]^2)[1]));
 for(j=2,n,
   ensure(poldegree(Kset[j].pol)==2^(j-1) && Kset[j].sign==[2^(j-1),0]);
   ensure(subst(Kset[j-1].pol,x,Kb[j])==0 && embed(j,Kd[j])==KV[j]^2));
};
sqtest(s,t)={my(r);if(!nfeltissquare(Kset[s],t,&r),return(0));nfbasistoalg(Kset[s],r)};
subnorm(s,t)={my(B=down(s,t));B[1]^2-Kd[s]*B[2]^2};

nzNorm(t)=if(t,abs(norm(t)),0);
linQ(a,b)=vector(3,i,a[i%3+1]*b[(i+1)%3+1]-b[i%3+1]*a[(i+1)%3+1])~;
reduce3(s,a,b)={
 my(K=Kset[s],d=[a*b,-b,-a],Z=lattice(K,d));
 my(sc=vector(#Z,j,nzNorm(dotQ(d,Z[,j],Z[,j]))),mn=vecmin(sc,&i0),u=Z[,i0],A=dotQ(d,u,u));
 if(!A,return([u[1]*b/u[3],u[2]*b/(u[3]*a)]));
 my(v,B,bm=oo);
 for(j=1,#Z,
   my(t=Z[,j],C=A*dotQ(d,t,t)-dotQ(d,u,t)^2);if(!C,next);
   if(nzNorm(C)<bm,v=t;B=C;bm=nzNorm(C)));
 if(bm==oo,error("no nondegenerate plane in chosen basis"));my(L=dotQ(d,u,v),w=linQ(matdiagonal(d)*u,matdiagonal(d)*v)/(a*b));
 ensure(dotQ(d,w,w)==B && dotQ(d,w,u)==0 && dotQ(d,w,v)==0);
 [-B,-A,u,A*v-L*u,w]
};
recover3(s,a,b,T,sol)={
 my(B=-T[1],A=-T[2],z=-B*sol[2]*T[3]+sol[1]*T[4]+A*T[5]);
 ensure(a*b*z[1]^2-b*z[2]^2-a*z[3]^2==0);
 [z[1]*b/z[3],z[2]*b/(z[3]*a)]
};
hsr(K,P,a,b)=if(type(P)=="t_INT",nfeltsign(K,a)[P]<0 && nfeltsign(K,b)[P]<0,nfhilbert(K,a,b,P)<0);
unitlift(K,f)=nfbasistoalg(K,nffactorback(K,f[,1],lift(Mod(f[,2],2))));
sqclassRed(s,z)={
 my(K=Kset[s],D=idealfactor(K,z),T=idealhnf(K,idealfactorback(K,D[,1],apply(e->-(e\2),D[,2]))),n=poldegree(K.pol));
 my(M=matdiagonal(sqrt(abs(nfeltembed(K,z))))*Mat(vector(n,j,nfeltembed(K,T[,j])~)),V=T*qflll(M*1.0));
 my(Y=vector(n,j,nfbasistoalg(K,V[,j])),mn=vecmin(apply(t->abs(norm(z*t^2)),Y),&m));
 [z*Y[m]^2,Y[m]]
};
places(k,L)={
 my(C=Map(),S=List());
 foreach(L,v,foreach(Vec(idealfactor(k,v)[,1]),P,my(M=idealhnf(k,P));if(!mapisdefined(C,M),mapput(C,M,1);listput(S,P))));
 Vec(S)
};
common4(s,a,b,c)={
 my(K=Kset[s],n=poldegree(K.pol),base=places(K,[2,a,b,c]),S=base,p0=3);
 for(attempt=1,7,
   if(attempt>1,
     my(p1=p0+20*attempt);
     forprime(p=p0,p1,if(!#select(P->P.p==p,base),S=concat(S,idealprimedec(K,p))));p0=p1+1);
   my(T=concat(vector(n,j,j),S),U=apply(f->unitlift(K,f),bnfunits(K,S)[1]));
   my(G=Mod(matrix(2*#T,#U,i,j,hsr(K,T[(i+1)\2],if(i%2,a,c),U[j])),2));
   my(V=Mod(vector(2*#T,i,if(i%2,0,hsr(K,T[i\2],c,b)))~,2));
   my(R=matinverseimage(G,V));if(!#R,next);
   my(z=prod(j=1,#U,if(lift(R[j]),U[j],1))*Mod(1,K.pol));

   return(sqclassRed(s,z)[1])
 );
 error("support insufficient")
};
solveQ(V)={
 my(D=apply(t->subst(lift(t),x,0),V),w=denominator(D),M=matdiagonal(D*w),P=qfsolve(M));
 if(type(P)=="t_MAT",P=P[,1]);
 if(type(P)!="t_COL",error("qfsolve ",P," D ",D));
 ensure(dotQ(D,P,P)==0);
 P*Mod(1,x)
};
quot2(a,u,v,w,z)={my(m=w^2-a*z^2);[(u*w-a*v*z)/m,(v*w-u*z)/m]};
solve4(s,a,b,c)={
 if(s==1,return(solveQ([1,-a,-b,b*c])));
 my(r=sqtest(s,a));if(r,return([r,1,0,0]~));r=sqtest(s,c);if(r,return([0,0,r,1]~));
 my(t=common4(s,a,b,c),u,v);v=solve3(s,c,t/b);u=solve3(s,a,t);
 [u[1],u[2],v[1],v[2]]~
};
desc2(s,a,b)={
 my(rt=sqtest(s,a));if(rt,return([(1+b)/2,(1-b)/(2*rt)]));my(A=down(s,a),B=down(s,b),d=Kd[s],z=KV[s]);ensure(!A[2]);A=A[1];
 if(!B[2],
   my(P=solve4(s-1,A,B[1]/d,d*A));
   if(!P[3] && !P[4],error("zero denominator"));
   return(quot2(a,z*embed(s,P[1]),z*embed(s,P[2]),embed(s,P[3]),z*embed(s,P[4]))));
 my(W=solve3(s-1,A,subnorm(s,b)),C=2*(B[1]+W[1]));
 if(!C,W[1]=-W[1];C=2*(B[1]+W[1]));
 my(P=desc2(s,a,embed(s,C)));
 quot2(a,b+embed(s,W[1]),embed(s,W[2]),P[1],P[2])
};
core3(s,a,b)={
 my(A=down(s,a),B=down(s,b),C=down(s,a*b),d=Kd[s],r=KV[s]);
 if(!A[2],return(desc2(s,a,b)));
 if(!B[2],my(P=desc2(s,b,a));return([P[1]/P[2],1/P[2]]));
 if(!C[2],my(P=desc2(s,-a*b,b));return([b/P[1],b*P[2]/P[1]]));
 my(P=solve4(s-1,subnorm(s,a),C[2]/A[2],subnorm(s,a*b)));
 my(U=embed(s,P[1]-A[1]*P[2])+r*embed(s,A[2]*P[2]),V=embed(s,P[3]-C[1]*P[4])+r*embed(s,C[2]*P[4]));
 my(T=a*(U^2-b*V^2));ensure(down(s,T)[2]==0);
 my(W=desc2(s,T,b));
 quot2(a,W[1],U*W[2],1,V*W[2])
};
solveraw(s,a,b)={
 my(r=sqtest(s,a));if(r,return([(1+b)/2,(1-b)/(2*r)]));
 r=sqtest(s,b);if(r,return([r,0]));
 if(s==1,my(Q=solveQ([1,-a,-b]));return([Q[1]/Q[3],Q[2]/Q[3]]));
 my(T=reduce3(s,a,b),P);
 if(#T==2,P=T,
   r=sqtest(s,T[1]);
   if(r,P=[(1+T[2])/2,(1-T[2])/(2*r)],r=sqtest(s,T[2]);if(r,P=[r,0],P=core3(s,T[1],T[2])));
   ensure(P[1]^2-T[1]*P[2]^2==T[2]);P=recover3(s,a,b,T,P));
 ensure(P[1]^2-a*P[2]^2==b);
 P
};

solve3(s,a,b)={
 if(s<3,return(solveraw(s,a,b)));
 my(A=sqclassRed(s,a),B=sqclassRed(s,b));

 my(t=solveraw(s,A[1],B[1]),P=[t[1]/B[2],t[2]*A[2]/B[2]]);
 ensure(P[1]^2-a*P[2]^2==b);P
};

\\ Optional projective reduction after a solution has been found.
redCon(C,P,d,n)={
 if(!P[3],
    if(!P[1] && !P[2],error("redCon requires a nonzero projective point"));
    \\ Move a nonzero coordinate to the affine denominator. Both swaps are involutions.
    my(swap=if(P[1],[3,2,1],[1,3,2]));
    return(vecextract(redCon(C,vecextract(P,swap),vecextract(d,swap),n),swap))
 );
 my(w=P[3],u=P[1]/w,v=P[2]/w,M=matconcat([matid(2*n),matconcat([Mat(vector(n,j,nfalgtobasis(C,u*nfbasistoalg(C,matid(n)[,j]))));Mat(vector(n,j,nfalgtobasis(C,v*nfbasistoalg(C,matid(n)[,j]))))])]));
 my(D=denominator(M),B=mathnf(M*D),CL=B*qflll(B)/D);
 my(Q=vector(2*n,k,[nfbasistoalg(C,CL[1..n,k]),nfbasistoalg(C,CL[n+1..2*n,k]),0]));
 my(T=apply(R->2*sum(j=1,3,d[j]*P[j]*R[j])*R-sum(j=1,3,d[j]*R[j]^2)*P,Q));
 my(best=vecmin(apply(v->#Str(v),T),&k));
 T[k]
};
balCon(C,P,n)={
 my(I=idealadd(C,idealadd(C,P[1],P[2]),P[3]),M=idealinv(C,I),B=Mat(vector(n,j,concat(vector(3,k,nfalgtobasis(C,P[k]*nfbasistoalg(C,M[,j])))))));
 my(T=qflll(B),L=M*T,Q=vector(n,j,nfbasistoalg(C,L[,j])*P),sz=vecmin(apply(v -> #Str(v),Q),&best));
 Q[best]
};
redbal(C,P,d)={
 my(n=poldegree(C.pol),Q=balCon(C,P,n));

 for(l=1,7,my(id=if(l%2,[1,2,3],[3,2,1]));Q=vecextract(balCon(C,redCon(C,vecextract(Q,id),vecextract(d,id),n),n),id);if(#Str(Q)<n^2*27,break));
 ensure(Q!=0 && sum(j=1,3,Q[j]^2*d[j])==0);
 Q
};
