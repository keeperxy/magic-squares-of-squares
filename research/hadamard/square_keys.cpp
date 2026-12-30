#include "square_factors.hpp"
#include <tuple>
using namespace quartic;
struct Entry {
    i64 u, v;
    int x, y;
    auto key() const { return tie(u, v); }
};
int main(int argc, char **argv) {
    assert(argc == 2);
    int cap = stoi(argv[1]);
    Sieve sieve(cap);
    cerr << "sieve entries " << sieve.nodes.size() << " time " << clock() / 1000000. << endl;
    vector<Entry> entries;
    vector<Root> f;
    int hist[16] = {};
    for (int x = 1; x * x < cap; x += 2)
        for (int y = 2; x * x + y * y <= cap; y += 2)
            if (gcd(x, y) == 1) {
                i64 X = abs(x * x - y * y), Y = 2 * x * y, A = X * X - Y * Y, B = 2 * X * Y;
                sieve.factors(x, y, A, B, f);
                hist[f.size()]++;
                i64 m[2] = {1, 1};
                for (auto [q, h, side] : f)
                    if (h & 1) m[side] *= q % 4 == 1 ? q : -q;
                if (m[0] > m[1]) swap(m[0], m[1]);
                entries.push_back({m[0], m[1], x, y});
            }
    cerr << "factored " << entries.size() << " time " << clock() / 1000000. << endl;
    for (int i = 0; i < 16; i++) cerr << hist[i] << " ";
    cerr << endl;
    sort(entries.begin(), entries.end(), [](auto a, auto b) { return a.key() < b.key(); });
    int repeated = 0;
    for (size_t j = 1; j < entries.size(); j++) {
        const auto &a = entries[j - 1], &b = entries[j];
        if (a.key() != b.key()) continue;
        cout << "key " << a.u << " " << a.v << ", pairs " << a.x << " " << a.y << " and "
             << b.x << " " << b.y << endl;
        ++repeated;
    }
    cout << "pairs " << entries.size() << ", repeated keys " << repeated << endl;
    if (cap == 100000000) assert(entries.size() == 15915492 && !repeated);
}
