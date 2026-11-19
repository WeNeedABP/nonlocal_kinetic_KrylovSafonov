# Independent audit of the selector's square-Dini occupation consequence

Date: 2026-11-19 UTC. Auditor: `/root/alternative`.
Frozen source: SDO32 version 1,
`../notes/native_selector_square_dini_occupation_below_one.md`,
Git blob `a6e8f84df18c4b41aa385385eea1dafe047f0f32`.
Verdict: **NO_GAP_FOUND as an application of the stated audited EAD
actual-law entropy theorem.** No target theorem, weak uniqueness in
the larger range, or exact immutable native tag is obtained.

I read SDO32 completely, the complete EAD source
`research/2026-10-28-window/entropy_approximation_square_dini.md`, blob
`c768eb6483a15983af4500de266b21f73296f129`, its matching complete audit
`98eacc08d2872bed4f008be97ed77cd23c348f98`, and TBE's exact rare-entrance
restriction, blob `9cebf8197fc83966993828eaef66c716821f5cbe`.
The EAD theorem is used at that established scope; this review does not
claim a new independent proof of all of EAD's older FRA/HFA dependencies.
My frozen-byte audit of FSR32 independently checks the selector estimate,
its source/exit construction, and the distinction between the two row norms.

For `sigma<kappa<1`, FSR32 gives the pointwise low-height estimate
`|q_U-m|<=C(L_(H+1)/epsilon)|w|^(1-kappa)` on |w|<1. The continuous
height cutoff makes it valid globally for qbar-m. Squaring and multiplying
by the CRITICAL measure |w|^(-d)dw gives radial integrand
`r^(1-2kappa)dr`, whose integral is `1/[2(1-kappa)]`. This is finite
for every kappa<1. Requiring also kappa>sigma is possible exactly in
the declared sigma<1 range. The outer stable marks have finite mass and
are retained in SDO4.

The reference coefficient m is a structural rank-one factor. The FULL
qbar, not the reference summand alone, stays in the indicated fixed
positive interval. EAD1.2 is the actual-law expectation with weight
`min(1,|w|^sigma)nu(dw)`. SDO4 supplies a deterministic bound on that
quantity for every sending state, so its actual-law time integral is
bounded by `C T(D_H+1)`. This is exactly the required EAD premise.
It is not the unweighted Levy square norm used by the Girsanov argument.

At a fixed classical stage, the bounded continuous-generator selector
admits the full finite-annulus/tightness construction already verified
in UGL32 and FSR32. Continuing at the actual domain/height exit by an
admissible all-birth qbar family yields a conservative law whose stopped
part is the original source law. Before the stop qbar=q_U, including
the outgoing row of an exit jump. The literal exit value and original
curvature/source payments therefore remain valid. EAD applies to this
actual pasted law regardless of the choice of continuation. No weak
uniqueness assertion is needed in the range 2/3<=sigma<1.

EAD's conclusion is phase-time occupation absolute continuity and
L log L control, rather than absolute continuity of every fixed-time
marginal. SDO32 states that distinction correctly. Stopped occupation
is dominated by the full occupation, so inherits the conclusion.

The rescaling identity SDO6 follows exactly by u=r w. On r<=|u|<1,
the extra factor `(r/|u|)^sigma` is at most one; the outer tail is bounded.
Thus the same fixed D_H controls all smaller kinetic scales. The
pointwise envelope also survives conditioning on any positive-probability
past event, and compact rescaled entrances supply moments without an
inverse-probability factor. This addresses the precise conditioning
restriction emphasized in TBE, rather than replacing it by an
unconditional expected row budget.

Finally the modified-law constants depend on the fixed sharp metric,
H, epsilon, and kappa. SDO32 does not assert that they beat NUI32's
constant positive retention error, nor that this error is an exact
immutable spatial tag. That unresolved native comparison prevents
using the checked occupation consequence as an unrestricted Holder
theorem for every sigma<1.
