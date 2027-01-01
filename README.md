# Can a blurred spin count read a GHZ sign?

**The relevant scale is the number of spins that cooperate before readout.** A detector reports one total count with independent Gaussian blur σ. An arbitrary quantum channel can act in each disjoint block of at most k spins before the count.

For a growing number of complete k-spin blocks, set s = σ/k. Optimal visibility tends to the expected sign of cos(πsG) for a standard Gaussian G. The best success probability is one half plus half the visibility.

| Relative blur s | Limiting chance of naming the correct sign |
| --- | ---: |
| 0.25 | 95.45% |
| 0.50 | 68.54% |
| 1 | 50.46% |

A logical Hadamard turns each block into a count step of k. Reading the nearest step’s parity attains the limiting optimum. A separate light-cone argument shows why local circuits on a line require depth of order σ to retain a fixed contrast when blur grows sublinearly.

[Model and theorem](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

## Follow the argument

- [How to amplify parity before counting](science/parity.md)
- [Uniform interference bound and the sharp Gaussian constant](science/bandwidth.md)
- [The nearest-neighbor circuit variant](science/depth.md)

## Scope

This is a binary GHZ sign experiment with a calibrated phase convention and one noisy count. The exact curve concerns independent blocks and N divisible by k. Overlapping nearest-neighbor circuits have an order bound.

## When the phase standard is also noisy

[GHZ-Reference-Loss](https://github.com/GoGoKo699/GHZ-Reference-Loss) gives the maximum visibility R with lossy local references. Even when a reference entangles different readout blocks, **one blurred count retains a fraction V(σ/k) of R in the many-block limit**. At σ = k/2 this fraction is about 37.08%. The bound tracks the fraction even as R tends to zero.

[Joint theorem and proof](science/distributed.md) · [Two-station check](verification/README.md#two-stations)

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) gives the expected values and the limits of the finite tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
