// Projective sieve for the smaller vertex in a cube relation.

#include <array>
#include <cstdint>
#include <numeric>
#include <algorithm>
#include <vector>

#include <iostream>
#include <stdexcept>
#include <string>

// The index p represents infinity on the projective line y/x.
struct Phase {
    int x, y, re, im, cosine;
};

inline std::vector<unsigned> slopes(int p, bool edge) {
    const int half = (p + 1) / 2;
    std::vector<std::vector<int>> roots(p);
    for (int x = 0; x < p; ++x) roots[x * x % p].push_back(x);
    auto square = [&](int a) { return !roots[(a + 4 * p) % p].empty(); };
    auto line = [&](int x, int y, int z) {
        return square(2 * y + x + z) && square(2 * y - x - z);
    };
    std::vector<std::vector<Phase>> slots(p);
    std::vector<int> offsets;
    for (int d = 0; d < p; ++d) {
        for (int x : roots[(1 + d) % p])
            for (int y : roots[(1 - d + p) % p])
                slots[d].push_back(
                    {x, y, (x + y) * half % p, (x - y + p) * half % p, x * y % p});
        if (!slots[d].empty()) offsets.push_back(d);
    }
    std::vector<unsigned> allowed(p * p), table(p + 1);
    // Orient the distinguished phase positively. The bits of k flip b,c,d
    // for a distinguished corner, or b,a,d for a distinguished edge.
    for (int a : offsets)
        for (int b : offsets) {
            int c = (a + b) % p, d = (a - b + p) % p;
            if (slots[c].empty() || slots[d].empty()) continue;
            for (auto A : slots[a])
                for (auto C : slots[c])
                    for (auto D : slots[d]) {
                        if (!line(C.x, A.x, D.x) || !line(C.y, A.y, D.y)) continue;
                        for (auto B : slots[b]) {
                            if (edge && (!line(C.x, B.x, D.y) || !line(C.y, B.y, D.x)))
                                continue;
                            auto U = edge ? C : A;
                            auto V = edge ? A : C;
                            for (int k = 0; k < 8; ++k) {
                                int r = (k & 1) ? -b : b,
                                    s = (k & 2) ? -(edge ? a : c) : (edge ? a : c),
                                    t = (k & 4) ? -d : d;
                                if ((U.re * B.cosine - U.im * r - V.cosine * D.cosine +
                                     s * t) %
                                    p)
                                    continue;
                                if ((U.re * r + U.im * B.cosine + V.cosine * t +
                                     s * D.cosine) %
                                    p)
                                    continue;
                                allowed[p * U.re + U.im] |= 1u << k;
                            }
                        }
                    }
        }
    std::vector<int> inv(p, 0);
    for (int a = 1; a < p; ++a)
        for (int b = 1; b < p; ++b)
            if (a * b % p == 1) inv[a] = b;
    for (int i = 0; i <= p; ++i) {
        const int x = (i != p), y = x ? i : 1, n = (x * x + y * y) % p;
        if (!n) {
            // A center prime must be 1 mod 8 except for the other
            // corner with equal edge signs (k = 0, 1, 6, 7).
            table[i] = (p % 8 == 1) ? 255u : (edge ? 0u : 195u);
            continue;
        }
        // Away from the center, the distinguished phase is U_s squared.
        const int A = (x * x - y * y + p * p) % p * inv[n] % p,
                  B = 2 * x * y % p * inv[n] % p;
        const int R = (A * A - B * B + p * p) % p, I = 2 * A * B % p;
        table[i] = allowed[R * p + I];
    }
    return table;
}

using Wide = __int128_t;
using Count = std::uint64_t;
struct Point {
    Wide x, y;
    Wide dot(Point w) const { return x * w.x + y * w.y; }
    Wide norm() const { return dot(*this); }
    Point times(Wide t) const { return {x * t, y * t}; }
    Point minus(Point w) const { return {x - w.x, y - w.y}; }
};
void require(bool test) {
    if (!test) throw std::runtime_error("Cube height check failed");
}
Wide power10(int n) {
    Wide r = 1;
    while (n-- > 0) r *= 10;
    return r;
}
int residue(Wide a, int p) {
    int b = static_cast<int>(a % p);
    return b < 0 ? b + p : b;
}
struct Lattice {
    Point u, v;
    Wide area;
    // Maintain |u| <= |v| and 2|u.v| <= |u|^2. The second vector can
    // be much longer than the first, so avoid squaring it unless needed.
    void reduce() {
        for (;;) {
            Wide n = u.norm(), d = u.dot(v);
            Wide k = (d + (d >= 0 ? n / 2 : -n / 2)) / n;
            v = v.minus(u.times(k));
            if (area >= n || v.norm() >= n) return;
            std::swap(u, v);
        }
    }
};
struct Test {
    int p;
    std::vector<unsigned> masks;
    std::vector<int> inverse, lines;
    Test(int q, bool edge, unsigned filter) : p(q), masks(slopes(q, edge)), inverse(q) {
        require(p >= 5 && p <= 1000);
        for (int d = 2; d * d <= p; ++d) require(p % d != 0);
        inverse[1] = 1;
        for (int j = 2; j < p; ++j) inverse[j] = p - p / j * inverse[p % j] % p;
        for (int r = 0; r <= p; r++) {
            if (r > 0 && r < p) require(masks[r] == masks[p - r]);
            if (masks[r] & filter) lines.push_back(r);
        }
    }
    unsigned mask(Point u) const {
        int a = residue(u.x, p), b = residue(u.y, p);
        return masks[a ? b * inverse[a] % p : p];
    }
};
struct Search {
    std::vector<Test> prefix, rest;
    Wide bound;
    Count visited = 0, inside = 0, primitive = 0;
    // The final determinant exceeds the squared radius. All vectors in
    // the disk lie on one line. Only its shortest pair can be primitive.
    void terminal(Point u, unsigned mask) {
        ++visited;
        if (!u.x || !u.y || u.norm() > bound) return;
        ++inside;
        if (std::gcd(static_cast<std::int64_t>(u.x), static_cast<std::int64_t>(u.y)) != 1)
            return;
        ++primitive;
        for (const auto &test : rest) {
            mask &= test.mask(u);
            if (!mask) return;
        }
        std::cerr << "Unresolved point " << static_cast<std::int64_t>(u.x) << " "
                  << static_cast<std::int64_t>(u.y) << " mask " << mask << "\n";
        throw std::runtime_error("Unresolved slope");
    }
    void walk(const Lattice &lat, std::size_t depth, unsigned mask, bool reflect) {
        if (depth == prefix.size()) {
            terminal(lat.u, mask);
            return;
        }
        const auto &test = prefix[depth];
        int p = test.p;
        int a = residue(lat.u.x, p), b = residue(lat.u.y, p);
        int c = residue(lat.v.x, p), d = residue(lat.v.y, p);
        for (int r : test.lines) {
            // Keep one of (x,y) and (x,-y) at the first non-fixed line.
            bool fixed = r == 0 || r == p;
            if (reflect && !fixed && 2 * r > p) continue;
            unsigned next = mask & test.masks[r];
            if (!next) continue;
            // Apply the line equation to the columns of the current basis.
            int h = r == p ? a : (b + p * p - r * a) % p;
            int k = r == p ? c : (d + p * p - r * c) % p;
            Lattice child;
            if (h) {
                int t = k * test.inverse[h] % p;
                if (2 * t > p) t -= p;
                child = {lat.u.times(p), lat.v.minus(lat.u.times(t)), lat.area * p};
            } else {
                require(k != 0);
                child = {lat.u, lat.v.times(p), lat.area * p};
            }
            child.reduce();
            walk(child, depth + 1, next, reflect && fixed);
        }
    }
    void run(int which) {
        bool edge = which == 2;
        // Case 0 has equal edge signs, case 1 opposite edge signs.
        // Case 2 has a distinguished edge and allows all eight signs.
        unsigned filter = which == 0 ? 195u : which == 1 ? 60u : 255u;
        bound = power10(edge ? 30 : 28);
        std::array<std::vector<int>, 3> lists{
            {{223, 47, 31, 23, 7, 271, 181, 151, 103, 89, 79, 73, 431, 353},
             {223, 47, 31, 23, 7, 149, 107, 271, 151, 103, 89, 79, 431, 353},
             {229, 197, 181, 173, 149, 101, 809, 617, 601, 449, 353, 337}}};
        const auto &qs = lists.at(which);
        Wide area = 12;
        for (int q : qs) {
            require(area % q != 0);
            area *= q;
            prefix.emplace_back(q, edge, filter);
        }
        require(area > bound && area < power10(31));
        for (int p = 5; p <= 313; p += 2) {
            bool prime = true;
            for (int d = 3; d * d <= p; d += 2)
                if (p % d == 0) prime = false;
            if (prime && area % p) rest.emplace_back(p, edge, filter);
        }
        walk({{1, 0}, {0, 12}, 12}, 0, filter, true);
        std::cout << "case " << which << " leaves " << visited << " in disk " << inside
                  << " primitive " << primitive << " survivors 0\n";
    }
};

int main(int argc, char **argv) {
    if (argc == 1)
        for (int j = 0; j < 3; ++j) Search().run(j);
    else if (argc == 2 && std::string(argv[1]).size() == 1 && argv[1][0] >= '0' &&
             argv[1][0] <= '2')
        Search().run(argv[1][0] - '0');
    else
        throw std::invalid_argument("Run with no argument or case 0, 1 or 2");
    return 0;
}
