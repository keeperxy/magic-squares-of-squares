// Necessary conditions (4) and (6) in axial-recovery.md.
// One pass covers either nonmatching block. All arithmetic is exact.
#include <array>
#include <charconv>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string_view>
#include <vector>

namespace {
using I = std::int64_t;
using Wide = __int128_t;
constexpr I maximum = 1'000'000'000;

[[noreturn]] void fail(const char* message) {
    std::cerr << message << '\n';
    std::exit(2);
}

I mod(Wide a, I n) {
    I r = a % n;
    return r < 0 ? r + n : r;
}

I power(I a, I k, I p) {
    I r = 1;
    for (; k; k /= 2) {
        if (k % 2) r = r*a % p;
        a = a*a % p;
    }
    return r;
}

// One solution of 2r^2 = 1 modulo p^(2k) for p = 1 mod 8.
I lift(I p, I pk) {
    I h = 2;
    while (power(h, (p-1)/2, p) != p-1) ++h;
    I t = power(h, (p-1)/8, p);
    I r = (t + power(t, 7, p))*((p+1)/2) % p;
    I inv = power(4*r % p, p-2, p);
    for (I z = p; z < pk*pk; z *= p) {
        Wide error = 2*Wide(r)*r-1;
        if (error % z) fail("Incorrect lift");
        r += z*mod(-(error/z % p)*inv, p);
    }
    return r;
}

// Store the least proper prime divisor for odd numbers congruent to
// 1 mod 8. The multiplier of each odd p must be congruent to p mod 8.
struct Roots {
    std::vector<std::uint16_t> factor;
    std::vector<I> values;

    explicit Roots(I bound) : factor(bound/8+1) {
        for (I p = 3; p*p <= bound; p += 2)
            for (I n = p*p; n <= bound; n += 8*p)
                if (!factor[n/8]) factor[n/8] = p;
    }

    bool compute(I n) {
        // After removing a power of p = 1 mod 8, the remaining n
        // still has a factor-table entry. Any other prime is fatal.
        values.clear();
        I base = 1;
        while (n > 1) {
            I p = factor[n/8];
            if (!p) p = n;
            if (p % 8 != 1) return false;
            I pk = 1;
            do {
                n /= p;
                pk *= p;
            } while (n % p == 0);

            I q = pk*pk, r = lift(p, pk);
            if (base == 1) {
                values.push_back(r);  // identify simultaneous negation
            } else {
                // Invert base mod q by Euler's theorem using wide products.
                I inv = 1;
                for (I k = q-q/p-1, a = base % q; k; k /= 2) {
                    if (k % 2) inv = Wide(inv)*a % q;
                    a = Wide(a)*a % q;
                }
                std::size_t count = values.size();
                for (std::size_t j = 0; j < count; ++j) {
                    I b = values[j];
                    values[j] = b + base*mod(Wide(r-b)*inv, q);
                    values.push_back(b + base*mod(Wide(-r-b)*inv, q));
                }
            }
            base *= q;
        }
        return true;
    }
};

template<std::size_t N>
std::array<bool, N> squares() {
    std::array<bool, N> out{};
    for (std::size_t j = 0; j < N; ++j) out[j*j % N] = true;
    return out;
}

bool square(Wide n, I D) {
    static const auto even = squares<65536>();
    static const auto odd = squares<45045>();
    static const auto more = squares<7429>();
    if (n <= 0 || !even[n % even.size()] || !odd[n % odd.size()]
        || !more[n % more.size()]) return false;
    I lo = 0, hi = 8*D;
    while (lo+1 < hi) {
        I mid = lo + (hi-lo)/2;
        if (Wide(mid)*mid <= n) lo = mid;
        else hi = mid;
    }
    return Wide(lo)*lo == n;
}

struct Counts {
    I primitive = 0, eligible = 0, residues = 0, disk = 0, positive = 0;
    I left = 0, right = 0, both = 0;

    // Delta^2 = R+iJ.  The coefficients k,l give (w/m)/Delta
    // multiplied by D.  Each lies strictly between -2D and 2D.
    void check(I a, I b, I R, I J, I D, I r) {
        ++residues;
        if (mod(2*Wide(r)*r, D) != 1) fail("Incorrect residue");
        I x = mod(Wide(r)*R, D), y = mod(-Wide(r)*J, D);
        Wide real = Wide(x)*R - Wide(y)*J;
        if (real % D || (Wide(x)*x + Wide(y)*y) % D)
            fail("Incorrect Gaussian class");
        I start = real/D;
        for (I i = -2; i < 2; ++i) {
            I k = x + i*D;
            for (I j = -2; j < 2; ++j) {
                I l = y + j*D;
                Wide size = Wide(k)*k + Wide(l)*l;
                if (size >= 4*Wide(D)*D) continue;
                ++disk;
                I U = size/D;
                I F = start + i*R - j*J;
                Wide f2 = Wide(F)*F;
                Wide numerator = Wide(U)*U - 2*f2;
                if (numerator % D) fail("Nonintegral V");
                Wide V = numerator/D;
                if (U+V == 0 || U-V <= -2*std::abs(F) || U-V >= 2*std::abs(F))
                    continue;
                ++positive;
                bool lsq = square(f2 + U*V, D);
                bool hsq = square(4*f2 - (U-V)*(U-V), D);
                left += lsq;
                right += hsq;
                if (lsq && hsq) {
                    ++both;
                    std::cout << "Trial " << a << ' ' << b << ' ' << r
                              << ' ' << i << ' ' << j << '\n';
                }
            }
        }
    }
};
}  // namespace

int main(int argc, char** argv) {
    if (argc != 2) fail("Usage: axial_recovery bound");
    std::string_view input(argv[1]);
    I bound = 0;
    auto end = input.data()+input.size();
    auto result = std::from_chars(input.data(), end, bound);
    if (result.ec != std::errc{} || result.ptr != end || bound < 1 || bound > maximum)
        fail("Expected an integer in [1,1000000000]");
    Counts c;
    Roots roots(bound);
    for (I a = 1; a*a <= bound; a += 2) {
        for (I b = 4; a*a + b*b <= bound; b += 4) {
            if (std::gcd(a, b) != 1) continue;
            ++c.primitive;
            I M = a*a + b*b;
            if (!roots.compute(M)) continue;
            ++c.eligible;
            I u = a*a - b*b, v = 2*a*b;
            for (I r : roots.values)
                c.check(a, b, u*u-v*v, 2*u*v, M*M, r);
        }
    }
    std::cout << "Bound: " << bound << "\nPrimitive parameters: " << c.primitive
              << "\nParameters with roots: " << c.eligible
              << "\nResidues up to sign: " << c.residues
              << "\nDisk points: " << c.disk << "\nH^2 positive and U+V nonzero: " << c.positive
              << "\nL^2 square: " << c.left << "\nH^2 square: " << c.right
              << "\nBoth squares: " << c.both << '\n';
    return c.both != 0;
}
