# Fourier averaging with the complete finite selected clock retained

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: exact conditional corollary of audited RTA, using TGI2/CPC.
No conditional density or moving-cohort current estimate is asserted.

## CFA1. Conditional source and clock convention

Fix a source time t0, a finite future horizon H, and an actual kinetic
law with X'=V, zero symmetric-truncation velocity drift, no continuous
velocity martingale, and even stable-comparable predictable rows. The
row may retain the whole actual past. Condition on the actual source
history F_(t0), and on the COMPLETE marked clock in (t0,t0+H] of a
finite deterministic even Gaussian channel J selected by fresh thinning.
Choose J below half the lower stable row.

TGI2's orthogonality argument preserves the remaining compensated
characteristics under this full clock conditioning. Its remaining row
is K-J, so it retains half the lower bound and the same stable upper
bound. The physical row response to selected past marks remains in
that conditional law. Neither an additive row nor an independent
remaining physical path is assumed.

This applies for almost every deterministic-time source history and
therefore under ordinary occupation-source disintegration by Fubini.
A bounded stopping source is also permitted when its future interval
is available: the deterministic-channel exponential martingale and
optional stopping give its same fresh future Poisson law, after which
the identical orthogonality proof applies. A source chosen by an
arbitrary future-dependent rule is not included.

## CFA2. Subtract the known kinetic path exactly

For the retained clock c={(tau_l,W_l)}, define the now known functions

    S_c(t)=sum_(t0<tau_l<=t) W_l,
    B_c(t)=integral_(t0)^t S_c(u)du
           =sum_(t0<tau_l<=t)(t-tau_l)W_l.

Set

    Vtilde_t=V_t-S_c(t),       Xtilde_t=X_t-B_c(t).

Then Xtilde'=Vtilde almost everywhere. The selected jumps are removed
exactly, not treated as atom errors. Since the selected channel is
even, subtracting it adds no symmetric-truncation drift. Under the
conditional law, the remaining velocity characteristics are precisely
those of K-J, evaluated along the actual shifted physical history.
They have no known-clock atoms, no continuous martingale part, and
uniform stable upper/lower bounds. Its source state is arbitrary;
RTA and PTC impose no initial density or moment condition.

## CFA3. Uniform conditional time-L2 spatial decay

Let eta(t) be a fixed smooth temporal cutoff supported inside
(t0,t0+H), a positive elapsed distance from t0. In the global lower-floor
case, apply RTA to (Xtilde,Vtilde) in almost every conditional law.
There are structural beta>0 and any fixed

    0<delta<beta/[2(1+sigma)]

such that, for every spatial frequency xi with |xi|>=1,

    ||eta(t) E[exp(i xi.Xtilde_t)
                   |source history,complete clock]||_(L2(dt))
                          <=C_eta |xi|^(-delta).             (CFA1)

The constant is independent of the source value, all selected times
and marks, and the actual subsequent row response. Dependence on the
fixed elapsed margin, horizon, and structural parameters is retained.
Since B_c(t) is known under these labels,

    E[exp(i xi.X_t)|labels]
       =exp(i xi.B_c(t)) E[exp(i xi.Xtilde_t)|labels].

Its temporal modulus is exactly unchanged. Hence CFA1 holds with the
ORIGINAL X as well. The known outer clock contributes an arbitrary
temporal Fourier phase, already licensed by RTA; no derivative of
that phase and no bound on its selected jump sizes is needed.

The estimates can be chosen simultaneously for all xi: first use a
countable dense set, then continuity of characteristic functions and
dominated convergence in the finite time interval. This also permits
frequencies or temporal dual phases measurable in the retained labels.

## CFA4. Small-increment lower floor

Suppose the lower bound is only imposed on 0<|w|<R_*, as in the inherited
bounded-large-jump suppression, and choose J below half this floor.
Keep H<=h_* from CPC. The velocity projection case of CPC (constant
focal direction, or its direct escape recursion) gives the uniform
beta-Frostman estimate for Vtilde_t after the same positive elapsed
margin. RTA then uses only that estimate and the stable UPPER row.
Its trace, resolvent, collision, and weak-test proof are unchanged.
Thus CFA1 remains valid in this localized lower-floor setting with
the stated horizon restriction. No global lower kernel is silently
reintroduced after conditioning or after subtraction.

## CFA5. Exact limit of this extension

CFA is a conditional time-integrated estimate for unweighted spatial
marginals, with a fixed source history and ONE complete finite clock
retained. It is stronger than a statement obtained only after
averaging away that label, but it does not yield conditional spatial
densities or a pointwise-in-terminal raw-information cap; JFG/CIS
show that the latter would be false.

In particular it provides no uniform estimate for the moving source
weight 1_S(t-h,Z_(t-h)), no source-time averaged entropy contraction,
and no bound for the rational-observation physical current. For a
FIXED bounded endpoint weighting, the conditional occupation's usual
L1-approximation/band extension gives qualitative Fourier decay; the
approximating constants may depend on that weighting, h, and the clock.
Passing to h-dependent moving cohorts or differentiating such weights
is precisely an additional chronology problem, not part of CFA1.

Inputs: root_temporal_resolvent_fourier_averaging.md (audited source
f8ff3ef9ad218c8ff2d7fa97e1bc8eaef03d4bf8);
carrier_packing_two_gaussian_hidden_innovation.md, TGI2;
lower_activity_clock_conditional_power_concentration.md, CPC1--4.

Continuation update: lower_activity_moving_source_fourier_cohorts.md
subsequently pays a FIXED-h moving-source Fourier estimate by placing
the conditioning anchor strictly after every source time in a short
terminal block. Its h-dependent constants and source normalization
remain; no uniform diagonal or entropy statement is added.
