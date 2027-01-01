# A map of 30 milestones

[Learning guide](README.md) · [Science](../science/README.md) · [Sources](../references/README.md)

The first 11 milestones build the concepts needed to state the experiment. The next 19 connect the construction and its limits. Within each phase the order follows the argument. The prerequisite column points to the previous step of that reading path.

## Background

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M01 | Why encode an unknown state? | Keep correlations with an untouched reference as part of the target. | Start | [Experiment and theorem](../science/README.md) |
| M02 | What is a phase word? | Track how a binary mask acts by applying Z at every marked site. | M01 | [Experiment and theorem](../science/README.md) |
| M03 | Why use a prefix? | Relate the serial gate order to a single random stopping index. | M02 | [Experiment and theorem](../science/README.md) |
| M04 | How does a classical time leave a quantum trace? | Distinguish a mixture over times from a coherent superposition of faults. | M03 | [Experiment and theorem](../science/README.md) |
| M05 | What do the clock modes store? | Read time as a relative Fourier phase, with no change in mode populations. | M04 | [Experiment and theorem](../science/README.md) |
| M06 | How do overlaps behave? | Derive the geometric sum for two clock vectors before testing its zeros. | M05 | [Packing](../science/packing.md) |
| M07 | What can a stabilizer reveal? | Connect anticommutation to one measurable syndrome bit. | M06 | [Interleaving](../science/interleaving.md) |
| M08 | What does a redundancy qubit buy? | Translate the dimension ratio into a count of independent binary checks. | M07 | [Experiment and theorem](../science/README.md) |
| M09 | What does fidelity one guarantee? | Use the normalized Choi state to recognize the identity channel. | M08 | [Packing](../science/packing.md) |
| M10 | Why can degeneracy matter? | Allow several errors to share one effect on a code without demanding labels. | M09 | [Packing](../science/packing.md) |
| M11 | Which two resources interact? | Separate the supplied clock dimension from the encoder’s lost logical dimension. | M10 | [Experiment and theorem](../science/README.md) |

## The argument

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M12 | Can a decoder be tested one flag at a time? | Pull back the Bell projection to a positive effect for each phase word. | M11 | [Packing](../science/packing.md) |
| M13 | Why complete the error set? | Recognize full phase averaging as a basis measurement with outcomes forgotten. | M12 | [Packing](../science/packing.md) |
| M14 | Where does the separable-state bound enter? | Bound a recovered product overlap by the inverse logical dimension. | M13 | [Packing](../science/packing.md) |
| M15 | How does a test on the same flag constrain all flags? | Convert a scalar inequality valid on every input into an operator bound. | M14 | [Packing](../science/packing.md) |
| M16 | Why is positivity needed? | Discard nonprefix words without weakening the direction of the bound. | M15 | [Packing](../science/packing.md) |
| M17 | What does tracing the budget reveal? | Find the mean fidelity ceiling from the number of flag modes. | M16 | [Packing](../science/packing.md) |
| M18 | How does exact correction alter the problem? | Use the full Kraus products, including every encoder Kraus index. | M17 | [Packing](../science/packing.md) |
| M19 | Which pairs force a data constraint? | Divide by a nonzero overlap to remove the timing register for that pair. | M18 | [Packing](../science/packing.md) |
| M20 | How long is a fully overlapping interval? | Relate the first Fourier zero to the greatest common divisor. | M19 | [Packing](../science/packing.md) |
| M21 | How is an exact converse obtained? | Apply the unflagged budget to a whole set of mutually overlapping times. | M20 | [Packing](../science/packing.md) |
| M22 | Which time labels should be measured? | Choose residues that group times with large separations. | M21 | [Interleaving](../science/interleaving.md) |
| M23 | Can the labels arise from valid checks? | Take binary differences of successive labels to specify each column. | M22 | [Interleaving](../science/interleaving.md) |
| M24 | Why are there exactly s constraints? | Use occurrence of all syndromes to establish rank. | M23 | [Interleaving](../science/interleaving.md) |
| M25 | What does the residue tell the receiver? | Remove the known clock phase to leave a shorter Fourier ensemble. | M24 | [Interleaving](../science/interleaving.md) |
| M26 | What happens with too few modes? | Normalize the short Fourier frame and calculate its success probability. | M25 | [Interleaving](../science/interleaving.md) |
| M27 | Can a wrong guess help? | Combine the success lower bound with the universal upper bound. | M26 | [Interleaving](../science/interleaving.md) |
| M28 | When is exact measurement possible? | Show that the selected class spacing makes clock states orthogonal. | M27 | [Interleaving](../science/interleaving.md) |
| M29 | What does one missing mode change? | Compare three and four modes in an eight-time experiment. | M28 | [Interleaving](../science/interleaving.md) |
| M30 | How different are exact and asymptotic costs? | Explain the growing gap in redundancy while preserving channel assumptions. | M29 | [Experiment and theorem](../science/README.md) |
