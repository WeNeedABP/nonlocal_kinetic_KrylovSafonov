# Actual SCI and classical comparison for signed whole-remainder controls

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Status: proved localized admissibility/interface extension. No global contracting cost, cutoff-uniform endpoint contraction, or target conclusion is asserted.

Sources read completely: WRC `whole_remainder_quantile_coupling_20261026b.md` (`314b50371926fdf36ef9c6ed9b05b916c880581d`); SWT `signed_whole_remainder_transport_20261026b.md` (`12584edf673a58de7eb23fa09bb71c76ce86c514`); MBT (`db968bc915b12829420176e9067fa6ebafbdd934`); RPA (`bbe27bedefc71c904113fb83c2c15141ff24bb2e`); VCB (`696f29855ce355822144db395fcabe466c2f6e41`); SCI (`764547c3adad09528467d3acd4cd30ac93844a29`); CT (`07a958a9a0716191b46dc0605526fd3804ea91a1`); CB (`2cd23572809bca17986841017590f6810fba2d10`); SK (`8534bd3914824215dbe715243d7f41e839c21089`); AB (`7aa897ee0f065687cb8370d36c03b614284932e3`). The new controls are scalar; no all-dimensional reduction is inferred.

## SWI1. A finite joint clock with exact original marginals

Fix an individual microscopic cutoff eta>0 and the original repaired coefficient. Each marginal is

    K_i^eta(w)=lambda |w|^(-1-sigma), |w|<eta,
               K_i(w),              |w|>=eta,

where K_i is evaluated at that coordinate's own current source state and physical time. It is the SAME original coefficient field for both coordinates; its values at their distinct sources need not agree.

Choose a fixed even additive density B(w), independent of the pair state, such that

    b |w|^(-1-sigma)<=B(w)<=lambda |w|^(-1-sigma),
    B(w)=lambda |w|^(-1-sigma) for |w|<eta,

for some b>0. The common diagonal additive noise `(dL,dL)` has this density in each coordinate. In WRC/QSR's explicit splitting one may keep the permanent b floor, the unused common c portion, and the added common microscopic part in this B; any finitely removed capture reserve is incorporated outside the small ball. The difference `K_i^eta-B` is nonnegative, even, and finite, with uniformly bounded total mass for the fixed eta.

At every pair source choose a Borel finite joint measure Pi on the two increments, allowing null coordinates, with nonzero-coordinate marginals EXACTLY

    (K_0^eta-B)(w)dw,   (K_1^eta-B)(w)dw.           (SWI1)

The finite signed physical-bin plans of SWT, or its signed common-rank-band plans with the unchanged exterior control, have this property when all allocated floors and exterior channels are counted once. No joint central symmetry is required.

The total nonnull mass of Pi is at most the sum of its two marginal masses. Choose a fixed deterministic M dominating that sum on the localized region and add null-null mass to make the total exactly M. A rate-M clock, independent of the additive noise, samples these state-dependent joint marks at each proposal. All sampling uses independent auxiliary uniforms and pre-proposal states. Finite signed-bin indices and conditional densities can be sampled by cumulative finite sums and the scalar monotone inverse CDF; the rank construction already gives explicit inverse maps. Thus measurable coefficients suffice for the recursive construction.

Conditional on a pair state, coordinate i's proposal transition is

    (K_i^eta-B)(dw)/M  on nonzero increments,
    1-[(K_i^eta-B)(R)]/M  at zero.                 (SWI2)

It depends only on that coordinate's own state, even though the joint mark plan may depend on both states. Between proposals each coordinate has the same fixed additive evolution. Finite-clock recursion therefore shows directly that its full marginal path law is the original SCI law. This is stronger than checking only an instantaneous formal generator. A different coupling policy or predictable policy flag can change the correlation while leaving (SWI2) unchanged.

## SWI2. The compensation convention that signed plans require

Use coordinate truncations `h(w)=w 1_(|w|<=1)`. The complete finite marginal measures in (SWI1) are even, so

    integral h(w_0)dPi=integral h(w_1)dPi=0.        (SWI3)

These integrals are absolutely finite. Therefore for a difference test g(W), the complete finite channel has generator

    integral [g(W+w_0-w_1)-g(W)]dPi.              (SWI4)

This is the raw signed SWT cost. Individual signed cells or capture channels need not have zero compensation; their compensation terms cancel only after the exact complete marginals are assembled. They must not be omitted separately if one rewrites only a subchannel.

The difference measure need NOT be even. If it is written using its own difference truncation `h(w_0-w_1)`, the corresponding drift correction must be retained. The familiar centered second-difference formula applies to the centrally paired exterior channels, not to the new arbitrary signed band. This is the precise place where old central-pair algebra changes. Marginal zero drift, the physical transport, and the original PDE drift remain unchanged.

For finite signed physical annuli and finite common rank bands, all band increments are uniformly bounded and bounded away from zero in nonnull coordinates, so their first-moment calculations are elementary. For the finite but unbounded exterior proposal channel, only the bounded coordinate truncation is used; no tail first moment is assumed when sigma<=1. Its raw action is integrable on costs of growth beta<sigma by the marginal stable tail bounds.

## SWI3. Measurable finite optimization and localization

For fixed physical bins, the masses are Borel integrals of the original coefficient; their conditional CDFs and inverse sampling maps are Borel. The padded transport constraints have a fixed finite matrix and a Borel mass-vector right side. Enumerate its finitely many possible bases after removing redundant equations. For each basis the candidate basic solution is affine in the mass vector; feasibility is a Borel condition. Evaluate its Borel cost and select the first minimizing feasible basis. Compact nonempty feasibility guarantees an optimum among these candidates. This proves Borel selection even though the vertices themselves MOVE with the actual mass vector. A phrase such as 'choose among fixed vertices' would be inaccurate for mass-box plans.

The same reasoning applies to finite signed rank plans; exact fixed-cell feasible plans or fixed finite candidate policies need no optimization selection theorem. Any certified cell enclosure used to choose a policy must be genuinely an upper bound, with the appropriate raw signed cost. A maximizing MILP incumbent alone is not such a certificate.

For intrinsically rescaled bands or capture controls, first stop the difference process in a compact annulus

    0<ell<=|W|+|Y|^(1/(1+sigma))<=R<infinity,

and stop source coordinates in a compact physical comparison region. Also require the selected policy's scaling radius to be uniformly comparable to rho on its admitted angular region. This does NOT follow from the rho-annulus alone: the position scale `|Y|^(1/(1+sigma))` can tend to zero while |W| stays above ell. On a compact-angle region `|W|<=Z|Y|^(1/(1+sigma))`, the position scale is at least `rho/(1+Z)`; in the CT/VCB velocity-dominant region the velocity scale |W| is comparable to rho. A finite covering by policies with these comparisons makes fixed normalized band endpoints have positive lower and finite upper physical scales, and all finite control rates have a deterministic bound. An independently shrinking policy parameter would need its own bound. Outside this region extend the policy by a default exact-marginal construction, for example common B plus independent finite remainders. Cap or switch the control before its rate could exceed the chosen bound. The stopped construction is unaffected, and the globally extended pair still has its two original marginal laws.

In the physical-bin construction choose eta below the smallest admitted physical inner endpoint. For a common-rank band use `q_+<(a/sigma)eta^(-sigma)` uniformly on the localized states, exactly as RPA4. The signed band then uses the exact original remainder quantiles. No microscopic approximation is made on that band.

## SWI4. Essential sources and exact exterior values survive the coupling

The additive B law contains a full stable component b, so each positive-length additive kinetic interval has an endpoint density. Condition on the COMPLETE independent rate-M proposal schedule and its uniforms up to a deterministic endpoint, including null proposals. Its last proposed time is strictly earlier than that endpoint almost surely. The remaining additive increment is independent of the history through that time and has a positive-time kinetic density in each coordinate. Mixing gives individual endpoint absolute continuity. Shared additive noise may make the JOINT pair singular; individual absolute continuity is all that is needed here.

Tonelli gives each marginal's spacetime occupation absolute continuity, including occupation before any pair comparison stop. Thus the repaired original equation's exceptional source set is invisible, and its source bound is the essential norm, exactly as SCI3. The joint mark measure may be singular, but its individual receiving kernels have the original Lebesgue densities, so the separated receiving null sets are invisible too.

For the original bounded classical solution use a smooth interior velocity cutoff and restore its actual exterior value at the first velocity-exit jump as in SCI3. The correction compensator is determined by the marginal kernel and cancels the cutoff-tail drift EXACTLY. This remains valid for simultaneous signed jumps; each coordinate retains its own exit receiver and correction. There is no new O(||f||_infinity) tail source caused by the coupling. Because the present pair is coadapted by explicit recursion, its coordinate martingales are valid in the joint filtration as well; one may also use the established own-exit comparisons without that extra observation.

For fixed f the only original-versus-SCI PDE error is

    e_f(eta)<=C(Lambda-lambda)||D_v^2 f||_(compact)
                                             eta^(2-sigma),       (SWI5)

independent of central symmetry or the finite plan. Both signs of the solution comparison use the SAME original coefficient field. CB's distinct extremal-kernel selection and AB's smooth counterexample realization are different conditional routes and need not be substituted into this same-kernel argument.

## SWI5. Local cost consistency and retained overshoots

For a fixed smooth kinetic cost on the preceding difference annulus, SWT's signed finite band is unchanged when eta is sufficiently small. The remaining QSR or independent even exterior comparison has the same local small-mark error as before:

    |(A_eta-A_full)G|<=C ||D_W^2 G||_(slightly larger compact)
                                             eta^(2-sigma).       (SWI6)

For QSR this follows from its tail-rank cutoff: all altered full/cutoff marks are O(eta), their squared integrals are O(eta^(2-sigma)), and the full signed finite band lies outside them. For independent microscopic exterior channels it is the ordinary centered second-difference estimate. The shared additive microscopic noise has zero difference action. No raw first-order estimate is used for infinitely many small marks.

Apply the actual jump formula first to smooth regularizations of G and bounded localizations. If G is continuous, locally smooth off the joint origin, and has growth at most a fixed power beta<sigma in velocity difference, the original marginal stable upper bound controls overshoots; `|w_0-w_1|^beta` is bounded by a constant times `|w_0|^beta+|w_1|^beta`. The usual small compensated martingale and finite large-jump decomposition provides the needed stopped moment bounds. Thus exit-triggering jumps, including jumps landing on the joint origin, are retained when removing the test regularization. This is the VCB5 argument with the finite signed channel included.

Consequently any separately verified negative full generator margin on this LOCALIZED region transfers to an actual stopped SCI inequality after choosing eta sufficiently small. Signedness adds no new process or classical-solution obstruction at this stage.

## SWI6. What the construction still does not prove

The following order is essential: fix the cost and positive exponent, fix a positive difference cutoff ell and all finite control bands, and only then choose the individual eta to pay (SWI5)--(SWI6). As ell decreases, cost curvature and control rates may diverge. Therefore local consistency alone does NOT prove SK1's endpoint contraction uniformly at every separation for one fixed eta, and does not justify running an infinite shrinking-scale chain unchanged through the microscopic cutoff.

A global continuation must separately establish the all-angle negative margin, handle all angle/annulus transitions and overshoots, and provide a justified near-diagonal limit or a finite-scale iteration with the correct order of ell and eta. A strict LOG-to-positive-power estimate is one input to that task, not a replacement for it. If a cutoff-uniform same-kernel endpoint contraction is established, SK supplies the already written route to the target-shaped classical estimate. If only a local Lyapunov inequality is established, the entrance/residence and stopping obligations remain.

No complete global profile margin has been found in the stated sources. The new signed whole-remainder controls are genuinely implementable and preserve the classical comparison, but the unrestricted mathematical target remains unresolved.

Review correction: `/root/clock_hessian` identified that the earlier SWI3 wording omitted the comparison between each policy radius and rho. The paragraph now states the required angular localization explicitly; a rho-annulus by itself is insufficient for position-scaled bands. No algebraic marginal or compensation statement changed.
