\\ Finite arithmetic for the proposed proof in research/paired-six/.
\\ AI-generated, unrefereed. PARI/GP >= 2.19.0. No external files.
\\ gp -fq -s 256M research/paired-six/verify.gp
default(nbthreads, 1);

require(ok, msg) = if(!ok, error(msg));
cols(v) = Mod(Mat(apply(z -> Col(z), v)), 2);
pairmat(A) = matconcat([A,0*A;0*A,A]);
rankgain(A, b) = matrank(matconcat([A,b])) - matrank(A);
nullity(A) = matsize(A)[2] - matrank(A);
diagblocks(v) = matconcat(matdiagonal(v));
stack(v) = matconcat(v~);
factors(K, a) = if(a == 0, [], Vec(idealfactor(K,a)[,1]));
oddpart(n) = n/2^valuation(n,2);

\\ Indices 1..16 are the rows of the determinant table, in order.
polynomials() = {
  my(R = List());
  for(pair = 1, 4,
    my([m,n] = [[1,3],[1,6],[2,3],[5,6]][pair]);
    my(a = polchebyshev(n), b = polchebyshev(m), nm = Str(m,n));
    listput(R, [Str(nm,"C"), 4*a^2+b^2-1]);
    listput(R, [Str(nm,"E"), 4*b^2+a^2-1]);
    forstep(s = -1, 1, 2,
      my(u = if(n==3,a,s*a), v = if(n==3,s*b,b));
      listput(R, [Str(nm,if(s==1,"+","-")), (1+u-v)^2+4*(1+u)*(1-v)])));
  Vec(R)
};

factor_h(i, F) = {
  my(r = valuation(F,x), h = simplify(F/x^r));
  require(r == if(setsearch([6,8,9,11,14,16],i),2,0), "power at zero");
  if((i-1)%4 < 2,
    my(H = sum(j=0,poldegree(h)/2,polcoef(h,2*j)*x^j));
    require(subst(H,x,x^2) == h, "even polynomial");
    h = H);
  require(polisirreducible(h) && issquare(subst(h,x,1)), "irreducible factor");
  if((i-1)%4 >= 2, require(issquare(subst(h,x,-1)), "second endpoint"));
  h
};

\\ The real intervals are proposed numerically and checked over Q.
intervals(H) = {
  my(v = polrootsreal(H), I = vector(#v));
  require(polsturm(H) == #v, "real root count");
  for(j=1,#v,
    my(a = floor(v[j]*2^24)/2^24, b = a+1/2^24);
    require(a*b>0 && (j==1 || I[j-1][2]<=a) &&
            subst(H,x,a)*subst(H,x,b)<0, "root isolation");
    I[j] = [a,b]);
  I
};

signbits(H, I, z) = {
  my(p = lift(z));
  require(p != 0, "zero in sign test");
  Mod(vector(#I,j,
    my([a,b] = I[j]);
    if(poldegree(p)>0,
      while(!subst(p,x,a) || !subst(p,x,b) || polsturm(p,[a,b]),
        my(m = (a+b)/2);
        if(subst(H,x,a)*subst(H,x,m)<0,b=m,a=m)));
    subst(p,x,a)<0)~, 2)
};

\\ S-units, with the two extra S-ideal classes in case 15.
basisS(K, S) = {
  my(su = bnfsunit(K,S), cl = su[5], V = concat([[K.tu[2]],K.fu,su[1]]));
  require(#V==K.r1+K.r2+#S, "S-unit dimensions");
  if(cl[1]!=1,
    require(cl[2]==[2,2] && K.cyc==[2,2], "S-class group");
    for(j=1,2,
      my(I = idealpow(K,cl[3][j],2), [ex,a] = bnfisprincipal(K,I,3));
      require(ex==0*ex && idealhnf(K,I)==idealhnf(K,a), "ideal square");
      V = concat(V,[nfbasistoalg(K,a)])));
  apply(u -> Mod(u,K.pol), V)
};

places(K, primes) = {
  vector(#primes,j,
    my(P=primes[j], id=idealstar(K,idealpow(K,P,2*(P.e)+1),1,2));
    require(vecmax(id.cyc)==2 &&
            vecsum(id.cyc)-#id.cyc==1+if(P.p==2,(P.e)*(P.f),0),
            "local unit quotient");
    [P,id])
};

lc(K,Q,z) = {
  my(a, v = nfeltval(K,z,Q[1],&a), u = ideallog(K,a,Q[2]));
  Mod(concat([v%2], [u[j] | j<-[1..#u], Q[2].cyc[j]==2])~, 2)
};
localvec(K,L,z) = concat([lc(K,Q,z)|Q<-L]);
localmat(K,L,V) = cols([localvec(K,L,z)|z<-V]);
pairvec(K,L,a,b) = concat([concat(lc(K,Q,a),lc(K,Q,b))|Q<-L]);
paircols(K,L,V) = stack([pairmat(localmat(K,[Q],V))|Q<-L]);

\\ Algebraic witnesses. The conic entries are descending coefficient
\\ vectors in the first displayed field. The last two lists give c,u.
witness8() = {[
  x^10 + 10*x^8 + 34*x^6 - 2*x^5 + 44*x^4 - 8*x^3 + 17*x^2 - 2*x + 1,
  [1, 14*x^9 - x^8 + 138*x^7 - 13*x^6 + 458*x^5 - 78*x^4 + 566*x^3 - 174*x^2 + 194*x - 45],
  [
   [
    [[1, -1, 10, -9, 33, -29, 40, -36, 16, -5]/1,
     [-64, 20, -607, 197, -1861, 777, -1880, 1213, -252, 70]/1],
    [[3, 0, 29, 4, 95, 26, 120, 49, 51, 28]/2,
     [-6, 144, -30, 1379, 72, 4322, 241, 4480, -503, 311]/2]
   ]
  ]
]};
witness15() = {[
  x^12 - 2*x^11 + 11*x^10 - 22*x^9 + 44*x^8 - 88*x^7 + 77*x^6 - 154*x^5 + 55*x^4 - 110*x^3 + 11*x^2 - 24*x - 2,
  [1, 83714*x^11 - 351*x^10 + 922558*x^9 - 11961*x^8 + 3760348*x^7 - 63533*x^6 + 6961364*x^5 - 70568*x^4 + 5723124*x^3 + 105818*x^2 + 1698116*x + 134957, 2*x^11 - x^10 + 8*x^9 - 3*x^8 - 28*x^7 + 22*x^6 - 146*x^5 + 88*x^4 - 144*x^3 + 65*x^2 - 36*x - 1, 111678*x^11 - 27620*x^10 + 705352*x^9 - 11958*x^8 + 23406*x^7 + 918225*x^6 - 7354690*x^5 + 2229697*x^4 - 15352784*x^3 + 397089*x^2 - 8614624*x - 683797],
  [
   [
    [[33441786624, -42650610802, 309104540088, -460177960994, 850880768373, -1777759988613, 262341624539, -2889557014883, -1665236703029, -1666638052974, -1306504788070, -92694703712]/14,
     [-26775351, 124407254, -425616635, 1320437593, -2576447115, 4974325400, -7356172524, 7760988935, -9748311618, 4211849351, -4624609076, 341814744]/14],
    [[68406962, -102952802, 661369913, -1103260532, 2049935081, -4214361517, 1704458911, -6706452359, -1590811213, -3672426810, -1738072992, -113997469]/7,
     [822912, 885031, 175593, 7792984, -27013245, 24840567, -85433390, 35003812, -83838913, 20207601, -25239698, 2538400]/7],
    [[-52114976174, 272416477500, -862959373455, 2840289249637, -5382588531459, 10346500920233, -15719728523440, 14935256657448, -21207497428428, 6048356079374, -10215209442056, -846898674700]/406,
     [384354078, -930592684, 4342190676, -9831522341, 18179901138, -36237867044, 34748812820, -52824579764, 30328179354, -21006543546, 10613152136, 4275286134]/406]
   ],
   [
    [[-25, 39, -222, 384, -555, 1302, 28, 1701, 1383, 507, 834, -204]/14,
     [676, -2503, 10008, -25773, 54924, -91448, 135387, -125636, 137889, -48121, 31380, -2302]/406],
    [[6, -6, 46, -58, 122, -189, 119, -217, 15, -1, -12, 82]/14,
     [-356, 1371, -3763, 10768, -14437, 29477, -24122, 32732, -15877, 12930, -2354, 1318]/406],
    [[434478, -829472, 4623669, -9256976, 18295503, -37457442, 32850415, -66172342, 26197202, -47726096, 7858812, -10640144]/2,
     [-11355277, 26722725, -120195684, 254919231, -471495074, 902564519, -834725177, 1434766320, -646510615, 967252888, -181448626, 206369610]/58]
   ],
   [
    [[-397, -391, -930, -2754, 9943, -5550, 37951, -3140, 37035, -373, 9534, 776]/14,
     [20649346, -23079285, 49443612, -38076419, -349696580, 493120026, -1334670257, 1672400448, -1347118535, 1537132826, -417535308, 368232396]/406],
    [[530, -723, 3538, -5817, 5243, -14614, -3751, -12412, -8535, -2924, -2816, -188]/14,
     [-163039008, 306817876, -1043461835, 2017628110, -1889372802, 4001718917, -410011162, 1914789812, 1041890661, -767986363, 518175546, -386306492]/406],
    [[142439, -285754, 1538748, -3121919, 6157482, -12431828, 11130308, -21713497, 8873027, -15554419, 2635294, -3450310]/2,
     [4634533894348, -8424981881406, 46284289688861, -91205040328835, 173473443654665, -360772879411403, 299112428653803, -627090970336440, 233952329682970, -448087282813160, 70263175785352, -99678105098218]/58]
   ]
  ]
]};
half1() = {[[1, 487425517520377512227619401519398705571973274206, 862193993657962957266619722299541435671315077622, 940282766975538370838282210565249805926280339240, 23016475136151974482654424045730507177732119137, 85621141222422772735120659090555501547892446930],[1, 790341383791104925101207911279704144296677986603, 723549946627812438187706718904754284765142253826, 453900950468585535496756073442295229898825157806, 460907708624038476741981657766475236935211242493, 165288327071549091565837477472023880205015802663]]};
half25() = {[[1, 494973680923893984547543796716765129983500471670, 614794729466499231927975696727477226237763556646, 598440292575844458113123983697087275027408569448, 407049901284083522056026246394925220420373062065, 709990570996932716656783695969299445665703903482],[1, 644801092069414109798958711650654768096813892619, 873687896051841420821845584070180387688209754466, 700218102544348358268087114384116005186716334862, 982519132024871634645377236330062223714560136989, 323798772696532176806617711270262465866101484903]]};

field(i,h) = {
  my(G,b);
  if(i==8 || i==15,
    G = if(i==8,witness8()[1],witness15()[1]);
    b = Mod(if(i==8,1,-1)*(1+x^2/2),G),
    [G,b] = polredbest(h,1));
  require(polisirreducible(G) && poldegree(h)==poldegree(G) &&
          subst(h,x,b)==0, "root field");
  my(K=bnfinit(G,1));
  require(nfcertify(K)==[] && bnfcertify(K), "field certification");
  [K,b]
};

\\ A square root at P, correct to relative precision at least 48
\\ in the normalization v(2)=1. Only used on actual local squares.
root2(K,P,z,near=0) = {
  my(e=P.e, v=nfeltval(K,z,P), pi0=nfbasistoalg(K,P[2]));
  require(v%2==0 && nfeltval(K,pi0,P)==1, "local valuation");
  my(a=z/pi0^v, B=idealpow(K,P,6*e), H=idealstar(K,B,2));
  my(u=ideallog(K,a,H));
  my(b=prod(j=1,#u, nfbasistoalg(K,H.gen[j])^((u[j]+(u[j]%2)*H.cyc[j])/2)));
  b = nfbasistoalg(K,nfeltreduce(K,b,B));
  require(nfeltval(K,b^2-a,P)>=6*e, "initial local square root");
  for(j=1,5,
    b = nfbasistoalg(K,idealchinese(K,Mat([P,56*e]),[(b+a/b)/2])));
  b *= pi0^(v/2);
  require(nfeltval(K,b^2-z,P)>=v+50*e, "square root precision");
  if(near,
    if(nfeltval(K,b-1,P)<2*e,b=-b);
    require(nfeltval(K,b-1,P)>=2*e,"root near one"));
  b
};

\\ E with roots 0,-1,-t.
norm_input(K,t) = {
  my(g=minpoly(t));
  g /= content(g);
  if(abs(oddpart(pollead(g)))!=1,
    require(issquare(norm(t)), "reciprocal norm");
    g = polrecip(g));
  require(denominator(g,1)==1 && poldegree(g)==poldegree(K.pol) &&
          abs(oddpart(pollead(g)))==1,
          "odd integral generator");
  my(d=poldisc(g)/K.disc);
  require(d>0 && denominator(d)==1 && issquare(d),"index");
  if(oddpart(d)!=1,
    require(oddpart(d)==25 && poldegree(gcd(Mod(g,5),Mod(deriv(g),5)))==1 &&
            polcoef(g,0)%5==0 && polcoef(g,1)%5==0, "odd index exception"))
};

torsionE(K,Q,t) = {
  my(P=Q[1], D=pairvec(K,[Q],t,1), J=pairvec(K,[Q],-1,1-t));
  if(D==0*D,
    my(u=root2(K,P,t));
    require(nfeltval(K,1+u,P)<6*(P.e), "torsion precision");
    D = pairvec(K,[Q],u,1+u));
  my(T=cols([D,J]));
  require(matrank(T)==2, "local torsion rank");
  T
};

lastE(K,Q,t) = {
  my(P=Q[1], s=(t-1)/4);
  require((P.f)%2==0 && nfeltval(K,s,P)>=0, "extra half hypotheses");
  my(w=ffprimroot(nfmodpr(K,1,P))^((2^(P.f)-1)/3));
  my(a=Mod(nfmodprlift(K,w,P),K.pol));
  for(j=1,5,a=1-a^2);
  require(nfeltval(K,a^2+a-1,P)>=3*(P.e), "lift of residue root");
  pairvec(K,[Q],1+4*s*a,(1+2*a+4*s)/a)
};

\\ A point on d_i a^2-d_j b^2=c from norms in K(sqrt(delta)).
\\ Witness search uses exact square tests in the smaller field.
conic(K,D,N,i,j,c) = {
  my(k=bitxor(i-1,j-1)+1, di=D[i], dj=D[j], delta=D[k]);
  if(k==1,return([(1+c/di)/2,(1-c/di)/2]));
  my(G=K.pol, V=apply(z -> [Mod(Pol(z[1]),G),Mod(Pol(z[2]),G)],N[k-1]));
  V=concat(V,[[0,1]]);
  my(Y=varhigher("Y",x), R=nfroots(K,Y^2-dj/(di*delta)));
  require(#R==2,"class product");
  for(mask=0,2^#V-1,
    my(a=1,b=0);
    for(l=1,#V,if(bittest(mask,l-1),
      my([r,s]=V[l], u=a*r+delta*b*s);
      b=b*r+a*s; a=u));
    my(h=nfroots(K,Y^2-c/(di*(a^2-delta*b^2))));
    if(#h,return([a*h[1],b*h[1]/R[1]])));
  error("missing norm witness")
};

conics(K,t,D,N,r,s,allowed) = {
  my(w=1+bitxor(r-1,s-1), pairs=[[r,s],[r,w],[s,w]], v=[-1,-t,1-t]);
  vector(3,k,
    my([i,j]=pairs[k], [a,b]=conic(K,D,N,i,j,v[k]));
    require(D[i]*a^2-D[j]*b^2==v[k], "conic equation");
    for(l=1,2,
      my(z=if(l==1,D[i]*a^2,D[j]*b^2));
      if(z!=0,
        my(d=denominator(nfalgtobasis(K,z)));
        for(m=1,#allowed,d/=allowed[m]^valuation(d,allowed[m]));
        require(d==1,"conic denominators")));
    [a,b])
};

\\ Pairwise products in the order (01,02), (01,12).
products(C) = concat(C[1]+C[2],C[1]+C[3]);
triples() = [[1,2],[1,3],[2,3]];

\\ Case 15. Determine the possible global classes at the start.
sieve(K,t,D) = {
  my(ok=[1,1,1]);
  forprime(p=5,19,
    if(p!=5 && p!=11 && p!=19,next);
    my(PP=idealprimedec(K,p), u=[nfmodpr(K,t,P)|P<-PP]);
    for(k=2,4,
      my(a=vector(#PP,j,
        require(nfeltval(K,D[k],PP[j])==0,"sieve unit");
        nfmodpr(K,D[k],PP[j])));
      my(pos=vecmin([issquare(v)|v<-a]));
      for(r=0,p-1,
        if(kronecker(r,p)>=0 && kronecker(1+r,p)>=0 &&
           vecmin([issquare((r+u[j])*a[j])|j<-[1..#PP]]),pos=1));
      if(!pos,ok[k-1]=0)));
  require(ok==[0,0,0],"initial classes")
};

shift2(K,Q,D,cc) = {
  my(P=Q[1], R=[root2(K,P,z)|z<-D], pairs=triples());
  products(vector(3,k,
    my([i,j]=pairs[k],[a,b]=cc[k], z=R[i]*a-R[j]*b);
    require(nfeltval(K,z,P)+2*(P.e) <
            min(nfeltval(K,a,P),nfeltval(K,b,P))+48*(P.e), "shift precision");
    lc(K,Q,z)))
};

shiftreal(K,I,t,D,cc) = {
  my(pairs=triples(), H=K.pol, s=signbits(H,I,1-t));
  my(C=vector(3,k,
    my([i,j]=pairs[k],[a,b]=cc[k],v=signbits(H,I,D[i]*a^2-D[j]*b^2));
    vector(#I,l,if(v[l],1-signbits(H,I,b)[l],signbits(H,I,a)[l]))~));
  C[1]+C[3]+matdiagonal(Vec(s))*(C[1]+C[2])
};

shiftodd(K,P,D,cc) = {
  my(pairs=triples());
  products(vector(3,k,
    my([i,j]=pairs[k],a=cc[k][1]);
    [if(a==0,0,min(0,nfeltval(K,a,P)+nfeltval(K,D[i],P)/2))]~))
};

case15(K,I,t,L,T,target) = {
  my([G,D,N]=witness15(),P2=apply(Q->Q[1],L));
  D=apply(d->Mod(d,G),D);
  require(D[1]==1 && D[2]*D[3]==D[4], "class representatives");
  for(k=2,4,
    require(localvec(K,L,D[k])==0*localvec(K,L,1) &&
            signbits(G,I,D[k])==0*signbits(G,I,1), "local kernel");
    my(f=idealfactor(K,D[k]));
    for(j=1,matsize(f)[1],
      require(f[j,2]%2==0 && f[j,1].p==29,"representative support")));
  sieve(K,t,D);
  my(Po=concat(idealprimedec(K,7),idealprimedec(K,29)));
  my(V=basisS(K,concat(P2,Po)), B=cols([signbits(G,I,v)|v<-V]));
  my(R=matconcat([matdiagonal(Vec(signbits(G,I,1-t)))*B,B]));
  my(O=stack([pairmat(Mat([nfeltval(K,v,P)|v<-V]))|P<-Po]));
  my(M=Mod(matconcat([paircols(K,L,V),T; R,matrix(#I,4); O,matrix(2*#Po,4)]),2));
  my(lam=Mod(concat(target,Col(vector(#I+2*#Po))),2), count=0);
  require(matrank(M)==26 && rankgain(M,lam)==1,"conic comparison");
  forvec(v=[[1,4],[1,4]],
    my([r,s]=v,w=1+bitxor(r-1,s-1));
    if(r==1 && s==1,next);
    my(H=[D[r],D[s],D[w]], cc=conics(K,t,D,N,r,s,[2,7,29]));
    my(d=Mod(concat([concat([shift2(K,Q,H,cc)|Q<-L]),shiftreal(K,I,t,H,cc),
                     concat([shiftodd(K,P,H,cc)|P<-Po])]),2));
    require(rankgain(M,d)==1 && rankgain(M,d+lam)==1,"conic obstruction");
    count++);
  require(count==15,"kernel enumeration");
  print("   15 conic systems excluded in both steps")
};

\\ Case 8. Representatives of the required local cosets modulo 4E.
local8(K,Q,t,D,cc) = {
  my(P=Q[1], e=P.e, h=(1+root2(K,P,17,1))*(1+root2(K,P,1+16*t,1))/16);
  my(v=pairvec(K,[Q],D[1],D[2]), ref=pairvec(K,[Q],h,h+1), xs=[h]);
  require(nfeltval(K,h,P)==-2*e && nfeltval(K,t,P)==0,"abscissa");
  if(P.f==2,
    require(v==ref && lc(K,Q,t)!=0*lc(K,Q,1),"first torsion shift"),
    require(P.f==3,"second place");
    my(u=root2(K,P,t), b=root2(K,P,h*(h+1)*(h+t)));
    if(pairvec(K,[Q],u,u+1)!=v-ref,u=-u);
    require(nfeltval(K,u+1,P)<4*e && pairvec(K,[Q],u,u+1)==v-ref,
            "second torsion shift");
    xs=[((b-a*u*(u+1))/(h-u))^2-h-u-1-t|a<-[-1,1]]);
  my(S=List(), pairs=triples(), c=[-1,-t,1-t]);
  for(m=1,#xs,
    my(A=[xs[m],xs[m]+1,xs[m]+t]);
    for(k=1,3,require(abs(nfeltval(K,A[k],P))<=2*e,"root size"));
    my(R=vector(3,k,root2(K,P,A[k]/D[k])));
    forvec(vv=[[0,1],[0,1],[0,1]],
      my(U=vector(3,k,(-1)^vv[k]*R[k]));
      my(C=vector(3,k,
        my([i,j]=pairs[k],[a,b]=cc[k]);
        my(g=a*D[i]*U[i]-b*D[j]*U[j]-c[k]);
        require(min(nfeltval(K,a,P),nfeltval(K,b,P))>=-2*e &&
                nfeltval(K,g,P)<=10*e, "linear form precision");
        lc(K,Q,g)));
      listput(S,products(C))));
  Vec(S)
};

case8(K,t,L,V,eps,target) = {
  my([G,D,N]=witness8(), s=if(eps==1,1,2));
  require(K.r1==0 && vecsort([Q[1].f|Q<-L])==[2,3],"case 8 places");
  D=apply(d->Mod(d,G),D);
  require(D[1]==1 && abs(norm(D[2]))==1 &&
          denominator(nfalgtobasis(K,D[2]))==1, "unit representative");
  my(H=[D[2],D[s],D[3-s]], cc=conics(K,t,D,N,2,s,[2,5]));
  my(W=paircols(K,L,V), u=pairvec(K,L,H[1],H[2]));
  require(rankgain(W,u)==0,"global class");
  my(T=diagblocks([torsionE(K,Q,t)|Q<-L]));
  require(rankgain(T,u-target)==0,"torsion coset");
  my(P5=idealprimedec(K,5));
  for(k=1,3,for(j=1,2,
    for(q=1,#P5,
      if(nfeltval(K,t,P5[q])==0,
        require(nfeltval(K,cc[k][j],P5[q])>=0, "odd denominator")))));
  my(A=List(),B=List());
  for(k=1,#L,
    my(Z=local8(K,L[k],t,H,cc));
    listput(A,Z[1]);
    listput(B,cols([z-Z[1]|z<-Z])));
  my(M=matconcat([W,diagblocks(Vec(B))]));
  require(matrank(M)==18 && rankgain(M,concat(Vec(A)))==1,"affine obstruction");
  print("   Local conic comparison 18 -> 19")
};

elliptic(i,K,b,eps) = {
  my(mixed=(i-1)%4>=2, t=if(mixed,(b+eps)/(b-eps),b/(b-1)));
  norm_input(K,t);
  my(P2=idealprimedec(K,2),L=places(K,P2),I=intervals(K.pol));
  my(S=Set(concat([P2,factors(K,t),factors(K,1-t)])), V=basisS(K,S));
  my(A=localmat(K,L,V), W=paircols(K,L,V), T=diagblocks([torsionE(K,Q,t)|Q<-L]));
  my(m=if(vecmin([nfeltval(K,t,P)|P<-P2])<0,3,2), c=4^(m-1));
  require(!mixed || m==2, "starting exponent");
  for(k=1,#P2,require(nfeltval(K,c*t,P2[k])>=2*(P2[k].e),"dyadic bound"));
  my(target=pairvec(K,L,1+c*(1+t),1+c*t));
  if(i==11,
    require(target==0*target && m==2, "extra half");
    target=concat([lastE(K,Q,t)|Q<-L]));
  my(M=matconcat([W,T]),g=2*#L);
  if(#I,
    my(B=cols([signbits(K.pol,I,v)|v<-V]), R=matdiagonal(Vec(signbits(K.pol,I,1-t))));
    M=matconcat([M; matconcat([R*B,B,matrix(#I,g)])]));
  my(v=concat(target,Col(vector(#I))));
  my(e=rankgain(M,v), k=nullity(M));
  require(matrank(T)==g && k==if(i==15,6,2) && nullity(A)==if(i==15,2,0),
          "kernel dimensions");
  require(e==(i!=8),"local target");
  if(i==15,
    require(#S==#P2 && #P2==2, "support");
    for(l=1,#L,
      require(matrank(cols([pairvec(K,[L[l]],t,1),pairvec(K,[L[l]],-1,1-t)]))==2,
              "no local four-torsion")));
  if(i==4,
    my(roots=nfroots(K,varhigher("Y",x)^2-t));
    require(#roots==2 && matrank(cols([pairvec(K,L,roots[1],1+roots[1]),
                                       pairvec(K,L,-1,1-t)]))==2,
            "global four-torsion"),
    require(matrank(cols([pairvec(K,L,t,1),pairvec(K,L,-1,1-t)]))==2,
            "global two-torsion"));
  print("   eps ",eps,"  d ",#V,"  places ",#L,"  m ",m,"  kernel ",k,
        "  target gain ",e);
  if(i==8,case8(K,t,L,V,eps,target));
  if(i==15,case15(K,I,t,L,T,target))
};

\\ Jacobian cases. The order of real roots is certified for H itself.
realJ(H,a,V) = {
  my(I=intervals(H), inv=modreverse(a), n=#I);
  require(n>0 && n%2==0,"real branch points");
  my(k=sum(j=1,n,I[j][2]<0));
  cols(vector(#V,j,
    my(b=subst(lift(V[j]),x,inv), w=Vec(signbits(H,I,b)));
    my(s=concat([w[1..k],[vecsum(w)],w[k+1..n]]));
    concat([s[1]],vector(n/2,l,s[2*l]+s[2*l+1]))))
};

\\ A branch class from each proposed factor. No irreducibility of the
\\ local factors is assumed. The count of places gives the rank bound.
branches(K,H,a,L,p) = {
  my(n=160, f=x*H, Z=factorpadic(H,p,n)[,1]);
  my(U=[localvec(K,L,-a)]);
  for(j=1,#Z,
    my(h=liftall(Z[j]));
    if(poldegree(h)%2,h=x*h);
    my(k=divrem(f,h)[1], loss=valuation(polresultant(h,k),p));
    require(pollead(h)==1 && denominator(h,1)==1 &&
            valuation(f-h*k,p)>=n && n>2*loss, "local factor lift");
    my(v=subst(h-k,x,a));
    for(l=1,#L,
      my(P=L[l][1]);
      require(nfeltval(K,v,P)+2*(P.e)<(n-loss)*(P.e),"branch precision"));
    U=concat(U,[localvec(K,L,v)]));
  my(M=cols(U));
  require(matrank(M)==#L,"branch rank");
  M
};

oddJ(K,H,a,L,p,V) = {
  my(D);
  if(p==3,
    my(y2=subst(x*H,x,-21),v=valuation(y2,3));
    require(v%2==0 && kronecker(y2/3^v,3)==1,"local point at 3");
    D=cols([localvec(K,L,-a),localvec(K,L,-21-a)]);
    require(matrank(D)==#L,"local rank at 3"),
    D=branches(K,H,a,L,p));
  matker(D~)~*localmat(K,L,V)
};

\\ A half of the sum of (0,0) and one of the points above U=1/4.
halfJ(K,H,a,L,s) = {
  my(n=160, [c,u]=apply(v->Pol(v),if(s==1,half1(),half25())));
  my(l=polcoef(u,0)^2/polcoef(H,0), f=x*H);
  require(poldegree(c)==5 && poldegree(u)==5 &&
          pollead(c)==1 && pollead(u)==1 && denominator(c,1)==1 &&
          denominator(u,1)==1 && issquare(l) && valuation(l,2)==0, "half data");
  require(valuation(4*x*c^2-(4*x-1)*u^2-l*H,2)>=n,"half equation");
  my(D=concat([vector(5,j,8*x^j*c),vector(5,j,-2*(4*x-1)*x^(j-1)*u),[-H]]));
  my(J=matconcat(apply(z->Colrev(z,11),D)), r=valuation(matdet(J),2));
  require(r==60 && n>2*r && valuation(polresultant(u,f*(4*x-1)),2)<n-r,
          "half Hensel check");
  my(v=-subst(u,x,a));
  for(j=1,#L,
    my(P=L[j][1]);
    require(nfeltval(K,v,P)+2*(P.e)<(n-r)*(P.e),"half precision"));
  localvec(K,L,v)
};

jacobian(i,K,b,h,eps) = {
  my(s=if(i==13,4,subst(h,x,eps)), n=poldegree(h), p=if(i==13,3,5));
  my(a=if(i==13,s*b/(1-b),s*(eps+b)/(eps-b)));
  my(v=if(i==13,x/(x+s),eps*(x-s)/(x+s)));
  my(H=simplify((x+s)^n*subst(h,x,v)/s));
  require(issquare(s) && minpoly(a)==H && pollead(H)==1 &&
          denominator(H,1)==1 && poldegree(H)==poldegree(K.pol),"Jacobian model");
  my(ix=poldisc(x*H)/K.disc, po=if(i==12,[],idealprimedec(K,p)));
  require(ix>0 && denominator(ix)==1 && issquare(ix),"polynomial index");
  ix=oddpart(ix);
  require(ix==1 || (i!=12 && ix==p^valuation(ix,p)), "odd index support");
  my(P2=idealprimedec(K,2), V=basisS(K,concat(P2,po)), L=places(K,P2));
  my(B=realJ(H,a,V), A=localmat(K,L,V));
  if(#po,B=matconcat([B;oddJ(K,H,a,places(K,po),p,V)]));
  my(C=matker(B), W=A*C, T=branches(K,H,a,L,2));
  my(M=matconcat([W,T]), d=matsize(C)[2]);
  require(d==if(i==12,5,6) && matrank(W)==d && T[,1]!=0*T[,1] &&
          rankgain(W,T[,1])==0 &&
          matrank(M)==d+#L-1,"intersection with local torsion");
  my(tan=localvec(K,L,1+4*(trace(a)-a)));
  if(i==16,
    require(s==if(eps==1,1,25) && tan==T[,1] && polcoef(H,0)%2==1,
            "torsion tangent");
    tan=halfJ(K,H,a,L,s));
  require(rankgain(M,tan)==1,"Jacobian obstruction");
  print("   eps ",eps,"  d ",#V,"  C ",d,"  T ",#L,"  sum ",matrank(M),
        "  with target ",matrank(M)+1)
};

verify() = {
  require(lex(version()[1..3], [2,19,0]) >= 0, "PARI/GP 2.19.0 or newer required for bnfcertify");
  my(R=polynomials());
  for(i=1,#R,
    my([name,F]=R[i]);
    print(i,"  ",name);
    if(i==10,
      require(F==(4*x^2-3)*(4*x^4+x^2-1),"aligned factorization");
      print("   Long's aligned case"); next);
    my(h=factor_h(i,F), [K,b]=field(i,h));
    forstep(eps=1,if((i-1)%4<2,1,-1),-2,
      if(i==12 || i==13 || i==16,
        jacobian(i,K,b,h,eps),
        elliptic(i,K,b,eps))));
  print("All paired-six calculations verified.")
};

iferr(verify(), err, print(err); quit(1));
