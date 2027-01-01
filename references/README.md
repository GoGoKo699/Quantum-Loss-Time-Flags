# Sources and comparison

[Overview](../README.md) · [Scientific argument](../science/README.md) · [BibTeX](references.bib)

**[Stabilizer Codes and Quantum Error Correction](https://arxiv.org/abs/quant-ph/9705052v1)**  
Daniel Gottesman (1997). Chapters 2 and 3 explain how orthogonal syndrome sectors allow correction without learning the logical state.

**[A Theory of Quantum Error-Correcting Codes](https://arxiv.org/abs/quant-ph/9604034)**  
Emanuel Knill, Raymond Laflamme (1996). The exact reversal condition is the algebraic input to the clique argument. The packing bound also treats non-isometric encoders.

**[AtomLossFEED: decoding delayed erasures with an effective energy](https://arxiv.org/abs/2612.50799v1)**  
Mingxin He, Yingfei Gu, Chao Xu (2026). The abstract and Section I introduce unknown loss times as latent variables in a decoder with full circuit faults. Our ordered unitary model instead specifies a separate finite timing channel.

**[Learning Atom Loss with Scalable Neural Decoders for Quantum Error Correction](https://arxiv.org/abs/2612.17014v1)**  
J. Chen et al. (2026). This work infers loss in detector records and uses terminal flags. The clock here directly supplies a state conditional on the time and the data error is a phase prefix.

**[Quantum flags, and new bounds on the quantum capacity of the depolarizing channel](https://arxiv.org/abs/1911.01977v3)**  
Marco Fanizza, Farzad Kianvash, Vittorio Giovannetti (2019). Nonorthogonal flags are useful in quantum-capacity bounds. The optimization here is over a single flagged dephasing experiment at a fixed logical dimension.

## Related models

[Quantum-Erasure-Flag-Compression](https://github.com/GoGoKo699/Quantum-Erasure-Flag-Compression/blob/ce6ab9f2d6e57967d8e6175a6cd6e7d3abad3417/science/model.md) — Its fixed-code exact flag theorem applies the same overlap criterion while optimizing the flag. Here the timing states are fixed and the data code varies.

[Quantum-Delayed-Syndrome-Decoder](https://github.com/GoGoKo699/Quantum-Delayed-Syndrome-Decoder/blob/5d7d21f5b54628a9df9f1ea59066d14395204722/science/odd-block-memory.md) — Its pure and mixed flag comparisons charge coherent memory before the syndrome. Here the receiver has both systems and pays for redundant carrier qubits.

These comparisons concern the cited models and results. The selection is not a comprehensive priority survey.
