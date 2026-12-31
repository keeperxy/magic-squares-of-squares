\\ Additional first-order tests to determine all rational points of C.
read("research/fifth-pair/directions.gp");

\\ Two more auxiliary classes put the remaining divisors in the same chart.
auxA = valid19([r19*(x^8+4*x^7+34*x^6+88*x^5+356*x^4+209*x^3+220*x^2+310*x+105),r19*(349*x^7+133*x^6+306*x^5+87*x^4+324*x^3+256*x^2+218*x+25)]);
auxB = valid19([r19*(x^8+4*x^7+44*x^6+118*x^5+285*x^4+17*x^3+143*x^2+334*x+269),r19*(292*x^7+333*x^6+127*x^5+244*x^4+246*x^3+331*x^2+318*x+189)]);
auxiliaries = [base19,auxA,auxB];
directions = [baseDirection,direction19(auxA),direction19(auxB)];
newdirection(j,D) = direction19(shift19(auxiliaries[j],D))-directions[j];

Dminus3 = finite19(x^2+2/3,4096*(1-x)/81);
extraDirection = newdirection(3,Dminus3);
six = concat(columns19,extraDirection);
requirefact(matrank(six)==6, "six rational directions");
requirefact(matrank(concat(full19,extraDirection))==8, "tangents at zero and infinity");
print("Sixth rational direction: ",lift(extraDirection)~);
print("Rank with both tangents: 8");

\\ For each nonzero finite residue t take one lift on C modulo 361.
\\ Verify its ordinate and the degree-two scheme of the double point.
{testdisk(t,h,j) =
  my(u=r19*(x-t)^2,v=r19*h+subst(deriv(F),x,t)/(2*h)*(x-t),Z,d,linear);
  requirefact(r19*h^2==subst(F,x,t) && h%p!=0, "disk lift");
  Z=valid19([u,v]);
  d=newdirection(j,Z);
  linear=concat(six,vector(8,i,(k19*t)^(i-1))~);
  requirefact(matrank(concat(linear,d))==8, "disk exclusion");
  print("Disk ",t,", ordinate ",h,", direction ",lift(d)~,", rank 8")
}
testdisk(7,126,2);
testdisk(8,68,2);
testdisk(11,103,1);
testdisk(12,7,3);
