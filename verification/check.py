"""Compare alternating Gaussian cells, Fourier series and finite readout laws."""
from math import comb, erf, exp, pi, sqrt

def cdf(x, s):
    return 0.5*(1+erf(x/(s*sqrt(2))))

def cells(s):
    return sum((-1)**abs(j)*(cdf(j+0.5, s)-cdf(j-0.5, s))
               for j in range(-50, 51))

def series(s):
    return 4/pi*sum((-1)**j*exp(-0.5*(pi*s*(2*j+1))**2)/(2*j+1)
                    for j in range(80))

def finite(n, s):
    # Compute the signed count masses directly from GHZ interference.
    plus, minus = [], []
    for j in range(n+1):
        plus.append(comb(n, j)*(1+(-1)**j)**2/2**(n+1))
        minus.append(comb(n, j)*(1-(-1)**j)**2/2**(n+1))
    assert abs(sum(plus)-1) < 1e-12 and abs(sum(minus)-1) < 1e-12
    contrast = 0
    for r in range(-50, n+51):
        mass = sum((a-b)*(cdf(r+0.5-j, s)-cdf(r-0.5-j, s))
                   for j, (a, b) in enumerate(zip(plus, minus)))
        contrast += (-1)**abs(r)*mass/2
    return contrast

if __name__ == '__main__':
    for s in (0.05, 0.125, 0.25, 0.5, 1, 2):
        value = cells(s)
        assert abs(value-series(s)) < 1e-12
        for n in (1, 2, 5, 11, 32):
            assert abs(value-finite(n, s)) < 1e-12
        print("s=%g visibility %.9f" % (s, value))
    print("All 30 finite parity decisions passed")
