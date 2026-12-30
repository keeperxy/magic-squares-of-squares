#include "variable_tables.hpp"
struct Root {
    int x, y, r, t, c;
};
using Pair = pair<int, int>;
int p;
int mod(int x) {
    x %= p;
    return x < 0 ? x + p : x;
}
int inv[BMAX + 1], chi[BMAX + 1];
int nz(int m, int a, int b) {
    int w = chi[mod(2 * m + a + b)], z = chi[mod(2 * m - a - b)];
    assert(w == 0 || z == 0 || z == w);
    return w ? w : z;
}
int code(const Root &a, const Root &b, const Root &c, const Root &d, int scale) {
    int z0 = nz(a.x, c.x, d.x), z1 = nz(a.y, c.y, d.y), z2 = nz(b.x, c.x, d.y),
        z3 = nz(b.y, c.y, d.x);
    if (z0 * z1 * z2 * z3 == 0) return -1;
    return (z0 * scale == -1) + 2 * (z1 * scale == -1) + 4 * (z2 * scale == -1) +
           8 * (z3 * scale == -1);
}
Pair mul(Pair a, Pair b) {
    return {mod(a.first * b.first - a.second * b.second),
            mod(a.first * b.second + a.second * b.first)};
}
int main() {
    const int limit = BMAX;
    for (p = 3; p <= limit; p += 2) {
        bool prime = true;
        for (int z = 2; z * z <= p; z++)
            if (p % z == 0) prime = false;
        if (!prime) continue;
        vector<vector<int>> sq(p);
        for (int x = 0; x < p; x++) sq[x * x % p].push_back(x);
        inv[1] = 1;
        for (int x = 2; x < p; x++) inv[x] = (p - p / x) * inv[p % x] % p;
        for (int x = 1; x < p; x++) {
            assert(x * inv[x] % p == 1);
            chi[x] = sq[x].empty() ? -1 : 1;
        }
        vector<vector<Root>> R(p);
        vector<int> idx(p * p, -1);
        vector<Table> tbl(p + 1);
        for (int h = 0; h <= p; h++) {
            int x = h == p ? 1 : h, y = h == p ? 0 : 1, den = inv[(x * x + y) % p];
            if (!den) continue;
            int a = mod((x * x - y) * den), b = mod(2 * x * y * den);
            assert(idx[a + p * b] == -1);
            idx[a + p * b] = h;
        }
        for (int a = 0; a < p; a++)
            for (auto x : sq[(1 + a) % p])
                for (auto y : sq[mod(1 - a)]) {
                    int r = mod((x + y) * inv[2]), t = mod((x - y) * inv[2]);
                    assert(mod(r * r + t * t) == 1);
                    int k = chi[mod(2 + x + y)];
                    R[a].push_back({x, y, r, t, k ? k : 1});
                }
        for (int j = 0; j < p; j++)
            for (int k = 0; k < p; k++) {
                if (R[j].empty() || R[k].empty() || R[(j + k) % p].empty() ||
                    R[mod(j - k)].empty())
                    continue;
                for (const auto &a : R[j])
                    for (const auto &b : R[k])
                        for (const auto &c : R[(j + k) % p])
                            for (const auto &d : R[mod(j - k)]) {
                                int f = code(a, b, c, d, a.c);
                                if (f < 0) continue;
                                int key = dkey(a.c, b.c, c.c, d.c);
                                for (int s = 0; s < 4; s++) {
                                    auto [l, m] =
                                        mul(mul({a.r, a.t}, {b.r, b.t * signs[s][1]}),
                                            mul({c.r, c.t * signs[s][2]},
                                                {d.r, d.t * signs[s][3]}));
                                    int ix = idx[l + p * m];
                                    assert(ix >= 0);
                                    tbl[ix][key][s] |= 1U << f;
                                }
                            }
            }
        if (!sq[p - 1].empty()) {
            int i = sq[p - 1][0];
            for (int j = 2; j < p - 1; j++)
                for (auto b : sq[j])
                    for (auto c : sq[j + 1])
                        for (auto d : sq[mod(1 - j)]) {
                            int entries[4] = {1, b, c, d};
                            for (int k = 0; k < 4; k++)
                                for (int orient : {1, -1}) {
                                    Root roots[4];
                                    for (int t = 0; t < 4; t++) {
                                        int h = signs[k][t] * orient;
                                        int y = mod(-i * h * entries[t]);
                                        roots[t] = {entries[t], y, mod(entries[t] + y), 0,
                                                    chi[mod(1 - i * h)] * chi[entries[t]]};
                                        assert(roots[t].r);
                                    }
                                    int key =
                                        dkey(roots[0].c, roots[1].c, roots[2].c, roots[3].c);
                                    int f = code(roots[0], roots[1], roots[2], roots[3],
                                                 roots[0].c);
                                    assert(f >= 0);
                                    for (int s = 0; s < 4; s++)
                                        if (s != k) {
                                            int val = 1;
                                            for (int t = 0; t < 4; t++)
                                                val = mod(val *
                                                          (orient * signs[k][t] == signs[s][t]
                                                               ? inv[roots[t].r]
                                                               : roots[t].r));
                                            int l = mod((val + inv[val]) * inv[2]);
                                            int m = mod((val - inv[val]) * inv[mod(2 * i)]);
                                            int ix = idx[l + p * m];
                                            assert(ix >= 0);
                                            tbl[ix][key][s] |= 1U << f;
                                        }
                                }
                        }
        }
        assert(fwrite(&p, sizeof(p), 1, stdout) == 1);
        assert(fwrite(tbl.data(), sizeof(Table), tbl.size(), stdout) == tbl.size());
    }
}
