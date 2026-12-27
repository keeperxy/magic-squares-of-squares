// Verify the Jacobi-symbol conditions emitted by exponents.py.
// The small moduli use native integers. GMP handles the larger ones.
#include <gmpxx.h>

#include <algorithm>
#include <set>
#include <tuple>
#include <type_traits>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Word = std::uint64_t;
using Wide = unsigned __int128;

static_assert(sizeof(unsigned long) >= 8, "GMP get_ui() requires a 64-bit unsigned long here");

static constexpr unsigned odd_part = 75075;

static int jacobi(Word a, Word n) {
    // Both arguments are reduced, with n odd and positive.
    unsigned sign = 0;
    while (a) {
        const auto v = std::countr_zero(a);
        a >>= v;
        sign ^= v & ((n >> 1) ^ (n >> 2));
        if (a < n) {
            sign ^= (a & n) >> 1;
            std::swap(a, n);
        }
        a -= n;
    }
    return n == 1 ? 1 - 2*int(sign & 1) : 0;
}

static int jacobi(const mpz_class& a, const mpz_class& n) {
    return mpz_jacobi(a.get_mpz_t(), n.get_mpz_t());
}

template<class T> struct Phase {
    T x, y;
    bool operator==(const Phase&) const = default;
};

static Phase<Word> multiply(Phase<Word> a, Phase<Word> b, Word n) {
    return {
        Word((Wide(a.x)*b.x + Wide(a.y)*(n-b.y)) % n),
        Word((Wide(a.x)*b.y + Wide(a.y)*b.x) % n)
    };
}

static Phase<mpz_class> multiply(const Phase<mpz_class>& a,
                                 const Phase<mpz_class>& b,
                                 const mpz_class& n) {
    return {(a.x*b.x+a.y*(n-b.y)) % n, (a.x*b.y+a.y*b.x) % n};
}

template<class T> struct Orbit {
    T n;
    Phase<T> z;

    Orbit(const mpz_class& d, long x, long y, unsigned start) {
        mpz_class odd = abs(d);
        while (mpz_even_p(odd.get_mpz_t())) odd >>= 1;
        mpz_class a = (x % odd + odd) % odd;
        mpz_class b = (y % odd + odd) % odd;
        if constexpr (std::is_same_v<T, Word>) {
            if (odd >= (mpz_class(1) << 62)) throw std::runtime_error("modulus too large");
            n = odd.get_ui();
            z = {a.get_ui(), b.get_ui()};
        } else {
            n = odd;
            z = {a, b};
        }
        for (unsigned i = 0; i < start; ++i) advance();
    }

    void advance() {
        z = multiply(z, z, n);
    }

    Phase<T> power(unsigned m) const {
        // Odd exponent, starting from the low bit.
        auto w = z;
        auto v = z;
        while ((m >>= 1)) {
            v = multiply(v, v, n);
            if (m & 1) w = multiply(w, v, n);
        }
        return w;
    }

    int symbol(const Phase<T>& w, int t) const {
        T a;
        if (t == 1) a = w.x+w.y;
        else a = w.x+(n-w.y);
        if (a >= n) a -= n;
        return jacobi(a, n);
    }
};

// The return value is a bit mask for possible u mod 4 (1 and -1).
template<class T>
static unsigned test(const Orbit<T>& first, const Orbit<T>& second,
                     int sign1, int sign2, unsigned mode, unsigned m, unsigned mask) {
    const auto a = first.power(m);
    const auto b = second.power(m);
    for (int t : {1, -1}) {
        // For this t the positive quarter-turn occurs when -t*u*m = 1 mod 4.
        unsigned positive = (t == (m % 4 == 1 ? -1 : 1)) ? 1 : 2;
        unsigned negative = positive ^ 3;
        if (mode == 1) {
            const int j = first.symbol(a, t);
            const int l = second.symbol(b, t);
            if (j < 0) mask &= ~(sign1 > 0 ? positive : negative);
            if (l < 0) mask &= ~(sign2 > 0 ? positive : negative);
            if (sign1 == sign2 && j*l == -1)
                mask &= ~(sign1 > 0 ? negative : positive);
        } else {
            if ((mask & positive) && first.symbol(a, t) < 0) mask &= ~positive;
            if ((mask & negative) && second.symbol(b, t) < 0) mask &= ~negative;
        }
        if (!mask) break;
    }
    return mask;
}

template<class T>
static unsigned solve(const std::string& name, long x, long y,
                      const mpz_class& d, const mpz_class& e,
                      unsigned mode, unsigned limit, const std::vector<unsigned>& factors) {
    constexpr unsigned start = 4;
    const unsigned depth = start + 1 + (mode == 2);
    Orbit<T> first(d, x, y, depth), second(e, x, y, depth);
    const int sd = sgn(d), se = sgn(e);
    const auto f0 = first.z, g0 = second.z;
    for (unsigned a = start; a <= limit; ++a) {
        unsigned mask = 3;
        for (auto m : factors) {
            mask = test(first, second, sd, se, mode, m, mask);
            if (!mask) break;
        }
        if (mask) {
            std::cerr << "Survivor " << name << ' ' << a << ' ' << mask << '\n';
            return 0;
        }
        first.advance();
        second.advance();
        if (first.z == f0 && second.z == g0) return a-start+1;
    }
    return limit-start+1;
}

int main() {
    std::vector<unsigned> factors;
    for (unsigned m = 1; m <= odd_part; m += 2)
        if (odd_part % m == 0) factors.push_back(m);

    std::string name;
    long x, y;
    mpz_class d, e;
    unsigned mode, limit, rows = 0, failures = 0;
    Word steps = 0;
    std::set<std::tuple<long, long, mpz_class, mpz_class, unsigned>> mixed;
    unsigned skipped = 0;
    while (std::cin >> name >> x >> y >> d >> e >> mode >> limit) {
        if (!d || !e || mode > 2 || limit < 4)
            throw std::runtime_error("malformed problem");
        ++rows;
        // Interchanging the mixed constants interchanges the choices of u.
        if (mode == 0 && !mixed.emplace(x, y, std::min(d, e), std::max(d, e), limit).second) {
            ++skipped;
            continue;
        }
        const auto verify = (abs(d) < (mpz_class(1)<<62) && abs(e) < (mpz_class(1)<<62))
                            ? solve<Word> : solve<mpz_class>;
        const unsigned n = verify(name, x, y, d, e, mode, limit, factors);
        if (!n) ++failures;
        steps += n;
        std::cout << name << ' ' << n << std::endl;
    }
    std::cout << "Checked " << rows << " problems, " << skipped
              << " duplicates, in " << steps
              << " steps with " << failures << " survivors\n";
    return !std::cin.eof() || failures || rows != 493;
}
