# Complete review of the spatial shell response and actual-law Fourier estimate

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Frozen source reviewed in full: `shell_response_20261026.md`,
`83949794a42407a05b5837b323d3658507410629`.

**Verdict: NO_GAP_FOUND in SR0--SR8 within their stated scope.**
This is a complete checking pass, not wholly independent discovery:
the reviewer proposed the integrated-time/all-shell extension and the
all-dimensional projection step; root proposed replacing conditional
velocity norms by actual pair inverse-spread energy. The source author
reconstructed the arguments. This provenance should be retained when
counting independent reviews.

## Scope and dependencies checked

I read the complete source, including its linear diagnostic examples and
its actual-law theorem. I also read the complete imported files
`velocity_slab.md` at `3f65b913c359299715b94c7002dc9d2f8d9a5619` and
`fractional_dispersion_core_transfer_20261025.md` at
`4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de`.
Only VS1--3 and FDC1 are used for SR8; FDC2's restrictions for sigma>1
do not enter. The source assumes an existing pure-jump velocity
semimartingale with zero symmetric-truncation drift and no continuous
martingale covariance. It does not assert existence for arbitrary raw
measurable kernels. All conclusions retain these assumptions.

The full-class actual conclusion, in every dimension, is

    integral_0^T |E[1_{t<zeta} exp(-i xi dot X_t)]|dt
       <= C |xi|^(-beta/[2(1+sigma)]),    |xi|>=1,

for a structural beta in (0,min(1,sigma)), bounded initial velocity,
and arbitrary original stopping before T. The constants may depend on
T and the initial velocity bound. No conditional density is assumed.

## SR1--SR4: transport trace, source norms, and shell sum

With the stated Fourier convention, the transformed transport equation
is `partial_t qhat-k partial_eta qhat=-kappa|eta|^sigma qhat+Shat`.
Following the characteristic backwards from eta=0 gives the positive
argument k(t-s), with damping
`exp[-kappa|k|^sigma(t-s)^(1+sigma)/(1+sigma)]`.
Tonelli and eta=|k|(t-s) yield the prefactor |k|^-1. The squared
Gaussian-type weights have integrals of order
`|k|^(1/(1+sigma))` and `|k|^(5/(1+sigma))` when the source is respectively
S and partial_vv R. Their square roots give exactly SR2.1--2.
This proves an almost-everywhere time trace, without evaluating an L2
Fourier function at a prescribed isolated point. The finite clock-measure
extension follows by integrating each L2-valued source against the same
bounded map into L1 of the terminal time.

For SR3, the adjoint translates the product b p. The expression
`a_w(v-w)-a_w(v)` is correct even when b is merely measurable in v.
Minkowski gives `||a_w||2<=B N_s`. Evenness in w produces cos(eta w)-1.
The triangle kernel `(|w|-|z|)_+` has second derivative
`delta_{-|w|}-2delta_0+delta_{|w|}` and L1 mass w^2, proving the
second-derivative primitive with the displayed factor 1/2.

Writing r0=|k|^-1/(1+sigma), the two bounds become

    C B r0^(1/2) (r/r0)^(-sigma) integral N_s ds,
    C B r0^(1/2) (r/r0)^(2-sigma) integral N_s ds.

Both geometric tails are summable because 0<sigma<2. No independence
or regularity across radial shells is needed. SR4 explicitly leaves
the actual mixed-norm budget conditional and does not infer its
propagation from an initial receiving product measure.

## SR5--SR7: fixed-phase sharpness and arbitrary-prior diagnostics

The substitution tau=r^sigma z gives SR5.1 with no remaining r power
in front. The change of variable (Kz-E)/r supplies the r^(1/q) factor.
Applying the shell before or after velocity modulation produces
respectively -psi(Kz) and -psi(Kz-E), as stated. At resonance z=E/K,
Fourier inversion gives the coefficient 2pi p(0)/K. The concentrated
prior and its sqrt(r)-weighted mixture have the asserted O(1) and
O(sqrt(r)) responses and L2 sizes.

Temporal chirping can make every source time focus at one terminal
time. This is compatible with the L1-time bound because the trace is
integrated over terminal times. The Fourier-L1 variant is justified
by fixing each source time before changing the terminal age variable;
translation of its Fourier profile preserves its L1 norm.

The additive-prior smoothing and receiving-input statements in SR6
are correct. The source expressly distinguishes a smooth receiving
INPUT from a terminal receiving TEST and from the actual later law.
The free-transport example is only a diagnostic of mixed-norm
propagation, not an admissible counterexample to the target.

For SR7, the dual phase is eta-k tau, and
`integral_0^tau |eta-k s|^sigma ds>=c |k|^sigma tau^(1+sigma)`
uniformly in eta. This follows by scaling to an interval of unit length
and minimizing its positive integral over the shift. It supplies an
integrable dominating function in the rescaled age z. Consequently the
smooth receiving-test limit is exactly the displayed nonzero constant.
This example deliberately uses a maintained singular arbitrary prior;
it is not misidentified as an actual positive-age process law.

## SR8a--b: actual pair energy and positive Fourier-band control

Two independent copies, stopped when either is killed, have projected
difference velocity with even scalar jump kernel between
`2c_(d,sigma)lambda` and `2c_(d,sigma)Lambda`. Projection preserves zero
symmetric-truncation drift because any change of truncation has an odd
integrand against an even kernel. The independent copies have no
simultaneous jumps. VS1--3 apply before the common stop and retain its
overshoot. FDC1's layer-cake argument then proves the time integral of
the inverse-spread pair energy uniformly in direction. Only a smaller
positive exponent than the slab exponent is needed, so this works for
every sigma in (0,2).

The complex-measure step does not assume pointwise Fourier domination.
The triangular Fourier weight majorizes half the target frequency band,
and its inverse kernel is nonnegative `C R sinc^2(R(u-u'))`.
Taking absolute values of the complex product measure and using
`|nu|<=B mu` is therefore legitimate. The bound
`sinc^2(Rz)<=C|Rz|^-beta` yields SR8.2, including its R^(1-beta) scale.
Dyadic bands with an exponentially decaying weight give the weighted
L2 estimate. Cauchy--Schwarz then yields
`R^(j+1-beta/2) sqrt(I_beta)` for j=0,2. The same scalar velocity
marginal dominates every history-, time-, and shell-dependent
coefficient measure used later.

## SR8c--d: actual stopped identity and full-class conclusion

For a fixed terminal time, the bounded test
`D_k(t-s) exp[-i xi dot(x+(t-s)v)]` cancels physical transport and the
lambda-stable floor exactly. The remaining even kernel gives
cos(k(t-s)e dot w)-1 with the complex measure specified in SR8.4.
This verifies the sign and every term in SR8.5.

The retained exit term is required and is correctly subtracted.
Its phase contains the actual overshoot velocity; modulus one makes
no overshoot density or first velocity moment necessary. Integrating
against the exit-time distribution bounds its L1 norm by the integral
of D_k, hence by `C r0^sigma`. Localization is legitimate: transport
cancels before expectation, the collision term is bounded by
`C|k(t-s)|^sigma`, and the terminal test is bounded. No hidden sigma>1
first-moment requirement appears.

For a radial shell, the j=0 estimate gives
`k^-1 R^(1-beta/2) r^-sigma`; the j=2 estimate gives
`k^-1 R^(3-beta/2) r^(2-sigma)`, where R=1/r0 and
k=R^(1+sigma). These are precisely the two quantities in SR8.7.
Their dyadic sum is `C r0^(beta/2) integral sqrt(I_beta) ds`.
Time Cauchy--Schwarz and SR8.1 prove SR8.8. Since beta<sigma,
the initial/exit term is smaller for |xi|>=1. This proves SR0.1
without a density assumption and uniformly over the stated full-stable
SCI approximants.

## Exact limitation

The theorem controls separate spatial Fourier modes in L1 of physical
time. A small positive Fourier-decay power does not imply absolute
continuity, spatial uniform integrability, or an upper bound on OCS's
posterior smoothing loss. The result also does not automatically apply
to an arbitrary path-dependent near-meeting subrecord as though its
weight were a stopping rule. The source preserves these limitations.
The full Holder target and the same-record signed upper comparison
remain unresolved.
