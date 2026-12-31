read("research/fifth-pair/model.gp");

G = z^18+18*z^16+134*z^14+532*z^12+1211*z^10-4*z^9+1582*z^8-32*z^7+1126*z^6-76*z^5+388*z^4-48*z^3+49*z^2-4*z+4;
requirefact(polisirreducible(G) && polisirreducible(f), "irreducibility");
K = nfinit(G);
requirefact(nfcertify(K)==[] && K.sign==[0,9], "integral basis or signature");
requirefact(K.disc==-2^35*3^7*1001587*4301395523, "field discriminant");
requirefact(poldisc(f)==2^346*K.disc, "polynomial discriminant");
requirefact(isprime(1001587) && isprime(4301395523), "odd primes");

\\ Coefficients are in ascending order, with common denominator 9512.
elt5(v) = Mod(subst(Polrev(v),x,z)/9512,G);
theta5 = elt5([-2308,2302,-14576,2040,48400,15244,323224,51500,571060,31834,442784,8520,169944,1332,31752,132,2308,6]);
requirefact(subst(f,x,theta5)==0, "field isomorphism");
P2 = idealprimedec(K,2);
P3 = idealprimedec(K,3);
ef(P) = [P.e,P.f];
requirefact(apply(ef,P2)==[[2,1],[8,2]], "places over 2");
requirefact(apply(ef,P3)==[[8,1],[1,10]], "places over 3");
