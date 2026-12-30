// Nonsquare and square denominator scans. Compile with assertions on.
// Each outer prime has one nibble. A bit selects a line, zero omits it.
// The same positions in the central-slot word hold the four characters
// chi_q(d_j), with a set bit meaning a negative character.
#include "variable_local.hpp"
#include <string>

using Vec = array<int, 4>;
vector<uint16_t> spf;
struct Factor {
    int p, h;
    unsigned outer;
    word across;
};
vector<Factor> factors(int n) {
    vector<Factor> f;
    while (n > 1) {
        assert(n & 1);
        int p = spf[n >> 1], h = 0;
        if (!p) p = n;
        do {
            n /= p;
            h++;
        } while (n % p == 0);
        f.push_back({p, h, 0, 0});
    }
    return f;
}
struct Query {
    unsigned pattern;
    Sig bits;
};
struct Outer {
    int p, h;
    bool forced;
};
struct Aux {
    const Tests *z;
    const Table *t;
    unsigned pattern;
};
static word expanded[65536];
static long long counts[9];
static constexpr int threshold = 71;
static bool squares = false;
static long long reference_rows = 0, remaining_rows = 0;
struct Run {
    int x, y, n, A, B, count;
    vector<Factor> fs;
    vector<Outer> qs;
    vector<Aux> aux;
    vector<Query> regular;
    Vec d{1, 1, 1, 1};
    unsigned opt[16], assign[16];
    bool seen = false;
    int looked = 0;
    unsigned pattern(int p) {
        unsigned r = 0;
        for (int i = 0; i < count; i++) {
            int q = qs[i].p;
            if (q == p) continue;
            if (Prime(p).chi(q % 4 == 1 ? q : -q) == -1) r |= 1U << i;
        }
        return r;
    }
    void block(int x0, int y0) {
        x = x0;
        y = y0;
        n = x * x + y * y;
        A = x * x - y * y;
        B = 2 * x * y;
        fs = factors(n);
        bool ns = false;
        for (auto &f : fs) ns |= f.h & 1;
        if (ns == squares) return;
        counts[0]++;
        qs.clear();
        seen = false;
        for (int f : {abs(A + B), abs(A - B)})
            for (auto pp : factors(f)) {
                int p = pp.p;
                assert((p % 8 == 1 || p % 8 == 7) && n % p != 0);
                qs.push_back({p, pp.h, (p % 12 == 5 || p % 12 == 7)});
            }
        assert(qs.size() <= 16);
        count = static_cast<int>(qs.size());
        for (int i = 0; i < count; i++)
            for (int j = 0; j < i; j++) assert(qs[i].p != qs[j].p);
        if (count_if(qs.begin(), qs.end(), [](auto &o) { return !o.forced || (o.h & 1); }) >=
            2)
            counts[1]++; // only a statistic, no axis is assumed nonsquare
        for (auto &f : fs) {
            f.outer = pattern(f.p);
            f.across = 0;
            if (f.h & 1)
                for (int j = 0; j < count; j++) {
                    if (Prime(qs[j].p).chi(f.p) == -1) f.across |= 1ULL << (4 * j);
                }
        }
        aux.clear();
        looked = 0;
        slot(0, 0);
        if (seen) counts[8]++;
    }
    void slot(int k, word wx) {
        if (k == (int)fs.size()) {
            candidate(wx);
            return;
        }
        auto &f = fs[k];
        if (!(f.h & 1)) {
            slot(k + 1, wx);
            return;
        }
        for (int j = 0; j < (f.p % 8 == 5 ? 2 : 4); j++) {
            d[j] *= f.p;
            slot(k + 1, wx ^ (f.across << j));
            d[j] /= f.p;
        }
    }
    void populate(int bound) {
        while (looked < (int)tables.size() && tables[looked].p <= bound) {
            auto &tab = tables[looked++];
            int p = tab.p;
            if (n % p == 0 || (A + B) % p == 0 || (A - B) % p == 0) continue;
            unsigned pat = 0;
            for (int i = 0; i < count; i++) {
                int q = qs[i].p;
                if (tab.ch(q % 4 == 1 ? q : -q) == -1) pat |= 1U << i;
            }
            aux.push_back({&tab, &tab.tab[tab.index(x, y)], pat});
        }
    }
    static uint16_t reverse16(uint16_t x) {
        x = ((x & 0x5555) << 1) | ((x >> 1) & 0x5555);
        x = ((x & 0x3333) << 2) | ((x >> 2) & 0x3333);
        x = ((x & 0x0F0F) << 4) | ((x >> 4) & 0x0F0F);
        return (x << 8) | (x >> 8);
    }
    Sig masks(const Aux &t) {
        auto &z = *t.z;
        int a = z.chi[d[0] % z.p], b = z.chi[d[1] % z.p], c = z.chi[d[2] % z.p],
            e = z.chi[d[3] % z.p];
        auto s = (*t.t)[dkey(a, b, c, e)];
        if (a == -1)
            for (auto &v : s) v = reverse16(v);
        return s;
    }
    void candidate(word wx) {
        counts[2]++;
        for (int i = 0; i < count; i++) {
            auto &o = qs[i];
            const int p = o.p;
            int k = (wx >> (4 * i)) & 15;
            int need = (p % 16 == 1 || p % 16 == 15) ? 0 : 1;
            int allow = 0;
            if (k == 2 * need || k == (15 ^ 2 * need)) allow |= 3;
            if (k == need || k == (15 ^ need)) allow |= 12;
            if (!allow && o.forced) return;
            opt[i] = o.forced ? ((o.h & 1) ? allow : 16) : (16 | allow);
        }
        counts[3]++;
        if (!looked) populate(threshold);
        regular.clear();
        int rows = 15;
        for (auto &t : aux) {
            if (t.z->p > threshold) break;
            auto s = masks(t);
            int allow = 0;
            for (int j = 0; j < 4; j++)
                if (t.pattern ? s[j] != 0 : s[j] & 1) allow |= 1 << j;
            rows &= allow;
            if (!rows) return;
            if (t.pattern &&
                (s[0] != 65535 || s[1] != 65535 || s[2] != 65535 || s[3] != 65535))
                regular.push_back({t.pattern, s});
        }
        counts[4]++;
        run(0, rows, 0, 0);
    }
    static int signature(unsigned pattern, word wordval) {
        word v = wordval & expanded[pattern];
        v ^= v >> 32;
        v ^= v >> 16;
        v ^= v >> 8;
        v ^= v >> 4;
        return v & 15;
    }
    static int filter(unsigned pattern, const Sig &m, word wordval, int rows) {
        int a = signature(pattern, wordval);
        int b = 0;
        for (int k = 0; k < 4; k++) b |= ((m[k] >> a) & 1) << k;
        return rows & b;
    }
    void run(int i, int rows, int axes, word val) {
        if (i < count) {
            for (int z = opt[i]; z; z &= z - 1) {
                unsigned k = __builtin_ctz(z);
                assert(k <= 4 && i < 16);
                assign[i] = k;
                run(i + 1, rows,
                    axes | (k == 4  ? 0
                            : k < 2 ? 1
                                    : 2),
                    val | (word((1U << k) & 15) << (4 * i)));
            }
            return;
        }
        for (auto &f : fs) {
            int w = signature(f.outer, val);
            int a = __builtin_parity(w & 3), b = __builtin_parity(w & 12);
            if (f.p % 8 == 1 ? (a || b) : a == b) return;
        }
        for (const auto &[p, s] : regular)
            if (!(rows = filter(p, s, val, rows))) return;
        // Degenerate references: d_a=sf(n), s=0,1,2 or
        // d_b=sf(n), s=1,2,3 with the two lines swapped for s=1.
        // For square n both alternatives can apply.
        if (axes != 3 && d[2] == 1 && d[3] == 1) {
            int ref_a = d[1] == 1 ? 7 : 0;
            int ref_b = d[0] == 1 ? 14 : 0;
            for (int j = 0; j < count && (ref_a || ref_b); j++) {
                if (!(qs[j].h & 1)) {
                    if (assign[j] != 4) ref_a = ref_b = 0;
                    continue;
                }
                unsigned side = ((A + B) % qs[j].p == 0) ? 0 : 1;
                if (assign[j] != 2 + side) ref_a = 0;
                if (assign[j] != side) ref_b &= ~12;
                if (assign[j] != 1 - side) ref_b &= ~2;
            }
            reference_rows += __builtin_popcount(rows & (ref_a | ref_b));
            rows &= ~(ref_a | ref_b);
            if (!rows) return;
        }
        counts[5] += __builtin_popcount(rows);
        populate(BMAX);
        for (auto &t : aux) {
            if (t.z->p <= threshold) continue;
            if (!(rows = filter(t.pattern, masks(t), val, rows))) return;
        }
        counts[6] += __builtin_popcount(rows);
        for (auto &f : fs)
            if (f.h & 1) {
                auto p = f.p;
                Prime pr(p);
                int j = 0;
                while (j < 4 && d[j] % p) j++;
                assert(j < 4);
                int r = pr.mod(-1LL * x * pr.powmod(y, p - 2));
                if (!(rows = filter(f.outer, pr.deficient(j, f.h, r, d), val, rows))) return;
            }
        counts[7] += __builtin_popcount(rows);
        for (int m = 0; m < count; m++) {
            int k = assign[m], p = qs[m].p;
            Sig s{};
            if (k < 4)
                s = Prime(p).vanishing(k, A, B, n);
            else if (qs[m].h == 1 && p <= tables.back().p) {
                auto &z = *lower_bound(tables.begin(), tables.end(), p,
                                       [](auto &z, int q) { return z.p < q; });
                assert(z.p == p);
                s = z.tab[z.index(x, y)]
                         [dkey(z.ch(d[0]), z.ch(d[1]), z.ch(d[2]), z.ch(d[3]))];
            } else if (qs[m].forced) {
                for (int b = 0; b < 4; b++) {
                    auto a = Prime(p).vanishing(b, A, B, n);
                    for (int t = 0; t < 4; t++) s[t] |= a[t];
                }
            } else
                continue;
            if (Prime(p).chi(d[0]) == -1)
                for (auto &v : s) v = reverse16(v);
            if (!(rows = filter(pattern(p), s, val, rows))) return;
        }
        seen = true;
        remaining_rows += __builtin_popcount(rows);
        for (int j = 0; j < 4; j++)
            if (rows >> j & 1) print(j, "end", stdout);
    }
    void print(int j, const char *stage, FILE *stream) {
        array<long long, 4> g{1, 1, 1, 1};
        for (int i = 0; i < count; i++)
            if (assign[i] < 4) {
                int q = qs[i].p;
                g[assign[i]] *= q % 4 == 1 ? q : -q;
            }
        fprintf(stream, "%s %d %d %d %d", stage, n, x, y, j);
        for (int z : d) fprintf(stream, " %d", z);
        for (auto z : g) fprintf(stream, " %lld", z);
        fputc('\n', stream);
    }
};
int main(int argc, char **argv) {
    assert(argc == 4);
    int lo = stoi(argv[1]), hi = stoi(argv[2]);
    assert(1 <= lo && lo <= hi && hi <= 100000000);
    assert(string(argv[3]) == "square" || string(argv[3]) == "nonsquare");
    squares = string(argv[3]) == "square";
    Run r;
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
    for (unsigned a = 1; a < 65536; a++)
        expanded[a] = expanded[a & (a - 1)] | (15ULL << (4 * __builtin_ctz(a)));
    int m = 2 * hi + 1;
    spf.resize((m + 1) / 2);
    for (int p = 3; p * p < m; p += 2)
        if (!spf[p >> 1])
            for (int j = p * p; j < m; j += 2 * p)
                if (!spf[j >> 1]) spf[j >> 1] = p;
    for (int x = 1; x * x < hi; x += 2)
        for (int y = 2; x * x + y * y <= hi; y += 2)
            if (x * x + y * y >= lo && gcd(x, y) == 1) r.block(x, y);
    assert(reference_rows == 6 * counts[0]);
    assert(fflush(stdout) == 0 && !ferror(stdout));
    for (auto c : counts) cerr << c << " ";
    cerr << "reference rows " << reference_rows << " remaining rows " << remaining_rows
         << endl;
}
