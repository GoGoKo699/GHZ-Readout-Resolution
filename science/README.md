# How much GHZ coherence can one count reveal?

[Achievable contrast](parity.md) · [Converse](bandwidth.md) · [Circuit depth](depth.md) · [Overview](../README.md)

## The experiment

A source chooses either sign with equal probability and prepares

> (|0…0⟩ ± |1…1⟩)/√2.

Each branch contains N spins. Divide the N qubits into disjoint blocks of size at most k. Each block may apply an arbitrary quantum channel on its qubits. Output the same number of qubits per block. Local environments are discarded. Shared classical randomness independent of the sign is allowed, even if available to the final decision rule. No entangled auxiliary state, communication between blocks or separate output record is supplied.

The detector counts the total number of ones and adds an independent normal error of standard deviation σ in units of one spin. The observer may use the full real outcome. Visibility is the total variation distance of its two distributions, so the best success probability is (1+visibility)/2. We optimize visibility over all allowed operations. This is a single-shot sign test with a known phase convention.

## The visibility theorem

Take N = nk and let n grow, allowing k itself to grow. If σ/k → s in [0,∞), the optimum visibility converges to

> V(s) = E sign(cos(πsG)), where G is a standard normal variable.

For s > 0 this has the absolutely convergent series

> V(s) = (4/π) ∑ over odd positive j of (−1)^((j−1)/2) exp(−π²s²j²/2)/j.

The limit at s = 0 is one. If σ/k diverges, visibility tends to zero. The corresponding upper bounds hold for arbitrary N with N/k diverging. The lower bound uses complete equal blocks. When a leftover block is present, preserving its interference can require extra care.

| Blur divided by block size | Limiting visibility | Best success |
| --- | ---: | ---: |
| 0 | 1 | 1 |
| 0.25 | 0.9090 | 0.9545 |
| 0.50 | 0.3708 | 0.6854 |
| 1 | 0.0092 | 0.5046 |

A larger sample of spins gives more possible counts. It does not help one preserve a GHZ sign against arbitrarily coarse detection at fixed block size. What matters is the count spacing available to each block.

The [attaining experiment](parity.md) turns the sign into parity with spacing k. The [converse](bandwidth.md) combines a spectral gap in the interference with an exact result on Gaussian approximation. The [circuit extension](depth.md) bounds overlapping nearest-neighbor layers separately.

## If the phase standard must be supplied

[Distributed references and a blurred count](distributed.md) charges the entangled reference explicitly. In this variant the phase average leaves an operator on the surviving modes, and the detector sees only the sum of neutral output bits.
