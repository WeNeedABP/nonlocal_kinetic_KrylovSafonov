# Audit of the time-dependent additive-reference theorem

CANDIDATE_VERSION: `time_dependent_reference_holder.md`, frozen Git
blob `f84bd652d6ade644085a820c72e7f5bca33668a9`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written reconstruction
by `/root/proof_route`, requested by root on 2026-10-24. Root proposed
the extension and `/root/theorem_interface` wrote the candidate. This
reviewer had already audited the small-contrast block argument and
discussed the new last-proposal and representative interfaces with the
author before the written candidate was frozen. The reviewer did not
author TR1–TR4. This is a separate-worker calculation/proof check, not
blinded expert review or formal verification.

VERDICT: **NO_GAP_FOUND in TR1–TR4's stated partial-theorem scope.**

SCOPE: Every dimension, arbitrary measurable time/radius/direction
dependence of a deterministic additive reference in its fixed
ellipticity interval, and a uniformly sufficiently small measurable
base-dependent perturbation. The classical domain and essential norms
are exactly those stated in SH1/AR1. The audit does not remove the
small-perturbation hypothesis or broaden that classical domain.

DEPENDENCIES_CHECKED: The reviewer read the fixed-reference candidate
`additive_reference_holder.md` at
`52bca3182baa9a51b2a881753d25ed247f6e2272` and reconstructed its
weighted-density and coupling inputs as used here. The complete
localized block proof was independently audited at
`small_contrast_holder.md` blob
`4962c5331f142199a498714e2e0ec9a2bd78e2bb`, recorded in
`small_contrast_holder_audit.md`. The present check reexamines the
changed time-dependent and exceptional-set interfaces rather than
assuming continuity of the time-dependent reference operator.

## TR1: representative repair and normalization

The transformation \(t'=\lambda_0t\),
\(x'=\lambda_0x\), \(v'=v\) divides both the generator and source
by \(\lambda_0\) and retains the kinetic transport form. The changed
fixed interior margins have only the allowed structural dependence.

For Lebesgue-measurable coefficients, bounded Borel representatives
can be chosen on the relevant sigma-finite parameter spaces.
Reflection \(w\mapsto-w\) preserves null sets. Symmetrization and
clipping the reference first therefore preserve it almost everywhere
and make it even and bounded at every point. Symmetrizing the actual
coefficient and clipping it into the interval centered at this Borel
reference likewise preserves it jointly almost everywhere. The
exceptional set for the reference, lifted through the other base
variables, is still null by sigma-finite Fubini. Thus all stipulated
pointwise bounds needed for the constructed processes hold after
repair, while the original equation for each compact classical test
is unchanged at almost every base.

No assertion that the original and repaired kernels agree at every
base is required. The exceptional bases are handled by TR3 below.
Extending outside the equation region by the additive baseline
preserves the perturbation bound and Borel evenness.

## TR2: additive density without time regularity

The deterministic intensity \(b(t,w)dt\,\nu(dw)\) defines a
time-inhomogeneous additive process with independent increments.
Evenness cancels all finite symmetric-annulus drifts. Compensated
small-jump construction and the finite large-jump part supply its
càdlàg law; no time derivative of \(b\) is used.

On a deterministic interval, kinetic scaling replaces the coefficient
by a rescaled/time-reversed Borel function of the unit interval and
increments, retaining \(1/2\le a\le R\). The lower Fourier bound
follows by integration of the stable lower bound. The continuous
function \(\int_0^1|\eta\mathbin\pm r\xi|^\sigma dr\) has a
strictly positive minimum on the Euclidean unit sphere, because an
affine function of \(r\) cannot vanish almost everywhere unless both
its coefficients vanish.

After subtracting the bounded large-mark exponent, the bounded-mark
characteristic function still has exponential frequency decay.
Frequency differentiation is legitimate under the integral: the first
derivative uses sine cancellation and the finite second truncated
moment; every derivative of order at least two uses a finite truncated
moment of that order. Its derivatives have uniform polynomial bounds,
so the characteristic function and all its derivatives are rapidly
decreasing. The small-mark density and its derivatives are therefore
Schwartz with the required uniform weighted bounds.

The remaining endpoint noise is compound Poisson, now with a
time-dependent deterministic mark measure. Its rate and
\(d_*^\gamma\) moment remain uniformly bounded by the same
integrals, since \(\gamma<\sigma\). Convolution proves TR2.2.
Fourier inversion with an integrable uniform dominator proves joint
Borel measurability in starting time, positive duration, and endpoint.
The family need not be self-similar; only its uniform normalized
bounds are used.

For completeness, measurable full path kernels may also be justified
from the Borel finite-dimensional distributions of the additive
independent-increment law. Coordinate evaluations at rational times
generate the Borel sigma-field of càdlàg path space, so the associated
path-law family is a Borel probability kernel. Interlacing finitely
many independent residual proposals with this baseline is then a
measurable path construction. Acceptance is evaluated at the actual
state; its residual intensity is even and at most
\(2\varepsilon\nu\). The maximal residual moments and the
weighted maximal coupling proof from SH2/AR3 therefore give TR2.4
with constants independent of the microscopic cutoff. The common
reference law is the same for the two endpoints because they start
at the same physical time.

## TR3: the last proposed jump and endpoint absolute continuity

This is the essential new interface, and its conditioning is valid.
Fix a deterministic positive elapsed time \(r\). The residual
proposal count before \(r\) is finite. The complete configuration of
proposal times, increments, and uniform acceptance marks is independent
of the additive baseline. Almost surely none of its times equals the
specified \(r\).

After conditioning on this configuration, its last proposed time
\(q<r\) is deterministic. The state immediately after \(q\) depends
only on baseline increments up to \(q\) and the conditioned earlier
proposal data. Conditioning does not reveal any acceptance event
involving future baseline noise. There are no proposals on \((q,r)\),
and the remaining baseline increments are independent of their past.
Consequently, conditional on the post-\(q\) state, the terminal state
is its affine transported value plus an independent full kinetic
additive endpoint noise. That noise has a density on every interval
of positive length by TR2, even if the interval is extremely short.

Mixture over the post-\(q\) state, and then over the proposal
configuration, preserves absolute continuity. The no-proposal case
uses \(q=0\) and the same argument. The last **accepted** time would
not justify this particular independence argument; the candidate
correctly uses the last proposed time.

The conclusion is qualitative absolute continuity for each fixed
cutoff and each deterministic positive elapsed time. It has no
uniform density bound, and none is needed. For a spacetime-null set,
Fubini gives null phase-space sections at almost every physical time.
Endpoint absolute continuity followed by Tonelli gives zero full
occupation of that set. Killed occupation, defined before the own
stopping time, is dominated by full occupation and has the same
property. This statement is valid from every deterministic initial
time and point, including starts lying in an exceptional base set:
the initial elapsed time is a zero-Lebesgue-time event.

Conditional on each joint block-start history, each marginal still
has exactly its specified path law. Thus the occupation statement
applies to that conditional law. This step needs no adaptedness of the
two paths to a common within-block filtration.

## TR4: small-jump error and the almost-everywhere comparison

Exterior clipping preserves interior values by continuity and the
equation almost everywhere by Fubini. For \(G=\chi f\), the changed
receiving velocities lie a fixed positive distance from comparison
base velocities. Their collision contribution is bounded by
\(C(R+1)M\), with no continuity requirement on the exterior data.

On \(|w|<\delta\), the repaired actual coefficient differs from
\(b=k_0-\varepsilon\) by a number in \([0,2\varepsilon]\).
The centered second-difference bound for the fixed classical \(G\)
therefore gives
\[
 |(L_{k_\delta}-L_k)G|
 \le C\varepsilon\|D_v^2G\|_{\infty,\mathrm{compact}}
       \delta^{2-\sigma}.
\]
This verifies TR4.2 with no radial regularity assumption. The
corresponding generator expression is bounded and Borel on every
fixed compact comparison region, by the same small-jump domination
and bounded tails.

Its inequality may fail on a base-null set, but TR3 shows that the
actual \(k_\delta\) process spends zero time there. The usual
classical own-stopped Dynkin formula hence integrates the
almost-everywhere absolute source bound, proving both sides of
TR4.3 from every start. This does not rely on continuity of
\(L_0(t)G\), which is unavailable for a merely measurable time
reference. The source and comparison processes both use the same
repaired original \(k_\delta\); no extremal selection is silently
substituted.

## Block iteration, limiting order, and conclusion

TR2 supplies the same uniform fractional-distance contraction and
full marginal block paths as SH2, while the stable upper bound supplies
the same maximal and Lyapunov estimates. TR4.3 supplies both
one-sided own-exit comparisons. Thus SH3's three failure estimates and
planned-duration bound, followed by SH5's synchronized finite-block
telescoping, apply with no additional premise. Failed branches cost
at most \(2M\); successful endpoint differences vanish by compact
uniform continuity and the contracting distances.

Each fixed cutoff process separately has qualitative occupation
absolute continuity. The resulting Hölder constants and coupling
bounds are uniform in the cutoff. Sending \(\delta\downarrow0\)
for the fixed classical function removes only its temporary
Hessian-dependent error. No limiting rough process, uniform density
bound, or uniform-integrability passage is invoked. The one-process
own-exit time comparison in SH6 has the same verified inputs and
gives the Euclidean exponent \(\gamma/(1+\sigma)\).

The written result is therefore a complete time-dependent additive
reference partial theorem in its exact stated scope. The smallness
threshold still depends on the reference ellipticity ratio and is
load-bearing in TR2.4; this audit establishes no unrestricted-contrast
target theorem.
