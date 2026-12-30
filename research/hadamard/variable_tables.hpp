#pragma once
#ifdef NDEBUG
#error "This certificate needs active assertions."
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <vector>
#include <cmath>
#include <iostream>
#include <map>
#include <set>
using namespace std;
using i64 = int64_t;
using word = uint64_t;
constexpr int signs[4][4] = {{1, 1, 1, 1}, {1, 1, -1, -1}, {1, -1, 1, -1}, {1, -1, -1, 1}};
using Sig = array<uint16_t, 4>;
using Table = array<Sig, 8>;
constexpr int BMAX = 601;
static_assert(sizeof(int) >= 4 && sizeof(word) == 8);
struct Tests {
    int p;
    vector<int> inv;
    vector<int> chi;
    vector<Table> tab;
    Tests(int p) : p(p), inv(p), chi(p, -1), tab(p + 1) {
        assert(3 <= p && p <= BMAX);
        inv[1] = 1;
        for (int z = 2; z < p; z++) inv[z] = (p - p / z) * inv[p % z] % p;
        for (int x = 1; x < p; x++) chi[x * x % p] = 1;
        chi[0] = 0;
    }
    int ch(int z) const { return chi[(z % p + p) % p]; }
    int index(int x, int y) const { return y % p ? x % p * inv[y % p] % p : p; }
};
static vector<Tests> tables;
static int dkey(int a, int b, int c, int d) {
    return int(a != b) + 2 * (a != c) + 4 * (a != d);
}
