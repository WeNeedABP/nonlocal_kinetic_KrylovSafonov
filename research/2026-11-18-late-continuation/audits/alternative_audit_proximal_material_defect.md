# Independent audit of the proximal material-defect identities

Date: 18 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: PHJ31 v1,
`notes/communication_proximal_material_defect_and_compression.md`,
Git blob `6691808b01027be07e08548011abd78644948d47`.

**Verdict: NO_GAP_FOUND at the stated auxiliary scope.** The actual
material-work estimate and the smooth-branch identities reconstruct.
They do not prove the endpoint inverse-capture estimate or the target.

## Exact inputs inspected

The complete candidate and the following complete sources were read:

- NSE, `research/2026-11-04-window/core_native_brownian_center_envelope_law.md`,
  `15ac751466206b6d6582058b09d1e3eaa28de537`;
- SOF, `research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md`,
  `8722c1037b5281e83375a0a2b2e89c891a4c2300`, previously reconstructed
  in this auditor's exact-source IFO31 review;
- NBG, `research/2026-11-05-native-overlap/notes/root_native_gaussian_bregman_budget.md`,
  `4e800bf771666424f65c879bafbe8883890a53a2`;
- ICC, `research/2026-11-08-endpoint-communication/notes/curvature_controls_inverse_center_compression.md`,
  `ec645fae8b92fc82f1f5a964c49ec7ac58f0be5e`.

The original NSE/SOF selected law and its retained curvature budget
are the imported construction. No original CPB occupation estimate is
used for that Brownian-center law.

## Reconstructed points

1. At each fixed classical global maximum of F, its spatial derivative
   vanishes and its full even collision generator is nonpositive.
   The source equation therefore bounds the lower Dini derivative of
   M by `-C alpha-o(alpha)`. The fixed-field maxima stay in a compact
   source region and are locally Lipschitz in time. Together with
   NSE1's upper increase from the initial value, this bounds the full
   strip oscillation of M by `C_H alpha+o(alpha)`. Replacing M(t) by
   its fixed strip supremum consequently adds only a bounded normalized
   height; it changes neither the active receivers nor the actual law.

2. For h=(Mbar-F)/alpha, the unchanged full source gives
   `|Th| <= C+(Lambda/2) integral |delta_w^2 h|nu(dw)+o(1)`.
   NSE12 and NSE13 pay the negative and positive receiving curvatures
   on the original flight winners, respectively. Thus both the full
   curvature and the two-sided material work have the stated expected
   integral bound. The candidate correctly retains the order of mesh,
   classical/native compact, and annulus limits. A weak limit of this
   bounded work is not identified with an ordinary derivative of a
   limiting profile or with work on an independently copied receiver.

3. With `Hcal=c^2/2-D/(2b)`, the unique smooth-branch envelope formulas
   give `Hcal_c=g`, `Hcal_x=-h_x(g)/(2b)`, and
   `Hcal_t=-h_t(g)/(2b)`. Therefore
   `Hcal_t+g Hcal_x=-(Th)(g)/(2b)`. The Brownian center has quadratic
   variation 2dt, so its Itô correction is `Hcal_cc=g_c`; all factors
   in PHJ7--9 are correct. The finite-step Bregman work of NBG, rather
   than a rough joint Itô formula, is the stated nonsmooth substitute.

4. Differentiating the smooth common-center family gives
   `J'=g_x J+g_c`. Subtracting t leaves the forcing
   `g_c+t g_x-1=-(D_cc+t D_xc)/(2b)`, exactly PHJ10. For the special
   profile `h_*(x-tv)`, the change of variable v-c shows
   `D(t,x,c)=d_t(x-tc)`, hence that forcing vanishes. At the actual
   mesh level the simultaneous transformation
   `(x,v,c)->(x+tz,v+z,c+z)` preserves both the objective and the
   free-flight update. Equivariant choices therefore give
   `X_t^z=X_t^0+tz` pathwise, and the retained common-family limit
   preserves that identity. A separately velocity-dependent profile
   does not have this invariance, as the candidate explicitly states.

## Boundary of the conclusion

The new bound controls H itself on the actual selected sources.
Differentiating the Hamilton--Jacobi identity in x or c introduces
derivatives and correlations not controlled by its total variation.
ICC compares receivers on one physical fiber and does not supply
the missing moving-position estimate. PHJ preserves both restrictions
and makes no unproved inverse-density or common-overlap claim.
