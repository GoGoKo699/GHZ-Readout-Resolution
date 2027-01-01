# Overlapping gates on a line

[Model](README.md) · [Fourier argument](bandwidth.md) · [Construction](parity.md)

Suppose the readout consists of h ≥ 1 layers of disjoint nearest-neighbor two-qubit unitaries on an open line, with free single-site gates and no ancillas. Count all N spins after the circuit U and add the same Gaussian blur. Gates may overlap across layers. This is separate from the block model.

## An upper bound

Set k = 2h. The evolved projector onto zero at input site j is Pⱼ = U |0⟩⟨0|ⱼ U† on the output. Its forward cone has at most 2h sites. For D = exp(iω count/k), define W = U† D U.

The probability of obtaining zero at site j in the state W|1…1⟩ is at most sin²(|ω|/2) for |ω| < π. To see this, work at the output of U, where the state is annihilated by Pⱼ. Rotations outside its support commute past the projector and drop out of the norm. Subtract the local chord midpoint as in the block proof and bound the remaining operator norm.

Select input sites separated by more than 4h. The backwards cones through W of those local measurement projectors are disjoint because W has 2h layers of nearest-neighbor gates. Their joint zero probability factors on the product input. The all-zero transition amplitude is bounded by sin(|ω|/2) raised to the number of selected sites, which is at least N/(4h+1). The reverse transition has the same bound. This exponential estimate suffices for steps 2 and 3 of the [visibility proof](bandwidth.md), since N/(4h+1) ≥ (2/5) N/k.

If N/h tends to infinity and σ/(2h) tends to s, the limiting upper bound is V(s). In particular, h negligible compared with σ cannot keep visibility positive when σ is sublinear in N.

## A concrete depth scale

A block of k sites can decode its two constant words to the first qubit and zeros by a reversed chain of k−1 controlled-NOT gates. Apply a Hadamard to the first site and run the chain forward. All blocks operate simultaneously, using depth at most 2(k−1) for two-site gates.

For arbitrary large N and 1 ≤ σ ≪ N take k = ⌈σ⌉. Make ⌊N/k⌋ blocks of k and attach any leftover sites to the last block. Decode the whole last block, then re-encode only the first k positions, leaving its remaining sites at zero. Every block contributes a count of zero or k. The resulting two-site depth is at most 3k and contrast at least V(1), a positive constant. Larger constant multiples of σ give larger contrasts.

Thus when σ diverges sublinearly in N, order σ layers are necessary and sufficient for fixed nonzero visibility, with constants depending on the required contrast below one. This gives no exact constant for the overlapping circuit model.
