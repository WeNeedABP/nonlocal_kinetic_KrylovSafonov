# Spatial column regularity and actual two-jump reachability force colored overlap

Date: 2026-11-15 UTC.
Author: /root/independent_route.
Abbreviation: **COR**, version 1.
Status: complete candidate theorem; fresh independent audit requested.

Provenance: the author derived the column-to-overlap argument from AFC
and the exact original-row steering event. /root independently checked
the two chosen marks and the conditional-small-martingale construction
before this version was frozen. The conclusion below is distinct from
the separate perturbative stable-density comparison being developed by
/root/lag_flux. No compact-dependent further shrink of the CFE contrast
threshold is used here.

## 1. Exact theorem

Use the full-mark fixed-envelope row CFE1, at the structural small
contrast of CFE, on R_x^d times R_v^d with global X'=V. Its actual
conservative Markov continuation is the one supplied by the finite
construction and the MTS limit. Every physical receiving mark is
retained. In particular, no later killing or conditioning on survival
is used.

Let B_0 and B_1 be two positive finite birth measures on
[s_0,s_1] times K, where K is a fixed compact phase set. Suppose

    m_*<=B_i(whole space)<=M_*,     i=0,1.                    (COR1)

Births retain their physical time and phase point. Their subsequent
paths use the SAME actual original row. Define, after all births,

    mu_i(t)=integral B_i(ds,dz) P_(s,t)(z,.),   t>s_1.        (COR2)

Fix h>0 with s_1-s_0<=h/2 and let

    J=[s_1+h,s_0+2h].

Thus |J|>=h/2 and every receiving age t-s lies in [h,2h].
Assume the row is defined on the entire required physical strip.

The projected spatial occupations have densities rho_i(t,x), and
there is a structural eta_0>0 such that

    integral_J integral_(R^d) min(rho_0,rho_1) dx dt
                                             >=eta_0.       (COR3)

The constant may depend on K,m_*,M_*,h,d,sigma,a_0 and the CFE
contrast bound, but not on the phase-library size, its frequencies,
the individual coefficient derivatives, or the arrangement of the
two birth measures inside the prescribed compact/time strip.

If g is any bounded positive Borel velocity weight with

    g_R=inf_(|v|<=R)g(v)>0   for every finite R,

then the endpoint-weighted spatial measures

    nu_i^g(dt,dx)=dt integral g(v)mu_i(t,dx,dv)

also satisfy an overlap lower bound

    integral_J integral min(rho_0^g,rho_1^g) dx dt
                                             >=eta_g>0.     (COR4)

All full laws in COR2 remain unchanged. The compact velocity observation
used in the proof is only a lower-bound submeasure.

Consequently EVERY measurable common spatial decoder theta:J times
R^d ->[0,1] obeys

    integral theta^2 dnu_0^g
         +integral (1-theta)^2 dnu_1^g >=eta_g/2.             (COR5)

This is a genuine common spatial-output overlap theorem in the stated
proper class. It is not a full-phase overlap statement and is compatible
with PVO. It does not by itself establish preservation of this proper
class under the repository's GSM native folded-kernel construction.

## 2. Uniform actual spatial reachability from compact initial phase

The following support estimate only needs the original even row bounds
and the actual constructions described below. For |x|<=R_x, |v|<=R_v,
|y|<=R_y, t in [h,2h], and 0<r<=1, there is kappa(r)>0, uniform
over those data and over the row, such that

    P_(0,x,v)(X_t in B_r(y))>=kappa(r).                       (COR6)

A shift of the physical time origin does not affect its constants.

First prove it for a finite-activity perturbation of a complete stable
baseline, with fixed structural positive lower and upper bounds
lambda,Lambda. Let e_1 be one fixed unit vector. Choose A large enough,
depending only on R_x,R_y,R_v,h, that the following marks are bounded
above and away from zero uniformly:

    w_1^*=A e_1,
    w_2^*=(2/t)(y-x-tv)-(3/2)A e_1.

For example A>=8[1+(R_x+R_y)/h+R_v] gives
A<=|w_2^*|<=2A after harmless enlargement. At the exact times
t_1=t/4, t_2=t/2 these marks satisfy

    x+tv+(t-t_1)w_1^*+(t-t_2)w_2^*=y.                       (COR7)

Choose disjoint time windows of half-width
tau<=min(h/32,r/(64A)) around t_1,t_2, and mark balls of radius
zeta<=min(A/8,r/(64h)) around w_1^*,w_2^*. Every pair of
times/marks in these windows changes COR7's endpoint by less than
r/4, after decreasing these fixed numerical constants if needed.

Choose a cutoff 0<delta<min(1,A/4). Drive the original marks
|w|>delta by an independent STATE-INDEPENDENT upper Poisson
proposal measure of intensity Lambda nu_sigma(dw)du dt,
0<u<1, accepting iff u<=q(t,Z_-,w)/Lambda. For the small
marks use independent driving noise realizing the remaining
original row. In the finite-activity class this is a direct
finite interlacing of an additive small stable part and finite
state-dependent proposals. Thus it is a nonanticipating actual
construction, not a change of row.

Force the following upper-proposal event on [0,t]:

- exactly one proposal in each of the two specified time/mark
  boxes, with u<=lambda/Lambda;
- no other proposal with |w|>delta.

The two prescribed proposals are always accepted, independently
of the state. The event has probability at least

    c lambda^2 tau^2 zeta^(2d) A^(-2d-2sigma)
                   exp[-C Lambda h delta^(-sigma)]>0.       (COR8)

The large marks have not been removed from the original process;
COR8 is one positive event inside that complete law.

Conditional on the complete large-proposal configuration, the
small driving noises remain independent of it. The accepted
small component M is still a compensated martingale with

    E([M]_t | large configuration)
                       <=C Lambda h delta^(2-sigma).        (COR9)

The state-dependent acceptance is predictable in the small-noise
filtration with that large configuration fixed. No independence
of the residual path from the prescribed marks is asserted.
Original increment evenness cancels the finite-annulus drift
when the truncation changes to delta. Thus on the specified event,

    V_u=v+sum_(s_l<=u)w_l+M_u.

Pick delta small enough, depending only on the displayed structural
data and r, that the conditional square-martingale maximal bound gives

    P(sup_(u<=t)|M_u|<=r/(8h) | large configuration)>=3/4.

The residual position error is at most
t sup|M|<=r/4. Together with the time/mark error in COR7, the
actual X_t lies in B_r(y). Multiplying by COR8 proves COR6.

For the full CFE row, use the exact cutoff q_delta of CFE5.
The finite-activity support estimate is uniform in that cutoff:
its original lower and upper bounds are unchanged. Apply it to
B_(r/2)(y). Choose a smooth cutoff equal to one on that smaller
ball and supported in B_r(y). MTS actual-law convergence passes
its expectation to the full row, proving COR6 there. The symbol
delta used for the physical steering split above is chosen anew
and is independent of the approximation cutoff in this passage.

## 3. The spatial columns of compact birth mixtures

Choose once and for all 0<alpha<1/4. CFE/AFC gives the uniform
single-start estimate

    integral_(s+h)^(s+2h)
        ||p_(s,t)(z,.)||_(C_b^alpha)dt<=C_alpha.             (COR10)

Here p is the actual spatial density for almost every t. Time
shifting preserves the class: it replaces zeta_j by zeta_j-s xi_j
and shifts the time argument of the amplitudes; the fixed positive
mark envelopes and all structural constants are unchanged.

Normalize B_i to probability by its total mass m_i. Tonelli,
Minkowski and J subset [s+h,s+2h] for every source time give
normalized spatial densities f_i=rho_i/m_i with

    integral_J ||f_i(t,.)||_(C_b^alpha)dt<=C_alpha.           (COR11)

The jointly measurable versions can be chosen by the truncated
Fourier inversions in AFC and their almost-everywhere limit.
Equivalently, absolute Fourier integrability and Tonelli identify
the mixture directly. No initial phase density is assumed.

COR6 gives, uniformly in t in J and bounded y,

    integral_(B_r(y)) f_i(t,x)dx>=kappa(r).                  (COR12)

It is valid whenever the density representative exists; the
probability statement is valid at every deterministic time.

## 4. Quantitative overlap on common good times

Let

    a=kappa(1/2)/(2 |B_(1/2)|)>0,
    L=max{1,a,4C_alpha/|J|}.

By COR11, the set G of times when BOTH C_b^alpha norms are at
most L has measure at least |J|/2. At such a time, COR12 in
B_(1/2)(0) yields a point x_t in that ball with f_0(t,x_t)>=a.
Define

    r_* = min{1/4, [a/(2L)]^(1/alpha)}.

Then f_0>=a/2 on B_(r_*)(x_t). The other density is bounded by
L there, so pointwise on this ball,

    min(f_0,f_1)>=[a/(2L)] f_1.

Apply COR12 to that ball; its center lies in the same fixed compact
target set. Thus every good time satisfies

    integral min(f_0,f_1)dx >=[a/(2L)]kappa(r_*).

There is no need to choose x_t measurably: this is a pointwise
lower bound by the same constant for every good t. Restoring
m_i>=m_* and integrating G proves COR3 with, for example,

    eta_0=m_* |J| a kappa(r_*)/(4L)>0.                       (COR13)

The possibly very small reachability constant is harmless.
Unlike a direct pointwise density minorant, this argument never
requires kappa(r) to dominate a power of r as r tends to zero.

## 5. Endpoint grounds and the SAME measurable decoder

All birth velocities lie in a fixed compact set. The full original
even-row maximal estimate NCM2 gives, uniformly over source points,
rows and times in the finite continuation strip,

    P(|V_t|>R)<=C_H (R-R_v)^(-sigma),   R>R_v.               (COR14)

Choose R large enough that the combined integrated mass of both
colors with |V_t|>R is at most eta_0/2; COR1 supplies the upper
mass bound needed for this choice. Restricting only the OBSERVATION
to |v|<=R gives projected subdensities tilde rho_i<=rho_i.
The elementary inequality

    min(tilde rho_0,tilde rho_1)
      >=min(rho_0,rho_1)
           -(rho_0-tilde rho_0)-(rho_1-tilde rho_1)

shows that their spacetime overlap is at least eta_0/2.
The full weighted measures dominate g_R times these submeasures.
They also have spatial densities, since g is bounded and the
unweighted projected measures do. This proves COR4 with

    eta_g=g_R eta_0/2>0.

No future is stopped and no tail is omitted from the law.

Finally, for any nonnegative a,b and 0<=theta<=1,

    a theta^2+b(1-theta)^2 >=ab/(a+b)
                               >=(1/2)min(a,b),

with the zero case interpreted continuously. Apply this with the
TWO actual weighted spatial densities and integrate to obtain
COR5. In particular the decoder may depend on the native index
and may oscillate arbitrarily rapidly. No decoder convergence,
modulus, or a.e.-trace substitution is used.

## 6. Exact native interface, and the remaining proper-class gate

NLA v2, NLA9, already supplies a common spatial decoder theta_j
with vanishing integrated absolute error on the complete unstopped
natural first-product cohort. NCM1 supplies positive integrated
compact birth mass for EACH color. The natural prefix density is

    Z_t^g=[g(V_t)/a_0] exp[-integral_S^t V_g],
    |V_g|<=C,

so on a fixed horizon it is bounded above AND below by structural
multiples of the original endpoint weight g(V_t). Restricting to
compact births only reduces its nonnegative error integral.
Therefore COR5 is incompatible with NLA9 tending to zero if that
native original continuation row is known to satisfy the CFE
hypotheses uniformly and the chosen old-source strip is inside
the native fidelity horizon. Squared error is at most absolute
error for this [0,1] decoder.

That conditional contradiction does NOT establish that GSM's
smooth folded realizing row belongs to CFE. GSM selects a new
original row from the folded profile; its preservation of fixed
Fourier envelopes and the small contrast is a separate obligation.
No such preservation is assumed here. The unrestricted target
therefore remains unresolved.

## Exact source bindings

- CFE v1, notes/lag_full_mark_fixed_envelope_rows_inherit_small_contrast_spatial_columns.md,
  507aa2ee372ac5c58b9d1588c354b09478fbb8e7.
- CFE extension audit, audits/alternate_audit_full_mark_fixed_envelope_column_extension.md,
  0cda352b824a9775f9060191e44cad8fd29bcde4.
- AFC v1, notes/alternate_absolute_fourier_columns_give_mixed_time_spatial_holder_density.md,
  e8911003f79a18cefee97b453b59452e7c199a2e.
- Its exact-version review,
  a8be05f7b2fee69a7888f1f874fdd22cf41a55e8.
- MTS v1, notes/lag_radial_coupling_removes_the_finite_physical_activity_restriction.md,
  829a206ea3694248868a90b38d7df827371eae99.
- NLA v2, research/2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, read in full.
- NCM v1, notes/native_compact_color_mass_and_the_actual_output_bridge_cost.md,
  31486bd63d25acf9b11c776f089dc4fd977e7c5e, read in full.

This version was newly written directly through the GitHub connector
after executor access became unavailable; no local-save claim is made.
