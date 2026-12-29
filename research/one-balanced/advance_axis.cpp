// Final determinant sieve for an edge-indexed balanced corner. C++17.
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;

struct Pair {
    int a, b;
};

Pair square(Pair z, int l) {
    return {(z.a*z.a-z.b*z.b)%l, 2*z.a*z.b%l};
}

Pair fourth(Pair z, int l) {
    return square(square(z, l), l);
}

int norm(Pair z, int l) {
    return (z.a*z.a+z.b*z.b)%l;
}

bool prime(int n) {
    for (int d=2; d*d<=n; ++d)
        if (n%d==0) return false;
    return n>=2;
}

bool allowed(int p) {
    int d=2;
    while (p%d) ++d;
    if (d%8!=1) return false;
    while (p%d==0) p/=d;
    return p==1;
}

// Exact ceiling of 5 P^(7/4).
int radius(int p) {
    __int128 target=625;
    for (int j=0; j<7; ++j) target*=p;
    int a=0, b=11000000;
    while (a+1<b) {
        int m=(a+b)/2;
        if ((__int128)m*m*m*m<target) a=m;
        else b=m;
    }
    assert((__int128)b*b*b*b>=target);
    return b;
}

struct Filter {
    int l;
    vector<uint8_t> table;

    Filter(int l, Pair z): l(l), table(l*l) {
        vector<int> sq(l);
        for (int i=0; i<l; ++i) sq[i*i%l]=1;
        Pair r=fourth(z,l);
        int p=norm(z,l);
        for (int u=0; u<l; ++u) for (int v=0; v<l; ++v) {
            Pair w={u,v}, q=square(fourth(w,l),l);
            int b=norm(w,l);
            int den=((((b*b%l)*b%l)*b%l)*p%l)*p%l;
            int x=(q.a*p%l)*p%l;
            int bit=1;
            for (int s: {-1,1}) {
                int y=(q.a*r.a-s*q.b*r.b)%l;
                for (int i: {-1,1}) for (int j: {-1,1}) {
                    int h=den+i*x-j*y;
                    int d=h*h+4*(den+i*x)*(den-j*y);
                    if (sq[(d%l+l)%l]) table[u*l+v]|=bit;
                    bit*=2;
                }
            }
        }
    }

    int mask(int u, int v) const {
        return table[(u%l)*l+v%l];
    }
};

int main() {
    int count=0;
    uint64_t checked=0;
    for (int x=1; x<64; x+=2) for (int y=4; y<64; y+=4) {
        int p=x*x+y*y;
        if (p>=4096 || gcd(x,y)!=1 || !allowed(p)) continue;
        ++count;
        vector<Filter> filters;
        for (int l=11; l<=251; ++l)
            if (prime(l)) filters.emplace_back(l, Pair{x,y});
        int m=p*p, r=radius(p);
        auto check=[&](int u, int v) {
            int mask=255;
            for (const auto& f: filters) {
                mask &= f.mask(u,v);
                if (!mask) return;
            }
            if (gcd(u,v)!=1 || gcd((int)(((int64_t)u*u+(int64_t)v*v)%p),p)!=1) return;
            cerr << "Survivor " << x << " " << y << " " << u << " " << v << " " << mask << "\n";
            exit(1);
        };
        // Negative sign: (v +/- u)^2 = 2 u^2 mod P^2.
        vector<int> slopes;
        for (int w=1; w<m; ++w) {
            if (((int64_t)w*w-2)%m==0) {
                slopes.push_back(w+1);
                slopes.push_back(w-1);
            }
        }
        // Positive sign: v = 0, +/-u or u = 0, only needed for P < 2048.
        if (p<2048) {
            slopes.insert(slopes.end(), {0,1,m-1});
            for (int u=m; u<=r; u+=2*m)
                for (int v=2; v<=r; v+=2) {
                    ++checked;
                    check(u,v);
                }
        }
        for (int z: slopes) {
            int step=(2*z)%m;
            int start=z%m;
            for (int u=1; u<=r; u+=2) {
                int first=(start%2 ? start+m : start);
                if (!first) first=2*m;
                for (int v=first; v<=r; v+=2*m) {
                    ++checked;
                    check(u,v);
                }
                start+=step;
                if (start>=m) start-=m;
            }
        }
    }
    cout << count << " balanced parameters, " << checked << " coordinate pairs excluded\n";
}
