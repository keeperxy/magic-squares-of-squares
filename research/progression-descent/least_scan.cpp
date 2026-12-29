// Exhaust the seven squares at the least coefficient corner.
// See least-scan.md for the norm representatives, bounds and coverage.
#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <charconv>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <mutex>
#include <string_view>
#include <thread>
#include <vector>

#include <gmpxx.h>

namespace {
using I = std::int64_t;
using U = std::uint64_t;
using Index = std::uint32_t;
using Wide = __uint128_t;
constexpr I limit = 10'000'000'000;
constexpr Index none = std::numeric_limits<Index>::max();

[[noreturn]] void fail(const char* message) {
    std::cerr << message << '\n';
    std::exit(2);
}

struct Seed {
    I z, y;  // z + y sqrt(2), of norm -x^2, with x < z <= 7x
};

struct Factor {
    I p, a, b;  // p = r^2 - 2s^2, (r + s sqrt(2))^2 = a + b sqrt(2)
};

Seed advance(Seed u) {
    return {3*u.z + 4*u.y, 2*u.z + 3*u.y};
}

Seed multiply(Seed u, I a, I b, I x) {
    Seed t{a*u.z + 2*b*u.y, a*u.y + b*u.z};
    if (t.z <= x) return advance(t);
    if (t.z > 7*x) return {3*t.z - 4*t.y, 3*t.y - 2*t.z};
    return t;
}

// Insert a factor p. For a repeated p, only the two extreme blocks need
// multiplication by the nonrational factors. Keep the block order here.
void extend(const std::vector<Seed>& prev, std::vector<Seed>& next,
            Factor f, std::size_t block, I x) {
    next.clear();
    for (std::size_t i = 0; i < block; ++i)
        next.push_back(multiply(prev[i], f.a, f.b, x));
    for (auto u : prev)
        next.push_back({f.p*u.z, f.p*u.y});
    for (std::size_t i = prev.size() - block; i < prev.size(); ++i)
        next.push_back(multiply(prev[i], f.a, -f.b, x));
}

struct Primes {
    I bound;
    std::vector<bool> composite;
    std::vector<Factor> small;
    U expected = 0;

    // In the reduced sector r > 2s > 0 there is one representation per
    // odd split prime. Only the smaller factors are needed recursively.
    template<class Visit>
    void row(I s, I end, Visit visit) const {
        for (I r = 2*s + 1; r*r <= end + 2*s*s; r += 2) {
            I p = r*r - 2*s*s;
            if (!composite[p/2]) visit(Factor{p, r*r + 2*s*s, 2*r*s});
        }
    }

    explicit Primes(I end) : bound(end), composite(end/2 + 1) {
        I root = 1;
        while ((root+1)*(root+1) <= end) ++root;
        for (I p = 3; p <= root; p += 2)
            if (!composite[p/2])
                for (I n = p*p; n <= end; n += 2*p) composite[n/2] = true;
        for (I p = 7; p <= end; p += 2)
            if ((p%8 == 1 || p%8 == 7) && !composite[p/2]) ++expected;
        for (I s = 1; 2*s*s <= root; ++s)
            row(s, root, [&](Factor f) { small.push_back(f); });
        std::sort(small.begin(), small.end(),
                  [](Factor f, Factor g) { return f.p < g.p; });
    }
};

struct Totals {
    U primes = 0, roots = 0, seeds = 0, pairs = 0, comparisons = 0;
    U congruences = 0, distinct = 0, solutions = 0;

    Totals& operator+=(const Totals& t) {
        primes += t.primes;
        roots += t.roots;
        seeds += t.seeds;
        pairs += t.pairs;
        comparisons += t.comparisons;
        congruences += t.congruences;
        distinct += t.distinct;
        solutions += t.solutions;
        return *this;
    }
};

std::mutex output;

struct Search {
    const Primes& primes;
    const I lower;
    const unsigned steps;
    Totals total;
    // At most eleven prime factors with multiplicity since 7^12 > 10^10.
    std::array<std::vector<Seed>, 12> levels;
    std::vector<Seed> ordered;
    std::vector<U> delta;
    std::vector<Index> link;
    std::array<Index, 1 << 14> heads;

    Search(const Primes& p, I start)
        : primes(p), lower(start), steps(std::bit_width(U(p.bound-1))) {
        levels[0].push_back({7, 5});
        heads.fill(none);
    }

    static Index bucket(U d) {
        return (d * 0x9e3779b97f4a7c15ULL) >> (64-14);
    }

    // Only candidates passing the full 64-bit congruence get here.
    void check(I x, Index ai, Index bi, Index ci) {
        ++total.congruences;
        if (ai == bi || ai == ci) return;
        ++total.distinct;
        auto root = [&](Index index) {
            const auto& seed = ordered[index/steps];
            mpz_class z(static_cast<long>(seed.z)), y(static_cast<long>(seed.y));
            for (unsigned j = 0; j < index%steps; ++j) {
                mpz_class next = 3*z + 4*y;
                y = 2*z + 3*y;
                z = next;
            }
            return z;
        };
        mpz_class a = root(ai), b = root(bi), c = root(ci), least(static_cast<long>(x));
        if (least < a && a < b && b < c && a*a + b*b == least*least + c*c) {
            ++total.solutions;
            std::lock_guard lock(output);
            std::cout << "Seven-square hit x a b c: " << x << ' ' << a << ' '
                      << b << ' ' << c << std::endl;
        }
    }

    void scan(I x, const std::vector<Seed>& seeds) {
        ++total.roots;
        total.seeds += seeds.size();
        ordered = seeds;
        std::sort(ordered.begin(), ordered.end(), [](Seed a, Seed b) { return a.z < b.z; });
        const Index count = ordered.size();
        delta.resize(count * steps);
        link.resize(delta.size());
        for (Index i = 0; i < count; ++i) {
            auto [z,y] = ordered[i];
            if (z <= x || z > 7*x || y <= 0 || (i && ordered[i-1].z == z))
                fail("Invalid or duplicate seed");
            // All arithmetic in this recurrence is deliberately modulo 2^64.
            U u = z, v = 3*z + 4*y;
            for (Index k = i*steps; k < (i+1)*steps; ++k) {
                U d = u*u - U(x)*U(x);
                U w = 6*v - u;
                u = v;
                v = w;
                delta[k] = d;
                auto& slot = heads[bucket(d)];
                link[k] = slot;
                slot = k;
            }
        }

        for (Index i = 0; i < count; ++i) {
            const auto b = ordered[i];
            for (Index j = i+1; j < i+count; ++j) {
                Index wrap = j >= count;
                Index t = wrap ? j-count : j;
                I c = wrap ? advance(ordered[t]).z : ordered[t].z;
                // The necessary condition on the two positive embeddings
                // is v_c < sqrt(2) v_b. Subsequent seeds are still larger.
                Wide d = 2*c - b.y;
                if (2*d*d >= Wide(9)*b.z*b.z) break;
                ++total.pairs;
                total.comparisons += steps - wrap;
                for (Index n = 0; n < steps-wrap; ++n) {
                    Index bi = i*steps + n, ci = t*steps + n + wrap;
                    U target = delta[ci] - delta[bi];
                    for (Index a = heads[bucket(target)]; a != none; a = link[a])
                        if (delta[a] == target) check(x, a, bi, ci);
                }
            }
        }
        for (U d : delta) heads[bucket(d)] = none;
    }

    void descend(I x, Factor f, std::size_t end, unsigned depth) {
        const auto block = levels[depth].size();
        const I largest = primes.bound / f.p;
        while (x <= largest) {
            x *= f.p;
            extend(levels[depth], levels[depth+1], f, block, x);
            ++depth;
            if (x > lower) scan(x, levels[depth]);
            for (std::size_t i = 0; i < end; ++i) {
                Factor g = primes.small[i];
                if (g.p >= f.p || g.p*x > primes.bound) break;
                descend(x, g, i, depth);
            }
        }
    }

    void run(std::atomic<I>& task) {
        for (;;) {
            I s = task.fetch_add(1);
            if (2*s*s > primes.bound) return;
            primes.row(s, primes.bound, [&](Factor f) {
                ++total.primes;
                descend(1, f, primes.small.size(), 0);
            });
        }
    }
};

I parse(std::string_view s) {
    I n;
    auto [end, error] = std::from_chars(s.data(), s.data() + s.size(), n);
    if (error != std::errc{} || end != s.data() + s.size()) fail("Invalid integer");
    return n;
}
}  // namespace

int main(int argc, char** argv) {
    static_assert(sizeof(long) >= 8);
    if (argc < 2 || argc > 4) fail("Usage: least_scan upper [workers [lower_exclusive]]");
    I upper = parse(argv[1]);
    I workers = argc >= 3 ? parse(argv[2]) : 1;
    I lower = argc == 4 ? parse(argv[3]) : 0;
    if (upper < 2 || upper > limit || lower < 0 || lower >= upper ||
        workers < 1 || workers > 256)
        fail("Require 0 <= lower < upper <= 10^10, upper >= 2, 1..256 workers");
    Primes primes(upper);
    std::atomic<I> task{1};
    std::vector<std::thread> pool;
    std::vector<Totals> results(workers);
    for (I j = 0; j < workers; ++j) {
        pool.emplace_back([&, j] {
            Search search(primes, lower);
            search.run(task);
            results[j] = search.total;
        });
    }
    for (auto& worker : pool) worker.join();
    Totals t;
    for (const auto& result : results) t += result;
    if (t.primes != primes.expected) fail("Split prime count mismatch");
    std::cout << "Least-root interval: (" << lower << ", " << upper << "]\n"
              << "Split primes through upper: " << t.primes << '\n'
              << "Admissible x > 1 in interval: " << t.roots << '\n'
              << "Seeds: " << t.seeds << '\n'
              << "Close seed pairs: " << t.pairs << '\n'
              << "Shifted comparisons: " << t.comparisons << '\n'
              << "64-bit congruences: " << t.congruences << '\n'
              << "With distinct indices: " << t.distinct << '\n'
              << "Seven-square hits: " << t.solutions << '\n';
    return t.solutions ? 1 : 0;
}
