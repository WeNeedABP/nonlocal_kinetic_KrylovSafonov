# Independent audit of regularized original-ground and source work

Date: 2026-11-14 UTC. Reviewer: /root.

Exact reviewed sources:

- VWT v1, `notes/velocity_regularization_original_ground_and_linear_weak_transport.md`, blob `d3409471c116cdc61cd6f310fcf0deee84278c2b`.
- PSW v1, `notes/smoothed_field_pointwise_curvature_and_literal_source_work.md`, blob `92364577a92b7b8071714e253fb1ef6ed742b162`.

This is a written independent reconstruction, not formal verification. The original NGB/NLA construction and its exact native order remain the inputs.

## VWT: complete first increments and the original natural ground

For the small marks |w|<=min(l,1), the positive numerator and its complement give |grad F_l|<=C l^(-1)min(F_l,1-F_l). Integrating the differential inequality along a short velocity segment bounds the increment by C l^(-1)|w|m(v), with the source m(v) retained. Multiplication by the extra |w| and integration against nu gives the displayed scale power.

For the other marks, choose the binary side that equals m(v), and use |a-m|<=a-m+2m for a>=0. The signed term pairs exactly against D_(g_l), since its auxiliary weight is even. The remaining receiving rate is bounded on the complete outer tail by Student comparability. Integration on the middle annulus gives respectively a constant, a logarithm, or l^(1-sigma). Thus VWT3 does not lose a square root and does not delete any tail.

The identity comparing qg'/g with qg_l'/g_l is an increment product with R=g/g_l. Uniform boundedness and bounded logarithmic derivatives of both grounds give |R(v+w)/R(v)-1|<=C min(|w|,1). VWT3 therefore proves the original-ground action and mixed-bracket bounds. The separate square estimate uses a squared small increment and |Delta F_l|^2<=|Delta F_l| on outer marks. Its larger l^(-sigma) loss is correctly retained.

The literal source identity is particularly useful: binary affinity cancels the g_l denominator, and symmetry moves P_l to the actual source density r_0. Since r_0 is precisely the original Student receiver, P_l r_0<=C_L r_0. This is a source calculation, not an assumed instantaneous A_gF trace.

## VWT: tested transport

The exact product rule on the actual natural source population has all four terms displayed in VWT12, including the mixed jump bracket and the literal source face. At a fixed native index and fixed l, positive mollification in (t,x) preserves bounded velocity derivatives. Local uniform convergence with those derivatives follows from the fixed-index continuity and the integrable differentiated smoothing kernels. Paired small marks have a uniform O(|w|^2) dominating bound; the actual full natural outer rate is bounded. These facts justify the stated limiting right side.

The resulting transport current depends continuously on the specified fixed smooth test through its displayed norms. It is not an absolute transport measure estimate: the proof gives no uniform bound over arbitrary tests or singular stopping clocks. VWT states this limitation correctly. The natural population used for this source identity must be the actual conservative natural cohort, not simply the endpoint-weighted original density without its bounded Feynman--Kac factor. VWT's NLA conversion is used only for nonnegative estimates, consistently with that distinction.

## PSW: actual source curvature

The positive Student kernel satisfies |L_b r_l|<=C l^(-sigma)r_l for every frozen signed even |b|<=1. Applying this to the two positive numerators P_l(gF) and P_l(g(1-F)), then dividing by g_l, bounds every signed controlled action by C l^(-sigma)min(F_l,1-F_l). Signed-row duality gives the full centered absolute curvature, including the factor from pairing. This is valid at every phase point and needs no curvature estimate for the unsmoothed F.

Substitution into VWT's original-ground action and full bracket estimates gives PSW3--4. Integrating under the literal product source and using the independently checked source value identity gives PSW5. Thus the new source work concerns the SMOOTHED field itself. It does not estimate P_l[g A_gF] or a horizontal derivative at the source.

## Conclusion

No gap found in VWT v1 or PSW v1 at their stated scopes. Together they supply linear ordinary-law and literal source budgets for a velocity-smooth SAME field, with explicit scale losses and all receiving tails. The remaining spatial/temporal or singular-trace step is not provided by either result.
