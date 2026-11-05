# A smooth receiving velocity does not give a later mixed velocity-Lp budget

Date: 2026-10-26. Author: `/root/fresh_target_attack`.
Status: complete corollary of the audited finite-time concentration
construction; independently checkable reduction, review requested.
This does not refute an estimate with additional actual opposite-color
or solution-energy information.

Complete input read: FT1--FT2 in `finite_time_nonconcentration.md`,
frozen blob `1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d`. That source
records its prior NO_GAP_FOUND audit and its N8a/IM2/IM3 dependencies.
The underlying two-scale construction is inherited here, not newly
reaudited. The reduction below is elementary and complete.

## PMN1. The proposed mixed norm dominates the velocity marginal

For a probability law mu(dx,dv), disintegrate with respect to its
position marginal m(dx). If its conditional velocity laws have
densities p_x(v), put, for p>1,

    N_p(mu)=integral ||p_x||_Lp(dv) m(dx).

Set N_p=+infinity when such a density representation or finite norm is
absent. This permits a singular position marginal. When mu has a
joint density rho, it is exactly
`integral ||rho(x,.)||_Lp(dv) dx`.

Minkowski's inequality gives for the velocity marginal

    ||dmu_v/dv||_Lp<=N_p(mu).                     (PMN1.1)

Consequently, for any receiving velocity set E of finite Lebesgue
measure and any fixed physical time interval I,

    integral_I mu_t(R_x times E)dt
       <=|E|^(1-1/p) integral_I N_p(mu_t)dt.       (PMN1.2)

Here R_x means the full position line; no restriction or density in x
is needed. The inequality is interpreted as trivial if the right
side is infinite.

## PMN2. Actual kernels from a fixed product receiving law violate the budget

Fix sigma in (0,2), strict ellipticity contrast lambda<Lambda, and
0<=tau<T. FT1--FT2 supply actual increment-even kernels depending
only on (v,w), with the same ellipticity constants, and compact
receiving sets E_N of velocity Lebesgue measure tending to zero.
From one fixed uniform velocity density their laws obey

    integral_tau^T P(V_t in E_N)dt>=c(T-tau),       (PMN2.1)

for all large N, with c>0 independent of N.

Choose ANY fixed initial position probability measure eta, including
a point mass, independent of that receiving velocity. Since these
kernels do not depend on position, the velocity dynamics and PMN2.1
are unchanged in the actual kinetic process X'=V. Applying PMN1.2
to its full phase law gives

    integral_tau^T N_p(mu_(N,t))dt
       >=c(T-tau)|E_N|^(-(1-1/p)) -> infinity     (PMN2.2)

for EVERY p>1. Holder's inequality in time also rules out any uniform
Lq-in-time bound on N_p for q>=1 over this fixed interval.

The same statement holds for a fixed smooth compactly supported
receiving density H which is positive on an interval. Choose one
smaller interval on which H has a positive lower bound, and rescale
the FT construction once so that this interval is a full velocity
period. Stable spatial/time scaling keeps the ellipticity constants
lambda,Lambda unchanged. For some fixed c_H>0,

    H>=c_H H_uniform_period.

Positivity and linearity of the transition law preserve that measure
domination at every later time. Thus PMN2.1 holds with its lower mass
multiplied by c_H, and PMN2.2 follows unchanged. A uniform receiving
ball is also covered directly by choosing that ball as the initial
period. This is a fixed initial law, not an N-dependent concentrated
preparation.

## PMN3. Scope for the shell-response route

A product receiving law eta(dx)H(v)dv has
`N_p=||H||_p` at the instant it is launched, even when eta is singular.
PMN2 proves that this instantaneous fact cannot be propagated to a
uniform positive-age occupation budget for the whole target kernel
class. The failure persists on every prescribed fixed interval
[tau,T], including tau>0.

This rules out a generic use of a full receiving reset to supply the
mixed-norm hypothesis in a forward shell-response estimate. It does
not rule out a SAME-RECORD estimate that additionally uses both actual
near-extremal solution colors, their original Gamma budgets, or other
quantities absent from FT. Nor does forward velocity concentration
produce a bounded classical backward solution violating Holder
regularity. The original target remains unresolved.
