\\ Optional checks of the reversal, the level coupling, and numerical margins.
default(realprecision,80);
check(b)=if(!b,error("failed check"))
surface(x,u,v)=(1+x^2)*(u^2+v^2)-1-6*x*u*v-x^2*u^2*v^2
check(surface(x,1/(x*u),1/(x*v))*x^2*u^2*v^2==surface(x,u,v));
check((1+x^2)*(u+v)^2-1-2*(3*x+1+x^2)*u*v-x^2*u^2*v^2==surface(x,u,v));
check((1+x^2)*(u-v)^2-1-2*(3*x-1-x^2)*u*v-x^2*u^2*v^2==surface(x,u,v));
\\ The positive part identity and the compensation are affine between cuts.
K=19/50; F=K^2/4;
{
for(j=0,9999,
  my(a=(j+1/2)/10000,y=[a,frac(K-a),frac(a-K),frac(2*K-a)]);
  my(b=K/4,r=b*frac(a+1-2*K),s=b*a);
  check(sum(t=1,4,max(0,K-y[t]))/4+2+s-r==2+2*F)
);
}
\\ Ratios of the Gram determinants of successive Taylor rows give (8).
{
for(n=1,12, forstep(w=-2,2,1/2,
  my(h=1);
  for(k=0,n,
    my(A=matrix(k+1,n+1,i,j,if(j>=i,binomial(j-1,i-1)*w^(j-i),0)));
    my(G=matdet(A*matdiagonal(vector(n+1,i,binomial(n,i-1)))*A~));
    check(G/h==binomial(n,k)*(1+w^2)^(n-2*k));
    h=G
  )
));
}
D0=9999999; N0=4*10^16; L0=(1+F)*D0/4+9;
check((2*L0+2*K*D0/4)*(2.00005/D0+2/N0)<1+F+K+0.00005);
check(1/2+(16*L0+4*10^7+4*K*D0/4)/N0<0.50001);
check(1/2-F-6/10^5==46384/10^5);
y=K-1/N0;
low=y^2/8*(0.46384-2*y/3);
check(low>0.0037996);
intH(y)=(5*(y^3+(1-y)^3)/36+1/9-(1-y)/4-(y^3*log(y)+(1-y)^3*log(1-y))/6)/log(2)
A0=1/12-F/(4*log(2)); B0=intH(K)/4+F*2.293*(1/2-K/3);
check(log(2*sqrt(6))/log(2)<2.293);
check(A0<0.070314 && B0<0.039802 && 0.110131<(0.0037996-3*10^(-8))*29);
check(1/10^5+3*(1+1/10^5)/(29*10^10)+(10^5+1)*(1+7/29)/10^10 < 0.000023);
check(1.037*10^9*(30/29)/N0 < 3*10^(-8));
check(32*L0*log(4*N0)/log(2)/N0 < 2*10^(-7));
print("lower coefficient ",low);
print("upper terms ",A0," ",B0);
print("numerical checks complete");
