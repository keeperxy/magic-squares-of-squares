\\ Optional polynomial checks for the explicit axial bound.
require(ok) = if(!ok,error("axial bound identity failed"));
check_bound() = {
  my(e,L,D,C,J,f,P,M0,M1,F,S,a);
  e = u^2*x^2*(u+x)^2 - (u-x)^2;
  L = 2*u^3*x^4+u^3+2*u^2*x^5-u^2*x+5*u*x^2-x^3;
  D = (4*u^4+1)*x^4+6*u^2*x^2+u^4+4;
  C = 10*u^4+4;
  J = u*(3*u^4+10);
  f = x*(u+x)*t-x^2;
  P = (1-f*u*x)^2*(u+x)^2-(u*x-f)^2*(u-x)^2-f*(u^2-x^2)^2;
  require(P == (u+x)^2*(x^2*e*t^2-x*L*t+(u*x^3+1)^2));
  require(L^2-(x-u)^2*D == 4*e*(u*x^3+1)^2);
  M0 = (640*u^8+256*u^4)*x^6 + (1152*u^9+1024*u^5)*x^5
     + (528*u^10+576*u^6-192*u^2)*x^4 + (32*u^11+1600*u^7+128*u^3)*x^3
     + (3*u^12-158*u^8+1248*u^4-16)*x^2 + (-3*u^13+508*u^9-224*u^5)*x;
  M1 = (160*u^6+64*u^2)*x^2 + (-32*u^7+128*u^3)*x -124*u^8-160*u^4-16;
  F = 64*u^2*x*(C*x+J)*e;
  S = 2048*u^4*x*(C*x+J)^2*e;
  require(poldegree(M0^2+M1^2*D-S*L,x) <= 6);
  require(poldegree(2*M0*M1-S*(x-u),x) <= 4);
  require(polcoef(M0,6,x) == polcoef(F,6,x));
  for(i=1,3,
    a=[M0,M1,F][i];
    require(sum(j=0,poldegree(a,x),vecsum(apply(abs,Vec(polcoef(a,j,x))))) == [8288,684,9856][i])
  );
  print("Axial bound identities verified");
}
iferr(check_bound(), err, print(err); quit(1));
quit(0);
