# Independent audit of finite response replacement and its path-action limitation

Date: 3 November 2026. Reviewer: `/root`, separate from `/root/communication`.

CANDIDATE_VERSIONS:

- `comm_profile_exact_finite_action_row_replacement.md`, Git blob `19a38ef821bd3290851340dae72244961578fe2e` (PFRR).
- `comm_pointwise_finite_action_infinite_path_obstruction.md`, Git blob `298984937fddb61be67643b08572b799661d9cf1` (PFO).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The reviewer read both complete notes, reconstructed the finite-dimensional moment matching and measurable minimum-norm selection, and separately reconstructed the actual stopped position-clock realization in PFO6. The reviewer requested the input-measurability wording correction now present in PFRR; the earlier unconditional Borel wording was not retained. This is mathematical review, not formal verification.

VERDICT: NO_GAP_FOUND in the exact displayed scopes.

VERSION COMPANION: The author subsequently made the midpoint-reference premise of the constructive PFO5--6 explicit, following the defect agent's review. Those sections fix original bounds [1,3], kappa=1, a0=2, and output bounds [1/2,7/2]. The prescribed-reference lower bounds PFO1--4 retain arbitrary distinct positive kappa,a0. The root reviewer checked this precise revision; the constructive assertion is not being extended to arbitrary references outside the admissible response range.

## PFRR reconstruction

On the essential response span, integral|zeta.G| is a genuine finite-dimensional norm. Uniform tail convergence on its unit sphere follows from the L1 tail of G, so the strict amplitude slack gives one finite cutoff with |zeta.d|<=a' N_n(zeta). The Huber-type objective has gradient integral clip(zeta.G,-a,a)G-d and is coercive on the restricted response span. Its minimizer hence matches all moments. Pointwise convex duality and strict convexity in the response correction prove uniqueness of that correction even if the multiplier is not unique.

For joint measurability, countably many rational support-function tests select a finite cutoff. Adding epsilon|zeta|^2/2 gives a unique minimizer; rational approximate minimizers are measurable and converge by strong convexity. Their epsilon-down-to-zero limit is the unique minimum-norm minimizer, automatically removing null directions. Thus rank loss is handled without an unlisted basis selection. Output measurability is in the input sigma-algebra, with Borel output for Borel data.

The two kinetic responses are even and O_z(|w|^2) at zero, bounded at infinity, and in both L1 and L2 of the stable measure. Their exact matching preserves Lf and L(f^2), so the pointwise carré du champ follows algebraically. The once-enlarged ellipticity interval remains strictly positive. No path law has been replaced inside an expectation. The all-tuples target equivalence retains the original f,h,domain and exterior values, and uses only a structural enlargement of the tuple.

## PFO reconstruction

For one cosine response, the ratio of the squared first response integral to its squared L2 norm is exactly (kappa-a0)^2 A_sigma^2/B_sigma times omega^sigma, independently of its amplitude and of any nonzero cosine phase. At the exceptional zero cosine phase, the doubled-frequency square response is nonzero and gives the same bound. This is why the action lower bound holds at every velocity, and why both preserved responses matter for the path statement.

The scaled cutoff condition follows by bounding the receiving response by two and integrating the stable tail outside delta. The superpolynomial decay 2^(-n^4) dominates every derivative factor 2^(jn+kn^2), so the accumulating cosine profile and its exact original forcing are smooth and bounded on the original Q. Its core widths times omega_n^sigma have divergent sum. A positive-velocity path with bounded speed traverses every core and spends at least width divided by its maximal speed there; the action integral therefore diverges pathwise on the crossing event.

The crossing event has uniformly positive probability from the genuine stable upper maximal estimate: exclude a fixed annulus of large marks and apply the L2 maximal bound to the symmetrically compensated small marks. On the selected event both phase and time stay strictly inside the original target interior. The discrepancy reference is prescribed and different from kappa; the original constant row itself remains an action-zero choice for a different reference, exactly as the source states.

For PFO6, the inverse-tail map satisfies H_x(F_(x,v)(z))=v z^(-sigma)/sigma. The lower and upper tail comparisons give F comparable to |z|. Differentiation of the locally absolutely continuous inverse gives |partial_v F|<=C|z| on a positive compact velocity interval. Clamping extends the L2-Lipschitz small-jump coefficient globally; the finitely many large input marks can be interlaced. This constructs the stopped position-clock law despite arbitrary measurable variation in x. Oddness removes every change of symmetric truncation drift. The time change dt=dq/W cancels the factor 1/W in the q-clock intensity, yielding the exact physical row and X'=V before the true stop. No post-stop continuation is used.

The nonflat sine-plus-tiny-cosine example is separate. At its limiting source the first even response vanishes but the second remains nonzero, so the exact moment rank drops. The first response at nearby cores alone forces cutoffs tending to zero. This excludes a positive lower-semicontinuous cutoff even at a velocity-nonflat limiting profile. Its whole-path action was correctly not inferred from a bound restricted to v=0.

SCOPE_CHECKED_AND_NOT_CHECKED: checked finite response matching, measurability, exact target coefficient reduction, finite pointwise action, cutoff collapse, positive-probability infinite path action, and one explicit stopped actual realization. Not checked or claimed are existence for every replacement row, preservation of the original occupation law, a uniform path/Kato budget, an optimal profile-adapted reference, or the unrestricted Hölder theorem.

MOST_FRAGILE_STEP_RECONSTRUCTED: the rank-varying measurable minimizer in PFRR and the physical-time compensation after inverse-tail position-clock construction in PFO6.

SOURCE_AND_HYPOTHESIS_CHECKS: all nonroutine identities needed for these conclusions are proved in the two notes. The likelihood comparison theorems are only motivations for distinguishing pointwise and path action; they are not used to certify a new regularity result here.

