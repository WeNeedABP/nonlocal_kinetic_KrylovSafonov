# Independent audit of time-dependent sliding-envelope Holder regularity

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in the exact proper-class theorem TSL1--6.
Frozen source: `reset_trace_time_dependent_sliding_log_square_holder.md`,
`08893540acd999cd5ccdedbb43f4210944d19fcf`.

This audit freshly reconstructs the theorem's new compactness and
reference-estimate interfaces. The phase-closure input TPC was authored
by this auditor and independently audited by `/root/reset_trace` in
`reset_trace_time_endpoint_phase_closure_audit.md` (40b007b508e3d97d98106d13478959309f9ebb9d).
The temporal realization TET was authored by that agent and independently
audited here in `counterexample_probe_time_regularization_audit.md`
(666772d814ae96c7f07cbf17b435d0fe660ee095). The division of checks matters:
this is not presented as an independent audit of the auditor's own TPC.

## 1. Exact class and normalization

One deterministic even baseline a(t,w) and one deterministic even
envelope e(t,w) must be shared across ALL x,v at each physical time.
They may vary arbitrarily measurably with t. The essential time supremum
of every length-L_* logarithmic square window is bounded by B; the same
full-measure time set may be used for every center, by first using
rational centers and continuity of finite-window integrals.

Kinetic blowup composes the triple with t_n+r_n^sigma t and r_n w.
The logarithmic measure is dilation invariant, and Galilean phase
translations change neither the functions nor their envelope property.
The original source and stable bounds undergo exactly the existing STF
normalization. Extending the endpoints/reference together by lambda
outside the expanding time intervals preserves every relevant bound.

## 2. Uniform time-section global budget in the weak limit

The baseline and TWO clipped endpoints are extracted jointly weak-star
in (t,w), on compact times and compact increment annuli. Order and
evenness pass by linear tests. For a fixed annulus A_R and every
nonnegative compactly supported continuous time weight phi, eventually
L_n>2 log R and

    int phi(t) int_(A_R)
        [(a_n-l_n)^2+(b_n-a_n)^2] dmu_log dt
            <=2B int phi(t)dt.

On this finite-measure product set, weak-star convergence implies weak
L2 convergence. Multiplication by sqrt(phi) preserves it. The norm
lower-semicontinuity of the two-component difference vector gives the
same inequality for the limit. Testing all nonnegative phi implies the
pointwise-in-time integral bound almost everywhere. A COUNTABLE
exhaustion in time and R produces one common exceptional time set;
monotone convergence then gives global logarithmic budget at most 2B
at every remaining time. This establishes an ESSENTIAL SUPREMUM in
time, not merely an integrated budget. No nonlinear operation is
commuted with weak convergence.

## 3. Fixed exponent and retained classical sequence

The global-budget EDH reference exponent gamma depends only on the
structural parameters and 2B. Fix alpha<min(1,sigma,gamma) first.
If any finite window class has a uniform weighted same-time alpha
bound, STF2 is already sufficient. Otherwise select unbounded examples
for that same alpha and window lengths tending to infinity. This is
the correct failure quantifier; no exponent is allowed to collapse in
the compactness argument.

STF's temporal compactness uses only the original stable bounds. It
therefore supplies the ancient sharp profile and the normalized distinct
same-time pair while preserving the original classical inputs and their
time-dependent endpoint triples. TSL never replaces that sequence by
an arbitrary measurable-time viscosity representative. This retention
is precisely what permits the separately audited TPC active-shift proof.

## 4. Fixed-radius clipping before temporal approximation

At a fixed large R, clip remote velocities outside a larger multiple
of R and work on a bounded backward time/spatial box of comparable
kinetic size. The intermediate STF growth bounds every retained value
by C R^alpha, so the clipped functions are genuinely bounded on the
whole receiving-velocity strip. The clipping is classical on the
needed receiving compact for all sufficiently large n.

On the inner velocity region, T is unchanged. The changed receiver
tail is bounded by C R^(alpha-sigma) plus the original vanishing STF
far-tail term. No coefficient is selected during this operation: the
same restricted inequalities still hold. Thus the bounded original
classical sequence meets TPC, with source H_R=C R^(alpha-sigma).
Its good-time/all-phase extension precedes the envelope shift, and
available receiving-radius errors remain explicit until their limit.

TPC produces phase-smooth distributional one-sided barriers. TET then
produces classical two-sided approximants in temporally AVERAGED
endpoint intervals. Its Jensen argument preserves the global budget
2B, and its integrated correction keeps the source bounded by H_R
exactly. Approximation parameters can depend on R and on all temporal
oscillations; only the subsequent EDH estimate must be uniform, and it
is uniform under exactly the proved budget.

## 5. Scaling and contradiction

After kinetic dilation by R, the norm is O(R^alpha), and the scaled
source is R^sigma H_R=O(R^alpha). The logarithmic budget remains 2B;
affine time reparametrization does not change its essential supremum.
Apply EDH to the classical approximants and first send their error to
zero at this fixed R.

For two fixed phase points at the same negative time, scaled velocity
separation is O(R^-1) and scaled spatial separation O(R^(-1-sigma)).
There is no scaled time separation to pay. Hence their difference is
bounded by C R^(alpha-gamma), tending to zero. The clip equals the
original profile at both points. Terminal continuity contradicts the
normalized sharp pair at time zero. STF2 then gives the stated positive
Euclidean interior exponent for some finite L_*.

The conclusion permits arbitrary measurable motion in physical time
of the rough increment bands or directions, but still requires one
phase-independent envelope at each time. No actual martingale law is
identified by passage through a weak coefficient limit. The unrestricted
state-dependent all-scale problem remains outside the theorem.
