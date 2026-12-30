"""Inhomogeneous aligned-square tests, using two checked conic points."""

from collections import Counter
from math import gcd, isqrt, prod

from aligned_matrix import character, dimension, factors, require, unit
from joint_aligned import four_norm_matrix, odd_support, triples


class Twist:
    """The orientation and local characters of a single norm representative."""

    def __init__(self, A, B, n, lam, sign, point):
        self.n, self.lam = n, lam
        self.h = -4*A*B + sign*n*n
        self.d = 5*n*n - 8*sign*A*B
        self.delta = D = prod(odd_support(self.d))
        self.f = isqrt(self.d//D)
        require(self.f**2 * D == self.d)
        self.a, self.b, c = a, b, c = point
        require(a*a - b*b*D == lam*c*c and gcd(a, b, c) == 1)
        require(lam % 8 == 1 and D % 8 == 5)
        orient = prod(q for q in factors(lam) if (a*n*self.f - b*self.h) % q == 0)
        self.e = e = 2 if c % 2 == 0 else 1
        require((a-b) % e == 0 and c % (2*e) == e)
        # Cube in the basis 1, omega, where omega**2 = omega + (D-1)/4.
        u, v = (a-b)*orient//e, 2*b*orient//e
        t = (D-1)//4
        U, V = u*u+t*v*v, 2*u*v+v*v
        h0, h1 = u*U+t*v*V, u*V+v*U+v*V
        require(h0 % 2 and h1 % 4 == 0)
        self.scale = orient * (-1 if h0 % 4 == 3 else 1)

    def chi(self, p, root=None):
        """Character of the unit part, using the other component at zero."""
        if root is None:
            root = next(r for r in range(p) if (r*r-self.delta) % p == 0)
        require((root*root-self.delta) % p == 0)
        val = self.a + self.b*root
        bit = character(unit(self.scale, p)*self.e, p)
        if val % p:
            return bit ^ character(val, p)
        return bit ^ character(self.a-self.b*root, p) ^ character(unit(self.lam, p), p)

    def at_J(self, q):
        return self.chi(q, -self.h*pow(self.n*self.f, -1, q))


def affine(A, B, n, lam, points):
    J = B*B - A*A
    require(A*A+B*B == n*n and gcd(A, B) == 1 and J % lam == 0)
    P = odd_support(n)
    S = odd_support(J//lam)
    twists = [Twist(A, B, n, lam, sign, pt) for sign, pt in zip((1, -1), points)]
    base = P + S
    columns = []
    for f in twists:
        block = []
        for p, k in factors(f.d).items():
            if k % 2:
                block.append(p)
            elif k % 4 == 2:
                if not character(f.delta, p):
                    if character(lam, p):
                        return "split"
                    block.append(p)
                elif character(lam, p):
                    block.append(p)
        columns.append(block)
    width = len(base) + sum(map(len, columns))
    labels = [dict(zip(base, range(len(base)))) for _ in twists]
    for i, block in enumerate(columns):
        offset = len(base) + sum(map(len, columns[:i]))
        labels[i].update({p: j for j, p in enumerate(block, offset)})
    rows = []

    def add(indices, bit=0):
        row = [0]*(width+1)
        for i in indices:
            row[i] ^= 1
        row[-1] = bit
        rows.append(row)

    def consistent():
        return dimension(rows) == dimension([r[:-1] for r in rows]) + 1

    def terms(i, p):
        return [col for r, col in labels[i].items() if r != p and character(r, p)]

    def bit_if(p, active):
        return [base.index(p)] if active else []

    for i, f in enumerate(twists):
        for p in columns[i]:
            col = labels[i][p]
            if f.delta % p == 0:
                coeff = character(unit(f.d, p), p)
            elif character(f.delta, p):
                add([col], 1)
                continue
            else:
                fourth = pow(unit(f.d, p), (p-1)//4, p)
                require(fourth in (1, p-1))
                coeff = character(2*J*n, p) ^ int(fourth != 1)
            add(terms(i, p) + ([col] if coeff else []), f.chi(p))
    if not consistent():
        return "discriminants"

    for p in P:
        for i, f in enumerate(twists):
            coeff = character(unit(n, p)*(B+(-1)**i*A), p)
            add(terms(i, p) + bit_if(p, coeff), f.chi(p))
    if not consistent():
        return "n"

    fp, fm = twists
    for q in factors(J):
        if q in S and q % 4 == 1:
            for i, f in enumerate(twists):
                coeff = character(2*unit(J, q)*f.h*unit(lam, q), q)
                add(terms(i, q) + bit_if(q, coeff), f.at_J(q))
        elif q in S or not character(3, q):
            add(terms(0, q) + terms(1, q) + bit_if(q, character(3, q)),
                fp.at_J(q) ^ fm.at_J(q))
    if not consistent():
        return "J"

    for p in factors(n):
        axis = [base.index(q) for q in S if character(q, p)]
        if p % 8 == 1 or p in P:
            add(axis + bit_if(p, p % 8 == 5))
        if p not in P:
            add(terms(0, p) + terms(1, p) + axis, fp.chi(p) ^ fm.chi(p))
    return "survives" if consistent() else "axis"


# n, lambda and two primitive points a^2 - Delta b^2 = lambda c^2.
CONICS = [
    (125, -1679, (-3365, 24, 77), (1599, -8, 55)),
    (149, -191, (-145, 9, 2), (-967, 9, 134)),
    (505, -239, (43, 3, 10), (-9495, 11, 818)),
    (509, -239, (-8457, 17, 1498), (-431, 12, -31)),
    (697, -71759, (10421, 33, 254), (-183, -32, 17)),
    (701, -911, (18433, 12, 479), (-213, 20, 139)),
    (1201, 1249, (3891, 1, 82), (-11433, 4, -79)),
    (1301, 1249, (68073, -20, 911), (13791, -1, 382)),
    (1325, -1871, (2883, 5, -454), (-20595, -16, -139)),
    (1601, -1679, (-56733, 17, 682), (2407, -12, 7)),
    (2197, -29039, (184967, 72, -2353), (12867, -4, 13)),
    (2561, -3119, (42321, -8, -599), (399, 32, -151)),
    (3005, 241, (15093, -4, 85), (-43779, 5, -226)),
    (3833, 268369, (1553, -12, -1), (-3766341, -124, 6773)),
    (3929, 2161, (599397, 52, 3973), (21767, -9, -410)),
    (3985, -155711, (-2145, 16, -1), (522195, 289, -5506)),
    (4001, -3119, (86169, -19, 1994), (-399499, 39, -334)),
    (4705, 4801, (413943, 13, -5650), (-33895, -39, 158)),
    (4913, -146879, (-546577, -231, 34), (118557, 17, -322)),
    (5645, 28129, (-654285, -52, 3403), (534047, -24, -2095)),
    (6037, 186001, (2314819, 3, 5366), (1151793, -136, 727)),
    (6197, -200399, (-1057689, -199, 1646), (862127, 111, 4162)),
    (6353, -191, (-18731, 9, -3938), (141, -5, -1378)),
    (6725, -3008639, (-2228031, 305, -626), (5592485, -456, 4037)),
    (7241, 6529, (-895911, -53, 5198), (-17451, 1, -22)),
    (7457, -49151, (43181, 192, 173), (83831, -129, -926)),
    (7673, -505391, (612317, -396, -307), (898983, -44, -631)),
    (7765, -10799, (915087, -65, -11338), (-477315, 56, -1013)),
    (8033, -1504031, (-539379, -292, 971), (6318477, 596, 2741)),
    (8077, 541441, (-8251367, 369, 5782), (-4539201, -236, 2951)),
    (8233, 86641, (-601167, 13, -1982), (1886963, 72, 2827)),
    (8317, -214751, (335129, 261, -1718), (-12083, 21, -926)),
    (8941, -12479, (1283609, -63, -9566), (41743, 9, -698)),
    (9281, 241, (945, 4, -17), (90247, 3, -3122)),
    (9349, 5281, (440897, 24, -3887), (-1348031, 33, -14314)),
    (9433, 769, (13227, -1, 274), (468117, 16, 5269)),
    (9445, 8209, (-493683, -19, 3730), (1092825, -44, -4439)),
    (9505, -12191, (-848405, 39, 5138), (-273, -1, 10)),
    (9529, 11569, (-62623, -15, 346), (259967, -3, -2314)),
]


def verify():
    data = iter(CONICS)
    counts, survivors = Counter(), []
    for A, B, n in sorted(triples(10000), key=lambda t: t[2]):
        cols, rows = four_norm_matrix(A, B, n)
        k = dimension(rows)
        if k == 0:
            continue
        key, lam, plus, minus = next(data)
        require(n == key and k == 1 and lam != 1)
        bits = [int(lam % q == 0) for q in cols]
        require(lam == prod(q if q % 4 == 1 else -q for q, bit in zip(cols, bits) if bit))
        require(all(sum(a*b for a, b in zip(row, bits)) % 2 == 0 for row in rows))
        result = affine(A, B, n, lam, [plus, minus])
        counts[result] += 1
        if result == "survives":
            survivors.append(n)
    require(next(data, None) is None)
    require(counts == {"split": 4, "discriminants": 9, "n": 12, "J": 5,
                       "axis": 2, "survives": 7})
    require(survivors == [125, 701, 2197, 4913, 6353, 7765, 8941])
    print(counts)
    print("Nontrivial classes left at", survivors)


if __name__ == "__main__":
    verify()
