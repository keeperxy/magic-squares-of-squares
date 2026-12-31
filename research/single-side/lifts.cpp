// Finite local certificates for a single prime shared at one corner.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using i64 = int64_t;
using byte_t = unsigned char;
struct Elem {
    int a, b;
};
struct Model {
    int p, g, G, e;
    Elem alpha, t;
    int sign;
};
void require(bool cond) {
    if (!cond)
        throw logic_error("certificate failure");
}
bool prime(int p) {
    if (p < 2)
        return false;
    for (int i = 2; i * i <= p; ++i)
        if (p % i == 0)
            return false;
    return true;
}
bool split(int p) { return p % 8 == 1 || p % 8 == 7; }
int cycle(int p) { return (p - (split(p) ? 1 : -1)) / 2; }
Elem mul(Elem x, Elem y) {
    i64 a = i64(x.a) * y.a + 2 * i64(x.b) * y.b;
    i64 b = i64(x.a) * y.b + i64(x.b) * y.a;
    require(0 < a && a < (i64(1) << 31) && -a < b && b < a);
    return {int(a), int(b)};
}
int mod(i64 x, int p) {
    int r = x % p;
    return r < 0 ? r + p : r;
}
// For each split prime choose one generator and both possible orientations.
// Keep alpha^g in (1,eta) by a running unit correction. Only one extra
// power of eta can satisfy the trace bound for t.
vector<Model> models(bool diagonal) {
    const int bound = diagonal ? 100000000 : 1000000;
    vector<bool> composite(bound);
    for (int i = 2; i * i < bound; ++i)
        if (!composite[i])
            for (int j = i * i; j < bound; j += i)
                composite[j] = true;
    // Only one residue mod 8 occurs in diagonal mode.
    auto relevant = [&](int p) {
        return (diagonal ? p % 8 == 1 : split(p)) && !composite[p];
    };
    const int stride = diagonal ? 8 : 1;
    vector<Elem> gen(bound / stride);
    for (int r = 1; r * r < 3 * bound; r += 2)
        for (int s = 1; r * r + 2 * s * s < 3 * bound; ++s) {
            int p = abs(r * r - 2 * s * s);
            if (p >= 7 && p < bound && relevant(p) && r * r + 2 * s * s < 3 * p)
                gen[p / stride] = {r * r + 2 * s * s, 2 * r * s};
        }
    vector<Model> all;
    for (int p = 7; p < bound; ++p)
        if (relevant(p)) {
            auto [a, b] = gen[p / stride];
            require(i64(a) * a - 2 * i64(b) * b == i64(p) * p && gcd(a, b) == 1 && b > 0);
            for (int v : {b, -b}) {
                Elem alpha = {a, v}, w = {1, 0};
                int e = 0, g = 0;
                for (i64 G = p; G < bound; G *= p) {
                    ++g;
                    w = mul(w, alpha);
                    while (w.b < 0) {
                        w = mul(w, {3, 2});
                        ++e;
                    }
                    while (w.a > 3 * G) {
                        w = mul(w, {3, -2});
                        --e;
                    }
                    require(w.b > 0 && w.a < 3 * G && w.a > G);
                    for (int j = 0; j < 2; ++j) {
                        auto t = j ? mul(w, {3, 2}) : w;
                        if (t.a >= 4 * G)
                            continue;
                        if (diagonal) {
                            all.push_back({p, g, int(G), e + j, alpha, t, 0});
                            continue;
                        }
                        for (int sign : {1, -1}) {
                            if (sign == 1 && t.a >= 3 * G)
                                continue;
                            all.push_back({p, g, int(G), e + j, alpha, t, sign});
                        }
                    }
                }
            }
        }
    return all;
}
// A cycle of norm-one elements modulo sign over an odd prime.
// val[i] is the squared real coordinate of lambda*el[i]. For a split
// auxiliary prime, other[i] gives el[i]^(-2) in one component.
struct Field {
    int p, d, eta;
    vector<int> inv, root, val, other, index;
    vector<Elem> el;
    vector<byte_t> allowed[2];
    int red(i64 x) const { return mod(x, p); }
    int sq(i64 x) const { return red(x * x); }
    Elem prod(Elem x, Elem y) const {
        return {red(i64(x.a) * y.a + 2 * i64(x.b) * y.b),
                red(i64(x.a) * y.b + i64(x.b) * y.a)};
    }
    int encode(Elem v, int den) const {
        int a = red(i64(v.a) * inv[den % p]), b = red(i64(v.b) * inv[den % p]);
        int j = index[a];
        require(j >= 0);
        // index[a] is a representative with first coordinate +/-a.
        Elem w = el[j];
        if ((w.a == a && w.b == b) || ((w.a + a) % p == 0 && (w.b + b) % p == 0))
            return j;
        require((w.a == a && (w.b + b) % p == 0) || ((w.a + a) % p == 0 && w.b == b));
        return (d - j) % d;
    }
    explicit Field(int l)
        : p(l), d(cycle(l)), inv(p), root(p, -1), val(d), other(d), index(p, -1) {
        inv[1] = 1;
        for (int i = 2; i < p; ++i)
            inv[i] = p - red(i64(p / i) * inv[p % i]);
        for (int i = 0; i < p; ++i)
            root[sq(i)] = i;
        for (int b = 1; b < p; ++b) {
            int a = root[red(1 + 2 * sq(b))];
            if (a < 0)
                continue;
            Elem w = {1, 0};
            el.clear();
            do {
                el.push_back(w);
                w = prod(w, {a, b});
            } while (w.b != 0);
            if (int(el.size()) == d)
                break;
        }
        require(int(el.size()) == d);
        for (int j = 0; j < d; ++j) {
            auto [a, b] = el[j];
            index[a] = index[(p - a) % p] = j;
            val[j] = sq(a + 2 * b); // squared real coordinate of lambda times this element
            if (split(p))
                other[j] = sq(red(a - i64(root[2]) * b));
        }
        eta = encode({3, 2}, 1);
    }
    bool mean(int a, int b) const { return root[(2 * (a + b)) % p] >= 0; }
    // Tabulate allowed (t,T) for each matching sign. In the first loop
    // i,b,j label w_i,w_b,w_j after division by lambda. The second
    // loop allows the auxiliary prime to be the other prime of x.
    void build() {
        for (auto &a : allowed)
            a.assign(d * d, 0);
        vector<vector<int>> at(p);
        for (int j = 0; j < d; ++j)
            at[val[j]].push_back(j);
        for (int i = 0; i < d; ++i)
            for (int b = 0; b < d; ++b) {
                int I = val[i], Z = val[b], t = mod(i - b, d);
                for (int s = 0; s < 2; ++s) {
                    int J = red(I + (s ? -1 : 1) * (Z - 1));
                    if (at[J].empty() || !mean(I, J) || !mean(Z, s ? I : J))
                        continue;
                    for (int j : at[J])
                        allowed[s][d * t + mod(i - j, d)] = 1;
                }
            }
        if (split(p))
            for (int t = 0; t < d; ++t)
                for (int j = 0; j < d; ++j) {
                    int Z = other[t], J = other[j];
                    for (int s = 0; s < 2; ++s)
                        if (red(Z + (s ? -1 : 1) * (1 - J)) == 0 && mean(1, J) &&
                            mean(Z, s ? 1 : J)) {
                            allowed[s][d * t + j] = 1;
                            allowed[s][d * ((d - t) % d) + (d - j) % d] = 1;
                        }
                }
    }
};
struct Test {
    int a, b, d, shift;
    const byte_t *row;
};
struct Pair {
    int k, m;
};
struct Stage {
    int r, M;
    vector<Field> places;
};
vector<Stage> setup(vector<int> steps, int top) {
    vector<Stage> stages;
    int M = 1;
    for (int r : steps) {
        stages.push_back({r, M, {}});
        for (int l = 3; l <= top; l += 2)
            if (prime(l) && M % cycle(l) && !(M * r % cycle(l))) {
                auto &f = stages.back().places.emplace_back(l);
                f.build();
            }
        M *= r;
    }
    return stages;
}
vector<Test> tests(const Model &z, const Stage &stage) {
    vector<Test> eq;
    for (auto &f : stage.places)
        if (f.p != z.p) {
            int t = f.encode(z.t, z.G), a = f.encode(z.alpha, z.p);
            require(t == mod(z.g * a + z.e * f.eta, f.d));
            // The diagonal is the negative-sign table after exchanging b and i.
            int shift = 0;
            if (z.sign == 0)
                shift = t = mod(-t, f.d);
            eq.push_back(
                {2 * a % f.d, f.eta, f.d, shift, f.allowed[z.sign <= 0].data() + t * f.d});
        }
    return eq;
}
// Lift every surviving pair in the two exponent coordinates.
vector<Pair> base_sieve(const Model &z, const vector<Stage> &stages) {
    vector<Pair> left = {{0, 0}}, tmp;
    for (auto &st : stages) {
        auto eq = tests(z, st);
        tmp.clear();
        for (auto v : left)
            for (int i = 0; i < st.r; ++i)
                for (int j = 0; j < st.r; ++j) {
                    int k = v.k + i * st.M, m = v.m + j * st.M;
                    bool ok = true;
                    for (auto &e : eq)
                        if (!e.row[(i64(k) * e.a + i64(m) * e.b + e.shift) % e.d]) {
                            ok = false;
                            break;
                        }
                    if (ok)
                        tmp.push_back({k, m});
                }
        left.swap(tmp);
        if (left.size() > 500000)
            throw logic_error("too many lifts");
    }
    return left;
}

// For an exponent lift (u,v) modulo r, let j = a*u+b*v mod r.
// Then start + h*j is the cycle label of T in this residue field.
struct Line {
    const Field *f;
    int a, b, t, start, h, side;
    bool accept(int j) const {
        int d = f->d, i = start + j * h;
        if (i >= d)
            i -= d;
        if (!f->allowed[side].empty())
            return f->allowed[side][t * d + i];
        // For larger residue fields use a direct necessary square test.
        int p = f->p, sg = side ? -1 : 1;
        auto [A, B] = f->el[i];
        // The lift representatives are modulo sign. Recover the actual squares.
        Elem s = f->prod(f->el[t], f->el[t]);
        int y2 = f->red(1 + i64(B) * (B + i64(sg) * f->red(i64(s.a) * B - i64(s.b) * A)));
        int y = f->root[y2];
        if (y < 0)
            return false;
        int n = f->red(9 - 8 * y2);
        if (n == 0)
            return true;
        Elem v = f->prod({A, -B}, {A, -B});
        Elem inv = {f->red(i64(s.a + sg * (1 - v.a)) * f->inv[n]),
                    f->red(i64(s.b + sg * v.b) * f->inv[n])};
        for (int a : {y, -y}) {
            Elem L = f->prod({3, 2 * a}, inv);
            int I = (L.a - 1 + p * ((L.a - 1) & 1)) / 2;
            if (f->root[I] < 0 || f->root[(L.a + 1) % p] < 0)
                continue;
            int jr = f->red(i64(L.a) * v.a + 2 * i64(L.b) * v.b);
            int zr = f->red(i64(L.a) * s.a - 2 * i64(L.b) * s.b);
            int J = (jr - 1 + p * ((jr - 1) & 1)) / 2;
            int Z = (zr - 1 + p * ((zr - 1) & 1)) / 2;
            if (f->mean(I, J) && f->mean(Z, side ? I : J))
                return true;
        }
        return false;
    }
};
struct RStep {
    int r;
    vector<int> rec;
    vector<Field> fields;
    RStep(int s, int n, int lim, int count) : r(s), rec(r) {
        rec[1] = 1;
        for (int i = 2; i < r; ++i)
            rec[i] = r - r / i * rec[r % i] % r;
        for (int h = 1; 2 * r * h - 1 <= lim && int(fields.size()) < count; ++h)
            if (n % h == 0) {
                for (int p : {2 * r * h - 1, 2 * r * h + 1})
                    if (cycle(p) == r * h && prime(p)) {
                        auto &f = fields.emplace_back(p);
                        if (f.d <= 3500)
                            f.build(); // Larger tables use the pointwise test in Line.
                    }
            }
    }
    bool force(const Model &z, Pair seed) const {
        require(fields.size() <= 40 && r < 300);
        Line eq[40];
        int len = 0;
        for (auto &f : fields)
            if (f.p != z.p) {
                int t = f.encode(z.t, z.G), a = f.encode(z.alpha, z.p);
                int h = f.d / r, iv = rec[h % r];
                int start = mod(2 * i64(a) * seed.k + i64(f.eta) * seed.m, f.d);
                if (z.sign == 0) {
                    t = mod(-t, f.d);
                    start = mod(start + t, f.d);
                }
                eq[len++] = {&f, (2 * a % r) * iv % r, (f.eta % r) * iv % r, t, start,
                             h,  int(z.sign <= 0)};
            }
        // Express all other linear forms in the first independent pair.
        int u = 0;
        while (u < len && eq[u].a == 0 && eq[u].b == 0)
            ++u;
        if (u == len)
            return false;
        swap(eq[0], eq[u]);
        int v = 1, det = 0;
        for (; v < len; ++v) {
            det = mod(eq[0].a * eq[v].b - eq[0].b * eq[v].a, r);
            if (det)
                break;
        }
        if (v == len)
            return false;
        swap(eq[1], eq[v]);
        int x = rec[det], a = eq[1].b * x % r, b = mod(-eq[0].b * x, r),
            c = mod(-eq[1].a * x, r), d = eq[0].a * x % r;
        for (int j = 2; j < len; ++j) {
            auto &e = eq[j];
            int p = (e.a * a + e.b * c) % r, q = (e.a * b + e.b * d) % r;
            e.a = p;
            e.b = q;
        }
        int values[2][300], n[2] = {};
        for (int i = 0; i < 2; ++i)
            for (int j = 0; j < r; ++j)
                if (eq[i].accept(j))
                    values[i][n[i]++] = j;
        for (int i = 0; i < n[0]; ++i)
            for (int j = 0; j < n[1]; ++j) {
                int s = values[0][i], t = values[1][j];
                if ((s * a + t * b) % r == 0)
                    continue; // Only u != 0 could obstruct the claimed divisibility.
                int k = 2;
                for (; k < len; ++k)
                    if (!eq[k].accept((eq[k].a * s + eq[k].b * t) % r))
                        break;
                if (k == len)
                    return false;
            }
        return true;
    }
};
int quarter_bits(int r) {
    i64 z = i64(r) * r * r * r;
    int v = 0;
    while (z > 1) {
        ++v;
        z >>= 1;
    }
    return v;
}
struct Job {
    int i;
    Pair ref;
    int quality;
};

int main(int argc, char **argv) {
    bool diagonal = argc == 2 && string(argv[1]) == "diagonal";
    require(argc == 1 || diagonal);
    constexpr int N = 1531530;
    const auto all = models(diagonal);
    const auto stages = setup({6, 5, 2, 3, 2, 3, 7, 2, 5, 11, 13, 2, 17}, 2600);
    require(N > (1 << 20) && stages.back().M * stages.back().r == 240 * N);
    vector<vector<Pair>> seeds(all.size());
    i64 final_count = 0;
#pragma omp parallel for schedule(dynamic, 32) reduction(+ : final_count)
    for (int i = 0; i < int(all.size()); ++i) {
        auto &z = all[i];
        auto left = base_sieve(z, stages);
        final_count += left.size();
        set<pair<int, int>> seen;
        for (auto v : left) {
            int k = mod(v.k + N / 2, N) - N / 2, m = mod(v.m + N / 2, N) - N / 2;
            require(abs(k) <= z.g && abs(m) <= 2 * z.g + 4);
            if (seen.emplace(k, m).second)
                seeds[i].push_back({k, m});
        }
    }
    vector<Job> jobs;
    for (int i = 0; i < int(all.size()); ++i)
        for (Pair seed : seeds[i])
            jobs.push_back({i, seed, 80});
    cout << "Models " << all.size() << ", final base classes " << final_count
         << ", reduced classes " << jobs.size() << endl;
    // quality counts certified quarter bits in a divisor of k-k0.
    for (int r = 19; r < 240; r += 2)
        if (prime(r)) {
            require(N % r != 0);
            auto rk = RStep(r, N, 48000, 15);
            int won = 0, done = 0, total = 0;
#pragma omp parallel for schedule(dynamic, 128) reduction(+ : won, done, total)
            for (int i = 0; i < int(jobs.size()); ++i) {
                Job &job = jobs[i];
                if (job.quality >= 868) {
                    ++done;
                    continue;
                }
                ++total;
                if (rk.force(all[job.i], job.ref)) {
                    job.quality += quarter_bits(r);
                    ++won;
                    if (job.quality >= 868)
                        ++done;
                }
            }
            cout << "Prime " << r << ", forced " << won << "/" << total << ", completed "
                 << done << endl;
            if (done == int(jobs.size()))
                break;
        }
    for (auto &job : jobs)
        require(job.quality >= 868);
    cout << "All divisors exceed 2^217." << endl;
}
