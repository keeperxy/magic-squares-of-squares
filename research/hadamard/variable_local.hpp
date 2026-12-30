#pragma once
#include "variable_tables.hpp"
struct Prime {
    int p;
    Prime(int p) : p(p) { assert(3 <= p && p < 200000001); }
    int mod(i64 z) const {
        int r = z % p;
        return r >= 0 ? r : r + p;
    }
    int powmod(i64 a, int n) const {
        a = mod(a);
        i64 b = 1;
        for (; n; n >>= 1, a = a * a % p)
            if (n & 1) b = b * a % p;
        return b;
    }
    int chi(i64 a) const {
        int r = powmod(a, (p - 1) / 2);
        return r == p - 1 ? -1 : r;
    }
    int root(int v) const {
        assert(chi(v) == 1);
        int h = p - 1, t = 0;
        while (!(h & 1)) {
            h >>= 1;
            t++;
        }
        if (t == 1) return powmod(v, (p + 1) / 4);
        int z = 2;
        while (chi(z) != -1) z++;
        i64 c = powmod(z, h), r = powmod(v, (h + 1) / 2), w = powmod(v, h);
        while (w != 1) {
            int i = 0;
            i64 b = w;
            while (b != 1) {
                b = b * b % p;
                i++;
            }
            assert(i < t && t <= 27);
            b = powmod(c, 1 << (t - i - 1));
            r = r * b % p;
            c = b * b % p;
            w = w * c % p;
            t = i;
        }
        assert(r * r % p == mod(v));
        return r;
    }
    int nz(int x, int v, int z) const {
        int u = chi(2LL * v + x + z);
        if (!u) u = chi(2LL * v - x - z);
        return u;
    }
    int sig(const int X[4], const int Y[4], int scale, int missing = -1) const {
        int L[4] = {nz(X[2], X[0], X[3]), nz(Y[2], Y[0], Y[3]), nz(X[2], X[1], Y[3]),
                    nz(Y[2], Y[1], X[3])};
        int r = 0;
        for (int j = 0; j < 4; j++) {
            if (j == missing) {
                assert(L[j] == 0);
                continue;
            }
            assert(L[j]);
            if (L[j] != scale) r |= 1 << j;
        }
        return r;
    }
    // q | L, slot 'k' disappears, U = (A+iB)/n.
    // Output bits are normalized by chi(d_a).
    Sig vanishing(int k, int A, int B, int n) const {
        assert(0 <= k && k < 4 && 1 <= n && n <= 100000000);
        int da = k < 2 ? ((k & 1) ? 1 : -1) : 0, db = k >= 2 ? ((k & 1) ? 1 : -1) : 0;
        int ds[4] = {da, db, da + db, da - db}, lam = root(2);
        int c_a = da ? chi(2 + lam) : 1;
        Sig out{};
        // Simultaneous negation leaves all products, and only flips
        // all line characters for p=3 mod 4, so keep both signs.
        for (int flip = 0; flip < 32; flip++) {
            int X[4], Y[4];
            for (int j = 0; j < 4; j++) {
                int sg = (flip >> j & 1) ? -1 : 1;
                X[j] = ds[j] == -1 ? 0 : ds[j] == 0 ? sg : sg * lam;
                Y[j] = ds[j] == 1 ? 0 : ds[j] == 0 ? sg * ((flip & 16) ? -1 : 1) : sg * lam;
            }
            int f = sig(X, Y, c_a, k);
            for (int s = 0; s < 4; s++) {
                i64 u = 1, v = 0;
                for (int j = 0; j < 4; j++) {
                    int r = mod(i64(X[j]) + Y[j]), t = mod(signs[s][j] * (i64(X[j]) - Y[j]));
                    int z = mod(u * r - v * t);
                    v = mod(v * r + u * t);
                    u = z;
                }
                if (mod(u * n - 16LL * A) == 0 && mod(v * n - 16LL * B) == 0)
                    out[s] |= (1U << f) | (1U << (f | (1 << k)));
            }
        }
        return out;
    }
    // At a pole p|n with odd order h, one deficient slot j is
    // specified. Output bits are actual chi(g_j), not normalized.
    Sig deficient(int j, int h, int i, const array<int, 4> &d) const {
        assert(0 <= j && j < 4 && (h & 1) && d[j] % p == 0 && mod(1LL * i * i) == p - 1);
        int a = 1, b = 1, c = 1, z = 1;
        if (j == 0) {
            a = 0;
            z = i;
        }
        if (j == 1) b = 0;
        if (j == 2) {
            if (chi(2) != 1) return {};
            c = 0;
            b = i;
            z = root(2);
        }
        if (j == 3) {
            if (chi(2) != 1) return {};
            z = 0;
            c = root(2);
        }
        int W[4] = {a, b, c, z};
        Sig out{};
        for (int r = 0; r < 16; r++) {
            if (r >> j & 1) continue;
            int mj[4], scale = 0;
            bool ok = true;
            for (int t = 0; t < 4; t++) {
                mj[t] = t == j ? 0 : ((r >> t & 1) ? -1 : 1);
                if (t == j) continue;
                int q = chi(1 - i * mj[t]) * chi(d[t]) * chi(W[t]);
                assert(q);
                if (!scale) scale = q;
                if (scale != q) {
                    ok = false;
                    break;
                }
            }
            if (!ok) continue;
            int allowed = 0;
            for (int s = 0; s < 4; s++) {
                int T = 0;
                for (int t = 0; t < 4; t++) T += mj[t] * signs[s][t];
                // T=1 admits k=h, T=3 admits k when 2k<h<4k.
                if (T == 1 || (T == 3 && h >= 3)) allowed |= 1 << s;
            }
            if (!allowed) continue;
            for (int f = 0; f < 16; f++) {
                if (f >> j & 1) continue;
                int X[4], Y[4];
                for (int t = 0; t < 4; t++) {
                    X[t] = (f >> t & 1) ? -W[t] : W[t];
                    Y[t] = mod(-1LL * i * mj[t] * X[t]);
                }
                int u = sig(X, Y, scale);
                for (int s = 0; s < 4; s++)
                    if (allowed >> s & 1) out[s] |= 1U << u;
            }
        }
        return out;
    }
};
