// Verify the two bounded functions per case in three-to-one.md.
// Requires FLINT 3. Use a single thread and exact arithmetic over F_3[x,y].
#include <flint/nmod_mpoly.h>
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
static nmod_mpoly_ctx_t ctx;

static void require(bool ok) {
    if (!ok) throw runtime_error("Certificate verification failed");
}

struct Poly {
    nmod_mpoly_t v;

    Poly() { nmod_mpoly_init(v, ctx); }
    Poly(const Poly& b) : Poly() { nmod_mpoly_set(v, b.v, ctx); }
    Poly(int c) : Poly() { nmod_mpoly_set_ui(v, (c % 3 + 3) % 3, ctx); }
    ~Poly() { nmod_mpoly_clear(v, ctx); }
    Poly& operator=(const Poly& b) {
        nmod_mpoly_set(v, b.v, ctx);
        return *this;
    }
    Poly operator+(const Poly& b) const {
        Poly c;
        nmod_mpoly_add(c.v, v, b.v, ctx);
        return c;
    }
    Poly operator-(const Poly& b) const {
        Poly c;
        nmod_mpoly_sub(c.v, v, b.v, ctx);
        return c;
    }
    Poly operator*(const Poly& b) const {
        Poly c;
        nmod_mpoly_mul(c.v, v, b.v, ctx);
        return c;
    }
    Poly pow(int n) const {
        Poly c;
        require(n >= 0 && nmod_mpoly_pow_ui(c.v, v, n, ctx));
        return c;
    }
    Poly gcd(const Poly& b) const {
        Poly c;
        require(nmod_mpoly_gcd(c.v, v, b.v, ctx));
        return c;
    }
    Poly strip(const Poly& b) const {
        Poly c, q = *this;
        require(q.v->length > 0);
        while (nmod_mpoly_divides(c.v, q.v, b.v, ctx)) q = c;
        return q;
    }
    int degree() const { return nmod_mpoly_total_degree_si(v, ctx); }
    void check(int a, int b, int limit) const {
        for (slong i = 0; i < v->length; ++i) {
            ulong exp[2];
            nmod_mpoly_get_term_exp_ui(exp, v, i, ctx);
            require(a * long(exp[0]) + b * long(exp[1]) <= limit);
        }
    }
};

struct Term {
    int i, j, l, e, f, g, c;
};
using Pair = array<vector<Term>, 2>;

static map<string, Pair> read_data() {
    map<string, Pair> data;
    string name, axis, digits;
    int e, f, g, l, fixed;
    while (cin >> name) {
        require(bool(cin >> e >> f >> g >> l >> axis >> fixed >> digits));
        require((e == 0 || e == 1) && (f == 0 || f == 1) && (g == 0 || g == 1));
        require(l >= 0 && fixed >= 0 && (axis == "x" || axis == "y"));
        for (int n = 0; n < int(digits.size()); ++n) {
            int i = axis == "x" ? n : fixed, j = axis == "y" ? n : fixed;
            int c = digits[n] - '0';
            require(0 <= c && c < 9);
            for (auto& terms : data[name]) {
                if (c % 3) terms.push_back({i, j, l, e, f, g, c % 3});
                c /= 3;
            }
        }
    }
    return data;
}

struct Ring {
    Poly x, y, R, D, S, N, C, E, Z;

    Ring() {
        nmod_mpoly_gen(x.v, 0, ctx);
        nmod_mpoly_gen(y.v, 1, ctx);
        R = Poly(0) - x - y;
        D = y - x;
        S = Poly(1) - x*y;
        N = Poly(1) - R*R;
        C = x*y*N;
        E = C + S*S;
        Z = x*(x+y-1);
    }
};

struct Function {
    const Ring& r;
    int L = 0;
    array<Poly, 8> p;

    Function(const Ring& ring, const vector<Term>& terms) : r(ring) {
        for (auto t : terms) L = max(L, t.l);
        vector<Poly> frame;
        for (int k = 0; k <= L; ++k)
            frame.push_back(r.N.pow(k) * r.S.pow(L-k));
        for (auto [i,j,l,e,f,g,c] : terms) {
            require(i+j+e+f+g <= 54 && abs(i-j)+2*l+e+f+g <= 54);
            int t = 4*e + 2*f + g;
            p[t] = p[t] + frame[l] * r.x.pow(i) * r.y.pow(j) * c;
        }
    }

    // The pair specifies the leading signs of w/R and B/D.
    void check_x(int a, int b) const {
        array<Poly, 2> sums;
        for (int t = 0; t < 8; ++t) {
            int e = t/4, f = t/2%2, g = t%2;
            Poly term = p[t] * r.S.pow(14*(2-f-g))
                        * (f ? r.C.pow(14)*a : r.R.pow(27))
                        * (g ? r.E.pow(14)*b : r.D.pow(27));
            sums[e] = sums[e] + term;
        }
        for (int e = 0; e < 2; ++e) sums[e].check(1, 1, 2*(L+28)+54-e);
    }

    // b is the sign of B/w. For Y+ use a = sign of z/x.
    // For Y- take a = 0 and keep the two powers of z separate.
    void check_y(int b, int a) const {
        array<Poly, 4> sums;
        for (int t = 0; t < 8; ++t) {
            int e = t/4, f = t/2%2, g = t%2;
            int k = f+g-2*f*g + (a ? 0 : 2*e);
            Poly term = p[t] * (g ? r.E.pow(14)*b : r.C.pow(14))
                        * (f*g ? r.C : r.S);
            if (a) term = term * (e ? r.Z.pow(41)*a : r.x.pow(81));
            sums[k] = sums[k] + term;
        }
        for (int k = 0; k < 4; ++k)
            sums[k].check(a ? 1 : -1, a ? -1 : 1, 28+(a ? 81 : 0)-k%2);
    }

    void check_boundary(string name) const {
        check_x(1,1);
        check_y(-1,-1);
        if (name == "a1" || name == "b" || name == "c") check_x(-1,-1);
        else check_y(1,0);
        if (name == "a1" || name == "d1") check_x(1,-1);
        else if (name == "d-1") check_x(-1,1);
        else if (name == "b" || name == "e") {
            check_y(1,1);
            check_y(1,-1);
        } else {
            require(name == "c" || name == "f");
            check_y(-1,0);
        }
    }

    Poly norm(int value) const {
        // Successively multiply by conjugates in z, w and B.
        array<Poly, 3> num{r.E, r.C, r.Z}, den{r.S, r.S, Poly(1)};
        auto a = p;
        a[0] = a[0] - r.S.pow(L)*value;
        for (int t = 2; t >= 0; --t) {
            array<Poly, 8> product;
            for (int i = 0; i < (2 << t); ++i) {
                for (int j = 0; j < (2 << t); ++j) {
                    if ((i ^ j) >= (1 << t)) continue;
                    Poly m = a[i] * a[j];
                    for (int k = 0; k <= t; ++k)
                        m = m * ((i & j) & (1 << k) ? num[k] : den[k]);
                    int d = i ^ j;
                    product[d] = i >> t ? product[d]-m : product[d]+m;
                }
            }
            a = product;
        }
        return a[0].strip(r.S);
    }
};

static void verify() {
    auto data = read_data();
    require(data.size() == 7);
    Ring r;
    for (string name : {"a1", "b", "c", "d1", "d-1", "e", "f"}) {
        const auto& pair = data.at(name);
        array<Poly, 9> gcds;
        int step = 0;
        for (const auto& terms : pair) {
            Function f(r, terms);
            f.check_boundary(name);
            map<int, Poly> norms;
            for (int k = 0; k < 9; ++k) {
                int v = step ? k%3 : k/3;
                if (!norms.count(v)) norms[v] = f.norm(v);
                gcds[k] = gcds[k].gcd(norms[v]);
            }
            ++step;
        }
        cout << name;
        for (const auto& g : gcds) {
            cout << " " << g.degree();
            Poly h = g;
            for (Poly a : {r.x, r.y, r.x-r.y, r.x-1, r.x+1, r.y-1, r.y+1, r.R-1, r.R+1})
                h = h.strip(a);
            require(h.degree() == 0);
        }
        cout << endl;
    }
}

int main() {
    nmod_mpoly_ctx_init(ctx, 2, ORD_LEX, 3);
    verify();
    nmod_mpoly_ctx_clear(ctx);
}
