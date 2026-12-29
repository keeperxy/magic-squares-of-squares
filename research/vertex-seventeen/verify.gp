\\ The real quadratic descent at denominator 17. See README.md.
\\ Run with gp -fq -s 256M research/vertex-seventeen/verify.gp
default(recover,0);
read("research/prime-vertices/descent.gp");
initfield(161,769,2405,17);
require(#PF==10&&#PK==14&&#GF==12&&#G==18,"place and generator counts");
require((325+12*w)^2==177905*(161+240*alpha)/289,"reference at 8/15");
descent(1,0);
descent(177905,8/15);
print("All checks passed.");
quit(0);
