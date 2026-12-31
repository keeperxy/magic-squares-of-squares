\\ Only generation by the reported ideal classes is required.
read("research/fifth-pair/field.gp");
B = bnfinit(G,1);
requirefact(B.cyc==[2,2] && #B.gen==2, "candidate presentation");
requirefact(B.zk==K.zk, "common integral basis");
{for(i=1,2,
  my(H=idealdiv(K,P2[i],B.gen[i]),t=bnfisprincipal(B,H,3)[2]);
  requirefact(idealhnf(K,t)==idealhnf(K,H), "principal quotient");
  requirefact(idealmul(K,B.gen[i],t)==idealhnf(K,P2[i]), "dyadic ideal identity")
)}
print("Verified both ideal identities. Certifying generation with PARI ",version());
requirefact(bnfcertify(B,1)==1, "unconditional generation");
print("The two primes over 2 generate Cl(K). In particular Cl(O_K[1/6]) is trivial.");
