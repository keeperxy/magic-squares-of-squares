// Test the invariant (sf(n), unordered signed sf(A+B),sf(A-B)).
// This pass is independent of the character and halving programs.
#ifdef NDEBUG
#error "Active assertions required"
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <tuple>
#include <vector>
using namespace std;

struct Entry {
    int d, u, v;
    uint16_t x, y;
    auto key() const { return tie(d, u, v); }
};
int main() {
    constexpr int limit = 100000000;
    constexpr int bound = 150000000; // |A±B| <= sqrt(2)n
    vector<uint16_t> root(bound / 2, 1);
    // Ascending order leaves the largest square divisor at each odd number.
    for (int r = 3; r * r < bound; r += 2)
        for (int j = r * r; j < bound; j += 2 * r * r) root[j / 2] = r;
    auto sf = [&](int a) {
        assert(a % 2 && abs(a) < bound);
        int r = root[abs(a) / 2];
        assert(a % (r * r) == 0);
        return a / (r * r);
    };
    vector<Entry> entries;
    entries.reserve(16000000);
    for (int x = 1; x * x < limit; x += 2)
        for (int y = 2; x * x + y * y <= limit; y += 2) {
            if (gcd(x, y) != 1) continue;
            int n = x * x + y * y, A = x * x - y * y, B = 2 * x * y;
            int u = sf(A + B), v = sf(A - B);
            if (u > v) swap(u, v);
            entries.push_back({sf(n), u, v, uint16_t(x), uint16_t(y)});
        }
    assert(entries.size() == 15915492);
    sort(entries.begin(), entries.end(),
         [](const Entry &a, const Entry &b) { return a.key() < b.key(); });
    int repeated = 0;
    for (size_t j = 1; j < entries.size(); j++) {
        const auto &a = entries[j - 1], &b = entries[j];
        if (a.key() != b.key()) continue;
        printf("key %d %d %d pairs %d %d and %d %d\n", a.d, a.u, a.v, a.x, a.y, b.x, b.y);
        ++repeated;
    }
    printf("pairs %zu, repeated keys %d\n", entries.size(), repeated);
    assert(repeated == 0);
}
