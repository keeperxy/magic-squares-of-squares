\\ Run gp -fq research/hadamard/axial_poles.gp from the repository root.
default(recover,0);
must(b)=if(!b,error("axial pole check failed"));

{checkPoles()=
  my(E,L,D,F,M,A,B,a,b,P,H);
  E=u^2*x^2*(u+x)^2-(u-x)^2;
  L=2*u^2*x^5+2*u^3*x^4-x^3+5*u*x^2-u^2*x+u^3;
  D=(4*u^4+1)*x^4+6*u^2*x^2+u^4+4;
  must(L^2-(x-u)^2*D==4*E*(u*x^3+1)^2);
  F=4*u*(2*x+3*u);
  M=8*u^2*x^4+16*u^3*x^3+(5*u^4-2)*x^2+(8*u-u^5)*x;
  A=(g+M)^2+4*D-F^2*x*L/2;
  B=-4*(g+M)+F^2*x*(x-u)/2;
  a=16*u^2*g-7*u^8-124*u^4+8;
  b=8-44*u^4;
  must(poldegree(A,x)==4 && polcoef(A,4,x)==a);
  must(poldegree(B,x)==2 && polcoef(B,2,x)==b);
  P=256*u^2*g^2+(-224*u^8-3968*u^4+256)*g
    +49*u^14-6008*u^10+16144*u^6-1536*u^2;
  must(a^2-b^2*(4*u^4+1)==u^2*P);
  must((16*112+139)^2+52^2*5<2^22);
  print("Axial pole identities verified")
}
checkPoles();
