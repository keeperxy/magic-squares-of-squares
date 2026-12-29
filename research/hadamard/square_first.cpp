// Initial and auxiliary character filters for n=N^2, N<=100000000.
#include "square_factors.hpp"
#include <string>
using namespace quartic;
struct Filter {
    word bits;
    Sig mask;
};
struct Run {
    vector<Root> fs;
    vector<Filter> checks[15];
    unsigned options[15];
    int count, x, y, X, Y, N;
    i64 A, B;
    long long pairs = 0, refs = 0, late = 0;
    word refa, refb, refc;
    static int signature(word w) {
        w ^= w >> 32;
        w ^= w >> 16;
        w ^= w >> 8;
        w ^= w >> 4;
        return w & 15;
    }
    void emit(int r, word v) {
        cout << N << " " << x << " " << y << " " << r << " " << v;
        cout << " " << count;
        for (auto f : fs) cout << " " << f.q;
        cout << '\n';
    }
    void go(int i, int rows, word v) {
        if (i == count) {
            int r = (v == refa ? 7 : 0) | (v == refb ? 12 : 0) | (v == refc ? 2 : 0);
            refs += __builtin_popcount(rows & r);
            rows &= ~r;
            late += __builtin_popcount(rows);
            while (rows) {
                emit(__builtin_ctz(rows), v);
                rows &= rows - 1;
            }
            return;
        }
        for (unsigned b = options[i]; b; b &= b - 1) {
            auto j = __builtin_ctz(b);
            word v2 = v | (word((1U << j) & 15) << (4 * i));
            int rs = rows;
            for (const auto &[bits, mask] : checks[i]) {
                int t = signature(v2 & bits);
                rs &= ((mask[0] >> t) & 1) | (((mask[1] >> t) & 1) << 1) |
                      (((mask[2] >> t) & 1) << 2) | (((mask[3] >> t) & 1) << 3);
                if (!rs) break;
            }
            if (rs) go(i + 1, rs, v2);
        }
    }
    void add(word bits, Sig m) {
        if (!bits) {
            assert((m[0] & m[1] & m[2] & m[3] & 1) != 0);
            return;
        }
        int j = (63 - __builtin_clzll(bits)) / 4;
        assert(0 <= j && j < count);
        checks[j].push_back({bits, m});
    }
    void block(const Sieve &s, int x0, int y0, const vector<uint16_t> &spf) {
        x = x0;
        y = y0;
        N = x * x + y * y;
        X = abs(x * x - y * y);
        Y = 2 * x * y;
        A = i64(X) * X - i64(Y) * Y;
        B = 2LL * X * Y;
        s.factors(x, y, A, B, fs);
        pairs++;
        count = fs.size();
        refa = refb = refc = 0;
        for (int j = 0; j < count; j++) {
            checks[j].clear();
            auto [q, h, side] = fs[j];
            bool forced = q % 12 == 5 || q % 12 == 7;
            options[j] = forced ? ((h & 1) ? 15 : 16) : 31;
            if (h & 1) {
                refa |= 4ULL << (4 * j + side);
                refb |= 1ULL << (4 * j + side);
                refc |= 1ULL << (4 * j + 1 - side);
            }
        }
        for (int m = N; m > 1;) {
            int p = spf[m >> 1];
            if (!p) p = m;
            do {
                m /= p;
            } while (m % p == 0);
            assert(p % 4 == 1);
            word bits = 0;
            for (int j = 0; j < count; j++)
                if (Prime(p).chi(fs[j].q) == -1) bits |= 15ULL << (4 * j);
            uint16_t mask = 0;
            for (int u = 0; u < 16; u++) {
                int a = __builtin_parity(u & 3), b = __builtin_parity(u & 12);
                if (p % 8 == 1 ? (!a && !b) : a != b) mask |= 1U << u;
            }
            add(bits, {mask, mask, mask, mask});
        }
        for (auto &tab : tables) {
            int p = tab.p;
            const auto &m = tab.tab[tab.index(X, Y)][0];
            if ((m[0] & m[1] & m[2] & m[3]) == 65535) continue;
            if (N % p == 0 || (A + B) % p == 0 || (A - B) % p == 0) continue;
            word bits = 0;
            for (int j = 0; j < count; j++) {
                i64 q = fs[j].q;
                if (tab.ch((q % 4 == 1 ? q : -q) % p) == -1) bits |= 15ULL << (4 * j);
            }
            add(bits, m);
        }
        go(0, 15, 0);
    }
};
int main(int argc, char **argv) {
    assert(argc == 3);
    int lo = stoi(argv[1]), hi = stoi(argv[2]);
    assert(1 <= lo && lo <= hi && hi <= 100000000);
    ios::sync_with_stdio(false);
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
    Sieve s(hi);
    cerr << "sieve entries " << s.nodes.size() << " time " << clock() / 1000000. << endl;
    vector<uint16_t> spf((hi + 1) / 2);
    for (int p = 3; p * p <= hi; p += 2)
        if (!spf[p >> 1])
            for (int j = p * p; j <= hi; j += 2 * p)
                if (!spf[j >> 1]) spf[j >> 1] = p;
    Run run;
    for (int x = 1; x * x < hi; x += 2)
        for (int y = 2; x * x + y * y <= hi; y += 2)
            if (x * x + y * y >= lo && gcd(x, y) == 1) {
                run.block(s, x, y, spf);
                if (run.pairs % 1000000 == 0)
                    cerr << "progress " << run.pairs << " late " << run.late << " time "
                         << clock() / 1000000. << endl;
            }
    assert(run.refs == 6 * run.pairs);
    cout.flush();
    assert(cout);
    cerr << "pairs " << run.pairs << " refs " << run.refs << " late " << run.late << endl;
}
