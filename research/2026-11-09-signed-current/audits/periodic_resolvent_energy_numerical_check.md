# Numerical sign check for the periodic resolvent identity

Date: 2026-11-09 UTC. Run by `/root/receiving_trace`.
Associated proof: PSR, `../notes/periodic_actual_source_second_resolvent_test.md`,
blob `8f917f560f1fcf41b868c7738746a5b7e46fce31`.
Status: **reproducibility check only; not a proof dependency or independent audit**.

The exact identity PSR6 was checked on periodic Fourier collocation
matrices for `sigma=1.25`, `q(y)=2+0.5cos(y)`. The observed values were:

| Grid points | mean(Ru-u) | mean(u A u) | Absolute discrepancy |
|---:|---:|---:|---:|
| 64 | -0.01419937678743505 | -0.014199376787429848 | 5.2024e-15 |
| 128 | -0.0141993767874797 | -0.014199376787472363 | 7.3361e-15 |
| 256 | -0.014199376787371716 | -0.014199376787378589 | 6.8730e-15 |

Executed code:

```python
import numpy as np

for N in [64, 128, 256]:
    y = 2*np.pi*np.arange(N)/N
    n = np.fft.fftfreq(N, 1/N)
    sigma = 1.25
    q = 2 + 0.5*np.cos(y)
    identity = np.eye(N)
    A = np.fft.ifft(
        -abs(n)[:, None]**sigma * np.fft.fft(identity, axis=0),
        axis=0,
    ).real
    T = np.diag(1/q) - A
    u = np.linalg.solve(T, np.ones(N))
    Ru = np.linalg.solve(T, u/q)
    H = Ru - u
    energy = np.mean(u*(A @ u))
    print(N, float(np.mean(H)), float(energy),
          float(abs(np.mean(H)-energy)))
```

The proof uses the self-adjoint identity on the full periodic operator,
not convergence of this discretization. The computation checks its sign
and normalization against three independent matrix sizes.
