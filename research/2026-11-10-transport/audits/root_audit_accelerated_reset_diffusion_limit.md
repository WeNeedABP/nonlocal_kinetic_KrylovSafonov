# Scoped audit: accelerated resets and the bounded-drift diffusion limit

Date: 2026-11-10 UTC. Reviewer: /root.

CANDIDATE_VERSION: notes/accelerated_reset_renewal_and_bounded_drift_diffusion_limit.md,
Git blob a9062efc0d77201e1f26605018251cc48eaa855b.

VERDICT: **NO_GAP_FOUND in ARH1--25 and the explicitly conditional native transfer.**
The strong occupation and information-trace gates in Section 9 remain open.
This is an independent written reconstruction, not formal verification.

## Inputs and law

The complete candidate, including revised Section 9, was read. It uses the
already-reviewed FGT and RLB sources at their stated hashes. The fixed weight
has M>max(d+2,4), the reset receiver is strictly positive and even, and its
covariance is finite and positive definite. The independent initial product
receiver is fixed and has the bounded-stopping moments supplied by RLB; no
uniformity over arbitrary specified initial velocities is used.

Removing the genuine rate-a reset leaves the conservative residual family.
Accelerating precisely this channel gives R+an(P_eta-Id). The counting
likelihood n^N exp[-a(n-1)H] is a true positive martingale because the marked
count has deterministic compensator aH. Its q-moment is exactly ARH5.
The exponent with H=nT is O(n^(q+1)), not O(n^q).
Native transfer over this growing horizon is correctly conditional on having
the original budget over that horizon. A fixed-horizon budget is not silently
extended. The own posterior is rebuilt, and no unbounded old energy is passed
through Holder without additional control.

## Renewal and small residual legs

For each leg, the transition killed at the next accelerated reset is exactly
exp(-an u) times the residual transition. The last-reset identity ARH9 is
therefore valid for the actual common family, even when its row depends
arbitrarily on time and position. RLB bounds hold before drawing the fresh
velocity; this is exactly the conditional uniformity needed at each reset.
Integrating exp[-(an-kappa)u] proves uniform physical-time moments and the
Lp bound on the full drift envelope B(v), for an>2kappa.

The RLB short-leg quadratic budget is O(sqrt(u)); the Lyapunov bound supplies
O(1+u) for longer legs. Stieltjes integration against exp(-an u) gives
O(n^(-1/2)) per actual leg. The expected number of starts on [0,nT] is
1+an^2T. Conditional summation followed by monotone convergence proves the
O(n^(3/2)) full bracket budget. Dividing the residual velocity martingale
by an gives a maximal squared error O(n^(-1/2)).
This calculation retains all receiving marks and the final partial leg.

## Corrected position and tightness

Full compensation gives residual drift b_res and reset drift -an v.
Consequently X_nt+V_nt/(an) has the exact decomposition ARH15.
The reset bracket is a^(-1) integral(Sigma+V tensor V)dt; its signs and
scaling agree with the final diffusion coefficient Sigma/a.

The Lp drift bound, p>1, and a velocity moment P>2 pay increments on
random short time intervals by Holder on probability times time.
The union bound for the velocity corrector uses the bounded-stopping
P-moment on each residual leg. The expected number of starts is O(n^2);
P>2 makes n^(2-P) tend to zero. Actual legs longer than one are separately
paid by their probability exp(-an), rather than excluded from the law.
Thus the corrector vanishes uniformly in probability and the position
and corrected-position laws are C-tight.

For a bounded smooth velocity test, dividing the generator identity by
an^2 leaves a residual contribution O(n^(-1/2)); its martingale term is
smaller. Truncation with the P>2 moment permits quadratic tests.
This independently establishes the bracket limit 2t Sigma/a without
assuming stationarity of the velocities.

## Tagged local equilibrium and bounded effective drift

Applying the generator to psi(t,X)Phi(V), with each immutable tag retained,
gives ARH20. The transport term is O(n^(-1)); the residual term is
O(n^(-1/2)). Compact tensor tests identify the weak occupation limit as
mu_i tensor eta. This is only weak convergence.

The vector drift measures are tight by their Lp envelope. For nonnegative
continuous tests their total variation is bounded by
a^(-1) integral f(t,x)B(v) rho_i^n. Truncating the continuous envelope B,
using the identified product limit, and then removing the truncation via
the uniform p-moment yields |nu_i|<=C_b mu_i.
Thus the effective drift is bounded, even though the prelimit drift is
not pointwise bounded. This step is stronger than an occupation Lp bound
alone and is essential to the conclusion.

The tail integral is finite: B eta is bounded by C<v>^(-2m+1), and
2m-1>d because m=d+sigma and d+2sigma>1. There is no use of a limit
of the rough coefficients or equality of the two effective tagged drifts.

## Diffusion equation and overlap

Taylor expansion at the corrected position has residual remainder
O(n^(-1/2)) and reset third-order remainder O(n^(-1)).
The corrector can be removed in products using its convergence in
probability and the uniform integrability of B(V) and |V|^2.
Tagged local equilibrium replaces the quadratic velocity tensor by Sigma.
These estimates give the weak tagged Fokker--Planck equations, including
the initial data, with constant positive diffusion Sigma/a and bounded
possibly different tagged drifts.

For bounded drift, Girsanov constructs a solution from Brownian motion.
The heat-kernel Duhamel estimate with integrable gradient singularity
(t-s)^(-1/2) proves uniqueness among the finite marginal solutions by
short-interval absorption and iteration. Thus the actual limiting
marginals are those solutions. The reverse Girsanov second moment is
bounded on a fixed interval, giving P_drift(A)>=exp(-CT)P_Brownian(A)^2.
Compact starting positions and positive tag masses then give positive
classification error, hence positive Brier risk, on every fixed interval
[t0,T] with t0>0.

## Scope and correction retained

The original version's proposed uniform-integrability implication needed
a time-scaling qualification. The reviewed successor explicitly retains it:
a fixed physical decoder chi(s,x) becomes chi(nt,x), and the native
alpha,j classifiers can also vary. Weak convergence plus uniform
integrability does not pass arbitrary varying decoders.
Strong tagged occupation convergence, a uniform translation modulus
combined with integrability, or a separately proved uniform information
trace would suffice. None is proved here.

The normal-moment divergence estimate retains the reset drift and grows
with n. Weak product equilibrium does not give a lower bound on the
prelimit conditional velocity covariance. The finite-grid free-transport
diagnostic correctly demonstrates this logical limitation and explicitly
omits the reset and stable lower-bound hypotheses; it is not a target
counterexample.

ARH therefore establishes an auxiliary weak diffusion limit with
quantitative limiting overlap. It does not establish strong occupation
convergence, the changing-law information trace, a complete native
contradiction, or the unrestricted Holder estimate.

