# Reproducing the finite checks

[Overview](../README.md) · [Analytical result](../science/README.md) · [Python source](check.py)

Run from the repository root with Python 3.10 or newer using the standard library. No network, external data or random seed is required.

```bash
python3 verification/check.py
```

The script evaluates Fourier inner products, telescopes binary prefix syndromes and constructs the padded measurement for every band through N = 32. For the eight-time example it independently computes the logical trace of each residual operation on the even-parity X basis.

## Expected output

```text
N=8 d=3 one check: entanglement fidelity 0.750000
62 clock bands passed
```

Floating-point tolerance is 10⁻¹⁰ for probabilities and 10⁻⁹ for detecting zeros in these small frames. Only the selected eight-time example explicitly evaluates decoded entanglement fidelity. The all-encoder converse is analytical.
