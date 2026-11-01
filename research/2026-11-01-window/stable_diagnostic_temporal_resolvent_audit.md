# Independent audit of the actual temporal-resolvent averaging estimate

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `root_temporal_resolvent_fourier_averaging.md`, Git blob
`f8ff3ef9ad218c8ff2d7fa97e1bc8eaef03d4bf8`.
Verdict: **NO_GAP_FOUND** in RTA1--7 under their stated full stable
upper/lower actual-law hypotheses and the inherited audited PTC input.
The exact full source and the inherited PTC statement/proof were read.

## Trace and exact resolvent norm

For a beta-Frostman probability measure m, the Bessel TT* kernel has
local singularity `|x-y|^(2q-1)`. Dyadic m masses bound its Schur
integral by a geometric series with exponent `beta+2q-1>0`; its bounded
far tail is paid by total mass one. This proves precisely the claimed
H^q-to-L2(m) trace, uniformly under translation. It does not need a
density of m or a conditional-on-position concentration bound.

The resolvent has Fourier transform
`k^(-1) exp(mu xi/k)b(t+xi/k)1_(xi<0)`, up to normalization.
Changing variables xi=-ku and then integrating t gives exactly RTA8.
The replacement of `(1+k^2u^2)^q` by the corresponding balanced power
after integration is valid for `1<=mu<=k` and q>0. Thus A and its first
two scalar derivatives have global time-L2/H^q norms bounded by
`D, D L, D L^2`, where `D=k^(-gamma)mu^(gamma-1)||b||_2` and L=k/mu.
No pointwise-in-time ratio of these norms is used or needed.

## Collision and transport estimates

For the large-increment bound, bounded F multiplies three translated
values of A; the unconditional scalar velocity projection trace pays
each one. For the small-increment bound, the integral second-derivative
formula produces bounded F derivatives times A,A',A'' at translated
scalar velocities. This works under the actual joint (X,V) law because
the F coefficients are bounded pointwise; no conditioning on X occurs.
The bound is uniform in the direction n and the interpolation parameter.

Taking time-L2 norms first yields the minimum of the two GLOBAL bounds,
`C_F D min(1,L^2|w|^2)`. Cauchy--Schwarz in the fixed temporal support
then gives the time-L1 bound. Evenness permits the symmetric difference
of the actual row, whose stable upper bound integrates that minimum
to `C D L^sigma`. This is valid even when the row depends on the entire
past and is correlated with the tested state.

The exact resolvent identity cancels the potentially large transport
factor `i k n.v`, giving RTA13 with the signs shown. For smooth compact
b, A and the velocity derivatives needed by Ito are bounded. Also
`i k z A=b-mu A-A_t`, so zA is bounded for that fixed b. More generally
the combined transport in RTA13 is bounded by the stated amplitude
assumptions; the jump martingale is integrable by bounded first velocity
derivatives for small jumps and bounded values for large jumps.
Localized Ito therefore passes to the full time-supported test without
an initial moment. This justifies the stated bounded noncompact
amplitudes as well as compact tests.

Balancing `mu=(k/mu)^sigma` gives
`[mu+1+(k/mu)^sigma]D<=C k^(-gamma/(1+sigma))||b||_2`.
Complex L2 duality applies because the estimate holds for every smooth
compact b. Density supplies the full L2-time conclusion.

## Scope and consequences

The constants are uniform in spatial directions. Bounded measurable
temporal factors have bounded L2 norm on the fixed strip, so the weak-*
claim follows first for smooth amplitudes and then by L1(rho) density.
Pointwise Cesaro limits on measurable occupation subsets are identified
by dominated convergence on those subsets. The proposed persistent
Riesz moment family therefore has a power-small digit amplitude, and
geometric spatial frequencies make its squared digit amplitudes
summable. No temporal phase-speed compactness is needed.

The positive but small Fourier exponent does not imply full spatial
density, full phase density, or exclusion of arbitrary Borel graph
carriers. The source-time-averaged TGI information obligation and the
original Hölder theorem are not paid by this audit.
