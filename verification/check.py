"""Fourier flags, prefix checks and decoded logical Bell overlap."""
from cmath import exp, pi
from math import gcd, sqrt

def dot(x, y):
    return sum(a.conjugate() * b for a, b in zip(x, y))

def flag(t, n, d):
    return [exp(2j*pi*j*t/n) / sqrt(d) for j in range(d)]

def column_span(columns):
    span = {0}
    for col in columns:
        span |= {v ^ col for v in span}
    return span

def test(n, d):
    tags = [flag(t, n, d) for t in range(n)]
    nonzero = [[abs(dot(x, y)) > 1e-9 for y in tags] for x in tags]
    width = n // gcd(n, d)
    assert all(nonzero[i][j] for i in range(width) for j in range(width))
    for s in range(n.bit_length()):
        r = 2 ** s
        columns = [(t % r) ^ ((t-1) % r) for t in range(1, n)]
        assert len(column_span(columns)) == r
        groups = [[] for _ in range(r)]
        syndrome = 0
        for t in range(n):
            if t:
                syndrome ^= columns[t-1]
            assert syndrome == t % r
            groups[syndrome].append(t)
        perfect = all(not nonzero[i][j] for group in groups
                      for i in group for j in group if i != j)
        assert perfect == (r >= width)
        if r*d <= n:
            # Construct actual columns of the zero-padded Fourier measurement.
            m = n // r
            vectors = [[exp(2j*pi*j*l/m)/sqrt(m) for j in range(d)]
                       for l in range(m)]
            for group in groups:
                for l, t in enumerate(group):
                    state = [z * exp(-2j*pi*j*group[0]/n)
                             for j, z in enumerate(tags[t])]
                    probs = [abs(dot(v, state))**2 for v in vectors]
                    assert abs(sum(probs)-1) < 1e-10
                    assert abs(probs[l]-d/m) < 1e-10

def logical_trace_example():
    # N=8, one all-X stabilizer. In the code's X basis the words
    # have even parity. A residual Z prefix difference XORs that mask.
    basis = [x for x in range(128) if bin(x).count('1') % 2 == 0]
    total = 0
    for t in range(8):
        for u in range(t % 2, 8, 2):
            mask = ((1 << t)-1) ^ ((1 << u)-1)
            trace = sum((x ^ mask) == x for x in basis)
            probability = 0.75*abs(dot(flag(t, 8, 3), flag(u, 8, 3)))**2
            total += probability * (trace/len(basis))**2 / 8
    assert abs(total-0.75) < 1e-10
    print("N=8 d=3 one check: entanglement fidelity %.6f" % total)

if __name__ == '__main__':
    for n in (2, 4, 8, 16, 32):
        for d in range(1, n+1):
            test(n, d)
    logical_trace_example()
    print("62 clock bands passed")
