# Independent analytic audit of the temporal shell response

Date: 2026-10-28. Reviewer: `/root/entropy_approximation`.
Candidate read in full: `counterexample_probe_temporal_shell_entropy_response.md`,
blob `e97df36ad70c8243db8c132d1a28d837871bcfcd`. This audit reconstructs
TSR1--TSR4. The actual-law entropy and Duhamel interfaces in TSR5 are assigned
to a separate reviewer.

Verdict: **NO_GAP_FOUND** for the two response-operator bounds and their
actual-source entropy interpolation. The reviewer independently derived the
free-characteristic scaling before reading the candidate, and the candidate
explicitly credits that input; this is a separate reconstruction of the
complete resulting analytic proof, not a claim of independent discovery.

## 1. Causal kernel and the uniform L1 endpoint

A velocity shift w at the forcing time shifts the future projected free
position by s w. Applying the centered difference to the source therefore
gives exactly the kernel D_(s w) G_s in TSR1.1, including its factor 1/2.
The free projected characteristic exponent is
a |n|^sigma integral_0^s u^sigma du, yielding the stated s^(sigma+1) scale.

For the positive sigma/2-stable Gaussian clock, Tonelli applied to
z^(-1)=integral_0^infinity exp(-r z)dr gives the displayed finite negative
moment. Gaussian derivative L1 bounds pass through the mixture and its
periodization; normalized torus Haar measure only changes normalization
constants. Taylor's centered second-difference formula then supplies
C |s w|^2 s^(-2-2/sigma), while the trivial bound supplies a constant.
Splitting its time integral at s=|w|^sigma gives C_sigma |w|^sigma. This
argument is valid for every 0<sigma<2 and requires neither large-time
mixing nor velocity moments. Tonelli proves the stated L1 operator norm
for arbitrary signed integrable sources. Shell integration cancels the
|w|^sigma factor and has constant logarithmic width.

## 2. The all-time-frequency L2 estimate

The causal time transform contributes exp(-i omega s), of unit modulus.
For n nonzero, u=|n|s yields the precise scalar kernel in TSR3. The estimate
min((h z/m)^2,1)<=min((h/m)^2,1) max(1,z^2) justifies the common integrable
envelope after u=h z. Taking its square integral gives
N^(-1)h^(1/2)min((h/m)^2,1). Multiplication by m^sigma and N=h^(sigma+1)
gives the two regimes written there. The maximum on 1<=h<=m occurs at
h=m for sigma<3/2, is constant in h at equality, and occurs at h=1
for sigma>3/2. The h>=m regime is smaller. Thus the critical logarithm
is genuinely absent in this free-characteristic estimate.

The spatial torus's restriction |n|>=1 is used here: the same uniform
bound must not be imported to noncompact x with unrestricted frequencies
approaching zero. The zero torus mode vanishes because its centered
difference multiplier is zero.

For almost every temporal Fourier frequency and every spatial mode,
weighted Cauchy--Schwarz gives both velocity integrability and the L2
bound for the transverse marginal along e. The reference pi has a bounded
one-dimensional marginal uniformly in e. The Fourier-ray restriction is
therefore the Fourier transform of a genuine L2 one-dimensional function,
not an unlicensed restriction of an arbitrary ambient Fourier L2 class.
One-dimensional Plancherel and then time/spatial Parseval prove TSR1.3,
with a bound independent of temporal frequency and of direction. Smooth
compact-time sources are dense, and approximation on the intersection of
L1 and weighted L2 identifies both operator extensions.

## 3. Measurable increment dependence and entropy truncation

Holding w fixed while differentiating the entire product B_w rho gives
the correct finite-annulus adjoint source. The evenness in w is sufficient
for this centered representation; no base-velocity symmetry is inserted.
On u=rho/pi<=L, the squared weighted L2 norm is bounded by
||B||infinity^2 L integral rho=||B||infinity^2 LT. On u>L, the L1 norm
is bounded by ||B||infinity E_T/log L. The per-mark estimates are uniform
in w, so Minkowski and the finite shell integral yield the asserted
response bounds for jointly measurable B.

The low-source L2-to-L1 conversion over output [0,T] times normalized
spatial Haar measure contributes sqrt(T), yielding T e_sigma(m)sqrt(L).
The high-source L1 estimate has no additional T factor. With
L=e_sigma(m)^(-1), log L is a fixed positive multiple of log m at every
sigma in (0,2), including 3/2, and the low term becomes T sqrt(e_sigma(m)).
This proves TSR4.2 with exactly the stated dependence. It is a bound on
the actual source B rho; no differentiability of a perturbed invariant
law, finite-rank representation, or weighted L2 hypothesis on rho is used.

## 4. Scope

The proof gives a finite-time projected occupation response, not a
deterministic endpoint density estimate. The positive-entropy budget is
essential for its quantitative use with arbitrary densities. In particular
an entropy bound growing with the number of shells cannot be silently
replaced by a shell-local bound or used as a uniform tail modulus for a
fixed old shell while the number of later shells tends to infinity.
The candidate states that limitation explicitly.
