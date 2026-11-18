# Independent audit of FIO28: every-mark nonpositive interval receiving costs

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Status: **NO_GAP_FOUND**, in the explicitly one-time scope below.

Audited source: `notes/receiving_full_interval_nonpositive_cost_current_obstruction.md`, **FIO28 version 2**, Git blob `fddcd199f420b58d49f1ab9012341705d14391e5`. Version 1, `9c61ca2a50d8eb0af13049b1a35395316123637e`, is preserved by its author. This audit read all eight sections and reconstructed the estimates rather than relying on the numerical probe.

## 1. Exact optimizer and KKT derivatives

For the three source heights, the scalar decision derivative changes only at the three displayed breakpoints. The decision regions in FIO4 follow with the stated inequalities. The source costs FIO6 include the far-red pivot contribution. Equivalently, with the notation of the source,

    E=L Z_bn,f+(0.4-L) Z_bf.

Varying the actual source heights gives

    m_b t_b=Z_bn,f,
    m_n t_n=Z_bn,f-Z_bf,
    m_f t_f=Z_bf.

These are the actual envelope/KKT tangents, including the zero-loss atoms. Using a zero tangent for the far source would be incorrect; the source does not do so.

The near overlap has a positive limit. The Gaussian Hellinger estimate for the far overlap has an exponent of order -A^2/8, strictly faster than L=exp(-A^2/64). Therefore E is comparable to L, while both weighted near tangents remain bounded below independently of A.

## 2. Gaussian events and smooth full-mark profiles

The far likelihood event is a half-space. Its signed distance at the blue center shifted by h is the exact expression in FIO10. At |h|<=A/4, its distance is at least A/4 plus a positive bounded correction for large A, so the stated C exp(-A^2/32) upper bound is valid. At the near-red center shifted by h>=A, the complementary distance is of order A/2; the weaker exponent 1/32 is again uniform.

At the near source centers, the fixed-event Gaussian derivatives through order two are bounded, and the far-event derivatives are bounded by a polynomial in A times an exponentially smaller tail. Hence the paired source-cost changes at fixed height are O(L h^2).

The blue local lowering is in an affine segment of the height loss with derivative P(E_m union E_f), bounded below there. The near-red local lowering has derivative P(E_b), also bounded below. A sufficiently large fixed quadratic lowering therefore pays the paired Gaussian cost change. The far-red local lowering has derivative P(F), and its source-cost second derivative is O(A^2 P(F)); on a neighborhood of radius r_f/A the shifted tail probabilities are uniformly comparable. Its quadratic lowering pays the full paired cost there.

Every interpolation uses the same even mixing coefficient for the two receivers. Since receiving cost is convex in height, mixing two feasible paired profiles remains feasible. The remote constant heights are genuine zero-loss heights for every old decision. The positive near-red ramp takes place only where the old far decision holds with overwhelming probability. Thus A_j(h)<=0 holds at every mark, with one smooth receiving profile on each complete velocity slice.

The local profiles have paired O(h^2) behavior, so all full stable integrals are legal for 0<sigma<2. Their full tails give exactly the scales stated in FIO15--17: near and blue O(A^(-sigma)+L), and far O(A^sigma). The far source's mass and KKT weight make its contributions harmless.

## 3. Complete current and fixed original contrast

With the original material jet Tu_j=-(k_j/2) integral D_j, the first variation is exactly FIO19. The physical receiving term is nonpositive for every bounded positive even auxiliary row. Its numerical upper bound can be arbitrary, can depend on A, and does not enter the sign.

The near-red material term has a positive curvature integral bounded below by c A^(-sigma)-C L and an order-one weighted KKT tangent. The blue adverse term is at most C A^(-sigma)+C L; the far term is exponentially smaller after its true tangent. Choosing a single original contrast Lambda/lambda sufficiently large before A grows yields the strictly negative complete current of polynomial size, while E is exponentially small.

This proves the claimed failure of a generic instantaneous width-only lower clock, and therefore of a stronger complete fractional-score lower bound at that unrestricted instantaneous scope. It is stronger than THI28's obstruction to one particular sign selector: here every auxiliary row has nonpositive physical receiving cost.

Version 2 explicitly restricts the absolutely integrable formulation to bounded rows. For a genuinely unbounded row it asserts only a defined extended nonpositive physical integral. This repairs the only wording issue found in version 1; smoothness of the profile alone would not justify absolute integrability for unrestricted q.

## 4. Common field, transformations, and exact limits

Three distinct spatial slices allow all full velocity profiles to come from one smooth common field. On each source slice the opposite coordinate is zero, and the prescribed coordinate remains in its own affine hinge branch. The original row can be smooth in the spatial coordinate with the three stated source values. Assigning its original material jet at the snapshot is legitimate.

Affine changes of active heights and thresholds scale risk and current by the same positive factor and retain the KKT tangents. They can place all active heights at any fixed near-cap fraction. The optional phase scaling preserves the adverse clock ratio. Localization has an explicitly paid full-tail error; it does not silently discard the stable tail.

The result does **not** construct an original-PDE solution on a fixed future strip, the launch's native small-deficit family, or a counterexample to the authoritative Hölder target. It does not contradict the two-source OIC28 result. A time-integrated argument using actual future native constraints remains outside its conclusion.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
