# Independent audit of the narrower-class exponential step

Date: 19 November 2026 UTC. Auditor: `/root/kinetic_mollification`.

Candidate read in full:
`../notes/duality_narrower_class_exponential_step_and_calibration.md`,
frozen blob `077f267b98ef773ad896fba0b8196aba7f5c14e8`.
The complete upper-reference source/Doob input
`duality_upper_reference_exponential_doob_source.md`,
`f703ca48fd31206e10fc6d41f8283c43878b4954`, was also read, including
the fixed-row weak passage and the genuine drift of its transformed law.

Result: **NO_GAP_FOUND in the stated auxiliary and conditional scope.**
The communication premise is not proved by this note, and neither is
continuation through arbitrary ellipticity contrast.

## Reconstructed operator and same-row calculation

For `m=kappa delta^2 W/2` and `z=delta^2 exp(-kappa W)/(2 exp(-kappa W))`,
Jensen gives `z>=exp(-m)-1`. If m<=0, z>=0 and the maximal narrower
row is u, giving the nonnegative remainder `u(exp(-m)-1+m)`.
If m>0, the only adverse case is z<0; the selected narrower row is
ell+eta. The exact scalar minimum of
`(ell+eta)(exp(-m)-1)+ell m` occurs at
`m=log(1+eta/ell)` and equals `-B_eta`, with B_eta as N1.
Its tangent lower bound is `-eta m`. Radial integration of
`min(eta kappa K |w|^2,B_eta)` gives precisely
`C(eta kappa K)^(sigma/2) B_eta^(1-sigma/2)`.
Thus the eta exponent in N3 is `2-sigma/2`, not one.

The rounded maximizing selector N4 stays in [ell+eta,u]. Its error
is supported on negative h curvature, whose relative size is at most
`2 min(kappa K |w|^2,1)`. This supplies both N5 and a deterministic
finite full-mark L1 distance from the constant upper row at every
fixed epsilon>0. The source passage keeps this SAME row; no Pucci
commutation or new selector after smoothing is used. The positive
reserve is retained by Fatou. All terms of the bounded Doob drift,
including the asymmetric velocity drift, remain as in the input.

## Communication and retention are conditional in exactly the needed places

For a likelihood D bounded by exp(A) with E D=1,
`min(D,1)>=exp(-A) D`, so TV(Q,P)<=1-exp(-A). The two reference
endpoint laws in N7 must therefore be the two entrances of the
declared SAME reference row. A common component of mass b loses
at most 2A upon the two changes of law.

Before the low-height stop, the transformed jump multiplier is at
most `u exp(kappa H)`. The retained original receiving-gap reserve
therefore pays low colour changes at the same true receivers.
The stopped height and reserve share the single budget A/kappa;
with kappa H comparable to one and gamma comparable to H this
gives a structural multiple of A. The candidate keeps the source,
region errors and true jump overshoot; N7 is a sufficient criterion
under those inherited geometric inputs, not an unconditional step.

## Quantitative continuation calibration

The source term in N9 forces the displayed certificate to use
`L=log Q` of order at least 1/b. Substitution into the curvature
term gives a sufficient eta of order
`b^((1-r)/(2-r)) exp(-C/b)`, r=sigma/2. This reconstruction confirms
N10--N11. It is a statement about the supplied upper certificate,
not a necessary upper bound on the true admissible perturbation.
The summability example for geometrically deteriorating b is valid
and shows why this certificate alone does not prove full continuation.

No source-small parameter was silently substituted for the normalized
native barrier source, and no new target coverage is claimed.
