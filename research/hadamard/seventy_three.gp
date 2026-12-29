\\ Run from the repository root with gp -fq -s128M research/hadamard/seventy_three.gp.
read("research/prime-vertices/descent.gp");
p73=73; A73=-55; B73=48;
J73=A73^2-B73^2; h73=-4*A73*B73-p73^2; f73=365; D73=221;
require(A73^2+B73^2==p73^2&&J73==7*103&&h73==5231,"vertex");
require(h73^2+4*J73^2==f73^2*D73&&gcd(J73,h73)==1,"conductor");
require(Mod(2,p73)^18==1,"exception to the fourth-power test");
foreach([7,103],q,require(q%8==7&&kronecker(3,q)==-1&&kronecker(p73,q)==-1,"outer primes"));

\\ The class of J times the quadratic factor is positive on the selected supports.
{allowed73(k)=
 if(kronecker(k,17)!=1,return(0));
 foreach([5,73],q,
   require(kronecker(D73,q)==1,"split conductor prime");
   if(k%q,
     if(kronecker(k,q)!=1,return(0)),
     my(rhs=kronecker(-2*h73*(f73/q),q)*Mod(D73,q)^((q-1)/4));
     if(kronecker(k/q,q)!=rhs,return(0))));
 1
}
twists73=select(allowed73,divisors(J73*5*13*73));
twists73=select(k->(k%7==0)==(k%103==0),twists73);
require(twists73==[1,684229],"the two twists");

initfield(J73,h73,D73,f73);
descent(1,0);
descent(684229,-B73/A73);
X73=J73/p73^2; rho73=(1-2*X73^2)/(2*X73^3);
require(valuation(rho73,p73)==2&&!issquare((1-X73^2)/(1+2*X73*rho73+rho73^2)),"reference exclusions");
print("denominator 73 verified");
