# Independent audit: paired-source affine tilt and upper endpoint control

Date: 2026-11-08. Auditor: /root. Verdict: **NO_GAP_FOUND in the stated proper-class conclusions.** The unrestricted target is unchanged.

## Frozen sources

- PAV: `notes/paired_source_affine_velocity_tilt_endpoint_repair.md`, Git blob `86a08b187f0d921c0e2dbbc0f17531ef42c60470`.
- UL: `notes/paired_source_upper_endpoint_lipschitz_addendum.md`, Git blob `cb0335f3ba97c55c2ceb79447400a77eb0cdbf1c`.

Both complete sources were read. The audit concerns their exact hypotheses, including fixed off-contact receiver bounds and common-family localization. It does not supply those hypotheses for the native profiles.

## 1. Original source signs and the three receivers

The lower bound in PAV1 follows from the literal color sum under the SAME original linear row: `G_i=2K(T+L_k)Q-G_(1-i)`. Thus the claimed lower bound follows from the other upper bound and the two-sided barrier bound. This is not an inference from selected contact data.

For the full affine tilt, the linear velocity tail is absolutely integrable at infinity when `sigma>1`; its small-mark principal value is zero by increment evenness. This proves PAV4 without source-receiver symmetry. The source decomposition is exactly

    G=A_t+v(A_x-a_t)-a_x v^2+Phi_t+L_k Phi.

The absolute full second-difference bound supplies `|L_k Phi|<=Lambda M_2/2`. The polynomial part is bounded by `F_*` at almost every velocity for almost every `(t,x)`. Its continuity in velocity legitimately extends this bound to the prescribed triple. Its second difference equals `-2r^2 a_x`; the sum of the absolute coefficients is four, giving `|a_x|<=2F_*/r^2`. Smoothness then removes the remaining `(t,x)` exceptional set. In particular, the proof does not evaluate an essentially bounded source on an exceptional fixed-velocity section, or commute a measurable collision row with a difference.

For the cutoff tilt, the original operator really contains `-a L_k psi`. The amplitude assumption and the full-tail bound on `psi` pay this term. The proof requires the receiver and winner regions to lie in the part where `psi(v)=v`, and the FULL objective to remain strongly convex. These qualifications are present.

## 2. Actual endpoint equations

At a unique smooth genuine minimizer, stationarity gives PAV11 with denominator `Phi_vv+2b`. Under PAV10 the response bounds and the linear parameter equation are exact. Variation of constants yields PAV15, and its coarser constants in PAV16 have the correct direction. The bounds are pathwise for each continuous center history, while the actual Brownian selector remains adapted. The fixed-field Euler limit and subsequent retained-map limit use difference inequalities rather than an unjustified convergence of derivatives.

UL correctly retains only the upper slope bound and the lower proximal-curvature bound. Since `q>=0`, the inequality `q'<=L_+q+Rho` follows even when `g_x` is arbitrarily negative. Thus the endpoint maps have a uniform upper Lipschitz bound without a positive lower derivative or an upper Hessian bound. This is the relevant direction for covering a spatial interval with positive occupation.

All these assertions use a common region or a common family stop. They do not claim that separately stopped-and-frozen paths retain the required ordering or derivative equation.

## 3. Occupation and scope

For a nondecreasing `U`-Lipschitz map whose actual range contains `J`, the image estimate `|f(E)|<=U|E|` with `E=f^{-1}(A)` gives the lower bound in UL4. Flat pieces only add possible atoms. A positive lower offset density and the SAME common range/localization event give the displayed quantitative common occupation after integration. Qualitative positivity alone is distinguished from a quantitative density constant.

The source explicitly leaves general native profiles outside the theorem: their velocity curvature may depend on space, off-contact receiver curvature is not paid by a selected-contact ledger, and proximal winners may switch. The exact shifted-center identity UL5 and its tie-surface slope UL6 are algebraic consequences of completing the square. The source appropriately stops short of a global nonsmooth flow theorem.

## Disposition

PAV and UL may be recorded as checked proper-class auxiliary results. They explain why the steep affine fan counterexample cannot obey the paired original-source bounds. They do not prove native endpoint absolute continuity, general occupation overlap, or the target Hölder estimate.
