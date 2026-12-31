\\ Rebuild the difficult tangent on the dual 65 cover, independent of stored GP binaries.
\\ Tested with PARI 2.17.3 and 2.19.1. Run from this directory with gp -fq -s256M sixty_five_from_d.gp.
default(nbthreads,1);default(realprecision,560);default(recover,0);
read("norm_tower.gp");
F=bnfinit(x^4-2*x^3-111654*x^2+50*x+3080298625);
cp=polcompositum(F.pol,x^2-2,1)[1];
H=nfinit(cp[1]);rr=cp[2];r0=cp[3];
towerStart([bnfinit(x),bnfinit(x^2-101),F,H],[0,Mod(0,x^2-101),nfroots(F,varhigher("Y",x)^2-101)[2],rr],[0,Mod(x,x^2-101),Mod(x-nfgaloisconj(F)[3],F.pol),r0]);
f2h(t)=embed(4,t);
\\ The only hard-conic input is D from the dual test. B is conjugate to theta.
aa=(59130790680-986722*rr-1149516*rr^2-627*rr^3)/4631577635;
bb=(1+aa)/(1-aa);
U=(16+63*aa)*(16+63*bb)*(bb-aa)/(aa-1)^2;
R=2*U*(r0-1);
ensure((1-aa^2)^2-2*8257/3713*aa*(1-aa^2)-4*aa^2==0);
elt65(v)=sum(j=1,8,v[j]*aa^((j-1)%4)*r0^((j-1)\4));
D65=[-2098777,-1679443,1706706,378726,-2477043,-2683332,2174084,493829];
Dn=elt65(D65)/1105;
theta65=down(4,-Dn/R);
Bg=f2h(theta65[1])-r0*f2h(theta65[2]);
Gg=Dn*Bg;D0=down(4,Dn)[1];D1=down(4,Dn)[2];G1a=down(4,Gg)[2];
rD=Mod((-3905*x^3+666496*x^2+198830074*x-35138470425)/55134859,F.pol);
ensure(subnorm(4,Dn)==-221*rD^2);
TG=D1/G1a;
fold65(P)={
 my(x1=P[2]/rD,x0=(P[1]-D0*x1)/D1,y0=P[3]/G1a,an=f2h(x0)+f2h(x1)*r0,bn=f2h(y0));
 my(T=Dn*(an^2-Bg*bn^2));ensure(down(4,T)[2]==0);
 [down(4,T)[1],an,bn]
};
\\ The first transfer uses the sub-conic obtained by setting its fourth coordinate to zero.
\\ GP 2.19 uses a different choice of finite field square roots.
pick65(old,new)={if(version()[2]>=19,setrand(new);towerRootMask=new,setrand(old);towerRootMask=0)};
pick65(15,32);
Q3=redbal(F,concat(solve3(3,Mod(-221,F.pol),TG),[1]),[1,221,-TG]);
ensure(Q3[1]^2+221*Q3[2]^2==TG*Q3[3]^2);
K0=fold65(Q3);T0=K0[1];
print("First transfer verified");
pick65(132,48);
W0=redbal(F,concat(solve3(3,T0,subnorm(4,Bg)),[1]),[1,-T0,-subnorm(4,Bg)]);
ensure(W0[1]^2-T0*W0[2]^2==subnorm(4,Bg)*W0[3]^2);
print("Norm transfer verified");
\\ Cache rational factors before factoring products of several large ideals.
addprimes(select(p->p>1,Vec(factor(norm(T0))[,1])));
addprimes(select(p->p>1,Vec(factor(norm(down(4,Bg)[1]+W0[1]/W0[3]))[,1])));
get4(sign) = {
 my(c=down(4,Bg)[1]+sign*W0[1]/W0[3],W=sign*W0/W0[3]);

 my(q=solve4(3,T0,c,2*T0));

 ensure(q[1]^2-T0*q[2]^2==c*(q[3]^2-2*T0*q[4]^2));
 my(u=quot2(f2h(T0),r0*f2h(q[1]),r0*f2h(q[2]),f2h(q[3]),r0*f2h(q[4])));
 ensure(u[1]^2-f2h(T0)*u[2]^2==2*f2h(c));
 my(w=quot2(f2h(T0),Bg+f2h(W[1]),f2h(W[2]),u[1],u[2]));
 ensure(w[1]^2-f2h(T0)*w[2]^2==Bg);
 my(z=quot2(Dn,w[1],K0[2]*w[2],1,K0[3]*w[2]));
 ensure(z[1]^2-Dn*z[2]^2==Bg);


 my(b=redbal(H,concat(z,[1]),[1,-Dn,-Bg]));
 ensure(b[3]!=0 && b[1]^2-Dn*b[2]^2==Bg*b[3]^2); b
};
pick65(3,1);T65=get4(1);
print("Verified exact point in powers of a times (1, sqrt(2))");
A65=Mat(vector(8,j,Vecrev(lift(aa^((j-1)%4)*r0^((j-1)\4)),8)~))^-1;
print(apply(z->A65*Vecrev(lift(z),8)~,T65));
