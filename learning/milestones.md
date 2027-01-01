# A map of 30 milestones

[Learning guide](README.md) · [Science](../science/README.md) · [Sources](../references/README.md)

The first 10 milestones build the concepts needed to state the experiment. The next 20 connect the construction and its limits. Within each phase the order follows the argument. The prerequisite column points to the previous step of that reading path.

## Background

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M01 | Where is the sign stored? | Identify the two off-diagonal terms that distinguish the cat states. | Start | [Experiment and theorem](../science/README.md) |
| M02 | Why is a single reduced state insufficient? | Trace out a spin and see both cross terms vanish. | M01 | [Experiment and theorem](../science/README.md) |
| M03 | What does a collective counter report? | Map every basis word to its Hamming weight before adding noise. | M02 | [Experiment and theorem](../science/README.md) |
| M04 | Which Gaussian scale matters? | Measure the detector error in single-spin count units. | M03 | [Experiment and theorem](../science/README.md) |
| M05 | What is an accessible decision? | Retain the real detector value but no block labels or environmental records. | M04 | [Experiment and theorem](../science/README.md) |
| M06 | What does success mean? | Convert total variation into the optimal equal-prior guessing score. | M05 | [Experiment and theorem](../science/README.md) |
| M07 | How large is a local operation? | Distinguish block width from the number of independently operated blocks. | M06 | [Experiment and theorem](../science/README.md) |
| M08 | Can classical randomness help? | Condition on chosen operations before averaging a decision score. | M07 | [Bandwidth](../science/bandwidth.md) |
| M09 | How is one block a logical qubit? | Use the constant words as orthogonal logical basis states. | M08 | [Parity](../science/parity.md) |
| M10 | What does the measurement optimize? | Compare sign visibility after constrained readout to ideal distinguishability. | M09 | [Experiment and theorem](../science/README.md) |

## The argument

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M11 | How does a logical Hadamard act? | Write the two possible outputs on a block’s constant words. | M10 | [Parity](../science/parity.md) |
| M12 | Where does destructive interference occur? | Cancel amplitudes for one parity of block weight. | M11 | [Parity](../science/parity.md) |
| M13 | How does the count spacing change? | Replace one logical excitation by a count jump of k. | M12 | [Parity](../science/parity.md) |
| M14 | Why does rounding recover parity? | Translate an integer shift into the sign change of a cosine. | M13 | [Parity](../science/parity.md) |
| M15 | Which Gaussian tails matter? | Sum all alternating cells, including errors that restore parity. | M14 | [Parity](../science/parity.md) |
| M16 | Why is the Fourier expansion harmless? | Use bounded Fejér means before Gaussian averaging. | M15 | [Parity](../science/parity.md) |
| M17 | Does the finite test always achieve the optimum? | Separate a fixed decision contrast from a limiting optimum. | M16 | [Parity](../science/parity.md) |
| M18 | What carries the interference spectrum? | Represent half the probability difference as a signed measure. | M17 | [Bandwidth](../science/bandwidth.md) |
| M19 | Why can an environment be included? | Lift each channel to an isometry with orthogonal branch images. | M18 | [Bandwidth](../science/bandwidth.md) |
| M20 | What constrains a local matrix element? | Subtract the midpoint of the spectral chord of the count rotation. | M19 | [Bandwidth](../science/bandwidth.md) |
| M21 | What happens below the parity frequency? | Multiply block contractions to suppress each cross term exponentially. | M20 | [Bandwidth](../science/bandwidth.md) |
| M22 | How does spectral suppression control all decisions? | Bound a smoothed measure inside a growing count interval and on its tails. | M21 | [Bandwidth](../science/bandwidth.md) |
| M23 | Why approximate the detector kernel? | Separate the invisible band from the remaining integral error. | M22 | [Bandwidth](../science/bandwidth.md) |
| M24 | What fixes the sharp Gaussian constant? | Use the residual sign in the best integral approximation theorem. | M23 | [Bandwidth](../science/bandwidth.md) |
| M25 | Why must the spectral band be strict? | Dilate and window a boundary-touching approximant. | M24 | [Bandwidth](../science/bandwidth.md) |
| M26 | Which inequalities now agree? | Match amplified parity with the uniform upper bound as blocks proliferate. | M25 | [Bandwidth](../science/bandwidth.md) |
| M27 | What changes when gates overlap? | Find the support of one evolved input projector on a line. | M26 | [Depth](../science/depth.md) |
| M28 | How do multiple sites constrain interference? | Select disjoint backward cones and factor their joint zero probability. | M27 | [Depth](../science/depth.md) |
| M29 | How much depth realizes a count step? | Decode, rotate and re-encode contiguous groups with controlled additions. | M28 | [Depth](../science/depth.md) |
| M30 | What survives when the phase standard is imperfect? | Divide the interference measure by the reference visibility before applying M20–M26. Identify why this gives a sharp limit for blocks while M27–M29 give a depth scale on a line. | M29 | [Distributed readout](../science/distributed.md) |
