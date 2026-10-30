# Independent audit of the recent-cohort age direction

Date: 2026-10-30. Auditor: `/root/fixed_cutoff`.
Frozen source: `current_recent_cohort_age_direction_identity.md`,
`7d018f79f6c96b63049d918abd5222621c6e5912`.
Verdict: **NO_GAP_FOUND in the exact identity, truncated damping,
weighted age trace, and scoped covariance debit.**

The full RAD source was reconstructed after full RTE and RCV reads.
The age derivative of the positive actual birth integral is exactly
partial_delta(delta n_delta)=lambda_delta. Adding its expanded form
to RTE's physical-time equation gives

    (partial_t+partial_delta)n_delta+div K_delta
                                      =(lambda0-n_delta)/delta.

After the equal static backgrounds are inserted, the incoming source
must become lambda0_epsilon+zeta rho. RAD2 includes this correction.
It is dominated by A(m_epsilon+zeta rho) when A>=max(1,A0), as stated.

For the C1 convex truncation phi_A, the perspective derivatives give
RAD3.1 with flux phi_A' K+(phi_A-r phi_A')J. On r>A the latter scalar
coefficient is A-r<=0, so the nonnegative total physical source is
favorable. The remaining source obeys

    phi_A'(lambda0_tilde-n)/delta
                               <=-m(r-A)log(r/A)/delta
                               <=-E_A/delta.

The last inequality is equivalent to log s<=s-1. On r<=A all terms
vanish. Local Lipschitz continuity of phi_A' across A pays the chain
rule without an interface measure. No unregularized chain rule for a
Borel velocity field is asserted.

The cap r<=1/delta and uniform masses give
integral E_A<=L log(1/delta)+A M. Hence delta E_A tends to zero in
joint physical-time/base L1. Multiplying the inequality by delta
correctly cancels E_A/delta against partial_delta(delta), yielding
RAD4.1. Only the WEIGHTED age trace has been paid. Physical-time
traces, spatial fluxes and commutator integrability remain present.

For the additional RCV heat construction, both numerator and denominator
use the same variance a=eta delta, with any background treated according
to RCV's consistent heat convention. Truncated relative Fisher information
is n|grad log r|^2 1_(r>A). Weighted Young inequality then cancels its
negative heat term and leaves exactly

    (1/(2eta)) m Var_pi(b)(1-delta r)1_(r>A).

The finite-second-moment/global-monokinetic premises of RCV are retained;
LFX's first-flux bound does not supply them. Positive heat blur is also
retained. A small or integrable blurred debit cannot by itself remove
the independent observation or control the unweighted unblurred recent
entropy. The source explicitly makes no such inference.

This is a genuine simplification of the signed aged-source term, while
the actual transport covariance, spatial/physical traces, and resolution
of the unblurred source carrier remain the next mathematical obligations.

One additional weighted-boundary payment was independently checked.
Let V_beta,epsilon be the common positive smoothing of the population's
absolute velocity-flux measure. Phase domination and zero background
flux give delta|K|<=V_beta,epsilon and |J|<=V_beta,epsilon. Since
phi_A'<=log(1/delta), |phi_A-r phi_A'|<=r and delta r<=1,

    delta |F_A|<=[1+log(1/delta)]V_beta,epsilon.

LFX therefore pays its local spatial-cutoff integral over ages
0<delta<delta0 by a constant times
delta0[2+log(1/delta0)] times the finite local flux, at the fixed common
regularization. This is age integrability of the WEIGHTED spatial
boundary. Division by delta0 does not make it vanish and supplies no
uniform raw-entropy or zero-blur conclusion.
