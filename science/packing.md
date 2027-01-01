# From a dephasing average to a packing bound

[Channel and claims](README.md) · [Interleaved decoder](interleaving.md)

## A budget valid for any encoder

Fix the encoder and decoder, including all local auxiliary systems. For a deterministic phase word Zˣ on n physical qubits and a separate input flag σ, the entanglement fidelity is a linear functional Tr(Aₓσ) with 0 ≤ Aₓ ≤ I. This follows by pulling the final maximally entangled projection back to the flag port while fixing the input state.

First supply **the same** flag σ for every word. Averaging uniformly over all D binary words erases every off-diagonal element of the encoded density matrix in the computational basis. This is a measurement followed by preparation. The result after decoding is separable across reference and output, even if the encoder was noisy. A product state has overlap at most 1/K with a rank-K maximally entangled vector by Cauchy–Schwarz. Convexity gives the same bound for a separable state.

As σ was arbitrary, ∑ₓ Aₓ ≤ (D/K)I. The prefix words are distinct and form a subset. Since each flag projector is bounded by I,

> N F ≤ ∑ₜ Tr(A[p(t)]) ≤ d D/K,

where p(t) is the binary prefix word. This reasoning never asks the decoder to name the stopping time.

## Exact recovery forces a larger unflagged problem

Let Eᵢ be the encoder Kraus operators. The flagged channel after encoding has Kraus maps taking ψ to (Pₜ Eᵢ ψ) ⊗ fₜ divided by √N. The [Knill–Laflamme criterion](../references/README.md) for exact reversal on the full logical input requires

> ⟨fₜ | fᵤ⟩ Eᵢ† Pₜ† Pᵤ Eⱼ to be a scalar times I for every t,u,i,j.

One way to see necessity is to compose with the recovery. Every resulting Kraus map must be proportional to the identity because the identity channel has a rank-one Choi matrix. Summing products over the recovery Kraus index gives the condition. Conversely, diagonalizing the scalar Gram matrix gives mutually orthogonal scaled isometries, reversed by a subspace measurement and inverse isometries.

At unit fidelity the normalized Choi state is exactly the target, so this criterion applies. For distinct times the geometric sum for the inner product vanishes exactly when N divides d(t−u). Write g = gcd(N,d) and L = N/g. Distinct flags are orthogonal exactly at separations divisible by L.

Now restrict to the consecutive times 0,…,L−1. All pairwise overlaps on this set are nonzero. Dividing them out shows that the *same encoder* permits exact recovery for a uniform mixture of these L phase errors **with no flag**. Apply the preceding budget with flag dimension one, keeping all D words in the averaging argument. Exactness requires L ≤ D/K.

A large family of nonorthogonal flags need not be linearly independent. The scalar-product condition depends on pairwise overlap, which is why a dimension argument alone misses this obstruction. This use of overlap is related to the [fixed-code flag criterion](../references/README.md). The packing step makes the conclusion uniform over encoders.
