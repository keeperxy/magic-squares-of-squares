\\ Check the numerical estimates in one-change.md.
default(realprecision,100)
check(b) = if(!b,error("one-change inequality"))
{
  check(2*sqrt(6)+2*sqrt(2)<8);
  check(37*65+6<69^2);
  check((69+4*8*6)*240*14*(5632*16)^13 < (9*2^15)^13);
  check(15*(5632*16) < 14*9*2^15);
  check((5/2)^3 < 2^4);
  check(15*14+1/3 < 23*(29/3-1/4));
  check(15*15+1/3 < 23*(14-11/3-1/4));
  check(5*2^23 < 2*68^4);
  check(log(2^23)+log(16)<19);
  check((log(67)+log(3+2*sqrt(2)))/2<4);
  check(log(1+sqrt(2))<89/100);
  check((32*exp(1))^8*3^(3/2)*log(12)*log(4)<6*10^16);
  check(5/2*6*10^16*2^23/log(2^23)*19*4*89/100<6*10^24);
  check(10^27/log(4*10^27)>6*10^24);
  check(2*10^27/log(7)+2<10^29);
  check(5*263*log(2)/log(7)+2<480);
  print("one-change bounds verified");
}
