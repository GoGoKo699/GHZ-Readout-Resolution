# Why arbitrary block bases cannot improve the limit

[Experiment](README.md) · [Attaining parity](parity.md) · [Analytical source](../references/README.md)

## 1. Interference loses low frequencies

Scale the count by k. Let μ be **half** the difference of the two pre-blur count distributions. This real signed measure has total variation norm at most one and support in [0,N/k]. With gₛ the normal density of standard deviation s = σ/k > 0, the visible contrast is the integral norm ‖μ ∗ gₛ‖₁. Conditioning on external randomness lets us bound each deterministic choice separately.

Use angular Fourier frequency ω, with characteristic function convention exp(iωx). For a block of h ≤ k spins let W be a Stinespring isometry and A,B the orthogonal images of the two constant input strings. On that block define the rotation D = exp(iω count/k) acting trivially on the environment. The off-diagonal contribution is ⟨A|D|B⟩. For |ω| < π its magnitude is at most sin(|ω|h/(2k)). Indeed, all eigenvalues of D lie on an arc of angle |ω|h/k. Subtract the scalar at the midpoint of the chord. This leaves the off-diagonal element unchanged while the largest distance to that scalar is the half-chord length.

The two cross terms in the GHZ density matrix each factor over blocks. The diagonal terms cancel in the signed difference. With r blocks this gives

> |μ̂(ω)| ≤ sin(|ω|/2)ʳ for |ω| < π, with r ≥ N/k.

This uniform estimate holds for arbitrary size-dependent channels. The half-difference includes both cross terms, so no factor of two enters the visibility.

## 2. Pass from a spectral estimate to total variation

Write L = N/k. For any Schwartz function F with angular Fourier support in [−a,a], a < π, Fourier inversion bounds the supremum norm of μ ∗ F by a constant depending on F times sin(a/2)ᴸ. Its integral over [−L,2L] tends to zero. Outside this interval the integral is bounded by the tail integral of |F| beyond distance L because μ is supported on [0,L] with norm at most one. Hence ‖μ ∗ F‖₁ → 0.

Young's inequality now gives limsup visibility ≤ ‖gₛ−F‖₁ for fixed s > 0. The same holds when σ/k approaches s, by continuity of Gaussian densities in integral norm. Using an integral bound here is essential since the decision rule can be any bounded function of the real observation.

## 3. The sharp constant

Use the Gaussian best-approximation theorem of [Carneiro, Littmann and Vaaler](../references/README.md), Theorem 1 and its proof. Their Gaussian exp(−πλx²) becomes gₛ after taking λ = 1/(2πs²) and multiplying by the normalization constant. Their approximant K is integrable and entire of exponential type at most π. Its angular Fourier support lies in [−π,π]. The residual has the sign of cos(πx) off its zeros. Consequently

> ‖gₛ−K‖₁ = ∫ sign(cos πx) gₛ(x) dx = V(s).

The approximant contributes zero in this integral because its Fourier transform vanishes at and beyond the endpoints by continuity. Fejér means justify pairing with the square wave.

To use step 2, first dilate to K(ax) with a just below one, then multiply by a broad bounded Schwartz window w(εx) with w(0)=1 and smooth compactly supported Fourier transform. For each a, small enough ε leaves a strict spectral margin. The products are Schwartz because the derivatives of the bandlimited K are bounded by Fourier inversion. Dominated convergence and continuity of dilation in integral norm let the error approach ‖gₛ−K‖₁. This establishes the matching upper bound.

At s = 0 the universal bound one suffices. For σ/k diverging, further independent Gaussian blurring contracts total variation. Compare with each fixed finite width and then take that width to infinity using the series in [the theorem](README.md).
