\\ Local 2-descent and five explicit S-units. No class-group call is used.
read("research/fifth-pair/field.gp");

\\ Each map below records valuation parity and unit squares modulo P^(2e+1).
groups2 = apply(P->idealstar(K,idealpow(K,P,1+2*P.e),1,2),P2);
{at2(j,t) =
  my(P=P2[j],pi=nfbasistoalg(K,P[2]),v=nfeltval(K,t,P));
  requirefact(nfeltval(K,pi,P)==1, "uniformizer");
  Mod(concat([v]~,ideallog(K,t/pi^v,groups2[j])),2)
}
vector2(t) = concat(at2(1,t),at2(2,t));
classes2(V) = Mat(apply(vector2,V));
scalars = classes2([-1,2,5]);
requirefact(matsize(scalars)==[22,3] && matrank(scalars)==3, "rational square classes");
requirefact(lift(matker(scalars[1..4,]))==Mat([0,1,1]~), "first scalar kernel");
requirefact(lift(matker(scalars[5..22,]))==Mat([0,0,1]~), "second scalar kernel");

\\ The five quadratic places are Eisenstein at 2. Verify a Hensel lift.
Q5 = [x^2+8*x+22,x^2+8*x+70,x^2+4*x+10,x^2+6,x^2+4*x+6];
shifts = [12,12,8,12,10];
{for(i=1,#Q5,
  my(q=Q5[i],v=(f%q)/2^(2*shifts[i]),r=(v-(1+x)^2)%q);
  requirefact(polcoef(q,1)%2==0 && polcoef(q,0)%4==2, "Eisenstein quadratic");
  requirefact(denominator(v)==1 && polcoef(r,0)%8==0 && polcoef(r,1)%4==0, "local square")
)}
{foreach([0,2,4],t,
  my(v=subst(f,x,t)/256);
  requirefact(denominator(v)==1 && v%8==1, "rational local square")
)}
local2 = concat(scalars,classes2(concat([-theta5,2-theta5,4-theta5],apply(q->subst(q,x,theta5),Q5))));
requirefact(matrank(local2)==11, "local image including scalars");

\\ Integral S-units. These representatives can be checked without a regulator.
s1 = -Mod(z,G);
s2 = elt5([9134,56769,181440,612020,765936,1725438,1215676,2240202,889914,1553811,346520,605564,74404,132158,8316,14982,378,681]);
s3 = elt5([9536,-35764,169208,-537408,295160,-1970280,96144,-3129456,-32496,-2568604,-24568,-1175208,-5328,-303112,-528,-41264,-24,-2308]);
s4 = elt5([-17392,-49196,-193616,-112784,-636744,-69104,-1081320,8968,-1058776,18052,-576744,5680,-172064,888,-26392,88,-1632,4]);
s5 = elt5([-3486,-34501,-76928,-287076,-41832,-584606,464788,-517242,898598,-258647,688744,-77108,260244,-13542,48156,-1342,3486,-61]);
Su = [s1,s2,s3,s4,s5];
requirefact(apply(t->denominator(nfalgtobasis(K,t)),Su)==[1,1,1,1,1], "integral representatives");
requirefact(apply(t->nfeltnorm(K,t),Su)==[4,6,59049,1,1], "S-unit norms");
requirefact(matrank(concat(local2,classes2(Su)))==16, "five independent constraints");
print("Local ranks including scalars at 2: 3, 11, 16");
print("Verified five S-units of norms 4, 6, 59049, 1, 1");
print("The global rank bound also requires Cl(O_K[1/6])[2] = 0.");
