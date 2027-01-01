# Reproducing the finite checks

[Overview](../README.md) · [Analytical result](../science/README.md) · [Python source](check.py)

Run from the repository root with Python 3.10 or newer using the standard library. No network, external data or random seed is required.

```bash
python3 verification/check.py
```

The script integrates the normal density over alternating cells, sums the damped odd harmonics, and independently constructs both parity-conditioned count distributions in finite blocks. It compares the resulting decision contrasts.

## Expected output

```text
s=0.05 visibility 1.000000000
s=0.125 visibility 0.999873315
s=0.25 visibility 0.908999476
s=0.5 visibility 0.370777430
s=1 visibility 0.009156990
s=2 visibility 0.000000003
All 30 finite parity decisions passed
```

Absolute tolerance is 10⁻¹². The script sums 80 odd modes and uses a margin of 50 count steps on either side, sufficient for the tested widths. This checks the stated decision rule and curve, without optimizing over channels. The universal upper bound uses the analytical argument.

## Two stations

Run [the distributed check](check_distributed.py) with `python3 verification/check_distributed.py`. It compares a closed Gaussian crossing integral with direct quadrature of the signed density to within 2 × 10⁻⁹. It rejects both substituting nearest-step parity for the optimal finite decision and using an unblurred record. It also tests the normalized Fourier transform of the signed binomial count law at five frequencies for each of four sizes. The [operator argument](../science/distributed.md) establishes uniformity beyond these cases.

```text
Two-site optimum 0.1413881182, rounding 0.0926943574
20 normalized Fourier checks passed through R = 2^(-128)
```
