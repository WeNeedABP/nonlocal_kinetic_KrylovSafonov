# Matched high-contrast extension of the finite decoding probe

Date: 3 November 2026. Author: /root. Status: completed finite-model
local searches; no continuum, global-optimum, or exact-graph claim.

The previously audited implementation is unchanged:
`root_spatial_velocity_decoding_probe.py`, Git blob
`f64ca494e7129a83fbec28661d10c5bb6b601d8a`.
This extends rather than replaces the earlier six-run report.

All three runs have sigma=1, lower row coefficient 1, a 32 by 33
periodic phase grid, the same seed and two circular velocity features,
a uniform initial phase law, horizon 1, buffer 1/2, and 100 iterations.
The upper coefficient alone varies. The positivity-preserving Euler
time step changes with the exit rate; it is recorded in each JSON.
The objective subtracts unconditional velocity bias from spatially
explained feature variance. Its time integral uses left quadrature.
The reported snapshot-average risk includes the terminal sample and
therefore is not exactly the complement of that quadrature objective.

| Upper/lower contrast | Optimized explained variance | Buffer snapshot-average conditional risk | Terminal conditional risk | Wall seconds |
|---|---:|---:|---:|---:|
| 16 | 0.344763745178 | 0.650642280466 | 0.695838949555 | 21.8081 |
| 64 | 0.601454436074 | 0.390738371084 | 0.513974881045 | 92.6662 |
| 256 | 0.784074881924 | 0.202216194005 | 0.268242665016 | 422.4127 |

The accepted objective curves are nondecreasing. For these three
runs, mass errors are at most 4.45e-16, all probabilities remain
positive, the explained-variance identity errors remain at roundoff,
and the discrete-adjoint directional central differences agree
within 6.45e-13. These checks concern the finite implementation.

Higher contrast in this grid model permits more persistent decoding
of the chosen bounded velocity features. This does not prove exact
decoding or failure of a structural bound at any FIXED contrast.
The velocity grid is periodic, unresolved small marks are omitted,
and the full real-velocity tail is omitted. Periodic return and
coefficient-driven velocity concentration are available mechanisms
that the original full-space law does not share in this form.
The runs are local searches and do not certify convergence or a
global optimum. No continuum extrapolation is made.

## Exact data versions

- `root_decoding_s1_c16_n32_average_100.json`: `2461d83a6ab2a9f8c2981d00a6633e9fa33884f9`.
- `root_decoding_s1_c64_n32_average_100.json`: `55cb006169a58bc65af81550fbc3cd5ad351e1ad`.
- `root_decoding_s1_c256_n32_average_100.json`: `b6d7ea15fda211f497dc5a64c12ade128c4e599e`.
