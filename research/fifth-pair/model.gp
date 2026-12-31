\\ Shared degree-18 model. Run the two certificates from the repository root.
default(nbthreads, 1);
default(recover, 0);
default(factor_proven, 1);

requirefact(ok, msg) = if(!ok, error(msg));
d5 = x^2-2;
u5 = x^2+2;
w5 = Mod(w,w^2-2);
Z5 = subst(lift((1+w5)*(x+w5)^10),w,0);
H5 = (2*d5^10+Z5^2)/u5;
R5 = (H5-d5^9)/2;
f = (H5+d5^9)/4;
requirefact(type(f)=="t_POL" && poldegree(f)==18 && pollead(f)==1, "model");
requirefact(denominator(f)==1 && polcoef(f,0)==256, "coefficients");
requirefact(4*u5*f==Z5^2+d5^9*(3*x^2-2), "square identity");
requirefact(R5==x^18*subst(f,x,2/x)/2^8, "reciprocal identity");
