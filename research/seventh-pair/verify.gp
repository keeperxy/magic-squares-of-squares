\\ Exact local descent for S_7 at two and three.
default(nbthreads,1);
default(recover,0);
default(factor_proven,1);
need(ok,msg)=if(!ok,error(msg));
Z=real((1+quadgen(8))*(x^2+2+2*x*quadgen(8))^7);
f=(Z^2+(x^2-2)^13*(3*x^2-2))/(4*(x^2+2));
need(type(f)=="t_POL" && denominator(f)==1 && poldegree(f)==26 && pollead(f)==1 && polisirreducible(f),"model");
need(poldisc(f)==-2^858*3^13*8291*397361*57381833695580819,"discriminant");
K=nfinit([f,[2,3]]);
th=Mod(x,f);

\\ For each place, use the fixed anti-uniformizer of nfeltval.
{part(t,P,G)=
  my(u,v=nfeltval(K,t,P,&u));
  Mod(concat([v]~,ideallog(K,u,G)),2)
}
{image(p,types,scalars,W,expected)=
  my(P=idealprimedec(K,p));
  need(apply(Q->[Q[3],Q[4]],P)==types,"local fields");
  my(G=apply(Q->idealstar(K,idealpow(K,Q,if(p==2,1+2*Q[3],1)),1,2),P));
  my(M=Mat(apply(t->concat(vector(#P,i,part(t,P[i],G[i]))),concat(scalars,W))));
  need(matsize(M)==expected && matrank(M)==expected[2],"independent classes");
  print("Prime ",p,", rank including scalars ",matrank(M),", modulo scalars ",matrank(M)-#scalars)
}

\\ One irreducible local orbit, with an ordinate in its abscissa field.
{orbit(q,p)=
  need(polisirreducible(q),"irreducibility over Q");
  my(L=nfinit([q,[p]]),P=idealprimedec(L,p),s=Mod(f,q));
  need(#P==1 && P[1][3]*P[1][4]==poldegree(q),"local orbit");
  need(s!=0 && nfislocalpower(L,P[1],s,2),"local square");
  subst(q,x,th)
}
X2=[-2,2,-4];
foreach(X2,a,need(subst(f,x,a)%2^15==2^12,"rational dyadic witness"));
{Q2=[x^2-12*x-10,x^2-12*x+10,x^2-8*x+6,x^2-4*x-2,x^2+6,x^2-10,x^2+8*x+22,
     (x^2-2)^2+32*x,x^6+2*x^4+64*x^3-20*x^2-128*x+1560];}
zc=(x^2-2)/8;
need(Q2[9]==8^3*(zc^3+zc^2+x*zc+3),"sextic identity");
W2=concat(apply(a->a-th,X2),apply(q->orbit(q,2),Q2));
image(2,[[1,2],[8,3]],[-1,2,5],W2,[30,15]);
P2=idealprimedec(K,2)[2];
s=subst(zc,x,th);
need(nfeltval(K,s,P2)==0 && nfeltval(K,s^3+s+1,P2)==2,"residue generator");
need(subst(f,x,1)%3==1,"rational witness at three");
W3=[1-th,orbit(x^2-10*x+8,3)];
image(3,[[2,1],[3,4],[1,6],[1,6]],[-1,3],W3,[8,4]);
