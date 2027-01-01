# A lossy phase standard and a blurred count

[Calibrated experiment](README.md) · [Gaussian bound](bandwidth.md) · [Finite check](../verification/README.md#two-stations)

If the phase convention is uncertain, can the reference light also help overcome detector blur? **The two visibility penalties multiply in the many-block limit**, even when the optical reference entangles different readout blocks.

## The experiment and the answer

The signal is one equiprobable GHZ sign on N intact qubits. Before the independent local phase averages, its state is a product with a sign-independent reference. At each site the same phase rotates the signal excitation and all local reference photons. There is a hard cap of b photons per site before independent vacuum loss of transmissivity η on the reference modes. The reference may be a mixture of products over groups of at most d sites. Count all shared quantum resources in this depth budget. There is no loss flag.

Use any fixed partition into disjoint blocks of at most k sites. A block of size h processes all its signals and surviving references jointly and emits h neutral bits. The only report is the sum of all bits plus independent Gaussian noise of standard deviation σ. Discard local records. No messages pass between blocks. Shared classical randomness chosen before the trial is harmless by conditioning.

Let J denote optimal visibility, the total variation distance between the two report laws, optimized over the reference, partition and channels. Write R for the optimum with an unrestricted joint detector on the phase-averaged input. For 1 ≤ d ≤ N, b ≥ 1 and 0 < η ≤ 1 this number is positive.

> If N is a multiple of k, N/k tends to infinity and σ/k tends to s, then J/R tends to V(s) = E sign(cos(πsG)) for a standard normal G. Take V(∞) = 0.

The error in the fraction is uniform over the reference parameters, so the result also applies when R is exponentially small. With vacuum alone or zero transmission, both contrasts vanish and the ratio is undefined.

## What survives the phase average

Write 0 and 1 for the two constant signal words. After matching the total charge at every site, the difference of the input density matrices is

> Δ = |0⟩⟨1| ⊗ X + |1⟩⟨0| ⊗ X†.

Here X keeps the entries of the surviving reference whose row has one more photon than its column at **every** site. The singular values of X occur in opposite-sign pairs as eigenvalues of Δ. Thus half the trace norm of Δ equals ‖X‖₁ ≤ R.

The [reference optimization and sector measurement](https://github.com/GoGoKo699/GHZ-Reference-Loss/blob/41e7d18491e4c66bcd329531544c69d56e2db64a/science/result.md) give R explicitly. For j from 0 through b−1 let Cⱼ be the square-root affinity of the two loss-count laws for j and j+1 photons. For a group of m sites use the symmetric matrix on 0 through b whose only nonzero entries are Cⱼ raised to power m, divided by two, on edge (j,j+1) in both directions. Multiply its largest eigenvalues for as many groups of size d as possible and one remaining group if needed. The product is R. These groups can cross the detector partition.

## A bound that retains the small factor

Let μ be half the difference of the laws of the ideal count divided by k. Data processing gives total variation norm at most R. To bound its Fourier transform, write W for one block's isometry into the output and a discarded environment. Restrict W to each of the two constant signal inputs, leaving the entire block reference space free. The resulting isometries A and B have orthogonal ranges, so A†B = 0.

For angular frequency ω of magnitude below π, rotate the output by D = exp(iω count/k). The eigenvalues lie on an arc from 1 to exp(iωh/k). Its chord midpoint c has maximum distance sin(|ω|h/(2k)) from the arc. Hence in operator norm

> ‖A†DB‖ = ‖A†(D−cI)B‖ ≤ sin(|ω|h/(2k)).

This holds also with A and B interchanged. In the full characteristic function the rotations and channels factor over blocks. Each term from Δ therefore pairs X or X† with a tensor product of these operators. The trace inequality |Tr(XT)| ≤ ‖X‖₁ ‖T‖ and multiplication of operator norms give, for r blocks,

> |μ̂(ω)| ≤ R sin(|ω|/2)ʳ, with r ≥ N/k.

Factoring X itself would exclude entangled references. For example, an equal superposition of joint vacuum and one photon at each of two sites has diagonal single-site marginals, yet a nonzero joint shift survives.

Now μ/R has norm at most one, support in [0,N/k] and exactly the spectral bound used in [the Gaussian argument, steps 2 and 3](bandwidth.md). In brief, convolution with any smooth rapidly decaying kernel of bandwidth strictly below π has vanishing integral norm, exponentially on an interval of length proportional to N/k and by the kernel tails outside. Approximate the Gaussian by such kernels. The optimal residual integral norm tends to V(s) by the Gaussian approximation theorem cited there. This bounds J/R from above for finite positive s, with no dependence on R. At s = 0 use J ≤ R. For diverging blur, add independent noise to any fixed positive scaled width and then send that width to infinity.

## Attaining the fraction

In each reference group use the nonnegative top eigenvector as the amplitudes for equal photon numbers at its sites. At each site interfere |0,j+1⟩ and |1,j⟩ in the plus and minus basis, returning an unbiased sign on unpaired sectors. The reference calculation gives expected product of signs +R or −R according to the input.

Inside each complete block output k zeros for positive local product and k ones for negative product. The parity of the ideal count divided by k is now the global product. No observer sees the individual signs. Rounding the noisy scaled count to the nearest integer and reading parity multiplies the expected product by V(σ/k), independently of the ideal integer. This attains contrast R V(σ/k) for every partition into complete k-site blocks and proves the limit.

## Exact finite answer with one bit per site

At k = 1 a stronger statement holds. For a local zero-bit effect E, the off-diagonal signal block of E has norm at most 1/2 by subtracting I/2. The one-bit effect I−E has the opposite block. Thus the signed half-difference for each bit string with j ones is the same scalar times (−1)ʲ, with scalar magnitude at most R/2ᴺ by the trace bound. The sector measurement attains this magnitude since its parity contrast is R.

Consequently the optimum is the integral norm after blurring the signed masses R (−1)ʲ binom(N,j)/2ᴺ. A decision can exploit the edges of the count range. Nearest-integer parity need not be optimal for finite N.

For N = d = 2, b = k = 1 and η = σ = 1/2, the reference matrix has off-diagonal entry η/2, giving R = 1/4. Divide the two count laws' difference by R. This compares an equal mixture of Gaussians centered at 0 and 2 with a Gaussian centered at 1, all of width σ. At displacement x from 1 the density ratio is exp(−1/(2σ²)) cosh(x/σ²). The crossings lie at 1 ± 0.6721341243. Integrating the middle excess between them gives 0.5655524727. Multiplying by R gives **J = 0.1413881182**, below the separate ceiling 0.25 and above the nearest-step contrast 0.0926943574.

[Calculate the example](../verification/check_distributed.py) · [Phase-reference background](../learning/README.md#reading-a-sign-without-a-shared-phase)
