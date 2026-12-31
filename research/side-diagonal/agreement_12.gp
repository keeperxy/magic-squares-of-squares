\\ Size comparisons in the two-side agreement proof.
default(realprecision, 70);
verify(test, label) = if(!test, error(label));
verify(37*65+6 < 69^2, "discriminant");
verify(261*240*14*5632^13 < 2^(14*13), "first row");
verify(15*5632 < 14*2^14, "monotonicity");
verify(14*14/(13-11/3) == 21, "gcd exponent");
verify(4*(2+log(8)/(20*log(7)))/3 < 3, "prime contributions");
verify(log(2^22*12) < 18, "first height");
verify(log(2^11*(3+2*sqrt(2)))/2 < 5, "second height");
verify(log(1+sqrt(2)) < 89/100, "unit height");
constYu = (32*exp(1))^8*3^(3/2)*log(12)*log(4);
verify(constYu < 6*10^16, "three logarithms");
verify(2*6*10^16*2^22/log(2^22)*18*5*89/100 < 3*10^24, "coefficient");
verify(3*10^24*log(4*10^27) < 10^27, "logarithm bound");
print("agreement of the sides size bounds verified");
