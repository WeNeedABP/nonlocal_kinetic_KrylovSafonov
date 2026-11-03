# Independent audit of the terminal pure-source cohort tilt

Date: 2026-11-03. Auditor: /root/entropy_gate.
Source: `copy_terminal_pure_source_cohort_tilt.md`, frozen
`c4ff309bfaa6d8bd0b2c2a5eec16389641ecf65c`.
Result: **NO_GAP_FOUND** in PCT1--7, with the stated terminal-rate and
born-current restrictions retained.

## 1. Actual density and exact endpoint laws

For the explicitly RESTARTED age H_s=0, differentiating
L=D+kappa H gives c kappa(dN-lambda_A dt). D>=0 pays positivity and
the bounded deterministic integrand on each fixed slab pays the true
martingale property. Its mean is M=lambda_A(exp(ell)-1), and L_s=M.
At T, L_T=kappa_T H_T and vanishes precisely when no source occurred.
Thus the normalized terminal density defines an actual path law with
the original initial marginal, pure recent terminal marginal, and at
least one source almost surely. Neither terminal face is discarded.

The forward product equation has the signed phase source
c kappa(beta_post-lambda_A mu dt). Its mass vanishes, and its first
velocity moment vanishes by the zero-mean annular mark. Both base
moment conservation equations and the scalar hinge Hessian follow.
The first-component formulation in higher velocity dimensions is
correctly restricted to one active position coordinate.

## 2. Source chronology and flagged compensators

The joint law (c/M) E_P sum_source kappa_r F(path,r) has exactly
the terminally tilted path marginal. For a bounded past/future
functional, first condition the future at the actual source, then
apply the original predictable marked compensator. This proves the
chronological representation on the actual source receiving support.
It does not require a future kernel at arbitrary off-support phases.

The distinguished time has density c lambda_A kappa_r/M. Its survival
probability is D_t/M, so its hazard is exactly

    q_t=c kappa_t/(kappa_T-kappa_t).

The marked jump distribution is j_A nu/lambda_A. In the augmented flag
filtration, this is a genuine once-only stopping-time event. Before
it the surviving path density is D_t/M relative to P; after it the
weight of that branch is known at its actual source, so the original
selected future is retained. This verifies both flag marginals and
the augmented predictable row.

The hazard diverges at the terminal no-birth edge. PCT states this
explicitly, claims bounded perturbation only before T-epsilon, and
uses the exact one-event count for moment payment. No uniform upper
ellipticity bound through T is inferred. The phase-projected row
K+c kappa j_A/B follows by multiplying the unborn posterior D/B by
q/lambda_A; it is not promoted to a Markov assertion about the
unflagged phase process. The direct history-density row and the
flagged row are consistent projections of the same path law.

## 3. Moment and compact-source payment

The conditional bounded-jump future estimates are applied AFTER each
true source and BEFORE compensation. Bounded source marks reduce the
post-source moment to a predictable incoming moment. The exponential
age kernel has c integral exp[-c(t-r)]dr<=1, which gives the uniform
stated deterministic-time moment bounds without a false independent
future or an age Holder loss. Equivalently the distinguished-source
representation inserts exactly one bounded mark between two original
actual conditional futures. It also gives the uniform integrability
needed for the velocity martingale to reach the terminal face.

The compact entropy source contains both B L_K eta and the explicit
added annular source. Both are retained. Its rate is O_eta(1+c) and
its integrated mass over the ell/c slab is O_eta(1). A time-uniform
bound for the age supremum is not claimed.

The inherited-age variant correctly retains the additional initial
age branch. It forces a future source only on the newly marked source
branch, not on all inherited-age paths.

## 4. Earlier work and the remaining interface

I read in full CVR
`research/2026-10-30-window/cutoff_cohort_volterra_and_reset_germ.md`,
`1f97f4d468bbab5e517fc7915cbe6a75963b1b65`, and SSC
`research/2026-11-02-window/direct_separated_source_cohort_current.md`,
`2e89158b8558371a1dbb67d36855fbd4bcf57466`.
They confirm PCT's careful provenance: actual-cohort spines and a
normal separated partial-coordinate source current already existed.
The new identity here is the explicit positive-martingale bridge with
conservative base moments and the prescribed pure recent terminal
face. It is not a first spine construction.

PCT does not infer that its bounded born posterior has a pressure
trace, or that the actual born subpopulation lifts as a positive
normal subcurrent of the full own-chart current. The mixed
one-endpoint-tag pressure term and old-chart transfer remain explicit.
The unrestricted regularity target is not claimed to follow.
