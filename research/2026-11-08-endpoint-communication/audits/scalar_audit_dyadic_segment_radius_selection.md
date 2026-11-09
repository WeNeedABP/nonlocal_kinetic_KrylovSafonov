# Independent audit of the dyadic segment-radius current selection

Date: 2026-11-09 UTC. Auditor: /root/scalar_endpoint.
Candidate: notes/dyadic_segment_radius_selection_and_regularized_pressure.md,
Git blob c4820fec4f07e483e4896b82d268cd71a911dd2a.
Verdict: **NO_GAP_FOUND in the stated actual-population and regularized-pressure scope.**
The normalized tensor telescope and physical-current upper bound remain open.

## Scope and exact dependencies

I read the complete candidate and reconstructed its identities from the frozen SSR and SLC sources, which I authored. Thus this is an independent audit of DRS's new selection calculation, not an independent re-audit of all SSR/SLC premises. The relevant frozen inputs are SSR 8f47f6ada11c42eeccc6981fd85bf13532666ea2 and SLC 6f839e31065f19a7f1d23f904088410ed41dde6e. The actual raw TSC law, true source futures, full receiving curvature and full tails remain their stated assumptions. No MRP/TSC law identification is made.

## Selection sign and geometric total variation

At an increasing copy coordinate crossing tau_j, the density changes from rho_j below to rho_(j-1) above. Thus partial_tau has jump rho_(j-1)-rho_j, and D=partial_t-partial_tau has exactly the source rho_j-rho_(j-1) in DRS3. Each tag mass cancels.

Comparing both radius populations with the SAME ordinary tagged law is sufficient; no coupling between the two thinning channels is needed. With q=2^(-sigma/2), the sum over j>=1 of R_j^(sigma/2)+R_(j-1)^(sigma/2) is exactly R_*^(sigma/2)(1+q)/(1-q). This gives DRS4 without a finest-scale factor. The common copy contracts each variation bound at its actual interface horizon.

Countably many thinnings do not require a finite sum of their rates. Each individual finite-radius channel has finite rate, and every positive-copy calculation involves finitely many bands. The limiting claim uses the summable signed selection measures, as stated.

## Current faces and zero-copy limiting order

Summing the fixed-band spatial continuity/information identities gives the four outer faces minus the sum of the D-directed information jumps. This verifies DRS6's sign. The information functional has coordinate derivatives bounded by one in absolute value, so the interface difference is bounded by its colored total variation. Integrating the four outer faces and the interface sum gives DRS7 with its stated harmless constant.

The limiting signed current is justified by this identity. On the lower face, the selected radius tends to zero, so the population variation from the ordinary law tends to zero. The ordinary approximate-identity information limit supplies the remaining convergence; no limiting phase or spatial density is required. The outer time faces are bounded information integrals, and the interface series converges absolutely. This proves convergence of the COMPLETE signed current. It gives no bound on its positive part or absolute integrand, exactly as the source says.

## Full-phase source and logarithmic jumps

Inside one band, the incoming normalized source is componentwise dominated by the ordinary copied law; birth and incoming partner have identical integrated masses separately for the two tags. Therefore SLC's exact error identity yields S_j<=f r_j/vartheta, even if the conditional source row retains the tag. The extra drift of a separately tilted diagonal law must not be added again, and the candidate correctly avoids doing so.

Along t=L-tau, the interior logarithmic derivative has sign +(T_j+S_j)/(r_j+eta). The actual jump of log(r+eta) at an interface is retained. Since the logarithm on [eta,infinity) is eta^(-1)-Lipschitz, its absolute jump is bounded by the information TV jump divided by eta. Summing gives DRS12. Its coarse and fine risks are at the different physical endpoint times L-H and L-epsilon. The stated terminal-time-strip integration does not introduce a same-time substitution.

## Native endpoint and parameter checks

The coarse lower risk can be checked directly from the population floor and the ordinary law's uniform finite-horizon tightness: each balanced tag retains fixed positive mass on a common compact, and the positive unit-copy density gives fixed overlap on an observation ball. This is only copied overlap.

For fixed alpha, the continuous clipped raw field is an admitted physical predictor for the ordinary law. Approximate-identity observation then gives a sufficiently small positive fine face. The adaptive population error tends to zero with its band index, so it can also be made at most alpha. This verifies DRS14 without claiming a quantitative native modulus.

The uniform fixed-radius curvature estimate is used correctly: at each fixed tau the selected radius is deterministic, and integration in the physical time remains inside the same paid interval. Tonelli over tau then gives the displayed O(alpha) bound on a bounded copy interval. This is not optional selection of a radius from future path data.

Finally R_*=alpha^p and eta=alpha^(theta_0) give selection error of order alpha^(p sigma/2-theta_0), which tends to zero under the stated strict inequality. The raw-field curvature term costs alpha/eta, also vanishing. Jensen at the actual endpoint strips gives DRS16's coefficient theta_0.

## Remaining mathematical scope

DRS pays a genuine previously explicit radius-selection term for the positive populations. It does not control the variation of R^(sigma-2)J_R, and it supplies no cancellation of the omitted large-jump action. The JSC intermediate-annulus example is therefore consistent with every reviewed identity. Any new copied coefficient or live-field covariance estimate must still be proved separately.

