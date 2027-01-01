# Sources and comparison

[Overview](../README.md) · [Scientific argument](../science/README.md) · [BibTeX](references.bib)

**[Quantum Sensing](https://arxiv.org/abs/1611.02427v2)**  
C. L. Degen, F. Reinhard, P. Cappellaro (2016). Section IX.C.1 develops GHZ phase amplification. Here we discriminate two specific phases under a constrained detector.

**[Engineering metrological resources through single-particle and collective spin nonlinearities](https://arxiv.org/abs/2612.48508v1)**  
C.-Z. Cao et al. (2026). Extremal Zeeman levels can enlarge magnetic spacing during preparation, and higher-spin control can reshape noise. We instead fix a GHZ input and optimize final processing locality.

**[The size of quantum superpositions as measured with “classical” detectors](https://arxiv.org/abs/1306.0843)**  
Pavel Sekatski, Nicolas Sangouard, Nicolas Gisin (2013). Provides a coarse-detector perspective on distinguishability. Our sign is a phase between two fixed branches and the allowed control is explicitly charged.

**[Using Interaction-Based Readouts to Approach the Ultimate Limit of Detection Noise Robustness for Quantum-Enhanced Metrology in Collective Spin Systems](https://arxiv.org/abs/1806.00057)**  
Simon A. Haine (2018). Analyzes detection-noise robustness of parameter sensitivity. We instead optimize binary total variation over disjoint local channels.

**[Gaussian Subordination for the Beurling-Selberg Extremal Problem](https://arxiv.org/abs/1008.4969v2)**  
Emanuel Carneiro, Friedrich Littmann, Jeffrey D. Vaaler (2010). Theorem 1 and its proof supply the sharp integral approximation and the sign of the residual. The application to uniformly suppressed interference and the attaining GHZ readout are developed here.

## Related models

[GHZ-Reference-Loss](https://github.com/GoGoKo699/GHZ-Reference-Loss/blob/ff6fb0a60d8c9ccab30c164c75827781cbfb3c27/science/result.md) — This also tests a GHZ sign, with a lossy phase standard and local phase restrictions. Here the phase convention is given and only the detector is coarse.

[Collective-Spin-Readout](https://github.com/GoGoKo699/Collective-Spin-Readout/blob/a34e52eff937644ce353ff05742c0b001ad824ae/science/README.md) — Separately resolves a full basis word nondestructively using several controlled optical modes. Here only one smeared number reaches the observer.

These comparisons concern the cited models and results. The selection is not a comprehensive priority survey.

## The joint measurement

[Bartlett, Rudolph and Spekkens, Reference frames, superselection rules, and quantum information](https://arxiv.org/pdf/quant-ph/0610030), arXiv v3, §§II.B and IV.A.1, explains why a joint signal and reference can carry relative phase after averaging. The [distributed count theorem](../science/distributed.md) combines the [hard-cap reference result](https://github.com/GoGoKo699/GHZ-Reference-Loss/blob/41e7d18491e4c66bcd329531544c69d56e2db64a/science/result.md) with the operator form of the bandwidth argument here.
