#pragma once
#include "variable_local.hpp"
// For coprime odd-even (x,y), N=x^2+y^2, write
// A+iB=((x^2-y^2)+2ixy)^2, n=N^2.  Factor both A+B and A-B.
namespace quartic {
struct Pair {
    i64 x, y;
    i64 norm() const { return x * x + y * y; }
    i64 dot(Pair b) const { return x * b.x + y * b.y; }
    Pair operator*(i64 k) const { return {x * k, y * k}; }
    Pair operator+(Pair b) const { return {x + b.x, y + b.y}; }
};
static i64 nearest(i64 x, i64 y) {
    assert(y > 0);
    return x >= 0 ? (x + y / 2) / y : -((-x + y / 2) / y);
}
static i64 isqrt(i64 n) {
    assert(n >= 0);
    i64 a = sqrt((long double)n);
    while (a * a > n) --a;
    while ((a + 1) * (a + 1) <= n) ++a;
    return a;
}
struct Node {
    int q, previous;
};
struct Root {
    i64 q;
    int h, side;
};
struct Sieve {
    int cap, bound, width;
    vector<int> first;
    vector<Node> nodes;
    int index(int x, int y) const {
        assert((x & 1) && !(y & 1) && x > 0 && y > 0 && x * x + y * y <= cap);
        return (x / 2) * width + (y / 2 - 1);
    }
    void lattice(int q, int t) {
        Pair a{q, 0}, b{t, 1};
        // Gauss reduction preserves the lattice x=t*y mod q.
        while (true) {
            if (a.norm() > b.norm()) swap(a, b);
            if (2 * abs(a.dot(b)) <= a.norm()) break;
            b = b + a * (-nearest(a.dot(b), a.norm()));
        }
        i64 s = a.norm(), h = a.dot(b);
        assert(abs(a.x * b.y - a.y * b.x) == q && 0 < s && s <= 2LL * q);
        // For a point ua+vb in the disk, |v|q<=sqrt(cap*s)
        // and |u+vh/s|<=sqrt(cap/s). Allow either sign of y,
        // with x positive, to handle t and -t together.
        int V = isqrt(cap * s) / q, U = isqrt(cap / s) + 1;
        for (int v = -V; v <= V; v++) {
            i64 middle = -nearest(v * h, s);
            Pair z = b * v + a * (middle - U);
            for (int u = -U; u <= U; u++, z = z + a) {
                if (z.x <= 0 || !(z.x & 1) || !z.y || (z.y & 1) || z.norm() > cap) continue;
                if (z.y % q == 0) continue; // a common factor of x and y
                int slot = index(z.x, abs(z.y));
                assert(nodes.size() < 2147483647);
                nodes.push_back({q, first[slot]});
                first[slot] = nodes.size() - 1;
            }
        }
    }
    explicit Sieve(int cap) : cap(cap) {
        assert(1 <= cap && cap <= 100000000);
        width = isqrt(cap) / 2 + 1;
        first.assign(width * width, -1);
        nodes.reserve(cap);
        bound = (119LL * cap + 99) / 100;
        // |A±B| <= sqrt(2)*cap^2, and 1.19^4 > 2.
        vector<bool> prime(bound + 1, true);
        for (int p = 2; p * p <= bound; p++)
            if (prime[p])
                for (int j = p * p; j <= bound; j += p) prime[j] = false;
        for (int q = 17; q <= bound; q += 2) {
            if ((q % 16 != 1 && q % 16 != 15) || !prime[q]) continue;
            Prime p(q);
            int r = p.root(2);
            array<int, 8> roots{};
            int nr = 0;
            for (int a : {r, -r}) {
                int b = p.root(p.mod(4 + 2 * a));
                for (int c : {b, -b}) {
                    int t = p.mod(1 + a + c);
                    i64 x = t;
                    int X = p.mod(x * x - 1), Y = p.mod(2 * x);
                    i64 A = i64(X) * X - i64(Y) * Y, B = 2LL * X * Y;
                    assert((A + B) % q == 0 || (A - B) % q == 0);
                    roots[nr++] = t;
                    roots[nr++] = q - t;
                    lattice(q, t);
                }
            }
            sort(roots.begin(), roots.end());
            assert(roots[0] > 0 && roots[7] < q &&
                   adjacent_find(roots.begin(), roots.end()) == roots.end());
        }
    }
    void factors(int x, int y, i64 A, i64 B, vector<Root> &f) const {
        f.clear();
        i64 m[2] = {abs(A + B), abs(A - B)};
        for (int i = first[index(x, y)]; i != -1; i = nodes[i].previous) {
            int q = nodes[i].q;
            int side = (m[0] % q != 0);
            assert(m[side] % q == 0);
            int h = 0;
            do {
                m[side] /= q;
                h++;
            } while (m[side] % q == 0);
            f.push_back({q, h, side});
        }
        for (int j = 0; j < 2; j++)
            if (m[j] > 1) {
                assert(m[j] > bound && (m[j] % 16 == 1 || m[j] % 16 == 15));
                f.push_back({m[j], 1, j});
            }
        assert(!f.empty() && f.size() <= 15);
    }
};
} // namespace quartic
