"""Check the signed quartics in quartic.md. AI-generated and unrefereed, 2026-12-27."""

from itertools import product

from sympy import Matrix, Poly, Rational, diag, expand, symbols

X, Y, U = symbols("X Y U")
x = (X**2 + X**-2) / 2
y = (Y**2 + Y**-2) / 2
light = Matrix([[1, -X**2], [-X**2, 1]])
heavy = Matrix([[Y**2, (1 + Y**4) / 2], [(1 + Y**4) / 2, Y**2]])
corners = Matrix.eye(2)
edges = Matrix([[1, 1], [1, -1]])
mixed = (Matrix([[1, 0], [1, 1]]), Matrix([[0, 1], [1, -1]]))


def require(condition):
    if not condition:
        raise ArithmeticError("Quartic calculation failed")


def verify_heavy(name, T, K, A, B, C, roots):
    a0, b0, a1, b1 = Matrix([[1, Y**2], [Y**2, 1]]) * K
    require(expand(A - 4*a0*a1) == 0 and expand(C - 4*b0*b1) == 0)
    W = symbols("W")
    delta = (X/Y)**2 * (1-Y**4)**2
    require(expand((A*W**2 + B*W + C)/4 -
                   (a0*W + b0)*(a1*W + b1) + delta*W) == 0)
    require(expand(a1**2*C - a1*b1*B + b1**2*A - 4*delta*a1*b1) == 0)
    counts = []
    for j, lam in enumerate(roots):
        gamma = T[1-j, 0] + T[1-j, 1]/lam
        lead = -gamma if j == 0 else -1/(gamma*lam)
        require(abs(gamma) == (2 if name == "corners" else 1))
        require(abs(lead) in (Rational(1, 2), 1, 2))
        classes = 4 if lam == 1 else 2 if lam == -1 else 1
        counts.append(classes if lam == 1 and abs(lead) != 1 else 2 * classes)
    if name == "mixed":
        require(counts in ([4, 2], [8, 2]))
        require(abs(a1.subs({X: 0, Y: 0})/b0.subs({X: 0, Y: 0})) == 2)
        require(Poly(b1 - 1 - Y**2 - X**2*Y**2, X, Y, modulus=2).is_zero)
        require(Poly(a0 - 1 - X**2 - X**2*Y**2, X, Y, modulus=2).is_zero)
    else:
        require(sorted(counts) == ([4, 4] if name == "corners" else [4, 8]))
        scale = T[0, 0]
        sigma, tau = T[0, 1]/scale, T[1, 0]/scale
        plus, minus = 1 + tau*Y**2, 1 - tau*Y**2
        require(expand(a0 - scale*(plus - sigma*X**2*minus)) == 0)
        require(expand(b0 - scale*(sigma*minus - X**2*plus)) == 0)
        require(expand(a1 - scale*tau*(plus + sigma*X**2*minus)) == 0)
        require(expand(b1 - scale*tau*(-sigma*minus - X**2*plus)) == 0)


def verify(name, first, second):
    count = 0
    for a, b, c, d in product((1, -1), repeat=4):
        T = diag(c, d) * second * first.inv() * diag(a, b)
        K = T * light
        form = 4 * K.T * heavy * K
        A = expand(form[0, 0])
        B = expand(2 * form[0, 1] - 4 * (X / Y)**2 * (1 - Y**4)**2)
        C = expand(form[1, 1])
        if name == "mixed":
            delta = (1 + a*b*x - c*d*y)**2 + 4*(1 + a*b*x)*(1 - c*d*y)
        else:
            delta = 4*x**2 + y**2 - 1 if name == "corners" else 4*y**2 + x**2 - 1
            base = 2 * Y**2 * (1 + X**4)
            part = c*d * (1 + Y**4) * (1 - X**4)
            multiplier = 4 if name == "corners" else 1
            require(expand(A - multiplier*(base + part)) == 0)
            require(expand(C - multiplier*(base - part)) == 0)
        factor = 8 * X**2 * (1 - Y**4) / first.det()
        require(expand(B**2 - 4*A*C - factor**2 * delta) == 0)
        roots = [-T[i, 1] / T[i, 0] for i in range(2)]
        verify_heavy(name, T, K, A, B, C, roots)
        magnitudes = [1, Rational(1, 2)] if name == "mixed" else [1, 1]
        require(list(map(abs, roots)) == magnitudes)
        require(abs(roots[0] - roots[1]) in (Rational(1, 2), 2))
        if name == "mixed":
            require(roots[0] * roots[1] == Rational(1, 2))
        for index, polynomial in enumerate((A, B, C)):
            terms = expand(polynomial.subs(X, U*Y)).as_poly(U, Y)
            require(terms.domain.is_ZZ)
            require(all(i <= 4 and j <= 8 for i, j in terms.monoms()))
            if index != 1:
                require(abs(terms.coeff_monomial(1)) in (1, 4, 8))
        count += 1
    print(name, "signed quartics", count)


if __name__ == "__main__":
    verify("corners", corners, edges)
    verify("edges", edges, corners)
    verify("mixed", *mixed)
