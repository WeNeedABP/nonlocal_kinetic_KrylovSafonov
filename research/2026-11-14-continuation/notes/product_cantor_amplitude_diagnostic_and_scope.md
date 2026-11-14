# Product Cantor amplitude diagnostic and its exact mathematical scope

Date: 2026-11-14 UTC. Author and implementer: /root.
Abbreviation: **PCD**, version 1.
Status: completed exploratory computation and refinement. SAC independently
proves a uniform amplitude bound for the underlying product-bit model.
No numerical claim here is a target theorem or native counterexample.

## Model and implementation

The diagnostic uses sigma=1 and kappa=1,2. Its fixed product prior is

    X=1/2+0.4(C_b-1/2),
    V=I+0.1(C_b'-1/2),
    P(I=0)=P(I=1)=1/2,

with independent Cantor variables and bit. C_b is the two-digit base-b
Cantor probability, and the same coefficient c(v)=I is used at all ages.
The two velocity supports fit inside the same fixed zero/one plateaus of
one smooth coefficient. Cases b=3,4,8 have total product dimensions
approximately 1.26186, 1, and 0.66667. Dimension alone is not used as an
amplitude estimate.

The output is X+hV plus periodic Cauchy noise with Fourier multiplier
exp(-2*pi*kappa*h^2*|n|). Thus the complete stable noise law is used on
the unit circle; physical marks are not truncated. The characteristic
functions of the two independent Cantor variables are evaluated as finite
products of cosines, taking their depth well below the resolved Fourier
scale. This is a computational approximation to the infinite model, not
an all-scale theorem about the finite digit law.

The colored densities are p0/2 and p1/2. Their Brier risk is
(1/2) integral p0*p1/(p0+p1), so the desired potential gap is exactly the
risk at kappa=2 minus that at kappa=1. The FFT grid is chosen separately
at each h with N>=16/h^2. The smaller-amplitude multiplier at Nyquist
is then at most exp(-16*pi). The code records positivity, masses,
Cantor depths, and grid size at every sample. The minimum reconstructed
density in the principal run was positive; no material clipping was used.

## Log-age band results

Each principal band uses 64 seeded stratified random samples of log h.
The final column uses 256 samples for the dimension-one case. These are
integral estimates over the displayed bands, not pointwise gap values.
The sampling is exploratory; its descriptive spread is not a certified
confidence interval or a rigorous age-quadrature error.

| Band j | Age interval | b=3, 64 samples | b=4, 64 samples | b=8, 64 samples | b=4, 256 samples |
|---|---|---:|---:|---:|---:|
| 3 | [0.12500000, 0.25000000] | 0.02515127 | 0.03481026 | 0.04357123 | 0.03480829 |
| 4 | [0.06250000, 0.12500000] | 0.02203452 | 0.02296969 | 0.03400973 | 0.02296914 |
| 5 | [0.03125000, 0.06250000] | 0.02146708 | 0.02375921 | 0.01756329 | 0.02375276 |
| 6 | [0.01562500, 0.03125000] | 0.01368504 | 0.01331389 | 0.01196191 | 0.01334277 |
| 7 | [0.00781250, 0.01562500] | 0.00902841 | 0.00874128 | 0.00612378 | 0.00874700 |
| 8 | [0.00390625, 0.00781250] | 0.00620802 | 0.00720713 | 0.00897520 | 0.00718015 |

The principal total estimates over h in [1/256,1/4] are approximately
0.09757433, 0.11080148, and 0.12220515 for b=3,4,8 respectively. The refined
b=4 total is approximately 0.11080012. Individual bands need not decay
monotonically; the base-eight case increases on the last sampled band.
None of these finite observations decides an infinite-age integral.

## Verification and reproducibility

The complete script and all sampled values are retained below. Twelve
independent grid checks, at four ages in each case, doubled the Fourier
size. Their largest absolute change in the computed gap was
2.7755575615628914e-17. This resolves the concrete FFT-grid concern at
those checks, not the age-sampling or infinite-depth mathematical limit.
The principal run took 35.77 measured seconds, the critical-case
refinement 49.34 seconds, and the separate grid checks 4.31 seconds.

- `product_cantor_amplitude_probe.py`, exact blob `99ab08904c350e749a1a73f5f6d892e9bd28fc30`.
- `product_cantor_amplitude_probe_results.json`, exact blob `cb78bef576658dc5df371ceeec3f97cf72190936`.
- `product_cantor_amplitude_probe_refinement.json`, exact blob `c00275c8429bd29e7e60d5a0d9fa1ba9209a6eee`.
- `product_cantor_amplitude_probe_fft_check.json`, exact blob `c2cda6e5dabda03e89f39e63ea689749ceb7042c`.

The principal run is reproduced by

    python product_cantor_amplitude_probe.py --samples 64 --bands 3 8 --bases 3 4 8 --output product_cantor_amplitude_probe_results.json

The refinement uses --samples 256 and --bases 4 with the refinement
output filename. The seed and all parameters are recorded in each JSON.
The grid-check JSON records both sizes and both gaps for every check.

## What actually settles this particular test

ACP proves uniform all-age likelihood-conditioned phase concentration
for the exact product Cantor model and its smooth compact approximations.
That property does not imply CVE's conditional velocity root-energy
premise. The experiment was designed to test this genuine gap between
premises.

During the computation, root proposed revealing a coarse self-similar
spatial cylinder. SAC proves that this cylinder is recoverable from the
original output except for a summable full stable tail. After its exact
posterior cost is paid, self-similarity gives a single amplitude family
and a bounded-overlap telescope. This proves a uniform amplitude budget
for the model's c(v), independently of its singular velocity law and
uniformly under the stated smooth mollifications. It is this argument,
not a fit to the table, that resolves the product-bit model positively.

SAC does not cover arbitrary c(x,v), non-product priors, or all native
laws merely from their likelihood-conditioned spread. The actual
physical-time/current problem remains unresolved. No additional sampling
is needed to decide the model already covered by SAC.

Exact related proofs: ACP `d84134762ced1ab9b6e4ea7f1757e5dbb52faf50`;
SAC `db3b43fa486703db4441ba5622aa88b66d6ad825`;
CVE `a4d18c94956a7f8d5facfcf7fd5c9e6c966b26a1`.
