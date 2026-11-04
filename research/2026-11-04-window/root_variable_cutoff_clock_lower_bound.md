# Time-varying cutoffs still require a quadratic deletion clock

Date: 2026-11-04. Author: `/root`. Abbreviation: VTC.
Status: elementary exact tradeoff; independent audit requested.

This answers one concrete possible repair of ODS: varying the physical
tail cutoff over time cannot make its total deleted-jump clock
logarithmic while retaining a uniformly nondegenerate diffusive
normalization and a small largest normalized jump. The conclusion is
about that clock, not about the actual native decoder loss.

## VTC1. A pointwise relation between covariance and removed rate

Fix d>=1, 0<sigma<2 and 0<l<=u. Let the original predictable even
multiplier satisfy l<=a_t(w)<=u against
nu(dw)=|w|^(-d-sigma)dw. At time t retain marks |w|<=r_t, where
r_t>0 is deterministic or predictable. Define

    A_t=(1/2) integral_(|w|<=r_t) ww^T a_t(w) nu(dw),
    q_t=integral_(|w|>r_t) a_t(w) nu(dw).

Writing omega_d=|S^(d-1)| and kappa=2-sigma, radial integration gives

    tr A_t <= u omega_d r_t^kappa/(2 kappa),
    q_t >= l omega_d r_t^(-sigma)/sigma.

Consequently, pointwise on every retained history,

    tr A_t <= [u sigma/(2 l kappa)] r_t^2 q_t.             (VTC1)

The argument is unchanged if one removes additional marks within the
cutoff: the retained covariance only decreases and the removed rate
only increases. No time regularity of r_t or derivative of a_t is used.

## VTC2. Diffusive normalization forces Q>=c epsilon^(-2)

Suppose r_t<=r_max on [0,T], and let S>0 be the velocity normalization.
Assume that the retained integrated covariance has the pathwise lower
bound

    integral_0^T tr A_t dt >= a_0 S^2,

for a fixed a_0>0. For example, after t=T tau and V=S v, the usual
pointwise normalized matrix bound A_normalized>=lambda_0 I implies
this with a_0=d lambda_0. The largest normalized jump is at most
epsilon=r_max/S. Integrating VTC1 yields

    Q:=integral_0^T q_t dt
       >= [2 l kappa a_0/(u sigma)] epsilon^(-2).          (VTC2)

This is pathwise under the stated pathwise covariance premise. If only
an expected covariance lower bound is assumed, the corresponding
conclusion is E Q>=c epsilon^(-2); a pathwise conclusion must not then
be substituted. These statements keep the same normalization S.

The bound is sharp in its power: a fixed cutoff and fixed stable row
give Q proportional to T r_max^(-sigma), whereas
S^2 proportional to T r_max^(2-sigma) gives
epsilon^(-2) proportional to T r_max^(-sigma).

Thus ODS's N=epsilon^(-2) is not an artifact of choosing one fixed
physical radius. The entire family of predictable radius schedules
with the displayed covariance and maximum-jump conditions has at
least the same order of removed-jump activity.

## VTC3. Relation to survival and to the native potential

When a literal clock construction is available, as for OEG's constant
core plus finite outer proposals, retaining a path with no accepted
deleted jump produces the usual factor exp(-Q) on the corresponding
retained history. Under the PATHWISE premises of VTC2, such a
no-deleted-jump branch has mass at most exp(-c epsilon^(-2)).
Equivalently, a direct estimate that removes the native potential by
multiplication with exp(Q) carries an exponential rather than
logarithmic scale cost. If Q has only an expectation lower bound,
this probability conclusion does not follow by Jensen and is not
claimed.

ODS10--13 instead derived the potential directly from the raw deficit
on its own truncated law. Its potential is an UPPER deleted rate,
which is at least q_t. VTC2 therefore also prevents reducing the size
of that upper-rate exponent merely by changing the radius schedule.

This does NOT say that actual deficits grow exponentially, or that
every argument must discard all large jumps. The source/receiver
inequality could have extra cancellation, the large jumps could be
retained, or a different observable might avoid this potential.
VTC only excludes a free clock saving within the stated truncation
and covariance normalization. A proof of the unrestricted target
still requires a genuinely sharper native or tail-preserving step.
