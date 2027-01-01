"""Check the two-site optimum and the normalized count law using only Python."""
from math import acosh, comb, cos, erf, exp, isclose, pi, sqrt
from cmath import exp as cexp

from check import cells


def compare(a, b, tol=1e-12):
    if not isclose(a, b, rel_tol=0, abs_tol=tol):
        raise ValueError((a, b))


def pilot():
    sigma = eta = 0.5
    r = eta / 2
    a = sigma**2 * acosh(exp(0.5 / sigma**2))
    cdf = lambda t: (1 + erf(t / (sigma * sqrt(2)))) / 2
    exact = r * (2*cdf(a) - 1 - (cdf(1+a) - cdf(1-a)))
    # Independent quadrature of the full signed count density, without crossings.
    step = 0.0001
    norm = 1 / (sigma * sqrt(2*pi))
    def density(x):
        return norm * exp(-0.5 * (x / sigma)**2)
    total = sum(abs(density(t*step) - 2*density(t*step-1) + density(t*step-2))
                for t in range(-50000, 70001)) * step * r / 4
    compare(exact, total, 2e-9)
    compare(exact, 0.14138811818056432)
    if not (r*cells(sigma) + 0.04 < exact < r - 0.1):
        raise ValueError("Rounding and a separate sign record must both differ")
    print(f"Two-site optimum {exact:.10f}, rounding {r*cells(sigma):.10f}")


def normalized():
    # At b=1, d=1, eta=1, even the reference optimum is only 2**(-n).
    for n in (2, 8, 32, 128):
        r = 2.0**(-n)
        masses = [r * (-1)**j * comb(n, j) / 2**n for j in range(n+1)]
        compare(sum(map(abs, masses)) / r, 1)
        for w in (0, pi/3, pi/2, 2*pi/3, pi):
            actual = abs(sum(p*cexp(1j*w*j) for j, p in enumerate(masses))) / r
            compare(actual, cos((pi-w)/2)**n)
    print("20 normalized Fourier checks passed through R = 2^(-128)")


if __name__ == "__main__":
    pilot()
    normalized()
