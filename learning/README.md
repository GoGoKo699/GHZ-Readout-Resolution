# Learning guide

[Overview](../README.md) · [30 milestones](milestones.md) · [Scientific argument](../science/README.md) · [Worked checks](../verification/README.md)

## Starting point

C. L. Degen, F. Reinhard, P. Cappellaro, [Quantum Sensing](https://arxiv.org/pdf/1611.02427v2) (1611.02427v2).

Read §IX.C.1. A GHZ state accumulates a multiple of a single-spin phase. The two signs used here are separated by a relative phase of π. The review explains why they encode a strong phase signal. We then ask how much of that signal a restricted final measurement can actually reveal.

## A first experiment

Start with three blocks, each containing four spins. A logical Hadamard in each block gives ideal counts 0 or 8 for the plus state and 4 or 12 for the minus state. Divide by four and round to the nearest integer. A one-step error reverses parity, whereas a two-step error restores it. This repeated alternation explains why one Gaussian tail is insufficient. For many blocks a more complicated local basis might appear to produce a smoother, easier signal. The Fourier bound excludes such a gain uniformly over all those bases.

## From the example to the result

Use [M01–M10](milestones.md#background) to reconstruct the assumptions. Then follow [M11–M30](milestones.md#the-argument) through the following steps.

- [How to amplify parity before counting](../science/parity.md)
- [Uniform interference bound and the sharp Gaussian constant](../science/bandwidth.md)
- [The nearest-neighbor circuit variant](../science/depth.md)

This is a binary GHZ sign experiment with a calibrated phase convention and one noisy count. The exact curve concerns independent blocks and N divisible by k. Overlapping nearest-neighbor circuits have an order bound.

## Reading a sign without a shared phase

Read Bartlett, Rudolph and Spekkens, [Reference frames, superselection rules, and quantum information](https://arxiv.org/pdf/quant-ph/0610030), arXiv v3, §II.B, Eq. (2.9), and §IV.A.1, Eqs. (4.3–4.4). Check which of the two matrix elements between |0,0⟩ and |1,0⟩ or between |0,1⟩ and |1,0⟩ survives averaging a common phase. Only the second connects equal total charges.

Repeat that comparison at every site. The surviving shift X can link different blocks. In [M30](milestones.md#the-argument), replace the two state vectors in the chord bound by isometries on the reference space. They are orthogonal because the two signal words are. Their common contraction bounds the observable fraction of ‖X‖₁ even when no block has a useful phase reference on its own.

[Read the proof](../science/distributed.md) · [Test the two-site prediction](../verification/README.md#two-stations)
