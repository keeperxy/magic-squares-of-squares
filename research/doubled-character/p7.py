"""Reproduce the rational polynomial calculation in Section 4 of sextic.md."""

from sympy import Matrix, Poly, Rational, S, cancel, symbols


x, z = symbols("x z")
q = Rational(3, 2)
f = x**6 + 2*x**4 - 4*x**3 + 9*x**2 - 4*x + 4


def sqrt_series(polynomial, initial, degree):
    coefficients = [initial]
    for j in range(1, degree + 1):
        previous = sum(coefficients[k]*coefficients[j-k] for k in range(1, j))
        coefficients.append((polynomial.nth(j) - previous)/(2*initial))
    return sum(value*z**i for i, value in enumerate(coefficients))


def residue(value, modulus=343):
    numerator, denominator = value.as_numer_denom()
    return int(numerator) * pow(int(denominator), -1, modulus) % modulus


at_base = sqrt_series(Poly(f.subs(x, q+z), z), Rational(41, 8), 6)
at_infinity = sqrt_series(Poly((f.subs(x, 1/z)*z**6).expand(), z), S.One, 9)
print("Expansion at infinity", at_infinity)

basis = []
for i in range(7):
    part = sum(at_infinity.coeff(z, j)*x**(3+i-j) for j in range(4+i))
    local = Poly(part.subs(x, q+z) + (q+z)**i*at_base, z)
    basis.append((part, local))
matrix = Matrix([[local.nth(j) for _, local in basis] for j in range(6)])
coefficients = matrix.nullspace()[0]
b = sum(value*x**j for j, value in enumerate(coefficients))
a = sum(value*basis[j][0] for j, value in enumerate(coefficients))
quotient = cancel((a*a - b*b*f)/(x-q)**6).subs(x, z+q).expand()

print("Determinant mod 7", residue(matrix[:, :6].det(), 7))
print("b mod 343", coefficients.T.applyfunc(residue))
print("b(q) mod 7", residue(b.subs(x, q), 7))
print("Quotient mod 343", [residue(quotient.coeff(z, j)) for j in range(3)])

d, e = [residue(quotient.coeff(z, j)/quotient.coeff(z, 2)) for j in range(2)]
sums = [2, -e]
for i in range(2, 5):
    sums.append((-e*sums[-1] - d*sums[-2]) % 343)
print("Power sums mod 343", [value % 343 for value in sums[1:]])

components = []
for numerator in [1, q+z]:
    series = (numerator/at_base).series(z, 0, 4).removeO().expand()
    print("Differential mod 343", [residue(series.coeff(z, j)) for j in range(4)])
    component = sum(residue(series.coeff(z, j-1)/j)*sums[j] for j in range(1, 5))
    components.append(component % 343)
print("-log W mod 343", tuple(components))
