# Independent audit of the all-joint high-contrast axis perturbation

Date: 2026-10-27. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed source: `all_joint_high_contrast_axis_perturbation_20261026b.md`, frozen Git blob `43d7b8a4083b16cb00093c28a5e14ba4e740a53d` (HAP).
Inputs: SBP `stable_backward_kernel_singular_potential_20261026b.md`, `8f5091c0cf6fe1454668449e820cfa21495e4311`; SCF `stable_corrected_barrier_finite_cutoff_interface_20261026b.md`, `783f55d03b459b02dde3dcaebe1b2bd82d4bd86c`.
Verdict: **NO_GAP_FOUND in the stated all-joint off-axis and cutoff-uniform scope.** Combined with SBP, the source supplies the barrier input used by SCF. The conclusion remains a coupling-strategy diagnostic, not a PDE counterexample.

Provenance: I supplied the weighted additive potential SBP and independently checked SCF's finite-cutoff stopping argument. Before receiving HAP I reconstructed its principal receiving-singularity split and a separate marginal cross-moment estimate; after receiving HAP I checked its actual three-region proof, which uses the sharper truncated-small-coordinate Cauchy bound. This audit attributes the explicit perturbation/corrector argument to the source and its recorded collaborators.

## 1. Exact difference action and its integrability

The dominant generator can be subtracted using the exact second-coordinate marginal, leaving precisely HAP1.3 with the first-coordinate compensation. No difference-law symmetry is used. At fixed nonzero Y the receiving slice is bounded, and the combined small-small integrand is quadratic. Regions with at least one large coordinate have finite mass. These facts justify both compensated generators and their difference. Null-coordinate marks cause no exception.

Symmetrically truncating either coordinate preserves its evenness and only decreases every marginal moment and tail bound used below. The subtracted dominant generator must use its matching cutoff, as the source explicitly requires.

## 2. Reconstructing all three perturbation regions

On `|u|>r`, the total mass is at most `C epsilon r^(-sigma)`. The two receiving values are at most `C delta^(-p)`. The source compensator on this region is either canceled by its finite-annulus even marginal integral or bounded absolutely by the same displayed estimate. There is no divergent untruncated first-moment argument.

On `|u|<=r, |w|<=1/4`, every intervening velocity argument is within `r+1/4<=3/8` of the source. The Taylor remainder is bounded by `C(|u||w|+u^2)`. The relevant marginal second moments are `C epsilon r^(2-sigma)` and a fixed finite constant, so Cauchy gives exactly `C sqrt(epsilon)r^(1-sigma/2)`; the square term gives `C epsilon r^(2-sigma)`. These estimates apply to arbitrary singular or correlated joint laws.

On `|u|<=r, |w|>1/4`, the pointwise oscillation majorant removes dependence on u before using the dominant marginal density. That density is bounded on the indicated region. On `|v|<=2r`, the value bound contributes `C r delta^(-p)`. Outside, every shifted argument has magnitude at least `|v|/2`, and integrating the derivative bound gives `C r(delta+r)^(-p)<=C r^(1-p)`. The remaining source compensation is bounded by `C r` times the finite dominant tail mass. Thus HAP2.1 controls the absolute integral, not merely its signed cancellation.

With `epsilon=r^(1+sigma)`, the three small-coordinate powers are exactly `r`, `r^(3/2)`, and `r^3`. Absorbing the smaller errors gives HAP3.1 for every `0<sigma<2`; no hidden sigma-greater-than-one restriction remains.

## 3. Corrector regularity and the bounded single-generator action

The slice formula in HAP4.2 is algebraically correct: `|Y|^(1-p/m)=delta^(m-p)`, and factoring `delta^(-p)` gives the stated q. This q vanishes on a neighborhood of zero, is smooth everywhere, and decays as `|z|^(-m)` with the corresponding derivative decay. Hence the corrector has the requisite value/first-derivative bounds and a uniformly bounded source Hessian away from the joint origin.

Across `Y=0,W!=0`, its velocity derivatives vanish like `delta^(m-p)`; the spatial derivative is the intended integrable cusp. On the unit kinetic sphere, a velocity neighborhood of radius one quarter remains uniformly separated from the joint origin, so the local Hessian bound used for the small marks is valid even when W is small.

The exact velocity integral is `delta^(1-p) int|q|`. It is uniformly bounded because `p<1` and `m>1`. This controls large receiving marks against their bounded density. Together with local Taylor and finite source terms it proves the absolute single-generator bound HAP4.3. The same estimates hold after symmetric truncation; cancellation of the finite compensator remains valid.

## 4. Transport sign and absorption

In the central cutoff region, direct differentiation yields

    W Q_Y=-(1-p/m)|W|^(-sigma)|Y|^(-p/m).

The sign is negative on both spatial sides and for both velocity signs. For transport `b W partial_Y`, choosing `Q_b=bQ` retains this same favorable action.

On the normalized near-axis region `delta<=1/4`, one has `3/4<=|W|<=1`, so the cutoff equals one and `|W|^(-sigma)>=1`. Adding the dominant core inequality, its perturbation, and `K r` times the corrector action gives every term in HAP5.3 with the displayed powers. First fixing K to dominate the core's singular perturbation, then choosing r small, absorbs the `r delta^(-p)` coefficient. All remaining errors tend to zero because `p<1`.

On `delta>=1/4`, the receiving slice has a fixed spatial separation from the origin. Its source values and all needed velocity derivatives are uniformly bounded on the relevant compact set, even for W=0. The same region proof gives a small perturbation with no delta singularity. The corrector transport and its single-generator action are bounded there. This verifies the complementary region rather than extrapolating the near-axis source-velocity assumption.

The global bound `|Q_b|<=C rho^(-p)` and a sufficiently small `K r` preserve the positive lower comparison. Homogeneous dilation has degree `-p-sigma` for transport and stable jumps alike; any change of coordinate-compensation radius contributes zero through the even coordinate marginals. This validates the all-radius conclusion for arbitrary joint laws.

## 5. The cutoff statement is sufficient for SCF

The entire perturbation proof holds for coordinate-truncated marginals and compares them with their truncated dominant generator. The latter differs from its full action on P by at most `C eta^(2-sigma)` on the unit sphere, using SBP's uniform local velocity Hessian. The corrector's single-generator bound was already uniform under truncation, so no unproved singular receiving truncation estimate is used for it.

After dilation, the cutoff ratio is `eta/rho`. On any fixed positive annulus it can be chosen uniformly small, leaving a strictly negative margin. This is exactly the finite-cutoff hypothesis SCF3, stronger than its nonpositive requirement. No action at the exceptional source slice Y=0 is asserted or needed for that premise.

## 6. Both normalization changes checked explicitly

Let `c=c_sigma>0`, so SBP's velocity generator is `c L_nu` while HAP uses unit density. If SBP supplies `P_c` for `W partial_Y+c L_nu`, set

    P_b(Y,W)=P_c(bY/c,W).

Then `b W partial_Y P_b=(W/c)(partial_Y P_c)(bY/c,W)` and `L_nu` acts on the unchanged velocity coordinate. Therefore the total operator is exactly `-phi_c(bY/c,W)/c`, as in HAP6. Homogeneity, positivity and all slice bounds survive this fixed spatial rescaling.

Conversely, to use HAP's unit-density corrected barrier in SCF's c-normalization, set

    U_c(Y,W)=U_unit(cY,W).

For any joint measure `Pi_c` with marginals `c epsilon nu` and `c nu`, the measure `Pi_c/c` has HAP's unit marginals. The complete relative action satisfies

    A_(Pi_c) U_c(Y,W)
      = c [A_(Pi_c/c) U_unit](cY,W).

The same equality holds for truncated marginals, whose velocity cutoff is unchanged. The two kinetic radii are comparable by fixed c-dependent constants, so the uniform annular cutoff choice and positivity bounds transfer exactly. The transformed cusp has only fixed coefficients and cutoff parameters changed, and still satisfies SCF's transport-variation bound. No velocity scaling or missing transport factor is required.

## 7. Exceptional-axis scope retained

The graph construction in HAP7 is legitimate: a finite positive graph measure on `w=u+W`, dominated by both marginal densities on a compact interval avoiding their singular points, has a positive difference atom at `-W`. Filling the remaining marginals by one-coordinate jumps gives an admissible full joint law. Its receiving value at Y=0 is singular.

Thus the absence of a pointwise all-joint generator inequality on that axis is substantive. HAP does not bypass it. The separate audited SCF argument handles the continuous integrable cusp along finite flights, excludes proposals at predictable axis crossings, and uses a receiving cap. Taken together, SBP, HAP and SCF address these distinct obligations without substituting additive receiving integrability for joint receiving integrability.

