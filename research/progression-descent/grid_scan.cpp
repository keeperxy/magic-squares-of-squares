// Exhaust nine-square grids by their least root. See grid-scan.md.
#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <charconv>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <mutex>
#include <string_view>
#include <thread>
#include <vector>

#include <gmpxx.h>

namespace {
using I = std::int64_t;
using U = std::uint64_t;
using Byte = std::uint8_t;
using Wide = __uint128_t;
constexpr I limit = 1'000'000'000'000;
constexpr int shifts = std::bit_width(U(limit - 1));

[[noreturn]] void fail(const char* reason) {
    std::cerr << reason << '\n';
    std::exit(2);
}

struct Seed {
    I z, y;  // z + y sqrt(2), of norm -x^2

    Seed advance() const { return {3*z + 4*y, 2*z + 3*y}; }

    // Multiply by a + b sqrt(2), then restore x < z <= 7x for the new x.
    Seed lift(I a, I b, I x) const {
        Seed t{a*z + 2*b*y, a*y + b*z};
        if (t.z <= x) return t.advance();
        if (t.z > 7*x) return {3*t.z - 4*t.y, 3*t.y - 2*t.z};
        return t;
    }
};

// At an inert prime, (z/x,y/x) has (p+1)/2 possibilities up to sign.
// The bit in position n tests all four missing squares at common shift n.
template<int p>
struct Filter {
    static constexpr int count = (p+1)/2;
    static_assert(p%8 == 3 || p%8 == 5);
    Byte code[p][p]{};
    U masks[count][count]{};

    Byte operator()(Seed s) const { return code[s.z%p][s.y%p]; }

    Filter() {
        bool square[p]{};
        for (int i = 0; i < p; ++i) square[i*i%p] = true;
        int value[count][shifts];
        int k = 0;
        // One of (z,y) and (-z,-y), with 2y^2-z^2=1.
        for (int z = 0; z <= p/2; ++z) {
            for (int y = 0; y < p; ++y) {
                if ((!z && y > p/2) || (2*y*y - z*z - 1)%p) continue;
                if (k == count) fail("Too many local classes");
                for (int t = 1; t < p; ++t) code[t*z%p][t*y%p] = k;
                Seed w{z,y};
                for (int n = 0; n < shifts; ++n) {
                    value[k][n] = w.z*w.z%p;
                    w = w.advance();
                    w = {w.z%p, w.y%p};
                }
                ++k;
            }
        }
        if (k != count) fail("Wrong local class count");
        for (int i = 0; i < count; ++i) {
            for (int j = 0; j < count; ++j) {
                for (int n = 0; n < shifts; ++n) {
                    int b = value[i][n], c = value[j][n], a = (1+c+p-b)%p;
                    if (square[a] && square[2*(1+a)%p] &&
                        square[2*(b+c)%p] && square[2*(a+c)%p])
                        masks[i][j] |= U(1) << n;
                }
            }
        }
    }
};

template<int p> const Filter<p> sieve;
struct Codes {
    Byte r, s, t, u;
    explicit Codes(Seed w) : r(sieve<67>(w)), s(sieve<83>(w)),
                              t(sieve<107>(w)), u(sieve<131>(w)) {}
    U allowed(Codes c) const {
        return sieve<67>.masks[r][c.r] & sieve<83>.masks[s][c.s] &
               sieve<107>.masks[t][c.t] & sieve<131>.masks[u][c.u];
    }
};

template<int p> U extra(Seed b, Seed c) {
    return sieve<p>.masks[sieve<p>(b)][sieve<p>(c)];
}

struct Factor {
    I p, a, b;  // (r + s sqrt(2))^2 = a + b sqrt(2)
    Factor(I r, I s) : p(r*r - 2*s*s), a(r*r + 2*s*s), b(2*r*s) {}
};

I isqrt(I n) {
    I t = std::sqrt(double(n));
    while (t*t > n) --t;
    while ((t+1)*(t+1) <= n) ++t;
    return t;
}

struct Primes {
    I bound, root;
    std::vector<int> divisor;
    std::vector<Factor> small;
    struct Split { I p, sqrt2; };
    std::vector<Split> split;

    explicit Primes(I end) : bound(end), root(isqrt(end)), divisor(root+1) {
        for (I p = 2; p <= root; ++p) {
            if (divisor[p]) continue;
            for (I m = p; m <= root; m += p) divisor[m] = p;
        }
        for (I s = 1; 2*s*s <= root; ++s) {
            for (I r = 2*s+1; r*r <= root+2*s*s; r += 2) {
                Factor f(r,s);
                I p = f.p;
                if (divisor[p] != p) continue;
                small.push_back(f);
                // r/s is a square root of 2 in the field of p elements.
                I d = r, t = s;
                for (I k = p-2; k; k >>= 1, t = t*t%p)
                    if (k&1) d = d*t%p;
                if (d*d%p != 2) fail("Invalid split prime");
                split.push_back({p,d});
            }
        }
        std::sort(small.begin(), small.end(),
                  [](Factor f, Factor g) { return f.p < g.p; });
    }

    // Sieve one row of r^2 - 2s^2 > floor(sqrt(bound)), visiting odd r.
    // A split divisor gives two progressions. An inert one must divide s.
    template<class Visit>
    void row(I s, std::vector<Byte>& marked, Visit visit) const {
        I first = std::max(2*s+1, (isqrt(root+2*s*s)+1) | I(1));
        I last = isqrt(bound+2*s*s);
        if (last < first) return;
        I length = (last-first)/2+1;
        marked.assign(length, 0);
        auto strike = [&](I p, I residue) {
            I offset = (residue - first)%p;
            if (offset < 0) offset += p;
            if (offset & 1) offset += p;
            for (I i = offset/2; i < length; i += p) marked[i] = 1;
        };
        for (auto [p,d] : split) {
            strike(p, d*s);
            strike(p, -d*s);
        }
        for (I t = s; t > 1;) {
            I p = divisor[t];
            if (p%8 == 3 || p%8 == 5) strike(p, 0);
            do { t /= p; } while (t%p == 0);
        }
        for (I i = 0; i < length; ++i)
            if (!marked[i]) visit(Factor(first+2*i, s));
    }
};

struct Totals {
    U primes = 0, roots = 0, seeds = 0, pairs = 0, wraps = 0;
    U checked = 0, hits = 0;
    void add(const Totals& t) {
        primes += t.primes;
        roots += t.roots;
        seeds += t.seeds;
        pairs += t.pairs;
        wraps += t.wraps;
        checked += t.checked;
        hits += t.hits;
    }
};

std::mutex output;

mpz_class shifted_square(Seed seed, int n) {
    mpz_class z(static_cast<long>(seed.z)), y(static_cast<long>(seed.y));
    while (n-- > 0) {
        mpz_class next = 3*z + 4*y;
        y = 2*z + 3*y;
        z = next;
    }
    return z*z;
}

bool square(const mpz_class& n) { return mpz_perfect_square_p(n.get_mpz_t()); }

struct Search {
    const Primes& primes;
    const I lower;
    const U active;
    Totals total;
    std::array<std::vector<Seed>, 15> levels;  // 7^15 > 10^12
    std::vector<Seed> ordered;
    std::vector<Codes> codes;

    Search(const Primes& table, I start)
        : primes(table), lower(start), active((U(1) << std::bit_width(U(table.bound-1))) - 1) {
        levels[0].push_back({7,5});
    }

    void exact(I x, Seed b, Seed c, U mask) {
        mask &= extra<109>(b,c) & extra<139>(b,c);
        if (!mask) return;
        mask &= extra<157>(b,c) & extra<179>(b,c);
        while (mask) {
            ++total.checked;
            int n = std::countr_zero(mask);
            mask &= mask-1;
            mpz_class X(static_cast<long>(x));
            X *= X;
            mpz_class B = shifted_square(b,n), C = shifted_square(c,n), A = X+C-B;
            if (X < A && A < B && B < C && square(A) && square(2*(X+A)) &&
                square(2*(B+C)) && square(2*(A+C))) {
                ++total.hits;
                std::lock_guard lock(output);
                std::cout << "Ordered corner squares: " << X << ' ' << A << ' '
                          << B << ' ' << C << std::endl;
            }
        }
    }

    void scan(I x, const std::vector<Seed>& seeds) {
        ++total.roots;
        const std::size_t size = seeds.size();
        total.seeds += size;
        ordered = seeds;
        std::sort(ordered.begin(), ordered.end(), [](Seed a, Seed b) { return a.z < b.z; });
        ordered.reserve(2*size);
        codes.clear();
        codes.reserve(2*size);
        for (auto u : ordered) codes.emplace_back(u);
        // Append just the initial segment that can wrap around the unit interval.
        auto close = [](Seed b, Seed c) {
            Wide d = 2*c.z - b.y;
            return 2*d*d < Wide(9)*b.z*b.z;
        };
        for (std::size_t j = 0; j < size; ++j) {
            Seed c = ordered[j].advance();
            if (!close(ordered[size-1], c)) break;
            ordered.push_back(c);
            codes.emplace_back(c);
        }
        // The upper endpoint for c increases with b.
        std::size_t end = 1;
        for (std::size_t i = 0; i < size; ++i) {
            Seed b = ordered[i];
            if (b.z <= x || b.z > 7*x || b.y <= 0 || (i && ordered[i-1].z == b.z))
                fail("Invalid seed");
            if (end <= i) end = i+1;
            while (end < ordered.size() && close(b, ordered[end])) ++end;
            total.pairs += end-i-1;
            if (end > size) total.wraps += end-size;
            Codes row = codes[i];
            for (std::size_t j = i+1; j < end; ++j) {
                U mask = row.allowed(codes[j]) & (active >> (j >= size));
                if (mask) exact(x, b, ordered[j], mask);
            }
        }
    }

    void descend(I x, Factor f, std::size_t last, unsigned depth) {
        auto block = levels[depth].size();
        const I max_base = primes.bound/f.p;
        while (x <= max_base) {
            x *= f.p;
            const auto& prev = levels[depth];
            auto& next = levels[++depth];
            next.clear();
            // Previous powers of f.p are in blocks of equal length.
            // Rational multiplication fills every interior block.
            for (std::size_t i = 0; i < block; ++i)
                next.push_back(prev[i].lift(f.a, f.b, x));
            for (auto u : prev) next.push_back({f.p*u.z, f.p*u.y});
            for (std::size_t i = prev.size()-block; i < prev.size(); ++i)
                next.push_back(prev[i].lift(f.a, -f.b, x));
            if (x > lower) scan(x, next);
            for (std::size_t j = 0; j < last; ++j) {
                Factor g = primes.small[j];
                if (g.p*x > primes.bound) break;
                descend(x, g, j, depth);
            }
        }
    }

    void run(std::atomic<I>& task) {
        std::vector<Byte> marked;
        const I count = primes.small.size();
        for (;;) {
            I i = task.fetch_add(1);
            if (i < count) {
                ++total.primes;
                descend(1, primes.small[i], i, 0);
            } else {
                I s = i-count+1;
                if (2*s*s > primes.bound) return;
                primes.row(s, marked, [&](Factor f) {
                    ++total.primes;
                    descend(1, f, count, 0);
                });
            }
        }
    }
};

I parse(std::string_view s) {
    I n;
    auto [end, error] = std::from_chars(s.data(), s.data()+s.size(), n);
    if (error != std::errc{} || end != s.data()+s.size()) fail("Invalid argument");
    return n;
}
}  // namespace

int main(int argc, char** argv) {
    static_assert(sizeof(long) >= 8);
    if (argc < 2 || argc > 4) fail("Usage: grid_scan upper [workers [lower_exclusive]]");
    I upper = parse(argv[1]), workers = argc >= 3 ? parse(argv[2]) : 1;
    I lower = argc == 4 ? parse(argv[3]) : 0;
    if (upper < 2 || upper > limit || lower < 0 || lower >= upper ||
        workers < 1 || workers > 256)
        fail("Require 0 <= lower < upper <= 10^12, upper >= 2, 1..256 workers");
    Primes primes(upper);
    std::atomic<I> task{0};
    std::vector<std::thread> pool;
    std::vector<Totals> results(workers);
    for (I i = 0; i < workers; ++i) {
        pool.emplace_back([&, i] {
            Search search(primes, lower);
            search.run(task);
            results[i] = search.total;
        });
    }
    for (auto& worker : pool) worker.join();
    Totals t;
    for (const auto& result : results) t.add(result);
    std::cout << "Least-root interval: (" << lower << ", " << upper << "]\n"
              << "Split primes through upper: " << t.primes << '\n'
              << "Admissible x > 1 in interval: " << t.roots << '\n'
              << "Seeds: " << t.seeds << '\n'
              << "Close seed pairs: " << t.pairs << '\n'
              << "Shifted comparisons: " << t.pairs*std::bit_width(U(upper-1))-t.wraps << '\n'
              << "GMP checks: " << t.checked << '\n'
              << "Ordered grids: " << t.hits << '\n';
    return t.hits ? 1 : 0;
}
