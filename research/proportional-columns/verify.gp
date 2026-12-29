read("research/proportional-columns/fields.gp");

verify_family() = {
  my(count=0);
  require(lex(version()[1..3],[2,19,0])>=0,"PARI 2.19.0 or later required");
  forstep(n=3,19,2,forstep(m=1,n-1,2,
    if(gcd(n,m)>1,next);
    print("Odd edges ",n,"/",m);
    descent(odd_polynomial(n,m,-1,2),-1);
    count++;
    if(n<=9, forstep(s=-1,1,2,
      if(s==1 && (n*m)%3!=0,next);
      print("Odd pair with a corner ",n,"/",m,", sign ",s);
      descent(odd_polynomial(n,m,s,1),-1);
      count++
    ))
  ));
  for(n=3,10,for(m=1,n-1,
    if(gcd(n,m)>1 || (n-m)%2==0,next);
    print("Opposite-parity edges ",n,"/",m);
    descent(edge_polynomial(n,m),1);
    count++
  ));
  require(count==77,"incomplete field list");
  print("Certified ",count," fields.")
};

iferr(verify_family(), err, print(err); quit(1))
