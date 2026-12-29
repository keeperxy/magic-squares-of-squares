// Local tests at q|K for n=N^2. The largest possible q is <1.42*10^16.
#include "variable_tables.hpp"
#include <string>
#include <sstream>
using Wide = __int128_t;
struct Prime64 {
    i64 q;
    i64 mod(Wide a) const {
        a %= q;
        return a < 0 ? a + q : a;
    }
    i64 mul(i64 a, i64 b) const { return mod(Wide(a) * b); }
    i64 power(i64 a, i64 n) const {
        i64 t = 1;
        a = mod(a);
        for (; n; n >>= 1, a = mul(a, a))
            if (n & 1) t = mul(t, a);
        return t;
    }
    int chi(i64 a) const {
        if (!(a % q)) return 0;
        i64 r = power(a, (q - 1) / 2);
        assert(r == 1 || r == q - 1);
        return r == 1 ? 1 : -1;
    }
    int nz(i64 x, i64 v, i64 z) const {
        int u = chi(2 * v + x + z);
        if (!u) u = chi(2 * v - x - z);
        return u;
    }
    // q|g_{k+1} and the other three characters are prescribed.
    // The unknown common scale has character 1 as q=+-1 mod 16.
    bool vanishes(int k, int row, int sig, i64 n, i64 A, i64 B) const {
        assert(0 <= k && k < 4 && n >= 1 && n <= 10000000000000000LL);
        int da = k < 2 ? ((k & 1) ? 1 : -1) : 0, db = k >= 2 ? ((k & 1) ? 1 : -1) : 0;
        int ds[4] = {da, db, da + db, da - db};
        i64 lam = mul(2 * A, power(n, q - 2));
        assert(mul(lam, lam) == 2 && chi(2 + lam) == 1);
        for (int flip = 0; flip < 32; flip++) {
            i64 X[4], Y[4], u = 1, v = 0;
            for (int j = 0; j < 4; j++) {
                int sg = (flip >> j & 1) ? -1 : 1;
                X[j] = ds[j] == -1 ? 0 : ds[j] == 0 ? sg : sg * lam;
                Y[j] = ds[j] == 1 ? 0 : ds[j] == 0 ? sg * ((flip & 16) ? -1 : 1) : sg * lam;
                i64 r = X[j] + Y[j], t = (X[j] - Y[j]) * signs[row][j];
                i64 z = mod(Wide(u) * r - Wide(v) * t);
                v = mod(Wide(v) * r + Wide(u) * t);
                u = z;
            }
            if (mod(Wide(u) * n - 16 * A) || mod(Wide(v) * n - 16 * B)) continue;
            int c[4] = {nz(X[2], X[0], X[3]), nz(Y[2], Y[0], Y[3]), nz(X[2], X[1], Y[3]),
                        nz(Y[2], Y[1], X[3])};
            bool ok = true;
            for (int j = 0; j < 4; j++) {
                if (j == k) {
                    assert(!c[j]);
                    continue;
                }
                assert(c[j]);
                if ((c[j] < 0) != bool(sig >> j & 1)) ok = false;
            }
            if (ok) return true;
        }
        return false;
    }
};
static bool check(int x, int y, int r, word v, const vector<i64> &qs) {
    int X = abs(x * x - y * y), Y = 2 * x * y;
    i64 A = i64(X) * X - i64(Y) * Y, B = 2LL * X * Y, n = i64(X) * X + i64(Y) * Y;
    int m = qs.size();
    i64 w[2] = {abs(A + B), abs(A - B)};
    for (int j = 0; j < m; j++) {
        i64 p = qs[j];
        int side = (w[0] % p != 0), h = 0;
        assert(w[side] % p == 0);
        do {
            w[side] /= p;
            h++;
        } while (w[side] % p == 0);
        unsigned b = (v >> (4 * j)) & 15;
        assert(!b || !(b & (b - 1)));
        int k = b ? __builtin_ctz(b) : 4;
        bool forced = p % 12 == 5 || p % 12 == 7;
        if (!b && !forced && (h != 1 || p > BMAX)) continue;
        Prime64 prime{p};
        int sig = 0;
        for (int t = 0; t < m; t++)
            if (t != j) {
                int mask = (v >> (4 * t)) & 15;
                i64 q = qs[t];
                if (mask && prime.chi(q % 4 == 1 ? q : -q) < 0) sig ^= mask;
            }
        if (k < 4) {
            if (!prime.vanishes(k, r, sig, n, A, B)) return false;
        } else if (forced) {
            assert(!(h & 1));
            bool any = false;
            for (int u = 0; u < 4 && !any; u++) any = prime.vanishes(u, r, sig, n, A, B);
            if (!any) return false;
        } else {
            auto it = lower_bound(tables.begin(), tables.end(), p,
                                  [](auto &z, int q) { return z.p < q; });
            assert(it != tables.end() && it->p == p);
            if (!(it->tab[it->index(X, Y)][0][r] >> sig & 1)) return false;
        }
    }
    assert(w[0] == 1 && w[1] == 1);
    return true;
}
int main(int argc, char **argv) {
    assert(argc == 1 || argc == 2);
    int limit = argc == 1 ? 100000000 : stoi(argv[1]);
    assert(1 <= limit && limit <= 100000000);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    FILE *f = fopen("variable_tables.bin", "rb");
    assert(f);
    int p;
    for (int q = 3; q <= BMAX; q += 2) {
        bool prime = true;
        for (int t = 2; t * t <= q; t++)
            if (q % t == 0) prime = false;
        if (!prime) continue;
        assert(fread(&p, sizeof(p), 1, f) == 1 && p == q);
        tables.emplace_back(p);
        auto &z = tables.back();
        assert(fread(z.tab.data(), sizeof(Table), z.tab.size(), f) == z.tab.size());
    }
    assert(fgetc(f) == EOF && !ferror(f));
    fclose(f);
    assert(tables.size() == 109);
    string line;
    int total = 0, passed = 0;
    while (getline(cin, line)) {
        assert(!cin.eof());
        int N, x, y, r, m;
        word v;
        istringstream s(line);
        assert((s >> N >> x >> y >> r >> v >> m) && 0 < N && N <= limit && 1 <= m && m <= 15);
        assert(0 < x && x <= 10000 && 0 < y && y <= 10000 && (x & 1) && !(y & 1));
        assert(x * x + y * y == N && gcd(x, y) == 1 && 0 <= r && r < 4 && !(v >> (4 * m)));
        vector<i64> qs(m);
        for (auto &q : qs)
            assert((s >> q) && q >= 17 && q <= 14200000000000000LL &&
                   (q % 16 == 1 || q % 16 == 15));
        string extra;
        assert(!(s >> extra));
        ++total;
        if (check(x, y, r, v, qs)) {
            ++passed;
            cout << line << '\n';
        }
    }
    cout.flush();
    assert(total && cout && cin.eof());
    if (limit == 100000000) assert(total == 1387880 && passed == 31338);
    cerr << "inputs " << total << " passed " << passed << endl;
}
