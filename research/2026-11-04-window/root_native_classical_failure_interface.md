# Retaining the native classical failure sequence before the sharp limit

Date: 2026-11-04. Author: /root.
Status: written auxiliary realization theorem; independent audit pending.
Abbreviation: NCI. The exact target remains unresolved.

The target itself quantifies over classical solutions. Its same-time failure blowup therefore supplies classical prelimit fields BEFORE TVA's separate smooth realization. This note retains those native fields, their original rows and their local sharp Holder control. It proves the actual exit/source interface needed by SCG without demanding a new regularization preserve a modulus. It does not estimate the signed core response.

## NCI1. Exact inherited blowup input

Assume failure of every positive structural exponent at one fixed tuple d,sigma,lambda,Lambda, with sigma=2s. Fix one sufficiently small alpha>0 with alpha<min(1,sigma). STF2--5 and the relative boundary-weight refinement in ZEP supply normalized ORIGINAL classical solutions u_m on expanding kinetic boxes, original admissible rows k_m, and numbers

    S_m -> infinity,   rho_m/b_m ->0,
    A_m >= (1-e_m) S_m (rho_m/b_m)^alpha,
    R_m=c b_m/rho_m ->infinity,  e_m ->0.

Here rho_m is the original blowup length, NOT a kernel truncation. The rescaled source satisfies

    ||h_m||infinity <= rho_m^sigma/A_m ->0.                   (NCI1)

Every fixed ancient compact is eventually inside the classical equation region. The same-time bounds on the full expanding box are

    |u_m(t,x,v)-u_m(t,y,w)|
        <=C [|v-w|+|x-y|^(1/(1+sigma))]^alpha,               (NCI2)

and local uniform convergence gives one ancient sharp profile u_alpha with same-time seminorm ONE, low anchor 0 and a unit-separated high anchor of value one. STF4 provides uniform boundedness of u_m(t,0,0) on each fixed time interval. The whole original velocity strip remains defined, with

    ||u_m||infinity <=C/A_m <=C S_m^-1 R_m^alpha.              (NCI3)

The last inequality is a direct rearrangement of the displayed near-maximization inequality. It is NOT an additional exterior-growth hypothesis.

There is a further prelimit consequence of the SAME selection: on every fixed normalized compact, its boundary weights divided by b_m tend uniformly to one. The near-maximization factor tends to one as well. Thus the same-time seminorm on that compact is at most 1+o_m(1), using STF's smooth eighth-power gauge rho_0. This is stronger than only local uniform convergence.

All physical stable constants are retained. If an inherited formula uses a (2-sigma) normalization, at the fixed order it is absorbed into the physical lambda,Lambda exactly once, as in MRP. The actual target has no varying-order step here.

## NCI2. A diagonal retains both sharp convergence and a fixed ancient buffer

Fix T>0 and an additional b>0, independent of m and alpha. Work after reflection with

    U_alpha(t,x,v)=u_alpha(-t,-x,v),
    W_m^native(t,x,v)=u_m(-t,-x,v),     0<=t<=T+b.

Then the transport convention is X'=V and

    T W_m^native+L_(k_m^reflected)W_m^native=-h_m^reflected.    (NCI4)

Choose a subsequence m(n), radii L_n->infinity and tolerances epsilon_n->0 slowly enough that, on [0,T+b] and |x|,|v|<=4L_n,

    |W_n^native-U_alpha|<=epsilon_n,
    [W_n^native]_(same-time C^alpha_rho0)<=1+kappa_n,
    kappa_n ->0,
    4L_n is inside the classical phase region,
    L_n/R_(m(n)) ->0,       ||h_(m(n))||infinity ->0.          (NCI5)

This diagonal is legitimate because, for each fixed integer L, local uniform convergence and the relative-weight estimate hold eventually on that compact and on the entire FIXED time interval. Choose successive m(n) after L=n and the required tolerances. The original row is not changed by this choice. The test horizon [0,T] is strictly inside the available ancient future [0,T+b]. No smooth realization is inserted after the limit.

For a global phase definition, multiply the native field by a smooth spatial cutoff equal to one on |x|<=2L_n, supported in |x|<=3L_n, with that support inside the original rescaled spatial strip. Set the result to zero outside its support and denote it by W_n. This operation changes neither the field nor ANY receiving velocity at a valid source |x|<=L_n, since collisions leave x fixed. Consequently (NCI4) holds there with its exact original source and full original receiving values. A row outside that valid cylinder is extended by a deterministic baseline solely to run the auxiliary process.

The exterior in v may be merely bounded Borel, as allowed in the original target. It is not silently replaced by a smooth tail. Inside the classical source cylinder and a fixed receiving margin the field retains the classical regularity required for the core formula. NCI4 has the original essential source bound if that is the target convention.

## NCI3. A polynomial envelope pays the actual overshoot without a global L_n bound

Although NCI3 bounds the global norm using R_m rather than L_n, no large exit cost results. On the fixed time strip, STF4 bounds |u_m(t,0,0)| by C_(T+b). For |x|<=3L_n and |v|<=c_1 R_m, the expanding-box same-time bound therefore gives

    |W_n(t,x,v)| <=C_(T+b)[1+|v|+|x|^(1/(1+sigma))]^alpha.   (NCI6)

Reduce the structural c_1 and the diagonal if necessary so the cited sources and receivers are in the expanding box. For |v|>c_1 R_m use NCI3 instead:

    |W_n(t,x,v)| <=C S_m^-1 R_m^alpha <=C |v|^alpha

for large m with S_m>=1. Combining these bounds gives the SAME polynomial envelope for all receiving velocities at source x, and at every possible stopped exit point. The spatial cutoff only decreases absolute value; outside its support the bound is trivial. Constants may depend on the fixed strip, but not on n or on alpha in a fixed small range.

Thus the original large exterior norm has been paid by its original large velocity scale, rather than incorrectly substituted for a bound C L_n^alpha. This is the reason the native sequence can be used directly.

## NCI4. Literal finite-core law and the Borel true-exit formula

Fix one r in (0,1] BEFORE n. Put l=lambda/2 and u=Lambda+lambda/2. At valid sources choose the FCS sign row from W_n: l on |w|<=r, and l or u above r according to the sign of e_I delta_w^2 W_n. Outside the valid phase cylinder use l. This Borel row is an additive stable baseline plus a nonnegative finite remainder with uniform potential rate C Lambda r^-sigma. It has a literal conservative construction even though the true far receiving data may be merely Borel.

Let zeta_n be the first exit from |x|,|v|<L_n, including a jump exit, and S_n=T wedge zeta_n. The retained endpoint is the ACTUAL W_n(S_n,Z_(S_n)). Classicality only inside the source region is enough for the stopped identity; here is an explicit justification for the Borel exterior.

Choose a bounded extension W_n^cl of the SAME Ito-adequate classical regularity as the native field, agreeing with W_n on a neighborhood of the stopped source closure and on a velocity margin of width one. Multiply the native classical values by a compact cutoff supported inside their larger classical neighborhood. This gives the extension without claiming C-infinity regularity or inserting a convolution. The difference q_n=W_n-W_n^cl vanishes there. Before the true exit q_n(t,Z_t)=0. At a continuous spatial exit it is still zero, while a jump exit contributes its actual Borel value q_n(t,Z_(t-)+(0,w)). Since this difference can be nonzero only for marks at least one in size from a stopped source, its compensated jump sum has finite activity and bounded integrand for each n. The predictable indicator 1_{t<=zeta_n} includes the exit jump. The compensation formula gives exactly the exterior difference in the collision integral. Add this to ordinary stopped Ito for W_n^cl.

The result is the original stopped classical identity with ALL true receiving values and the actual post-jump exit value, without assuming exterior smoothness. For each fixed n the core Hessian is bounded on the stopped compact enlarged by r, and the full field is globally bounded by NCI3. Thus the core, coarse and source drifts are integrable before S_n. Constants may depend on n; no uniform positive-variation estimate is required.

If the source identity is only a.e., the finite-core literal process has an absolutely continuous phase law at every positive deterministic time: its final interval after the last of finitely many potential proposals is a positive-age additive kinetic evolution. Its dt occupation therefore ignores the joint Lebesgue-null exceptional source set. This is the same paid interface as in the LFR audit, not a claim about arbitrary infinite-feedback laws.

## NCI5. Actual range, source and exit estimates

The common initial tagged receiving law is the fixed compact balanced law supplied by DSC3/MRP, using U_alpha's exact anchors and its two nearly pure receiving fibers. NCI5 transfers its initial deficit to W_n with error epsilon_n.

Under EVERY actual upper-stable law used here, the fixed-horizon maximal beta moment is structural. Before the true exit, NCI5 and AHB give expected maximal range overshoot at most C alpha+epsilon_n. At the exit, use NCI6 and the event that the phase maximum is at least L_n. For 0<alpha<beta,

    E[|W_n(S_n,Z_(S_n))| 1_(zeta_n<=T)]
       <=C L_n^(alpha-beta) E(1+sup_(t<=T)|Z_t|)^beta.        (NCI7)

This holds even for an arbitrarily large exit jump. It does not replace the endpoint by its incoming value. For 2alpha<beta, the same argument with 2alpha pays squared uniform-integrability tails.

Accordingly the total initial/range/source debit in SCG is

    C[alpha+epsilon_n+L_n^(alpha-beta)+T||h_(m(n))||infinity], (NCI8)

which tends to C alpha at each fixed alpha and r. There is no additional receiving-tail source, because the original scaled equation and its original exterior values were retained at valid x. The original far-tail estimate C A_m^-1 R_m^-sigma<=C S_m^-1 R_m^(alpha-sigma) remains available for comparisons with the limiting profile; it was not discarded.

## NCI6. Consequence for the exact remaining gate

Define the SIGNED response on this actual native finite-core law by

    J_(n,r)(T)=E integral_0^(S_n) (e_I/2)
                integral_(|w|<=r)(l-k_(m(n)))delta_w^2 W_n nu(dw)dt.

SCG's finite-n signed ledger and its alive two-jump component apply verbatim, by NCI4. For n large after fixed r,

    J_(n,r)(T)+C[alpha+epsilon_n+L_n^(alpha-beta)
                              +T||h_(m(n))||infinity]
                           >=c r^(2sigma(1+sigma)).          (NCI9)

The TCO bounded-stop version and its corresponding different signed integral are likewise available. The approximation retains the extra information (NCI5): a same-time alpha seminorm tending to ONE on each growing compact. It therefore excludes arbitrary post-limit perturbations that destroy that modulus. A hypothetical closing argument may use this stronger information without proving a regularization preserves it.

NCI9 is still only a lower gate. No uniform signed-core payment has been proved. One may choose the native sequence and its slow diagonal, but may not alter its original row or its actual new-law occupation by fiat. In particular, the prelimit Holder bound with exponent alpha<sigma does not make the singular linear core integral absolutely small by direct power integration.

## Source provenance

- ../../near_local_weighted_holder_blowup_20261026b.md, NLB3--4: normalization, exact scaling, expanding same-time bounds and far-tail accounting; used at a fixed order as in STF/FVO, not as a near-local theorem.
- ../../same_time_sharp_failure_profiles_20261027a.md, STF2--5: exact-target failure gives same-time classical blowups, temporal compactness and sharp same-time limit.
- ../../zero_exponent_contact_fibre_purity_20261027a.md, ZEP1.3: relative boundary weights converge to one.
- ../../direct_same_time_contact_overlap_reduction_20261027a.md, DSC3: fixed compact initial receiving law and purity.
- ../2026-10-30-window/current_ancient_horizon_curvature_budget.md, AHB: original sharp range under every actual upper-stable law.
- challenge_signed_finite_core_gate.md, SCG1--4: signed stopped identity and alive deterministic communication component.

Independent scrutiny is requested for the native polynomial envelope, source-only spatial extension and Borel post-exit compensation. No target resolution or general fixed-buffer regularity theorem is asserted.
