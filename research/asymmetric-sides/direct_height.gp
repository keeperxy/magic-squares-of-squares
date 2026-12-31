\\ Numerical audit for direct-height.md.
default(realprecision,60);
check(z,msg)={if(!z,error(msg))};
main()={
  my(R=10^6,t=R/2-2,m=800,up,lo,r1,r2,C,L,V,D,E);
  check((3*(R+1)+2)*32768*log(2)+18<2*exp(25),"moderate slope");
  check((R/3-6)*15>14*(R/3+1),"single change");
  check(2*log(7)+18<(R+1)*log(7),"T for single change");
  check(2^14<7^5,"minimum a");
  for(i=1,2,
    my(a0=if(i==1,14/5,42),delta=if(i==1,5,3)/1000);
    up=(1+1/m)*(1+3/(R*a0))+(m+1)*(2+7/a0)/R;
    lo=(1-(m+1)*(2+7/a0)/R)/(1+1/m)-3/(R*a0);
    check(lo>1-delta,"lower recurrence");
    if(i==2,check(up<1+delta,"upper recurrence"))
  );
  check(1+1/R<102/100*995/1000,"T for double change");
  check(R/3-5>(2*R/3+3)*499/1000 && 14*(R/3+1)<7001/1000*(2*R/3+3),"b lower");
  r1=R/(R/2+2);r2=R/t;
  check(997*r1>1993 && 1003*r2<2007,"sigma bound");
  check(min(2*r1,min(4,8-r2))-7/2-1/t>499/1000 && 1/t<1/1000,"Padé gap");
  check(499*42+485*42>40000 && 499*98>40000,"first b upper");
  check((4499*499-1508*1000)*98>40*10^6+4499*7001,"second a upper");
  check(4499*42>40000+1508*98,"second b upper");
  check(98*log(2)<68 && 140*log(2)+log(12)<101 && 15*log(2)+log(16)<14,"heights");
  check(log(1+sqrt(2))<89/100 && 1/log(6)^3<89/100,"unit heights");
  C=(32*exp(1))^8*3^(3/2)*log(12)*log(4);
  L=2^42/log(2^42);
  check(C<6*10^16 && 2*2^15/log(2^15)<101/100*L,"local estimate");
  check(2^42<44*10^11 && log(2^42)>29,"prime");
  V=101/100*44*10^11/29*6*10^16*101*35*89/100;
  check(V<29*10^30,"constant");
  D=10^33*log(10);
  check(log(4*D)<79 && 29*10^30*79<D,"conclusion");
  E=(1+x^2)*(u^2+v^2)-1-6*x*u*v-x^2*u^2*v^2;
  check(E==(1+x^2)*u^2-1-v*(6*x*u-(1+x^2-x^2*u^2)*v),"J");
  check(E==v^2-(1-u^2)-6*x*u*v+x^2*(u^2+v^2-u^2*v^2),"single log");
  print("direct height identities and bounds verified")
};
main();
quit;
