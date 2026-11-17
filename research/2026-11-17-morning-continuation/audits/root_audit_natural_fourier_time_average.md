# Independent audit of NFT27

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/audit_pressure_natural_fourier_time_average_and_sparse_codes.md`,
Git blob `eba4f32ad60b65acebe548f480efabd357f5a9a5`.

**Verdict: NO_GAP_FOUND in the weighted actual-law Fourier theorem, its
NML product-birth application, and its fixed sparse-library consequence.**

The complete NFT source and AFH source
`f24368bf15fd78968162cf35c53affddc9630f0d` were read. The PTC/TPD scalar
small-ball estimate and the exact NML likelihood are retained as the
declared inherited inputs; the present review checks their stated
interfaces rather than claiming a fresh proof of those inputs.

## Weighted Fourier calculation

The integrated damping has the correct lower bound
`D_h>=c(h|eta|^sigma+h^(1+sigma)|xi|^sigma)`. The compact rescaled-vector
argument handles opposed terminal and transport frequencies. A pointwise
bound on `|eta+h xi|` would not suffice, and is not used.

The reference exponential, kinetic phase, and bounded predictable
Feynman--Kac weight give the exact three terms in NFT4. The initial label
is measurable before the martingale evolution. Increment evenness
cancels the imaginary physical symbol. The coefficient measure at each
physical time includes the terminal modulation `exp(-i eta.V_s)`; its
absolute measure is still bounded by a fixed multiple of the actual
scalar velocity marginal. Thus the inherited small-ball estimate gives
the same absolute Riesz-energy bound, without a conditional density or
an invalid weighted-Plancherel translation.

On an age band `[b,2b]`, Cauchy--Schwarz in age contributes `b^(1/2)`;
the Riesz estimate contributes `N^(-beta/2)b^((1-beta)/2)`.
Their product is precisely the prefactor in NFT8. The FULL mark integral
of the supremum of the cosine defect is bounded by
`C(|eta|+Nb)^sigma`. Changing `(T,h)` to physical time and age keeps the
coefficient measure fixed before applying its Fourier-energy bound.

At `b_N=N^(-sigma/(1+sigma))`, the transport mark term has power
`N^(-beta/[2(1+sigma)])`. The terminal-frequency and bounded-potential
terms have the stronger power
`N^(-(beta+2sigma)/[2(1+sigma)])`. Both dyadic tails converge. Early
physical source times have age bounded away from zero, and both damping
terms absorb their polynomial factors uniformly in the terminal frequency.
The final Fourier inversion is justified by the explicitly assumed
weighted Fourier L1 norm of G.

## Natural law and code consequence

The NML product-start likelihood cancels its incoming ground factor,
leaving exactly terminal `g(V_T)/a` and bounded potential `L_qg/g`.
The Student ground and sufficiently many of its derivatives are L1,
which proves the required weighted Fourier integrability. The fixed
projected frequency has the same norm in full dimension. Mixing original
birth records uses Minkowski with the SAME fixed age buffer and receiver.
No realized-velocity or future-value selection is inserted.

Tonelli over a frequency library with summable `|xi_n|^(-gamma)` gives
almost-every-time square summability, regardless of timewise selection
within that library. The Riesz-product example additionally assumes
strong dissociation giving its displayed fundamental coefficients;
that assumption must stay attached. With TV defined as a supremum over
events, the factor-two bound for a complex character yields the stated
finite-product estimate at `delta<=theta/8`.

The estimate is per frequency. No full shell summation, spatial density,
native decoder identification with a Riesz code, or general colored
communication follows. Constants depend on the fixed ambient dimension,
age buffer, receiver, and displayed structural parameters. An application
to a different limiting natural process needs either the preserved
marginal Fourier bound or its own verified ground-law representation.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
