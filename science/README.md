# When does the timing of a lost control matter?

[A packing bound](packing.md) · [An attaining code](interleaving.md) · [Worked checks](../verification/README.md) · [Overview](../README.md)

## An interrupted sequence

A control in the state |1⟩ visits n data qubits in order. Each completed controlled-Z leaves one Z on the data. The control vanishes at a random boundary. The receiver knows the sequence stopped and sees a timing signal. The entire uncertainty concerns how many gates fired. Correcting to the intended final product is equivalent to restoring the input because the full product is known.

Let N = n + 1 = 2ᵐ with m positive. The stopping index t is uniform on 0,…,N−1. Put P₀ = I and Pₜ = Z₁⋯Zₜ. The timing register has d consecutive Fourier modes with 1 ≤ d ≤ N. Its normalized pure state is

> fₜ = (1/√d) ∑ⱼ exp(2πijt/N) |j⟩, with j running from 0 to d−1.

Physically this is the output of a calibrated phase clock that advances once per completed gate. The stopping index is classical even though its record is quantum. The model supplies that record to the receiver and charges its mode dimension d. It does not require a real lost atom to radiate such a state. A missing control in superposition, uncertain data loss, overlapping interruptions and gate faults require different channels.

For D = 2ⁿ the channel sends a D-dimensional input ρ to

> (1/N) ∑ₜ (Pₜ ρ Pₜ) ⊗ |fₜ⟩⟨fₜ|.

The encoder maps a K-dimensional input into D dimensions, where K = 2^(n−s). Here s is an integer between zero and n, and R = D/K = 2ˢ. Encoder and decoder may be arbitrary trace-preserving quantum channels. Local workspace is unrestricted. The receiver gets no other side information, preshared entanglement or access to the encoder environment. Score the decoded channel on one half of a normalized maximally entangled state of rank K, using the overlap with that original pure state. Call the optimum F.

## What the receiver can guarantee

| Regime | Sharp statement |
| --- | --- |
| All s | F ≤ min(1, Rd/N) |
| Rd ≤ N | F = Rd/N |
| Perfect recovery | F = 1 exactly when R ≥ N/gcd(N,d) |
| d a power of two | F = min(1, Rd/N) for all s |

The upper and exact converse bounds hold for arbitrary K with R = D/K. The constructions in the table concern integer qubit redundancies. The remaining interval between the first saturation of the upper bound and the exact threshold for non-dyadic d is generally open.

A striking case has N ≥ 4 and d = N/2−1. This odd d shares no prime factor with N. Perfect recovery costs all m redundancy qubits, exactly as if the timing register were absent. A single redundancy qubit already achieves F = 1−2/N. With no redundancy F = 1/2−1/N. Thus **one qubit is necessary and sufficient for vanishing error** along this sequence, whereas the exact cost diverges.

## Why small errors and zero error differ

The flag has a finite dimension available to distribute across N errors. This limits mean fidelity even if the receiver acts jointly on all systems. Exact correction is sensitive to each nonzero pairwise overlap separately. Removing one mode from a half-band can turn every zero between distinct same-class times into a tiny nonzero number. The [two converse arguments](packing.md) expose the difference. The [interleaving construction](interleaving.md) gives the two receivers and their resource costs.
