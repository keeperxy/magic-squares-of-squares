// Finite certificate for the two simultaneous Pell matches.
// See match-lifting.md and match-certificate.md. No input data files.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
constexpr int prime_limit = 521;
constexpr int line_limit = 53;
constexpr int cubic_limit = 263;
constexpr int n_cut = 524288;
constexpr int m_cut = 786432;

bool prime(int p) {
    for (int i = 2; i * i <= p; ++i)
        if (p % i == 0) return false;
    return p >= 2;
}

struct Local {
    int p, period;
    std::vector<int> u{1}, v{0}, root;
    std::vector<std::uint8_t> grid, quartic;

    int mod(int x) const { return (x % p + p) % p; }
    int sq(int x) const { return x * x % p; }
    int index(int m, int n) const { return n % period * period + m % period; }

    explicit Local(int prime) : p(prime), root(p, -1) {
        for (int x = 0; x < p; ++x) root[sq(x)] = x;
        do {
            int a = u.back(), b = v.back();
            u.push_back(mod(3 * a + 4 * b));
            v.push_back(mod(2 * a + 3 * b));
        } while (v.back() != 0);
        u.pop_back();
        v.pop_back();
        period = static_cast<int>(u.size());
    }

    // Test Q(Z) = (Z^2 + l Z + c)^2 - k (t +/- Z^2).
    // If side = +/- 1, divide off the known root on the indicated line.
    bool has_root(bool mixed, int m, int n, int side) const {
        int U = u[m % period], V = v[m % period];
        int R = u[n % period], W = v[n % period];
        int a = sq(U), b = sq(R), g = mod(b - 1);
        int D = mixed ? mod((a - 2) * g + 1) : mod(a + b + 2);
        int l = mixed ? mod(-2 * R) : mod(4 * R * W);
        int c = mixed ? mod(mod(2 * (a - 1) * g + 1) * D)
                      : mod((2 * b - 4 * a - 2) * D);
        int k = mixed ? mod(4 * a * mod((a - 1) * sq(g))) : mod(16 * a * sq(V));
        int t = mixed ? sq(D) : mod(2 * sq(D));
        if (side == 0) {
            for (int z = 0; z < p; ++z) {
                int value = sq(mod(sq(z) + l * z + c)) - k * (mixed ? t + sq(z) : t - sq(z));
                if (mod(value) == 0) return true;
            }
            return false;
        }
        int T = mod(R + side * 2 * W);
        int x = mixed ? mod(R - side * 2 * W + mod(4 * T * (sq(T) + 1)) * g)
                      : mod(D * side);
        int q2 = mod(2 * l + x);
        int q1 = mod(sq(l) + 2 * c + (mixed ? -k : k) + x * q2);
        int q0 = mod(2 * l * c + x * q1);
        if (mod(sq(c) - k * t + x * q0) != 0)
            throw std::logic_error("nonzero remainder at known root");
        for (int z = 0; z < p; ++z)
            if (mod(z * mod(z * mod(z + q2) + q1) + q0) == 0) return true;
        return false;
    }

    // X is the signed x, A the signed a, y is 1 or 0.
    // In the mixed pattern use both signs of e. Only squares of b matter.
    void prepare(bool mixed) {
        grid.assign(period * period, 0);
        for (int i = 0; i <= p; ++i) {
            int X = i == p ? 1 : i, y = i == p ? 0 : 1;
            int aa = mod(2 * y - sq(X)), A = root[aa];
            if (A < 0) continue;
            for (int n = 0; n < period; ++n) {
                int c = mod(u[n] * X + 2 * v[n] * y);
                int two_e2 = mod(sq(X) + sq(c));
                int bb = mod(two_e2 - aa), e = root[mod(two_e2 * ((p + 1) / 2))];
                if (e < 0 || root[bb] < 0 || root[mod(two_e2 - y)] < 0) continue;
                for (int m = 0; m < period; ++m) {
                    int r = u[m] * (mixed ? c : A);
                    int s = 2 * v[m] * (mixed ? e : y);
                    if (sq(mod(r + s)) == bb || sq(mod(r - s)) == bb)
                        grid[index(m, n)] = 1;
                }
            }
        }
        if (p <= line_limit) {
            quartic.resize(period * period);
            for (int n = 0; n < period; ++n)
                for (int m = 0; m < period; ++m)
                    quartic[index(m, n)] = has_root(mixed, m, n, 0);
        }
    }

    bool blocks_line(bool mixed, int j, int h, int m, int n, int side) const {
        for (int i = 0; i < period; ++i, m += 2 * j, n += 2 * h) {
            if (side == 0 ? !quartic[index(m, n)] : !has_root(mixed, m, n, side))
                return true;
        }
        return false;
    }
};

using Points = std::vector<std::pair<int, int>>;
using Tables = std::vector<Local>;

void lines(const Tables& tables, bool mixed) {
    std::uint64_t total = 0;
    int largest = 0;
    // h denotes the positive denominator k of the slope j/k.
    for (int h = 1; h <= (mixed ? 48 * 9 : 32); ++h) {
        for (int j = 1; j <= (mixed ? 21 : 54) * h; ++j) {
            if (!mixed && j < h) continue;
            if (mixed && !(h <= 32 && j >= 2 * h) &&
                !(j <= 48 && h <= 9 * j && j <= 2 * h)) continue;
            if (std::gcd(j, h) != 1) continue;
            for (int n0 = 0; n0 < 2 * h; ++n0) {
                int base = j * n0 / h;
                for (int m0 = base - 2; m0 <= base + 2; ++m0) {
                    int d = m0 * h - n0 * j;
                    if (std::abs(d) >= 2 * h || (!mixed && j == h && d <= 0)) continue;
                    int m = m0, n = n0;
                    while (m < 2 || n < 2) {
                        m += 2 * j;
                        n += 2 * h;
                    }
                    int side = (h == 1 && j == (mixed ? 2 : 1) && std::abs(d) == 1) ? d : 0;
                    auto obstruction = std::find_if(tables.begin(), tables.end(), [&](const Local& f) {
                        return f.p <= line_limit && f.blocks_line(mixed, j, h, m, n, side);
                    });
                    if (obstruction == tables.end()) {
                        std::cerr << "unresolved line " << j << ' ' << h << ' ' << m << ' ' << n << '\n';
                        throw std::logic_error("no line obstruction");
                    }
                    ++total;
                    largest = std::max(largest, obstruction->p);
                }
            }
        }
    }
    std::cout << "excluded line classes " << total << ", largest prime " << largest << '\n';
}

void finite_range(const Tables& tables, bool mixed) {
    Points points{{0, 0}};
    int step = 1;
    for (int f : {2, 3, 2, 5, 3, 2, 7, 11, 13}) {
        int next = step * f;
        std::vector<const Local*> added;
        for (const auto& t : tables)
            if (next % t.period == 0 && step % t.period != 0) added.push_back(&t);
        Points good;
        for (auto [r, s] : points) {
            for (int m = r; m < next; m += step) {
                for (int n = s; n < next; n += step) {
                    if (std::all_of(added.begin(), added.end(), [=](const Local* t) {
                        return t->grid[t->index(m, n)] != 0;
                    })) good.emplace_back(m, n);
                }
            }
        }
        points.swap(good);
        step = next;
    }
    std::cout << "residue pairs mod " << step << ' ' << points.size() << '\n';

    std::vector<const Local*> rest;
    for (const auto& t : tables)
        if (step % t.period != 0) rest.push_back(&t);
    std::sort(rest.begin(), rest.end(), [](const Local* a, const Local* b) {
        return a->period > b->period;
    });

    int limit = mixed ? std::max(n_cut, (15 * m_cut + 11) / 2) : n_cut;
    std::uint64_t total = 0, special = 0;
    for (auto [r, s] : points) {
        for (int n = s; n <= limit; n += step) {
            if (n < 2) continue;
            int cap = mixed ? 18 * n + 24 : 53 * n - 1;
            if (mixed && n > n_cut) cap = std::min(cap, m_cut);
            for (int m = r; m <= cap; m += step) {
                if (m < 2 || (!mixed && m <= n) || (mixed && 2 * n >= 15 * m + 12)) continue;
                ++total;
                int side = m - (mixed ? 2 : 1) * n;
                if (std::abs(side) == 1) {
                    ++special;
                    if (std::any_of(tables.begin(), tables.end(), [=](const Local& f) {
                        return f.p <= cubic_limit && !f.has_root(mixed, m, n, side);
                    })) continue;
                }
                if (std::any_of(rest.begin(), rest.end(), [=](const Local* t) {
                    return t->grid[t->index(m, n)] == 0;
                })) continue;
                std::cerr << "unresolved indices " << m << ' ' << n << '\n';
                throw std::logic_error("no index obstruction");
            }
        }
    }
    std::cout << "excluded index pairs " << total << ", including " << special
              << " on the known-root lines\n";
}
} // namespace

int main() {
    Tables tables;
    for (int p = 3; p <= prime_limit; p += 2)
        if (prime(p)) tables.emplace_back(p);
    for (bool mixed : {false, true}) {
        std::cout << "pattern " << (mixed ? 2 : 1) << '\n';
        for (auto& f : tables) f.prepare(mixed);
        lines(tables, mixed);
        finite_range(tables, mixed);
    }
}
