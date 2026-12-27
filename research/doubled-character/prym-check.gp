\\ Exact arithmetic for the negative corner-pair relation.
\\ Run with PARI/GP 2.19.0 or later.
default(recover, 0);
default(nbthreads, 1);
check(ok, msg) = if(!ok, error(msg));
check(lex(version()[1..3], [2,19,0]) >= 0, "PARI/GP 2.19.0 or later is required");

f = x^6 - 10*x^4 - 4*x^3 + 9*x^2 - 4*x + 4;
a = 5*x^2 - 16*x + 16;
b = (2*x + 3)*(6*x - 5);
c = 4*x^2 + 14*x + 16;
g = a*b*c;
p0 = -3/2;
p1 = 5/6;
tr = 32*x^10 + 18*x^9 - 93*x^8 - 60*x^7 + 197*x^6 - 64*x^5 - 60*x^4 + 288*x^3 - 272*x^2 + 128*x - 64;
sq = (x + 2)*(8*x^6 - 2*x^5 - 17*x^4 + 56*x^3 - 56*x^2 + 32*x - 16);
check(tr^2 - 4*x^14*g == f*sq^2, "dual norm");
check(polresultant(f, g*sq) != 0, "dual branch points");
go = simplify(subst(g, x, p0 + 1/x)*x^6);
has_odd_factor(F,p) = #select(e -> e%2, factormod(F,p)[,2]) > 0;
{equations() =
  my(h=Mod(x,x^2-subst(f,x,t)), q,v,j,F,z,aa,bb,cc,gg);
  aa=subst(a,x,t); bb=subst(b,x,t); cc=subst(c,x,t); gg=aa*bb*cc;
  q=(t^4-2*t^3+5*t^2-4*t+4+(t-2)*h)/(8*t^4);
  v=(t^4+2*t^3+3*t^2+4-(t+2)*h)/(2*t^4);
  check(v==((4*t+8)*q-t)/(2-t), "norm of the linear row");
  check(norm(q)==aa/(16*t^4) && norm(1-q)==bb/(16*t^2) && norm(v)==cc/t^4,
        "three quadratic norms");
  j=q*(1-q)*v;
  check(trace(j)==subst(tr,x,t)/(16*t^12) && norm(j)==gg/(256*t^10), "trace and norm");
  check(gcd(g,tr)==1, "disjoint sheets");
  forprime(p=3,1709,
    if(poldisc(f)*poldisc(g)%p, next);
    check(has_odd_factor(f,p) && has_odd_factor(g,p), "geometrically integral reductions");
    if(p!=3, check(poldegree(gcd(f*Mod(1,p),gcd(g*Mod(1,p),deriv(g)*Mod(1,p))))==0,
                   "smooth branch specialization")));
};
equations();
K = bnfinit(f);
Gauss = bnfinit(x^2 + 1);
C = bnfinit(x^2 + 15);
dK = idealprimedec(K, 2);
dI = idealprimedec(Gauss, 2);
dC = idealprimedec(C, 2);
th = Mod(x, f);
ta = Mod((8 + 4*x)/5, Gauss.pol);
tc = Mod((-7 + x)/4, C.pol);
check(subst(a,x,ta) == 0 && subst(c,x,tc) == 0, "branch fields");

\\ Verify S-unit bases and enumerate their classes modulo global squares.
{sunits(F, primes) =
  my(P = concat(apply(p -> idealprimedec(F,p), primes)), L);
  check(bnfcertify(F) == 1, "unconditional field data");
  L = bnfsunit(F,P);
  check(L[5].no == 1, "S-class group");
  concat(concat([F.tu[2]], F.fu), apply(z -> nfbasistoalg(F,z), L[1]))
};
{classes(B) =
  vector(2^#B, i, prod(k=1,#B, if(bittest(i-1,k-1), B[k], 1)))
};
{local_square(F, D, z) =
  for(j=1,#D, if(!nfislocalpower(F, D[j], z, 2), return(0)));
  1
};
{split_bits(z) =
  my(m = valuation(z,2));
  check(m < 80, "dyadic residue precision");
  [m%2, lift(Mod(z/2^m,8))]
};
{split_class(z) =
  vector(2, j, split_bits(subst(lift(z), x, 4*rootsC[j] + 7)))
};
rootsC = lift(polrootspadic(c,2,320));
check(valuation(rootsC[1],2) == 3 && valuation(rootsC[2],2) == -1, "split c");
for(j=1,2, check(valuation(subst(c,x,rootsC[j]),2) >= 300, "roots of c"));
S0 = classes(sunits(K,[2]));
SI = classes(sunits(Gauss,[2]));
SC = classes(sunits(C,[2,3,5]));
S = select(z -> issquare(norm(z)), S0);
diag = [1,-1,2,-2,5,-5,10,-10];
{field_data() =
  my(n=0, val);
  check(K.sign == [4,1] && #S0 == 128 && #S == 32, "sextic S-units");
  check(apply(p -> [p.e,p.f],dK) == [[2,1],[2,2]], "dyadic factors");
  check(nfeltval(K,th,dK[1]) > 0 && nfeltval(K,th,dK[2]) == 0, "dyadic order");
  check(#SI == 4 && #SC == 32, "quadratic S-units");
  check(#select(z -> local_square(Gauss,dI,z),SI) == 1, "Gaussian localization");
  check(#Set(apply(z -> split_class(z),SC)) == 32, "split localization");
  check(!local_square(Gauss,dI,3) && !#select(z -> local_square(Gauss,dI,3*z),SI),
        "forbidden Gaussian class");
  for(i=1,#S, for(j=1,#diag, if(local_square(K,dK,S[i]*diag[j]), n++)));
  check(n == 4, "kernel on the norm-square classes");
  check(#select(z -> local_square(K,dK,z),diag) == 1, "diagonal localization");
  check(polisirreducible(Mod(1,37)*f), "irreducible sextic");
};
field_data();
print("Certified the three fields and the localization calculations.");

\\ The four dyadic approximations. Entries 1 to 4 specify A.
\\ Entries 5 and 6 are the low coefficients of a monic quadratic V.
{seed0 = [
  15919398794572552783610733457869699544746705206391199849249396231565247/4,
  17987747250160371192267495736485207146912319184410002079257244325968833/8,
  55435110246716670797537288069163134572693088575911072643160952291347573/16,
  165036707031314707797971395503976094009489701224160036539300526394984051/32,
  5111662501130061185424516426192070659480750453723528862723450232116,
  5127366625892057341512045520971964640956804413574650647277298419259196
]};
{seed1 = [
  15683012254167010745936041827947372918103148995269788584949887123374,
  2831059305741386832632043343660835442323591380738481094944317831777515,
  5654521248717948087247207053592227432575590513276878412569340053904172,
  6606002831655880750510695887843927951890374126548532647340603469137801,
  6315196535358047238080337522728660618241079904431114436906209441269529,
  2151735070156423038395305692729169068149483793630338810402838136724881
]};
{seed2 = [
  12967646742217996203954310014409395205805942351475449770192825147014453/4,
  1235022718417745667775533403428985418714176672810428754646802721635369,
  7823516780299120198567229549870599603838439128217654371449212212818833/2,
  2130659022523553852783555873745096913101111533471632132906321374963957/2,
  11155507552335871757667999358306310595166932970659828335217626523032595/2,
  1912773415430269628197143465867512134331960717275088756569737902723497
]};
{seed3 = [
  379753175410903811881055488060102313322510158487822061582409042820851815/64,
  105592747019796686169911759883504501782672192590599235002240435388369643/16,
  49120466234745659318715181734370194330110973675193586816572989235651087/16,
  5965778544968926827042295585846020800055877278395489087627976915496440,
  35772797140160811161275092129413890387226251145843405357676809880351131/32,
  23751600630839522296683503391030635301029091502525070911743077870524991/16
]};
seeds = [seed0,seed1,seed2,seed3];
f2 = lift(factorpadic(f,2,320)[1,1]);
check(poldegree(f2) == 2 && pollead(f2) == 1, "monic quadratic");
check(Mod(1,2)*(f2-x^2) == 0 && valuation(f%f2,2) >= 300, "Hensel factor");
u0 = simplify(x^2*subst(f2,x,p0+1/x))/subst(f2,x,p0);
u1 = (x-p0)*(x-rootsC[1]);
u2 = (x-p0)*(x-p0-12);
u3 = (x-p1)*(x-p1-20);
inputs = [u0,u1,u2,u3];

{polynomials(index, D) =
  my(A, B, V, L, H, U);
  U = inputs[index+1];
  V = x^2 + D[6]*x + D[5];
  A = D[1] + x*D[2] + x^2*D[3];
  if(index < 2,
    A += x^3*D[4];
    B = if(index == 0, -1, 1);
    L = D[4]^2 - index,
    A += x^3 + x^4*D[4];
    B = 1 + x*D[4];
    L = 2*D[4]*D[3] + 10*D[4]^2);
  H = if(index == 0, go, f);
  [A, B, V, L, A^2 - H*B^2 - L*U*V^2]
};
{residual(index, D) =
  my(F = 2^30*polynomials(index, D/64)[5]);
  check(poldegree(F) <= 5, "leading terms");
  vector(6,i,polcoef(F,i-1))~
};
{derivative(index, D, i) =
  my(E=vector(6,j,j==i));
  (residual(index,D-2*E) - 8*residual(index,D-E)
     + 8*residual(index,D+E) - residual(index,D+2*E))/12
};
{hensel(index) =
  my(D=64*seeds[index+1], r, J, j, h, out, A, B, V, H);
  check(valuation(D,2) >= 0, "scaled coefficients");
  r = valuation(residual(index,D),2);
  J = Mat(vector(6,i,derivative(index,D,i)));
  j = max(0,-valuation(J^-1,2));
  print("System ", index, " residual ",r," inverse loss ",j);
  check(r >= 230 && j <= 50, "multivariate Hensel inequality");
  out = polynomials(index,D/64);
  A=out[1]; B=out[2]; V=out[3]; H=if(index == 0,go,f);
  check(valuation(out[4],2) < 40 && valuation(polcoef(A,poldegree(A)),2) < 40,
        "pole orders");
  check(valuation(polresultant(A,B),2) < 40 &&
        valuation(polresultant(H,V),2) < 40 &&
        valuation(polresultant(inputs[index+1], V),2) < 40,
        "distinct supports");
};
for(i=0,3,hensel(i));

\\ Checks in the local rings. Altering the four coefficients of A by
\\ multiples of 2^120 leaves all the following residues unchanged.
{Hsheet(z, kind) =
  my(P=z^4-2*z^3+5*z^2-4*z+4);
  if(kind==1, -P/(z-2),
    if(kind==2, (8*z^4-P)/(z-2), -19*z/4-16))
};
{cover_value(z,h) =
  my(q=(z^4-2*z^3+5*z^2-4*z+4+(z-2)*h)/(8*z^4));
  my(v=(z^4+2*z^3+3*z^2+4-(z+2)*h)/(2*z^4));
  q*(1-q)*v
};
{branch_value(index,z,kind,remove) =
  my(P=polynomials(index,seeds[index+1]), A=P[1], B=P[2], h=Hsheet(z,kind));
  my(value=subst(A,x,z)+subst(B,x,z)*h, dh,q,v,dq,dv,d);
  if(!remove, return(value));
  check(valuation(value,2)>=100 && valuation(h,2)<=10, "vanishing on designated sheet");
  check(valuation(subst(A,x,z)-subst(B,x,z)*h,2)==if(kind==3,2,if(index==2,-4,-2)),
        "opposite branch sheet");
  dh=subst(deriv(f),x,z)/(2*h);
  q=(z^4-2*z^3+5*z^2-4*z+4+(z-2)*h)/(8*z^4);
  v=(z^4+2*z^3+3*z^2+4-(z+2)*h)/(2*z^4);
  dq=(4*z^3-6*z^2+10*z-4+h+(z-2)*dh)/(8*z^4)-4*q/z;
  dv=(4*z^3+6*z^2+6*z-h-(z+2)*dh)/(2*z^4)-4*v/z;
  d=if(kind==2,-dq*v,dv*(1-q))*q;
  value=subst(deriv(A),x,z)+subst(deriv(B),x,z)*h+subst(B,x,z)*dh;
  check(abs(valuation(d,2))<=30 && abs(valuation(value,2))<=30, "first derivatives");
  -value/d
};
{cover_classes() =
  my(fv, fi, fc, r, zz, z, P, h, v, odd, target);
  fv=subst(f2,x,p0);
  fi=subst(f2,x,ta)/fv;
  fc=subst(f2,x,tc)/fv;
  check(local_square(Gauss,dI,fi) && local_square(C,dC,fc)
        && issquare(subst(f2,x,p1)/fv+O(2^60)), "kernel at 2");
  target=Set(apply(v -> split_class(v),SC));
  for(index=1,3,
    r=branch_value(index,p0,2,index!=3);
    if(index==3, branch_value(index,p1,2,1));
    check(abs(valuation(r,2))<=40, "base value");
    zz=vector(2,i,branch_value(index,rootsC[i],3,index==1 && i==1));
    check(vecmax(apply(y -> abs(valuation(y,2)),zz))<=40, "split c values");
    odd=apply(y -> split_bits(y/r),zz);
    if(index==1,
      check(odd==[[1,7],[1,5]] && !setsearch(target,odd), "extra split class"),
      check(odd==[[0,5],[0,5]] && setsearch(target,odd), "allowed split class");
      fi=branch_value(index,ta,1,0);
      check(abs(nfeltval(Gauss,fi,dI[1]))<=80 && local_square(Gauss,dI,fi/(3*r)),
            "last Gaussian class");
      z=if(index==2,p0+12,p1+20);
      P=polynomials(index,seeds[index+1]);
      h=sqrt(subst(f,x,z)+O(2^180));
      if(valuation(h/Hsheet(if(index==2,p0,p1),2)-1,2)<2, h=-h);
      check(valuation((z^4-2*z^3+5*z^2-4*z+4+(z-2)*h)/(8*z^4)-1,2)==4,
            "odd q sheet");
      check(valuation(subst(P[1],x,z)+subst(P[2],x,z)*h,2)>=100, "terminal sheet");
      check(valuation(subst(P[1],x,z)-subst(P[2],x,z)*h,2)==if(index==2,-4,-2),
            "opposite terminal sheet");
      v=cover_value(z,h);
      check(valuation(v,2)==4 && issquare(v) && valuation((z-if(index==2,p0,p1)),2)==2,
            "arc with parameter of valuation one")));
};
cover_classes();

{dual_class() =
  my(A=polynomials(0,seeds[1])[1], u=th-p0, Y=-subst(tr,x,th)/(2*th^7));
  my(B=simplify(subst(A,x,1/(x-p0))*(x-p0)^3), dY, d, z1,z2,v);
  dY=subst(deriv(g),x,th)/(2*Y);
  d=subst(deriv(tr),x,th)+14*th^6*Y+2*th^7*dY;
  z1=subst(B,x,th)-Y;
  z2=-(subst(deriv(B),x,th)-dY);
  check(nfeltval(K,z1,dK[1])>=200 && abs(nfeltval(K,z1,dK[2]))<=80,
        "ramification in the quadratic factor");
  check(abs(nfeltval(K,z2,dK[1]))<=80 && abs(nfeltval(K,d,dK[1]))<=80,
        "dual regularization");
  z2/=d*u^3;
  z1/=u^3;
  for(i=1,#S, for(j=1,#diag,
    v=S[i]*diag[j];
    check(!nfislocalpower(K,dK[1],z2*v,2) || !nfislocalpower(K,dK[2],z1*v,2),
          "unexpected global sextic class")));
};
dual_class();
print("Verified both intermediate obstructions and both terminal classes.");

\\ Fibers on the second cover at the possible bad primes.
{local_points() =
  my(P=[2,3,5,7,13,17,41,137,1009,1709]);
  my(Z=[-45/4,-47,-47,-45,-48,-48,-46,-47,-46,-48], p, t, y, z, ok);
  check(Set(factor(abs(2*poldisc(f)*poldisc(g)))[,1])==Set(P), "bad prime list");
  for(i=1,#P,
    p=P[i]; t=Z[i]; y=sqrt(subst(g,x,t)+O(p^80));
    ok=0;
    for(k=1,2,
      z=subst(tr,x,t)+(-1)^k*2*t^7*y;
      if(valuation(z,p)<20 && issquare(z), ok=1));
    check(ok, "local point"));
};
local_points();
print("All Prym checks passed.");
