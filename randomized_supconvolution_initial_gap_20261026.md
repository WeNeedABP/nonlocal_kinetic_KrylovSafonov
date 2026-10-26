# Randomized velocity sup-convolution and the ONC initial-gap interface

Date: 2026-10-26. Author: `/root/clock_variance`.
Status: exact auxiliary diagnostic, author checked. No target
counterexample, actual small-source solution sequence, or impossibility
of a solution-specific regularization is claimed.

The task is to extend ONC's finite-residual low-to-high probe comparison
by controlling omitted microscopic residuals through one-sided velocity
regularization. The full original receiving-fiber mean from LFD is now
available. This note identifies two separate premises that cannot be
silently obtained from that mean and actual source energy.

## RSG1. Uniformly small fiber means can have large randomized envelopes

Work in d=1, take a compact receiving interval J=[1/4,3/8] inside the
admitted velocity ball, and use actual source velocity V=0. Let
0<=g_n<=1 be smooth, supported in a fixed slightly larger interval away
from zero. Place unit-height bumps at a mesh of spacing at most 1/n
throughout J, including its endpoints. If the number of bumps is N_n,
choose disjoint bump widths rho_n so N_n rho_n tends to zero. Then

    g_n(0)=0,
    int g_n(u)du ->0,
    Gamma_K(g_n)(0) <= C int g_n(u)^2du ->0.       (RSG1.1)

The last bound holds uniformly for every target-class kernel at the
source 0, since all bump supports are a fixed positive distance away.
It also holds uniformly for source velocities in a sufficiently small
fixed neighborhood of zero. No receiving generator estimate is used.

For a finite curvature coefficient a>=0 define

    S_a g(c)=sup_u [g(u)-a|u-c|^2].                (RSG1.2)

The supremum may be restricted to any fixed neighborhood of J containing
the bumps. Every center c in J has a unit-height bump center within C/n,
so

    1 >= S_a g_n(c) >= 1-C^2 a/n^2.              (RSG1.3)

The nonnegative lower bound 0 is also available from u=c. Consequently,
for ANY fixed probability law of (a,c) with a finite almost surely and
c in J, dominated convergence gives

    E S_a g_n(c) ->1.                            (RSG1.4)

This includes arbitrary random curvature distributions, arbitrary
bounded center densities, and dependence between curvature and center.
Thus randomizing a finite penalty or center does not, by itself, turn
full receiving-fiber L1 smallness and actual source Gamma smallness into
a small raised initial value.

The same construction defeats any PREASSIGNED curvature budget depending
only on the size of the fiber mean and source energy. More precisely,
fix epsilon_n down to zero and any finite thresholds A_n. Choose a finer
grid whose mesh d_n satisfies A_n d_n^2<=1/n, and then choose the bump
widths so the total integral is at most epsilon_n. For any possibly
function-dependent randomized selection satisfying

    P(a<=A_n)>=1-1/n,

one has E S_a g_n(c)>=1-O(1/n). The centers can even be selected after
seeing g_n, because the covering bound is uniform in c. A moment budget
E a^q<=B_n, q>0, gives such a threshold by Markov's inequality.
The conclusion does not exclude selecting an arbitrarily enormous
penalty based on the full function; it says that the displayed small
budgets do not control the required penalty cost.

For each fixed a, S_a g is semiconvex with second differences bounded
below by -2a|w|^2. This is precisely the useful small-residual sign.
The diagnostic concerns the missing initial-value estimate, not that
elementary semiconvexity fact.

## RSG2. The kinetic drift direction is an additional issue

ONC uses the observable with physical time reversed along the probe.
Its generator is A=L-T, with T=partial_t+v partial_x. A low initial
nonnegative gap is controlled by an UPPER drift inequality A g<=eta.
After deleting a symmetric residual below radius epsilon, this would
remain valid with error C a epsilon^(2-sigma) if the SAME observable
already had both A g<=eta and delta_w^2 g>=-2a|w|^2.

An upper sup-convolution does not automatically preserve that first
premise. The complete saved joint kinetic sup-convolution KJS, whose
sheared penalty exactly cancels transport at an attained contact,
instead satisfies

    T G <= L_(pulled kernel) G+h,
    hence (L_(pulled kernel)-T)G >= -h.           (RSG2.1)

This is a LOWER backward drift bound. Its sign is the opposite of the
one needed to keep a low initial probe value low in ONC. Replacing a
solution by G therefore requires a separate upper-drift estimate; the
semiconvex small-jump bound does not supply it. Inf-convolution supplies
the opposite viscosity direction, but its available curvature bound is
upper rather than lower, and lowering the observable can destroy the
high crossing trace.

There is also a geometric tradeoff in trying to preserve actual initial
positions. A velocity-only envelope has a contact transport mismatch
(v-w)partial_x g. The degenerate sheared envelope

    sup_w [g(t,x+(t-t0)(w-v),w)-|v-w|^2/(2epsilon_v)]

has exact kinetic transport matching and keeps x unchanged at t=t0.
However, it regularizes only along the phase direction (t-t0,1).
It does not imply a lower bound for PURE velocity second differences
at fixed x, because varying v with the physical contact held fixed
also shifts the sampled spatial argument. The full KJS spatial penalty
restores that semiconvexity but samples different initial positions.
No spatial regularity of the coefficient or solution can be inserted
to discard this distinction.

For a direct geometric check, at a fixed nonzero tau=t-t0 take
g(t,y,w)=h(y-tau w). The degenerate sheared envelope is exactly
h(x-tau v), since its sampled h argument is independent of w and the
quadratic penalty is maximized at w=v. Its pure velocity curvature is
tau^2 h'', which has no lower bound from epsilon_v alone.

## RSG3. What the actual PDE can still contribute

The bump arrays in RSG1 are snapshot examples. Defining them to be
stationary in spacetime would create a generally large source at their
receiving velocity peaks. They do NOT obey the additional small-source
and actual evolution requirements of the intended ONC application.
They therefore leave open an estimate exploiting those requirements.

The existing WFC/LFD contact inequality pinpoints what such an estimate
must add. At an upper velocity contact, it bounds the selected value by
the fiber deficit and the one-sided contact transport

    [-T g(t,x,v_*)]_+.

Integrating over the actual LFD measure gives its proved power estimate,
but the source Gamma and full receiver mean control velocity VALUES,
not this selected transport. Randomizing centers cannot make that
derivative discrepancy favorable pointwise: the saved CTS diagnostic
already gives smooth nonnegative functions for which it has the wrong
sign at every admissible center. An integrated actual-PDE contact budget
or a different observable preserving the necessary drift direction is
still required.

## Complete prior sources inspected

- `original_nearmeeting_crossing_20261026.md` (ONC), complete local source;
- `linear_fiber_deficit_observation_20261026.md` (LFD), complete source;
- `weighted_fiber_contact_transfer_20261026.md` (WFC), complete source;
- `contact_transport_sign_selection_20261026.md` (CTS), complete source;
- `moreau_fiber_transfer_20261025.md` (MFT), Git blob
  `833af9c4019291a409edf89d863ac371e9d983e5`, complete GitHub source;
- `normalized_lower_envelope_20261025.md` (NLE), Git blob
  `d2aae9d0385d3de47c0d55fdeabe2cf20611ce43`, complete GitHub source;
- `kinetic_joint_supconvolution_20261025.md` (KJS), Git blob
  `c138d366c25797fb5c68015a3078ba1e7ede0c2b`, complete GitHub source.

MFT controls the envelope near a HIGH contact, not the raised envelope
at a low original value. NLE retains low values and physical receiver
averages but has a cone transport allowance; it is not an ONC probe
generator. Neither is being asserted as a new result here.
