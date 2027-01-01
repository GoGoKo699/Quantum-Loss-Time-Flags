# How much does an interrupted gate sequence cost?

**One missing clock mode can make exact correction dramatically more expensive while barely changing the attainable fidelity.** A control stops after applying a random prefix of phase flips. The receiver gets the data and a quantum clock state with d consecutive Fourier modes.

For N possible stop times, a power of two, the minimum number of redundancy qubits for exact recovery is **log₂(N/gcd(N,d))**. With s redundancy qubits, optimal entanglement fidelity is 2ˢd/N whenever 2ˢd ≤ N.

| N = 64 | No checks | One check | Checks needed for zero error |
| --- | ---: | ---: | ---: |
| 32 modes | 1/2 | 1 | 1 |
| 31 modes | 31/64 | 31/32 | 6 |

One check reveals the low bit of the time. The remaining clock states within that class can be measured together in the appropriate Fourier basis. Exact correction hinges on which pairs are *exactly* orthogonal.

[Model and theorem](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

## Follow the argument

- [Why a common flag gives a packing bound and nonzero overlaps impose exact constraints](science/packing.md)
- [Constructing the check matrix and clock measurement](science/interleaving.md)

## Scope

This result concerns a uniform classical interruption in an ordered Z sequence and an engineered pure timing flag. The timing channel is part of the input model. The intermediate non-dyadic fidelity region remains open.

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) gives the expected values and the limits of the finite tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
