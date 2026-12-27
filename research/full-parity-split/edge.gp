\\ AI-generated, unrefereed. See edge.md. PARI/GP 2.19.1, exact arithmetic.
\\ Run with gp -fq -s 256M research/full-parity-split/edge.gp

grid(c) = {
  my(s=x+y-1, t=x*y+s, d=s*x*y, k=c*t^2-(x-1)^2);
  (4*d*(k^2-4*d)^2-k^2*(x+y)^2*(4*s-(x-y)^2)*(x-1)^2*(y-1)^2)/t^2;
}

\\ Lift the selected monic factor of z^8 f(1/z,y) through z^7.
branch(f,h) = {
  my(a=vector(8), b=vector(8), e, r);
  a[1]=h/pollead(h);
  b[1]=polcoef(f,8,x)/a[1];
  r=lift(1/Mod(b[1],a[1]));
  for(j=2,8,
    e=polcoef(f,9-j,x)-sum(i=2,j-1,a[i]*b[j-i+1]);
    a[j]=(e*r)%a[1];
    b[j]=(e-a[j]*b[1])/a[1];
  );
  for(j=1,8,
    if(type(a[j])=="t_RFRAC" || type(b[j])=="t_RFRAC",error("factor"));
    if(polcoef(f,9-j,x)!=sum(i=1,j,a[i]*b[j-i+1]),error("lift"));
  );
  a;
}

\\ Columns are the remainders of 1,y,...,y^8 modulo this monic lift.
\\ Row 1+i*d+j reads the coefficient of z^i y^j.
remainders(h) = {
  my(d=poldegree(h[1]), m=matrix(9,8), w);
  m[1,1]=1;
  for(i=2,9,
    for(j=1,8,
      w=m[i-1,j]*y-sum(k=1,j-1,h[k+1]*polcoef(m[i-1,j-k],d-1,y));
      m[i,j]=w%h[1];
    );
  );
  matrix(8*d,9,i,j,polcoef(m[j,(i-1)\d+1],(i-1)%d,y));
}

column(a,i,j,d) = {
  if(i==0,return(vector(8*d)));
  concat(vector(d*(8-i)),Vec(a[1..d*i,j+1]));
}

\\ The output polynomials have integral values at both denominator primes.
integralspace(g) = {
  my(a,b,idx=[],v,r,s,i,j);
  a=remainders(branch(g,(3*(y+1)^2-1)^2));
  b=remainders(branch(substvec(g,[x,y],[y,x]),4*9*y*(y+1)^4+(y-1)^2));
  for(i=0,8,for(j=0,8,if(i!=8 || j!=7,idx=concat(idx,[[i,j]]))));
  v=Mat(vector(#idx,n,i=idx[n][1];j=idx[n][2];concat(column(a,i,j,4),column(b,j,i,5))~));
  r=matkerint(v);
  if(v*r!=0 || denominator(r)!=1,error("integrality matrix"));
  vector(#idx,n,x^idx[n][1]*y^idx[n][2])*r;
}

\\ Enumerate the local possibilities for (x,y) at an inert prime.
\\ Each table entry is a list of [R,A] with A^2+B^2=1, step 2AB.
localpairs(q) = {
  my(roots=vector(q,i,[]), pairs=[], half=lift(1/Mod(2,q)), tab);
  my(a,b,c,d,p1,p2,tt,uu,w);
  for(i=0,q-1,roots[1+i^2%q]=concat(roots[1+i^2%q],[i]));
  for(eps=0,1,
    tab=vector(q,i,[]);
    for(A=0,q-1,
      if((#roots[1+(1+A)*half%q]==0)!=eps,next);
      for(B=0,q-1,
        if((A^2+B^2-1)%q,next);
        w=1+(2*A*B)%q;
        tab[w]=concat(tab[w],[[ (2*A^2-1)%q,A ]]);
      );
    );
    for(i=0,q-1,for(j=0,q-1,
      if(!#tab[i+1] || !#tab[j+1] || !#tab[1+(i+j)%q] || !#tab[1+(i-j)%q],next);
      foreach(tab[i+1],a,foreach(tab[j+1],b,
        foreach(tab[1+(i+j)%q],c,foreach(tab[1+(i-j)%q],d,
          if(!#roots[1+(2*a[1]+c[1]+d[1])%q] || !#roots[1+(2*a[1]-c[1]-d[1])%q],next);
          foreach(roots[1+(a[1]+(c[1]-d[1])*half)%q],p1,
            foreach(roots[1+(a[1]-(c[1]-d[1])*half)%q],p2,
              tt=(a[2]+(p1+p2)*half)%q;
              if(!tt || (tt^2*(a[1]+b[1]+c[1])-3)%q,next);
              uu=(p1-p2)*half;
              pairs=setunion(pairs,[lift([a[2]-uu,a[2]+uu]/Mod(tt,q))]);
            );
          );
        ));
      ));
    ));
  );
  pairs;
}

\\ Bound the value in the open square 0<x,y<2 using shifted coefficients.
reducebasis(v) = {
  my(a=matrix(81,#v),w,h);
  for(k=1,#v,
    w=substvec(v[k],[x,y],[1+x,1+y]);
    for(i=0,8,for(j=0,8,a[1+9*i+j,k]=polcoef(polcoef(w,i,x),j,y)));
  );
  h=qflll(a);
  if(denominator(h)!=1,error("basis"));
  v*h;
}

valuebound(f) = {
  my(w=substvec(f,[x,y],[1+x,1+y]));
  sum(i=0,8,sum(j=0,8,abs(polcoef(polcoef(w,i,x),j,y))));
}

proof() = {
  my(g=grid(3),v,rr,u,a,h,q,primes=[11,67,71,79,163,23,31,59,83,43,107,179,211,547]);
  my(extra=[43,12,12;107,100,44;179,116,171;211,84,65;23,14,14], modulus=prod(i=1,#primes,primes[i]));
  my(f1,f2,res,expected);
  if(subst(grid(4),y,3*(1-x)/(2*(1+x)))*(1+x)^6!=-108*x^3*(x-1)^4*(2*x-1)^3,error("level four"));
  if(polcoef(g,8,x)!=(3*(y+1)^2-1)^2*(36*y^3+72*y^2+12*y+1),error("first leading coefficient"));
  if(polcoef(g,8,y)!=9*(x+1)^2*(36*x*(x+1)^4+(x-1)^2),error("second leading coefficient"));
  v=integralspace(g);
  rr=Mat([substvec(v,[x,y],[0,2])~,substvec(v,[x,y],[2,0])~,substvec(v,[x,y],[1/2,1/2])~])~;
  u=reducebasis(v*matkerint(rr));
  for(k=1,5,
    q=extra[k,1];
    a=substvec(u,[x,y],[extra[k,2],extra[k,3]])%q;
    h=matkerint(Mat(concat(a,[q])));
    u=reducebasis(u*h[1..#u,]);
  );
  f1=u[1]; f2=u[2];
  if(denominator([f1,f2])!=1,error("integer coefficients"));
  print("Bounds ",[valuebound(f1),valuebound(f2)]," versus ",modulus);
  if(max(valuebound(f1),valuebound(f2))>=modulus,error("bound"));
  foreach(primes,p,
    if(!isprime(p) || p%4!=3,error("inert prime"));
    a=localpairs(p);
    print(p," ",a);
    foreach(a,t,if(substvec([f1,f2],[x,y],t)%p!=[0,0],error("local residue")));
  );
  res=gcd(polresultant(g,f1,y),polresultant(g,f2,y));
  expected=(x-2)^2*x^2*(2*x-1)*(36*x*(x+1)^4+(x-1)^2)^8;
  if(!res || res*pollead(expected)!=expected*pollead(res),error("elimination"));
  print("Verified");
}
proof();
quit
