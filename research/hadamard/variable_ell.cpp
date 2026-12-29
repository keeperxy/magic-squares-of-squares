// Exact local tests of R+P = 2Q. The Python driver passes residues only.
#ifdef NDEBUG
#error "This certificate needs active assertions."
#endif
#include <cassert>
#include <vector>
#include <algorithm>
#include <array>
#include <cstdint>
#include <unordered_map>
#include <memory>
using namespace std;
struct Phase {
    int r, t, x, y, o;
};
constexpr int rows[4][4] = {{1, 1, 1, 1}, {1, 1, -1, -1}, {1, -1, 1, -1}, {1, -1, -1, 1}};
struct Local {
    int p, i;
    vector<int> inv, sq, chi;
    vector<Phase> Z;
    vector<vector<int>> idx;
    explicit Local(int p) : p(p), inv(p), sq(p), chi(p, -1), Z(p), idx(2 * p) {
        chi[0] = 0;
        inv[1] = 1;
        for (int a = 2; a < p; a++) inv[a] = (p - p / a) * inv[p % a] % p;
        for (int a = 1; a <= p / 2; a++) {
            int w = a * a % p;
            sq[w] = a;
            chi[w] = 1;
        }
        i = sq[p - 1];
        assert(i * i % p == p - 1);
        for (int a = 1; a < p; a++) {
            int r = (a + inv[a]) * inv[2] % p, t = mod(a - inv[a]) * inv[2 * i] % p;
            int x = mod(r + t), y = mod(r - t), o = mod(x * x - 1);
            Z[a] = {r, t, x, y, o};
            idx[o + (chi[a] < 0 ? p : 0)].push_back(a);
        }
    }
    int mod(long long a) const {
        a %= p;
        return int(a < 0 ? a + p : a);
    }
    int power(int a, int s) const { return s > 0 ? a : inv[a]; }
    int nz(int m, int a, int b) const {
        int u = mod(2 * m + a + b);
        if (!u) u = mod(2 * m - a - b);
        return chi[u];
    }
    int signature(const Phase &a, const Phase &b, const Phase &c, const Phase &d,
                  int scale) const {
        int r = nz(a.x, c.x, d.x), s = nz(a.y, c.y, d.y), t = nz(b.x, c.x, d.y),
            u = nz(b.y, c.y, d.x);
        if (!r || !s || !t || !u) return -1;
        return (r != scale) + 2 * (s != scale) + 4 * (t != scale) + 8 * (u != scale);
    }
    bool center(int V, int row, int target, int dc) const {
        auto s = rows[row];
        for (int b = 2; b < p - 1; b++) {
            if (!sq[b] || !sq[b + 1] || !sq[p + 1 - b]) continue;
            int roots[4] = {1, sq[b], sq[b + 1], sq[p + 1 - b]};
            for (int j = 0; j < 4; j++)
                if (j != row) {
                    for (int sign : {1, -1}) {
                        int w = 1;
                        Phase r[4] = {};
                        const int scale = chi[mod(1 - sign * i)] * ((dc & 1) ? -1 : 1);
                        bool rejected = false;
                        for (int t = 0; t < 4; t++) {
                            int e = sign * rows[j][t], x = roots[t], y = mod(-e * i * x);
                            r[t].x = x;
                            r[t].y = y;
                            if (chi[x] * chi[mod(1 - i * e)] * (((dc >> t) & 1) ? -1 : 1) !=
                                scale)
                                rejected = true;
                            w = w * power(mod(x + y), -s[t] * e) % p;
                        }
                        if (rejected || (w != V && w != p - V)) continue;
                        for (int flips = (w == V ? 0 : 1); flips < 8; flips++) {
                            if (bool(__builtin_popcount(flips) & 1) != (w != V)) continue;
                            Phase q[4] = {r[0], r[1], r[2], r[3]};
                            for (int t = 1; t < 4; t++)
                                if (flips & (1 << (t - 1))) {
                                    q[t].x *= -1;
                                    q[t].y *= -1;
                                }
                            int sig = signature(q[0], q[1], q[2], q[3], scale);
                            if (sig == target) return true;
                        }
                    }
                }
        }
        return false;
    }
    int mask(int row, int target, int n, int A, int B, int dc) const {
        int K = mod(1LL * A * A - 1LL * B * B), H = mod(3LL * n * n), c = mod(4 * K),
            M = mod(1LL * H * H + 1LL * c * c);
        int C = mod(5LL * n * n + 8LL * B * B - 12LL * n * B);
        if (!M || !C || !n || !A || !K) return 32;
        assert(mod(1LL * A * A + 1LL * B * B - 1LL * n * n) == 0);
        int U = mod(A + i * B) * inv[n] % p;
        assert(U && mod(n - B));
        if (center(U, row, target, dc)) return 16;
        int e = mod(H + i * c), f = mod(H - i * c);
        // The extra index p represents infinity. Seed it with Q=O.
        // The three roots of F below put in the remaining 2-torsion.
        vector<unsigned> masks(p + 1);
        masks[p] = 1;
        for (int x = 0; x < p; x++) {
            int F = mod(1LL * x * (x - e) * (x - f));
            if (chi[F] < 0) continue;
            int L = mod(x * x - M);
            int k = !F ? p : L * L % p * inv[4 * F % p] % p;
            int b = (chi[mod(x == e ? e * (e - f) : x - e)] < 0) +
                    2 * (chi[mod(x == f ? f * (f - e) : x - f)] < 0);
            masks[k] |= 1u << b;
        }
        int XP = C * (n + B) % p * inv[mod(n - B)] % p, YP = 2 * K * XP % p * inv[A] % p;
        assert(mod(1LL * YP * YP - 1LL * XP * (XP - e) * (XP - f)) == 0);
        auto at = [&](int vc, int wc) {
            auto v = Z[vc], w = Z[wc];
            if (v.t == 1) return masks[XP];
            int den = inv[mod(1 - v.t)], xr = C * (1 + v.t) % p * den % p;
            int z = mod(1LL * n * (1 - v.t * v.t) * w.r -
                        1LL * (3 * n * v.t - 2 * B) * v.r * w.t);
            int yr = 2 * C * z % p * den % p * den % p;
            assert(mod(1LL * yr * yr - 1LL * xr * (xr - e) * (xr - f)) == 0);
            if (xr == XP && mod(yr + YP) == 0) return masks[p];
            int slope = (xr == XP)
                            ? mod(3LL * xr * xr - 4LL * H * xr + M) * inv[2 * yr % p] % p
                            : mod(yr - YP) * inv[mod(xr - XP)] % p;
            int X = mod(slope * slope + 2 * H - xr - XP);
            return masks[X];
        };
        auto s = rows[row];
        unsigned all = 0;
        // Last component is forced by the prescribed product U.
        for (int a = 1; a < p; a++)
            for (int b = 1; b < p; b++) {
                int eps = chi[a] * ((dc & 1) ? -1 : 1);
                if (chi[b] != eps * ((dc & 2) ? -1 : 1)) continue;
                int diff = mod(Z[a].o - Z[b].o), sum = mod(Z[a].o + Z[b].o);
                int suffix = eps * ((dc & 4) ? -1 : 1) < 0 ? p : 0;
                int last = eps * ((dc & 8) ? -1 : 1);
                if (idx[diff + (last < 0 ? p : 0)].empty()) continue;
                int v0 = U * inv[a] % p * power(b, -s[1]) % p;
                for (int z : idx[sum + suffix]) {
                    int d = power(v0 * power(z, -s[2]) % p, s[3]);
                    if (Z[d].o != diff || chi[d] != last) continue;
                    if (signature(Z[a], Z[b], Z[z], Z[d], eps) != target) continue;
                    int v = a * power(z, s[2]) % p, w = a * power(d, s[3]) % p;
                    v = mod(s[2] * (v * v % p) * inv[U]);
                    w = mod(s[3] * (w * w % p) * inv[U]);
                    all |= at(v, w);
                    if (all == 15) return 15;
                }
            }
        return all;
    }
};
extern "C" int get_mask(int p, int row, int target, int n, int A, int B, int dc) {
    assert(p >= 5 && p % 4 == 1 && p <= 10000);
    assert(0 <= row && row < 4 && 0 <= target && target < 16 && 0 <= dc && dc < 16);
    assert(0 <= n && n < p && 0 <= A && A < p && 0 <= B && B < p);
    static unordered_map<int, unique_ptr<Local>> tables;
    auto &T = tables[p];
    if (!T) T = make_unique<Local>(p);
    return T->mask(row, target, n, A, B, dc);
}
