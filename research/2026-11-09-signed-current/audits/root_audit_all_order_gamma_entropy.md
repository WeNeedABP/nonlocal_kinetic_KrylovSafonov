# Root audit of the all-order signed copy and gamma entropy extension

Date: 2026-11-09 UTC. Auditor: `/root`.
Frozen source: ASC,
`notes/all_order_signed_copy_commutator_and_gamma_two_entropy.md`,
blob `3507c1c689110942907dffb21754f356616a8fe1`.

Verdict: **CHECKED for the all-order finite-positive-floor identity
and its stated birth/cap scope.** The source's original derivation
credits this auditor for the Fourier repair. The author independently
reconstructed that identity; this review separately reconstructs its
weighted extension, occupation calculus and complete cap passage.
No closing current inequality is certified here.

## Signed kernel, including the small orders

With the displayed positive Fourier convention, multiplication by
v followed by an x derivative transforms to -xi.grad_eta. Direct
differentiation of the integrated stable symbol therefore gives
exactly A_0(L_(D_-tau)-L_v)g. The signs agree with both the reflected
transport equation and partial_tau g=A_0 L_(D_-tau)g. The derivative
of the integrated symbol is legitimate also below order one: along
the one-dimensional integration variable its possible singularity
has exponent sigma-1, which is locally integrable for every sigma>0.

The weighted L1 bound for either stable directional operator uses
two derivatives at small marks and only a beta moment of the large
mark measure. It therefore requires beta<sigma, not 1+beta<sigma.
The same proof after phase differentiation uses the corresponding
higher, fixed-order derivative norms of the additive kernel. The
classical product y_v.grad_x g equals this integrable distribution,
so its absolute integrability follows without a stable first moment.

For the sheared fixed Student factor, splitting y_v into the velocity
of the g argument and the added Student mark gives ASC6 with a plus
sign. The extra mark's finite 1+beta moment is freely arranged by
its fixed tail exponent; the stable component is not required to
have that moment. The same decomposition differentiates in tau,
giving ASC7 in weighted L1. The stated Student is dominated by a
constant times the original stable mark density, including near
zero, so a fixed sufficiently small genuine mark channel is legal.

## Occupation and kinetic chain rule

For compact observed tests, the commutator has exactly the signed
convolution kernel j. In particular T_0 C f=C T_0 f+j*f has a
bounded generator pairing when f and its displayed compact-test
derivatives are bounded. This supplies the legal extension from
the actual occupation equation before introducing an unbounded
latent velocity moment.

The convolved collision action is L1 by the full even-mark split.
The source and outflow are finite L1 measures at fixed h. ASC10
therefore places T_0 P_i in L1. Conjugating by x -> x+tv proves
the ordinary L1-valued time Sobolev statement. The binary
perspective has bounded first derivatives, and its quotient on
positive sections gives the asserted weighted derivative bound
for u. On each compact phase/time region of positive total mass,
the ordinary local quotient rules apply. Zero-mass sections are
handled by the zero perspective.

Q/P is bounded by the complete resolvent domination at fixed h.
Thus the products with Q and T_0u are integrable. One can make
the weak testing step entirely at the observed-density level:
locally apply the kinetic Sobolev product rule, then pass the
phase cutoff. It does not require a pointwise physical generator
formula for the unsmoothed posterior on a singular latent measure.

The cutoff chi(x/R^2)chi(v/R) has transport derivative O(1/R).
The collision product error is dominated by the integrable
small-mark square and the full finite large-mark tail. The signed
commutator is bounded by its L1 kernel. Consequently there is no
unpaid first-moment boundary term. The common output transport
then vanishes by the conditional posterior identity with an
integrable directional derivative, as in ASC15.

## Complete time cap and parameter derivatives

For each birth time, the exponential interior density at T- is
the exponential survival weight divided by h. The gamma-two
interior weight is the gamma-two survival weight minus the
exponential survival weight, divided by h. Convolving the actual
arrival laws and using stochastic continuity proves both exact
colored identities in ASC14. Thus the current P-posterior has
the required compatible left and cap versions. The Q-posterior
need not equal that version; the calculation does not assume it.

At positive h and tau the complete measures and their parameter
derivatives live on dt plus the true terminal atom. The L1
copy derivative and the complete resolvent derivative justify
the perspective chain rule on that common space. The cap has
not been frozen with respect to the independent observation.
Its signed copy term is paid by the same j norm, giving ASC17
without an actual first moment.

This checks GTR's full collision decomposition and transport
remainder at every order 0<sigma<2 under the faster fixed Student
choice. It does not make their constants uniform at tau=0, make
the gamma coefficient covariance favorable, or change the exact
direction partial_tau-partial_h. Actual exits remain in the
previously established native error; this note adds no new
spatial or velocity killing.
