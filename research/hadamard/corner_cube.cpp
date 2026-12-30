// Odd balanced corner M = p^k at the missing vertex of denominator M^3.
#include "variable_local.hpp"
#include <bit>
#include <string>

constexpr int limit = 10000000;
using wide = __int128;
vector<int> primes, base;
array<i64, 5> stats{};

void prepare(int hi) {
    base.resize(hi + 1);
    vector<bool> seen(2 * hi + 1);
    for (int p = 2; p <= 2 * hi; ++p) {
        if (seen[p]) continue;
        for (int j = p; j <= 2 * hi; j += p) seen[j] = true;
        if (p % 8 == 1 || p % 8 == 7) primes.push_back(p);
        if (p % 4 != 1) continue;
        for (i64 j = p; j <= hi;) {
            base[j] = p;
            if (j > hi / p / p) break;
            j *= i64(p) * p;
        }
    }
    FILE *f = fopen("variable_tables.bin", "rb");
    assert(f);
    for (int q = 3; q <= BMAX; q += 2) {
        bool prime = true;
        for (int z = 2; z * z <= q; z++)
            if (q % z == 0) prime = false;
        if (!prime) continue;
        int p;
        assert(fread(&p, sizeof(p), 1, f) == 1 && p == q);
        tables.emplace_back(q);
        auto &z = tables.back();
        assert(fread(z.tab.data(), sizeof(Table), z.tab.size(), f) == z.tab.size());
    }
    assert(fgetc(f) == EOF && !ferror(f));
    fclose(f);
    assert(tables.size() == 109);
}

struct Factor {
    i64 q;
    int h;
    unsigned options = 0;
};
struct Check {
    unsigned pattern;
    array<int, 16> rows;
};

struct Run {
    int a, b, m, p, j;
    i64 x, y;
    wide A, B, n;
    vector<Factor> fs;
    vector<Check> checks[25];
    array<unsigned, 4> use{};

    // Every prime divisor is +/-1 mod 8 and each input is at most 3 M^2.
    void factor(i64 q) {
        assert(q > 0 && q <= 3LL * m * m);
        for (i64 l : primes) {
            if (l * l > q) break;
            if (q % l) continue;
            int h = 0;
            do {
                q /= l;
                h++;
            } while (q % l == 0);
            fs.push_back({l, h});
        }
        if (q > 1) fs.push_back({q, 1});
    }
    unsigned pattern(const Prime &r) const {
        unsigned mask = 0;
        for (unsigned i = 0; i < fs.size(); i++) {
            i64 q = fs[i].q;
            if (r.chi(q % 4 == 1 ? q : -q) == -1) mask |= 1U << i;
        }
        return mask;
    }
    int signature(unsigned pat) const {
        int result = 0;
        for (int l = 0; l < 4; ++l) result |= (popcount(pat & use[l]) & 1) << l;
        return result;
    }
    static int allowed(const Sig &s, int f) {
        int rows = 0;
        for (int t = 0; t < 4; t++) rows |= ((s[t] >> f) & 1) << t;
        return rows;
    }
    // Apply each check when all factors seen by its character have a slot.
    void add(const Prime &r, const Sig &s, int flip) {
        if (s == Sig{65535, 65535, 65535, 65535}) return;
        Check z{pattern(r), {}};
        for (int f = 0; f < 16; ++f) z.rows[f] = allowed(s, f ^ flip);
        checks[bit_width(z.pattern)].push_back(z);
    }
    // The four bitsets use[l] hold primes assigned to the respective lines.
    // rows is a mask of the possible sign rows s, initially all four.
    void visit(unsigned i, int rows) {
        for (const Check &z : checks[i]) {
            rows &= z.rows[signature(z.pattern)];
            if (!rows) return;
        }
        if (i < fs.size()) {
            for (unsigned opts = fs[i].options; opts; opts &= opts - 1) {
                int slot = countr_zero(opts);
                if (slot < 4) use[slot] |= 1U << i;
                visit(i + 1, rows);
                if (slot < 4) use[slot] ^= 1U << i;
            }
            return;
        }
        if (!(use[2 * j] | use[2 * j + 1])) return;
        stats[3] += popcount(unsigned(rows));
        trace("check", rows);
        for (int slot = 0; slot < 4; slot++) {
            for (unsigned bits = use[slot]; bits; bits &= bits - 1) {
                i64 q = fs[countr_zero(bits)].q;
                if (q > 100000000) continue;
                Prime r{int(q)};
                Sig s = r.vanishing(slot, r.mod(i64(A % q)), r.mod(i64(B % q)),
                                    r.mod(i64(n % q)));
                int f = signature(pattern(r));
                if (j == 0 && r.chi(p) < 0) f ^= 15;
                rows &= allowed(s, f);
                if (!rows) return;
            }
        }
        stats[4] += popcount(unsigned(rows));
        trace("survives", rows);
    }
    void trace(const char *tag, int rows) const {
        cout << tag << ' ' << m << ' ' << a << ' ' << b << ' ' << j << ' ' << rows;
        for (int u = 0; u < 4; ++u)
            for (unsigned bits = use[u]; bits; bits &= bits - 1)
                cout << ' ' << fs[countr_zero(bits)].q << '/' << u;
        cout << '\n';
    }
    void block(int a0, int b0, int m0) {
        a = a0;
        b = b0;
        m = m0;
        p = base[m];
        stats[0]++;
        i64 c = i64(a) * a - i64(b) * b, d = 2LL * a * b;
        x = abs(a * c - b * d);
        y = abs(a * d + b * c);
        n = wide(x) * x + wide(y) * y;
        A = wide(x) * x - wide(y) * y;
        B = 2 * wide(x) * y;
        assert(gcd(x, y) == 1 && n == wide(m) * m * m);
        // Up to conjugation A+iB = (c+id)^3. Split both sextics.
        fs.clear();
        factor(abs(c + d));
        factor(abs(c - d));
        factor(abs(i64(m) * m + 4 * c * d));
        factor(abs(i64(m) * m - 4 * c * d));
        assert(fs.size() <= 24);
        Prime pr(p);
        int root = pr.mod(-(x % p) * pr.powmod(y, p - 2));
        for (unsigned k = 0; k < fs.size(); ++k) {
            i64 q = fs[k].q;
            for (unsigned l = 0; l < k; l++) assert(q != fs[l].q);
            assert((q % 8 == 1 || q % 8 == 7) && ((A + B) % q == 0 || (A - B) % q == 0));
            assert(pr.chi(q) == (q % 16 == 1 || q % 16 == 15 ? 1 : -1));
        }
        for (j = 0; j < 2; j++) {
            bool eligible = false;
            i64 choices = 1;
            for (auto &g : fs) {
                i64 q = g.q;
                int mask = pr.chi(q) == 1 ? 15 : (j == 0 ? 12 : 3);
                // Bits 0..3 name outer lines, bit 4 means omission.
                bool forced = q % 12 == 5 || q % 12 == 7;
                g.options = forced ? (g.h % 2 ? mask : 16) : (mask | 16);
                if (g.options & (3U << (2 * j))) eligible = true;
                choices *= popcount(g.options);
            }
            if (!eligible) continue;
            stats[1]++;
            assert(choices <= INT64_MAX - stats[2]);
            stats[2] += choices;
            for (unsigned i = 0; i <= fs.size(); ++i) checks[i].clear();
            array<int, 4> dc{1, 1, 1, 1};
            dc[j] = p;
            // Taking both T=1 and T=3 is a relaxation of the balanced pole.
            add(pr, pr.deficient(j, 3, root, dc), 0);
            for (const Tests &z : tables) {
                int r = z.p;
                if (n % r == 0 || (A + B) % r == 0 || (A - B) % r == 0) continue;
                int ac = z.ch(dc[0]), bc = z.ch(dc[1]);
                auto s = z.tab[z.index(x % r, y % r)][dkey(ac, bc, 1, 1)];
                add(Prime(r), s, ac < 0 ? 15 : 0);
            }
            visit(0, 15);
        }
    }
};
int main(int argc, char **argv) {
    assert(argc == 3);
    int lo = stoi(argv[1]), hi = stoi(argv[2]);
    assert(1 <= lo && lo <= hi && hi <= limit);
    prepare(hi);
    Run run;
    for (int a = 1; a * a <= hi; a += 2)
        for (int b = 2; a * a + b * b <= hi; b += 2) {
            int m = a * a + b * b;
            if (m >= lo && base[m] && gcd(a, b) == 1) run.block(a, b, m);
        }
    assert(fflush(stdout) == 0 && !ferror(stdout));
    for (auto count : stats) cerr << count << ' ';
    cerr << endl;
    return stats[4] != 0;
}
