# Log-time completion, maximal error, and a genuine repeated coupling gate

Date: 2026-11-04. Author: /root.
Status: written auxiliary candidate; independent reconstruction pending.
Abbreviation: LCC. The exact target is not resolved.

The new ingredients here are a maximal completion estimate uniform over a polynomial number of log-time trials and a coupling of the ORIGINAL completed path laws at a common stopping grid. No deterministic-marginal mimic is used. The final section retains the sharp-profile time cost; repeated communication alone does not close it.

## LCC1. Original law and a growing physical cutoff

Let an actual conservative kinetic law have X'=V, no continuous velocity martingale, zero symmetric-truncation drift, and an even predictable multiplier k_t(w) between fixed lambda and Lambda against nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. An immutable tag and arbitrary old history are allowed. Assume a fixed beta moment of its initial phase, where 0<beta<min(1,sigma).

For 0<r<1, retain its entire original path and add a conditionally centered Poisson martingale with predictable intensity

    (Lambda-k_t(w)) 1_{|w|<=r(1+t)^(1/sigma)} nu(dw) dt.

The independent added driving measure is not read by the old row. Define V^r=V+M^r and X^r=X+integral_0^t M^r_s ds. This is SOC's actual small-only completion with a deterministic time-dependent cutoff. Conditional on the entire old history, the added process is a centered Poisson integral. Its operational filtration remains causal.

Use q=log(1+t), t=e^q-1, and normalized variables

    eta_q=e^(-q/sigma)V_t,
    xi_q=e^(-(1+1/sigma)q)X_t.

Their deterministic drift is

    d eta=-(1/sigma)eta dq + rescaled jumps,
    d xi=[eta-(1+1/sigma)xi]dq.

The time/mark Jacobians preserve the stable multiplier bounds. The COMPLETED normalized row is Lambda on |w|<=r and the rescaled old row on |w|>r. Thus its deterministic baseline is

    a_0^r(w)=Lambda 1_{|w|<=r}+lambda 1_{|w|>r},

and its nonnegative remaining intensity is supported on |w|>r with potential rate M_r=C_(d,sigma)(Lambda-lambda)r^(-sigma).

This completion changes no old source equation or original-law budget.

## LCC2. A maximal normalized completion estimate

Write D_eta=eta^r-eta and D_xi=xi^r-xi. In log time,

    D_eta(q)=integral_0^q e^{-(q-a)/sigma} dN_a,
    D_xi(q)=integral_0^q [e^{-(q-a)/sigma}-e^{-(1+1/sigma)(q-a)}] dN_a,

where N is a centered pure-jump vector martingale with jumps at most r and deterministic predictable quadratic-variation bound

    d<tr N>_a <= C r^(2-sigma) da.

The second formula follows by solving the triangular linear drift system; the difference of its two decay exponents is exactly one.

For each fixed q and each component, these are martingale integrals in the integration variable a with deterministic integrands bounded by one. Their jumps are bounded by r, and their total predictable quadratic variations are at most C_sigma r^(2-sigma), uniformly in q. The elementary compensated-jump exponential inequality gives

    P(|D_eta(q)|+|D_xi(q)|>z)
       <= C exp[-c min{z^2/r^(2-sigma), z/r}].                 (LCC1)

For clarity, the scalar exponential proof uses e^u-1-u <= u^2/[2(1-|u|/3)] for |u|<3 in the compensator of the exponential martingale. The bracket bound then gives
E exp(theta H_q) <= exp[C theta^2 r^(2-sigma)/(1-theta r/3)] for 0<theta<3/r. Optimize theta and sum the 2d component tails. The deterministic integrands may depend on the terminal q, but this argument is applied separately for each q; no false martingale assertion in q is needed.

A union bound at the integer grid and integration of the Bernstein tail yield

    E max_{0<=j<=N} (|D_eta(j)|+|D_xi(j)|)
      <= C [r^(1-sigma/2) sqrt(log(N+2)) + r log(N+2)].       (LCC2)

This holds on the actual enlarged law. In particular, for every fixed P<infinity and N<=C r^(-P), the right side tends to zero at EVERY order sigma<2. An L2 union estimate would lose a power of N and would miss this conclusion. Conditional centering is not used at a selected stopping grid; (LCC2) is a maximal pathwise-error bound.

## LCC3. Literal baseline and potential clocks on the original completion

One must justify a literal independent-driver construction before using a quiet interval. The following extension retains the actual original-plus-completion law.

On completed coarse jumps, add independent marks and thin the actual original jump into a baseline channel of predictable intensity lambda nu and a remaining accepted channel of intensity (k-lambda)nu. Add rejected potential events with intensity (Lambda-k)nu on |w|>r. The remaining accepted plus rejected channel has deterministic intensity (Lambda-lambda)nu. The completed small channel has deterministic intensity Lambda nu. The channels have no simultaneous atoms and deterministic joint compensators on each finite mark annulus. Their joint conditional Laplace exponentials therefore identify independent Poisson random measures, with increments independent of the full past. This follows directly by the same exponential compensator calculation with deterministic test functions; passing through increasing finite annuli gives the small-jump channel. Compensated even truncations retain zero drift.

Consequently the completed phase, on any interval without potential coarse events, is the deterministic additive OU baseline from its actual incoming phase. The old hidden path can still influence accept/reject labels and later feedback. It does not change that conditional quiet-baseline law. This proves a history-dependent literal version, stronger than merely replacing the completed law by a one-time Markov mimic.

## LCC4. Uniform conditional minorization for one log-time step

Fix a compact normalized phase set K. For EVERY complete incoming history whose current completed phase belongs to K, the completed phase transition across one log-time unit has a common submeasure eta_r satisfying

    P(Z^r_(j+1) in A | full history to j) >= eta_r(A),
    eta_r(R^(2d)) >= c_K (1+M_r)^(-2-2sigma).                 (LCC3)

The same eta_r works for every integer j and every admitted tagged history-dependent row.

Here is the adaptation of SOC's two-mark argument, including the OU drift. The uniform upper-stable moment bound puts the phase at time j+1-h in a fixed larger compact K' with conditional probability at least 3/4, where h=c/(1+M_r). Retain no potential event in the last h; its probability is at least exp(-c), independently of the additive baseline. Split two selected baseline jumps from a fixed wide annulus of marks of size 1/h, at times in [h/8,h/4] and [3h/4,7h/8]. The remainder has normalized velocity supremum at most epsilon/h and spatial displacement at most C epsilon with probability at least 1/2, uniformly in the compact incoming phase, by the upper-stable maximal estimate.

Put a=1+1/sigma and b=1/sigma. A mark at remaining age u contributes

    (B(u)w,C(u)w),
    B(u)=e^(-bu)-e^(-au),  C(u)=e^(-bu).

For two separated selected ages u1,u2, the phase Jacobian is

    |B(u1)C(u2)-B(u2)C(u1)|^d
      =[C(u1)C(u2)|e^(-u2)-e^(-u1)|]^d,

which is comparable to h^d. Uniform target rectangles with spatial volume of order one and velocity volume of order h^(-d) can be chosen exactly as in SOC4, with slightly enlarged fixed annulus and margins to pay the O(h) change from the kinetic coefficients. Both inverse marks then remain in the selected annulus for every incoming phase in K' and every good remainder.

Each mark density is at least c h^(d+sigma); the two time intervals have product length c h^2. Dividing by the Jacobian and multiplying the target volume gives mass c h^(2+2sigma). The selected-channel no-extra-event probability stays bounded below. This proves (LCC3). The dependence on K is fixed and no future success event is imposed on a physical compensator.

## LCC5. Repeated coupling of full segments, with original grid martingales

Take two original-plus-completion laws, with tags 0 and 1 and fixed initial beta moments. They may have completely different predictable rows. The stable maximal estimates and the log-time scaling give

    sup_j E(|eta^r_j|^beta+|xi^r_j|^beta) <= C.

Choose one K so that each law is outside K with probability at most epsilon/2 at every integer j. Set eta=eta_r(R^(2d)); decrease its mass if needed so that eta<=1/2. Whenever both current completed phases are in K, couple their next completed endpoints using the common eta_r component with probability exactly eta. Conditional on each chosen endpoint, disintegrate its entire ORIGINAL-plus-completion segment and sample that segment from its own regular conditional law. On the complementary branch use any coupling of the residual segment laws. Iterate at the grid.

This construction preserves each full marginal path law. It is a coupling of full conditional SEGMENTS, not a common continuous-time driving filtration. In particular no continuous-time semimartingale assertion in the enlarged two-path filtration is made. At grid times, each old conditional transition law is unchanged given the joint past. Hence any old supermartingale sampled at the grid remains a supermartingale in the joint GRID filtration.

Let S_j denote survival without a successful common endpoint by trial j. The conditional success probability is eta on the both-compact event. Marginal compactness gives

    P(S_(j+1)) <= (1-eta)P(S_j)+eta epsilon,

and therefore

    P(no common completed endpoint by N) <= (1-eta)^N+epsilon. (LCC4)

For N=ceil(log(4)/eta) and epsilon=1/4, the success probability is at least 1/2. Since eta>=c r^[2sigma(1+sigma)], this N is polynomial in 1/r. If tau is the first successful grid, capped by N, then on success the original normalized phases satisfy

    |Z^0_tau-Z^1_tau| <= |D^0_tau|+|D^1_tau|.

Consequently their expected gap on the success event is at most twice the right side of (LCC2). The meeting time is common; time has not been erased. Old TSC grid supermartingale fidelity can be applied at this tau, because the whole original segments were retained. No deterministic-marginal mimic transfers an arbitrary stopping law.

## LCC6. A precise decoder gate and the surviving time cost

Let F_j:R^(2d)->[0,1], 0<=j<=N, be common deterministic L-Lipschitz readouts in NORMALIZED phase coordinates. On the actual joint stopping grid above, binary loss and common completed endpoints imply

    P(success) <= E|F_tau(Z^0_tau)-0| + E|F_tau(Z^1_tau)-1|
       + C L [r^(1-sigma/2)sqrt(log(N+2))+r log(N+2)].      (LCC5)

Thus uniformly faithful normalized readouts at this ORIGINAL stopping grid, together with a suitable Lipschitz cost, would contradict (LCC5). The original sharp field itself is not assigned such a Lipschitz bound, and deterministic-time noisy-risk estimates cannot be inserted as stopping-grid estimates without an actual transfer.

The known sharp modulus alone still fails this scale test. At grid j the physical dilation is e^(j/sigma), so a normalized gap delta gives only

    |U_alpha(t_j,Z^0_phys)-U_alpha(t_j,Z^1_phys)|
       <= e^(alpha j/sigma) [C(delta+delta^(1/(1+sigma)))]^alpha.

Meanwhile AHB's paid old stopped range/fidelity on the full physical horizon e^N-1 costs C alpha(1+N)e^(alpha N/sigma). For N of order r^(-P), the maximal gap above is only polynomially small in r (up to logarithms). Its useful logarithm has order log(1/r), while both the dilation and the known range debit have order N. This is the same substantive time/decoder issue recorded in LSC, now on a genuine repeated common-time coupling.

SCT/WPT keep one deterministic terminal observation and a short birth strip. They do NOT directly supply (LCC5)'s variable-grid normalized readout. The new coupling and maximal estimate are auxiliary results, not a claim that those terminal-posterior hypotheses have been met. The next mathematical obligation is a faithful normalized decoder on this actual grid with a paid stopping cost, or a modification that avoids the accumulating physical dilation.

## Sources inspected and scope

- SOC: ../2026-11-03-evening/defect_small_only_common_feedback_criterion.md, actual small-only completion and two-mark additive component.
- TCO: ../2026-11-03-evening/defect_tagwise_finite_core_stopping_overlap.md, tagwise literal-law communication and stopping-law distinction.
- AHB: ../2026-10-30-window/current_ancient_horizon_curvature_budget.md, exact ancient-horizon moment/range budgets.
- LSC: ../2026-10-30-window/cutoff_lamperti_classifier_scale_cancellation.md, existing Lamperti scaling and decoder obstruction.
- SCT/WPT: ../2026-11-03-evening/comm_stopping_birth_continuation_trace.md and root_stopping_clock_posterior_transfer.md, their fixed-terminal limitations.

No external theorem beyond elementary martingale exponentials, regular conditional probabilities on standard path spaces, and the displayed source arguments is used. Independent review is pending, especially the literal-driver extension in LCC3 and the full-segment/grid-filtration distinction in LCC5.
