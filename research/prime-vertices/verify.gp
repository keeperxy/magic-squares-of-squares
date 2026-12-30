\\ Prime signed products, both aligned factors. See README.md.
\\ From the repository root run gp -fq -s 512M research/prime-vertices/verify.gp
default(recover,0);
read("research/prime-vertices/descent.gp");
read("research/prime-vertices/adjacent.gp");
read("research/prime-vertices/twists.gp");

{check(p,h,useAdjacent=0)=
  my(x,y,A,B,J,g,T,R,ks,k,X,rho);
  require(isprime(p) && p%4==1 && Mod(2,p)^((p-1)/4)!=1,"prime and fourth power");
  forstep(j=1,sqrtint(p),2,if(issquare(p-j^2,&y),x=j; break));
  A=x^2-y^2; B=2*x*y; J=A^2-B^2;
  require(A^2+B^2==p^2 && A%4==1 && B%4==0 && (h+4*A*B)^2==p^4,"circle");
  g=-8*A*B-h;
  kernel(p,A,B,J);
  T=candidates(p,J,h); R=candidates(p,J,g);
  ks=select(a->#select(b->compatible(a,b,p,J,h,g),R[3]),T[3]);
  require(#ks==2 && ks[1]==1,"paired twists");
  k=ks[2];
  print("p=",p,", h=",h,", d=",T[1],", f=",T[2],", individual counts ",[#T[3],#R[3]],", paired ",ks);
  initfield(J,h,T[1],T[2]);
  if(useAdjacent,
    adjacent(J,h,T[1],T[2],k,-B/A),
    descent(1,0);
    descent(k,-B/A));
  X=J/p^2;
  rho=(1-2*X^2)/(2*X^3);
  require(valuation(rho,p)==2 && !issquare((1-X^2)/(1+2*X*rho+rho^2)),"reference exclusions")
}

check(13,-409,1);
check(61,-1081,1);
check(1409,-1094881,1);
check(29,-2521);
check(37,3049);
check(101,18121);
check(109,9959);
check(173,-4391);
check(241,-42239);
check(349,93479);
check(401,-96961);
check(661,-1143721);
check(941,-2604601);
check(1021,3099001);
check(1061,-3261001);
check(1229,826681);
check(1237,1101431);
check(1373,-2693209);
check(1453,3419929);
print("All checks passed.");
quit(0);
