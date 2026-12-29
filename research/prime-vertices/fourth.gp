\\ Prime denominators where two is a fourth power.
\\ Run with gp -fq -s512M research/prime-vertices/fourth.gp from the repository root.
read("research/prime-vertices/descent.gp");
read("research/prime-vertices/twists.gp");

{checkFourth(p,epsilon)=
  my(x,y,A,B,J,h,g,Q,T,W,ks,k,X,rho);
  require(isprime(p)&&p%8==1&&Mod(2,p)^((p-1)/4)==1,"prime and fourth power");
  forstep(j=1,sqrtint(p),2,if(issquare(p-j^2,&y),x=j;break));
  A=x^2-y^2; B=2*x*y; J=A^2-B^2;
  require(A^2+B^2==p^2&&A%4==1&&B%4==0&&abs(epsilon)==1,"circle");
  h=-4*A*B+epsilon*p^2;g=-4*A*B-epsilon*p^2;
  kernel(p,A,B,J);
  Q=select(q->kronecker(p,q)==-1,oddorders(J));
  require(#Q>0,"outer obstruction");
  T=candidates(p,J,h);W=candidates(p,J,g);
  ks=select(a->#select(b->compatible(a,b,p,J,h,g),W[3]),T[3]);
  my(paired=#ks);
  ks=select(a->#Set(apply(q->a%q==0,Q))==1,ks);
  require(#ks==2 && ks[1]==1,"two twists");
  k=ks[2];
  print("p=",p,", h=",h,", Delta=",T[1],", f=",T[2],", Q=",Q,
        ", sizes ",[#T[3],#W[3],paired],", final ",ks);
  initfield(J,h,T[1],T[2]);
  descent(1,0);descent(k,-B/A);
  X=J/p^2;rho=(1-2*X^2)/(2*X^3);
  require(valuation(rho,p)==2&&!issquare((1-X^2)/(1+2*X*rho+rho^2)),"reference exclusions")
}

\\ Optionally select one row with MAGIC_PRIME=281, for example.
casesFourth=[[73,-1],[257,1],[281,-1],[2281,1],[3217,-1],[4177,-1],[15361,1]];
onlyFourth=getenv("MAGIC_PRIME");
if(type(onlyFourth)=="t_STR",casesFourth=select(v->Str(v[1])==onlyFourth,casesFourth));
require(#casesFourth>0,"MAGIC_PRIME does not name a listed prime");
foreach(casesFourth,v,checkFourth(v[1],v[2]));
print("Verified ",#casesFourth," fourth-power cases.");
