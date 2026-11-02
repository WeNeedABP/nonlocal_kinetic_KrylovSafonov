# Independent audit of anchored root-tube density convergence

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `current_anchored_gaussian_density_trace.md`, frozen
8b6c55d7a2fd5ed2096308d709fbd0d1ab5f6cd1.
Verdict: NO_GAP_FOUND in the stated regular-pressure scope. The main
independent assignment was AGT2--3; I also reconstructed the posterior
recovery, root freezing, and PPA11 regular-component interface below.

## AGA1. The root restriction has the needed AC clock

The retained indicator is evaluated at actual transverse roots. Its
partner average is a continuous intrinsic clock bounded by the first-
anchored regular clock. Its mean phase measure is therefore dominated
by an ordinary-time phase measure. ECI applies to this restriction
itself and yields its pathwise AC time density. A Borel regular carrier
need not be closed. No nearby-time graph indicator is used to select
the roots.

## AGA2. Exact root linearization and expectation

A compact interval contains only finitely many roots with a fixed
positive crossing-speed cutoff. Otherwise an accumulation point and
the appropriate one-sided limit of the cadlag speed make the speeds
tend to zero; a nonzero one-sided speed would make position difference
strictly monotone on that side. A meeting at a velocity jump is already
excluded by the actual WCP input.

At each retained root, continuity of both velocities gives a small
disjoint interval with |W|>=delta/4 and |V|,|V'|<=M+1. On it,
|D_t|>=delta|t-tau|/4. After t=tau+epsilon s, the integrand W_t^2
g_(sqrt(2)epsilon)(D_t) converges pointwise to the corresponding
linear-root Gaussian; it is bounded by a fixed integrable Gaussian
in s with constants depending only on delta,M. The linearized mass
outside that interval vanishes. Thus each root has the asserted L1
error, and finite summation is legitimate.

The selected true tube mass is bounded by the complete positive
Gaussian W2 tube. The sum of the linearized masses is bounded by the
weighted meeting clock. WCP supplies a moment strictly above one for
both in the actual H6 scope. Hence their sum is a uniformly integrable
bound for the pairwise L1 error. Almost-sure convergence therefore
passes to expectation. Conditional partner averaging and Jensen then
give AGT4 without any adaptedness requirement on the latent tubes.

## AGA3. The marked approximate identity argument

For fixed first path, the slope-marked root measure has AC time
marginal a_rho(t,Z_t)dt. Every restriction to a slope bin is consequently
also AC, with an L1 density. The kernel

             K_(epsilon,w)(r)=|w|g_(sqrt(2)epsilon)(wr)

has total integral one. Differentiation in |w| gives an L1 derivative
bound C/|w|, independent of epsilon. Finite slope partitions therefore
replace variable slopes by fixed Gaussian kernels at cost at most
C_delta eta A_rho(T). Those finitely many convolutions converge in L1
to the bin densities. Taking epsilon->0 before eta->0 proves pathwise
L1 convergence. The bound 2A_rho(T) pays expectation convergence.
This is a substantive density argument, not a deduction from weak or
cumulative convergence to an AC limit.

## AGA4. Full posterior and final regular interface

Ordinary noisy-observation posterior recovery follows by L1
approximation of the conditional mean with bounded continuous
time--space functions and conditional-expectation contraction. The
shared-observation likelihood ratio in AGT10 is correct: maximizing
-n^2/2-nz-z^2/4 over n gives z^2/4. A fixed |D|/epsilon cutoff thus
reduces transfer to the uniform integrability paid by AGA3. Root
rescaling pays the omitted Gaussian tail before that cutoff is sent
to infinity.

At almost every first-path time, t->a(t,X_t) has a Lebesgue point.
The AC anchored clock charges none of its exceptional times. The
compact slope interval gives a common Gaussian approximate-identity
envelope, so root freezing is valid even for a Borel ordinary mean.
The full posterior remains present in this argument; the latent root
selection is only a positive submeasure used to prove its trace.

I reread PPA11: almost every ordinary base point has a unique completed
chart fiber and lifts to J>0. Pi_ac ignores its null exceptions. The
two anchored orientations exhaust this regular part. Each latent
singular-root piece has the same weak base limit as its actual root
measure, by the already proved root localization and UI. This does
not require its Borel carrier to be closed. WCP low-gap pressure and
PWM velocity tails pay the final exhaustion, without dividing by the
gap.

For velocity means, the positive-label pressure inequality and PWM
pay truncation tails. For tagged endpoint identities, the actual
cadlag/continuity-at-meeting hypothesis of CTI/HLS remains necessary;
ordinary posterior recovery alone works for a wider measurable-label
class and does not give an endpoint value for a pathological label.

The conclusion identifies the regular observation-center mark with
ordinary u and the regular posterior tag mean with its ordinary
conditional mean. It does not identify the other endpoint's tag, and
it gives no uniform inverse-gap or receiving-derivative estimate.
