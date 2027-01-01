# Turn each block into one large step

[Experiment](README.md) · [Why this is optimal](bandwidth.md)

On k qubits write a and b for the all-zero and all-one strings. Implement a logical Hadamard sending a to (a+b)/√2 and b to (a−b)/√2, interpreting the strings as state vectors. These outputs are orthonormal, so the map extends to a unitary. The [circuit construction](depth.md) gives one implementation.

With n equal blocks the amplitude for any block word containing ℓ copies of b is proportional to 1 ± (−1)ᶫ. Thus the plus sign gives a uniform word of even weight and the minus sign a uniform word of odd weight. The physical count is kℓ.

For observed y output the sign of cos(πy/k), i.e. parity of the nearest integer to y/k. Ties have zero probability for positive blur. The answer is correct whenever the additive error lands in an even cell. The conditional probability is the same for every ideal count because a one-cell shift reverses the rule. Thus this test has contrast V(σ/k) for every n, even if the optimal finite-sample rule can do better near the count boundaries.

For s > 0, expand the even square wave sign(cos πx) in odd frequencies. The integral of cos(jπx) against the normal density with standard deviation s is exp(−π²s²j²/2). To interchange the series and expectation one can first take Fejér means, bounded by one and converging off cell boundaries. Gaussian damping then gives the absolute convergence of the resulting series.

This readout uses neither individual detector outcomes nor a hypothetical noiseless count. The final decision processes the actual blurred value.
