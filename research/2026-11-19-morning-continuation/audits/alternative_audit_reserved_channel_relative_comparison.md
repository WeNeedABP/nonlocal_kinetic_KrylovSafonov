# Independent audit of RCS32

Date: 19 November 2026 UTC. Reviewer: `/root/alternative`.
Source: `../notes/native_reserved_channel_relative_comparison.md`.
Frozen blob: `baf3fe1648d5ad71e5ab628e453aa08c0e0e0e7a`.
Verdict: **NO_GAP_FOUND** in the stated reserved-schedule comparison,
its fixed-metric full-phase component for sigma<1/2, and its explicit
remaining certificate conflict. No target theorem is audited.

I read the complete RCS32 source and the complete OSF32 source
`7f2c7430ce2336c6fae9481dc4f597302ba64546`, together with its review
`da167f6ceaa7bf6fba39b4f7089bbd3e26209592`. UGL32, FSR32 and ZBU32
were previously read completely in this same window; this reviewer
independently audited the first two at their displayed versions.
The present review reconstructs the new conditional-law and finite
packet steps rather than assuming a previously proved rare-event
source transfer.

## 1. Reserved schedule and causal residual likelihood

The reserved channel j is state independent, finite, and at most
lambda/4. Every reserved jump is applied, so q_actual-j remains
at least lambda/4. There is no state-dependent acceptance event in
the conditioning variable J. The reference residual m-j is an
additive Levy row with the same finite scheduled jumps adjoined.

For a fixed schedule, local bounded-action stops permit both the
residual likelihood and its reverse. Forced schedule jumps occur
at finitely many known times; the dt residual compensator has no
jump at those times almost surely. Between them, stopped uniqueness
is the same local likelihood uniqueness as OSF/FSR. The posterior
height or source-domain exit is an ordinary stopping rule for the
combined past. Uniform residual upper-row bounds plus one fixed
finite schedule prevent finite-time explosion, so the stopped
families paste as stated.

There is an important causal point which checks correctly here.
Conditioning on a full schedule alone does not in general preserve
its compensator in an enlarged joint filtration. In this construction,
however, the residual likelihood L_t^J depends only on the schedule
already occurred by t. For fixed full J it is a residual martingale.
Under the independent reference drivers,

    E[L_T^J | J, residual history through t]=L_t^J.

Averaging the future schedule then leaves the same L_t, because it
is measurable in the joint past. Thus L_t is the causal joint density
process. It has no jump when the reserved driver jumps, and changing
only the residual compensator leaves the reserved compensator j nu
unchanged. Conditional mean one also preserves the full schedule
marginal Pi. These facts validate both uses in the proof; mere
preservation of the schedule's marginal would not have sufficed.

The weights g(J) are predeclared schedule weights. They may depend
on an initial tag/phase known before the future is sampled, but not
on residual-path success. This distinction is maintained throughout.

## 2. Full action, weighted entropy, and removal of the temporary stop

The capped radial integrals in RCS3 are correct. For the linear
small-mark bound, min(1,C sqrt(U A_Q)r^(1-kappa)/epsilon)^2
integrates to at most C(A_Q U/epsilon^2)^a_0 with
a_0=sigma/[2(1-kappa)]<1. For the quadratic term the exponent is
sigma/(2-kappa), giving the displayed K_0. Large marks have finite
rate. Uniform positive rate bounds compare the relative entropy
of q_actual-j against m-j with this same squared difference.

The normalized cohort entropy has the factor m_g^(-a_0), not
m_g^(-1). Precisely, on the ORIGINAL joint law,

    E[g 1_live U^a_0]
       <=(E[g 1_live U])^a_0 (Eg)^(1-a_0)
       <=B_t^a_0 m_g^(1-a_0).

This is ordinary Holder under the weighted finite measure g dP.
The second inequality uses the unconditional own-law source. It
does not pretend that the source is unchanged after conditioning.
The constant action term contributes K_0 h after normalization
because the schedule mass is exactly m_g.

Before the temporary height stop, the truncated comparison and the
original law agree conditionally on the same schedule by local
stopped uniqueness. The original source therefore pays the displayed
pre-stop weighted action even though g sees the future schedule.
After the stop the residual row is the reference row, so no further
relative entropy is accrued. The original height-hit probability
is at most B_h/N by the full nonnegative source supermartingale
and optional stopping, including an initial high value and the
genuine hitting overshoot. Coupling at that stop, with the SAME
schedule retained, makes the unnormalized cohort difference at most
this quantity. For fixed m_g>0 it tends to zero. Lower
semicontinuity of relative entropy gives RCS4 on the actual law;
Pinsker gives RCS5 with the stated common mass factor.

With B_t=a t, the time integral is exactly a^a_0 h^(1+a_0)/(1+a_0),
and the harmless factor is absorbed in the constant in RCS7. The
classical b0 term follows from concavity of x^a_0 and is retained
before taking its prescribed limit.

## 3. Full phase packet and its Jacobian

For a schedule with two ordered jumps, the ballistic endpoint is

    c=w_1+w_2,
    y=x_i+(h-tau_1)w_1+(h-tau_2)w_2.

Solving gives RCS8. The two d by d identity blocks give determinant
(tau_2-tau_1)^d for the forward map and hence the absolute inverse
Jacobian d_tau^(-d). Both position AND velocity coordinates are
included. In the declared box d_tau is between h/4 and h/2, and
the numerator of w_1 has norm between .485 and .515. The slightly
looser published mark bounds therefore hold; subtracting c changes
them by at most .01/h. All marks lie inside the common annulus.

The ordered schedule density has no additional factorial: its two
times lie in disjoint chronologically ordered windows. It is
e^(-c_j h^(1+sigma)) times the two Levy mark densities. Pullback
gives h^(d+2sigma); multiplying the two time-window volumes, the
fixed y-volume, and the h^(-d) c-volume gives h^(2+2sigma), as in
RCS9. The minimum of the two parameter densities defines genuine
schedule submeasures with weights in [0,1].

Under the additive residual reference, the residual integrated
noise is independent of the reserved schedule and identical for
the two tags. The ballistic endpoint parameter measure is also
identical. Their FULL phase endpoint submeasures are consequently
exactly the same, as claimed in RCS10. No state-dependent endpoint
map or hidden receiving Jacobian is used.

## 4. Restricted component and scope

Substituting m_h comparable to h^(2+2sigma) into RCS7 gives the
exponent 1-(1+2sigma)a_0. Positivity is equivalent to
kappa<1-sigma/2-sigma^2. Together with kappa>sigma this is possible
exactly for sigma<1/2. At a fixed metric and selector, both relative
endpoint errors can therefore be made at most m_h/2. With total
variation interpreted as the variation norm, the equal-mass common
part identity m_h-(1/2)||mu_0-mu_1||_TV and the triangle inequality
give at least m_h/2 common mass. The choice of a smaller h can absorb
any convention-dependent Pinsker factor.

The midpoint continuation after original-domain exit is present in
both laws. A live-before-exit component requires the separately
retained actual exit mass, as the note states. The later retention
comparison keeps a h/H versus h^(2+2sigma), the positive powers of
A_Q, and A_Q>=4H exp(2L). Its incompatibility statement concerns
these sufficient estimates only. It does not assert that the actual
error or actual color loss saturates them.

No revision is requested. A later use of RCS4 for accepted packets
depending on the residual path, or for a row with infinite local
square action, would need a new proof and is outside this audit.
