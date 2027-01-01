# Learning guide

[Overview](../README.md) · [30 milestones](milestones.md) · [Scientific argument](../science/README.md) · [Worked checks](../verification/README.md)

## Starting point

Daniel Gottesman, [Stabilizer Codes and Quantum Error Correction](https://arxiv.org/pdf/quant-ph/9705052v1) (quant-ph/9705052v1).

Read §§2.3 and 3.2–3.3. The commutation sign of an error with a stabilizer becomes one syndrome bit. In this experiment the error is a whole prefix. Summing the column signatures of its constituent flips produces exactly the binary information the clock needs. The extra ingredient is a timing register whose pairwise overlap controls whether the code has to separate two histories.

## A first experiment

Imagine eight ticks and a three-mode clock. Measure the product of X over the seven data qubits. An even answer leaves times 0, 2, 4, 6. Their three-component states occupy the first three rows of a four-point Fourier matrix, after normalization. Padding with a zero and measuring in the four-point Fourier basis identifies the correct tick three times out of four. No two distinct times have exactly orthogonal clocks. The distinction explains why a detector with good average performance can still be useless for reducing the cost of a guarantee with zero error.

## From the example to the result

Use [M01–M11](milestones.md#background) to reconstruct the assumptions. Then follow [M12–M30](milestones.md#the-argument) through the following steps.

- [Why a common flag gives a packing bound and nonzero overlaps impose exact constraints](../science/packing.md)
- [Constructing the check matrix and clock measurement](../science/interleaving.md)

This result concerns a uniform classical interruption in an ordered Z sequence and an engineered pure timing flag. The timing channel is part of the input model. The intermediate non-dyadic fidelity region remains open.
