# Coding the low bits of the stopping time

[Model](README.md) · [Converse](packing.md) · [Checks](../verification/README.md)

## Build the checks

For s ≤ m let h(t) be the s low binary digits of t. Define the i-th column of an s by n binary matrix H as h(i) XOR h(i−1). Measure the X-type stabilizer for each row, with X on its ones. Their products commute. The syndrome of the prefix Pₜ telescopes to h(t). Every s-bit string occurs, so H has rank s and the simultaneous +1 space has dimension 2ⁿ⁻ˢ. For s = 0 this is the whole space.

The receiver gets r = t mod R without learning the logical state. There are M = N/R possible times r+ℓR, for 0 ≤ ℓ < M. Undo the known diagonal phase from r on the timing register. The candidate states become the first d components of the M-point Fourier vectors normalized by √d.

## Decode a short band

If d ≤ M, let vℓ denote those vectors. The finite Fourier sum gives ∑ℓ |vℓ⟩⟨vℓ| = (M/d)I because no two mode indices agree modulo M. Use measurement effects (d/M)|vℓ⟩⟨vℓ|. Every candidate is identified with probability d/M. Apply the guessed prefix again, then invert the encoding on its code space. A correct guess always works and other branches contribute nonnegative fidelity. The bound in [Packing](packing.md) forces exact equality.

For example, N = 8, d = 3 and s = 1 give a single all-X check. Each parity identifies four possibilities. The three-mode flag has equal success probability 3/4 within either class. Every pair of distinct flags overlaps, so zero error requires three redundancy qubits.

## Decode exactly

Take R = L = N/gcd(N,d). Distinct candidates within each residue class differ by a nonzero multiple of L. The g candidates are orthogonal, so one projective measurement suffices. Extra redundancy may be used by restricting the logical input to a smaller subspace. This completes the theorem.

## Implementation and boundary cases

Binary elimination on H gives an encoder using basis changes and controlled additions. The syndrome can be read with s reusable or fresh check ancillas, one per row when used simultaneously. Each measurement uses at most n controlled couplings in an ideal circuit. In the short-band case one may embed the flag in M dimensions, pad with zeros, and Fourier transform before the final measurement. This means a total of log₂ M receiver qubits for that step. In the exact case d is a multiple of g and the mode index splits into its quotient and residue modulo g. Only the residue needs a g-point Fourier measurement. Gate precision and laboratory implementation of the clock are outside the channel model.

At d = 1 the flag has no information. At d = N it resolves every stopping time without a data check. Between these endpoints the number of occupied modes and the locations of exact overlap zeros answer different operational questions.
