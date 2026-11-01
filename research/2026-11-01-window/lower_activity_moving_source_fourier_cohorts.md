# Moving source Fourier cohorts through an earlier conditioning anchor

Date: 2026-11-01. Author: `/root/lower_activity`, developing the anchor
construction proposed by `/root`.
Status: complete actual-law auxiliary estimate; independent audit requested.
This pays a fixed-age moving-source Fourier interface. Its constants
are not uniform as that age decreases, and it is not an entropy gate.

## MSF1. One global clock and the actual endpoint experiment

Fix h>0, r>0 and one global finite Gaussian channel J_r, freshly thinned
from the original actual jumps on [0,T]. Keep the same channel for ALL
sliding source windows. It has deterministic marked intensity and lies
below half the stable lower floor. Let W_s be any measurable adapted
source weight with 0<=W_s<=1. In particular W_s may be a Borel carrier
indicator evaluated at the actual source state, or include an actual
past selected-count weight. No time derivative or variation bound on
W is assumed.

Let I be a compact terminal band with I subset [h,T-h], and let E_s be
the chosen two-window selected-clock event in (s,s+h]. It is a measurable
function of the one global clock and s. As in TGI/CIS, its conditional
probability given F_s is a fixed p=p_r(h)>0. For a compact small-mark
channel any radial restriction is included in p. Set

    M=E integral_(I-h) W_s ds>0.

The normalized original-law source/endpoint probability is

    Q_h(G)=(Mp)^(-1) E integral_I
                  W_(t-h) 1_(E_(t-h)) G(t,path) dt.          (MSF1)

The normalization is exact by the deterministic future selected-clock
law at every source time. The source marginal is the original W-weighted
occupation, normalized by M. No unmarked coefficient or path is changed.

## MSF2. Earlier anchors make the entire moving weight known

Partition I consecutively into intervals J_l of length exactly h/4,
except for a possible final shorter interval. If u_l is a left endpoint, set

    alpha_l=u_l-h/2,
    G_l=F_(alpha_l) joined with the COMPLETE global selected clock.

For t in J_l,

    t-h<=u_l-3h/4<alpha_l.

Thus W_(t-h) has a G_l-measurable version as a function of t, modulo
dt dP-null sets. For a general jointly measurable adapted W this follows
by conditional Fubini, since every source time precedes the anchor;
the concrete carrier/count source weights are already progressive.
The event E_(t-h)
is also G_l-measurable because the entire selected clock is retained.
The source weight is known BEFORE the conditional future physical
interval in which the Fourier estimate will be used. This is the
chronological point missing from simply differentiating a moving
source indicator.

Conditionally on G_l, subtract the known selected velocity step and
its ballistic spatial integral as in CFA. The actual remainder is
kinetic with the retained lower floor and original stable upper bound.
For t in J_l the elapsed time from alpha_l lies in [h/2,3h/4]. Choose
a smooth cutoff equal to one on J_l and supported at elapsed times
in (3h/8,7h/8). The assumed terminal margins keep this cutoff inside
the actual horizon. CFA gives, almost surely in G_l,

    integral_(J_l) |m_l(t,xi)|^2 dt
                          <=C_h^2 |xi|^(-2delta),            (MSF2)
    m_l(t,xi)=E[exp(i xi.X_t)|G_l].

Here delta>0 is the RTA exponent; C_h depends on the fixed h and the
structural constants, but not on the source values, clock realization,
W, or subsequent physical row response. If the lower floor is only
local in w, require h<=h_* from CPC/CFA. The global Gaussian-clock
conditioning preserves the local remainder identities exactly as in
TGI2; past selected marks are already part of F_(alpha_l).

## MSF3. Unlabeled moving-cohort Fourier decay

Write w_t=W_(t-h)1_(E_(t-h)). Since w_t is G_l-measurable and bounded
by one, on J_l,

    E[w_t exp(i xi.X_t)]=E[w_t m_l(t,xi)].

Minkowski and MSF2 give

    ||E[w_t exp(i xi.X_t)]||_(L2(J_l))
                               <=C_h |xi|^(-delta).          (MSF3)

If N is the number of blocks, summing their DISJOINT squared norms
costs sqrt(N), not N. Consequently the Fourier transform of MSF1's
endpoint measure, viewed as a density in terminal time, satisfies

    ||(Mp)^(-1)E[w_t exp(i xi.X_t)]||_(L2(I))
                <=sqrt(N) C_h (Mp)^(-1)|xi|^(-delta).         (MSF4)

The number N is at most 1+4|I|/h. Thus there is genuine quantitative
Fourier decay at every fixed h, with all normalization costs displayed.
No derivative of W or selected-event boundary term appears.

## MSF4. The exact moving labels can also be retained

Let L_t be ANY displayed label such that (t,L_t) is G_l-measurable
on each J_l. This includes the actual source history through t-h,
the selected times and Gaussian spatial sum A of TGI, and even its
hidden Gaussian B if that stronger conditioning is desired. It may
also contain the complete global clock. All these labels are fixed
measurable functions in the SAME endpoint experiment MSF1.

Under Q_h, conditioning on (t,G_l) does not alter the physical endpoint
law beyond its original G_l conditional law, because the Radon--Nikodym
weight w_t is G_l-measurable. Tower property and conditional Jensen
therefore imply

    integral |E_(Q_h)[exp(i xi.X_t)|t,L_t]|^2 d(Q_h)_(t,L)
       <=(Mp)^(-1) sum_l E integral_(J_l) w_t |m_l(t,xi)|^2dt
       <=N C_h^2 (Mp)^(-1)|xi|^(-2delta).                    (MSF5)

This retains the actual incoming histories and clock labels. It is
not an average in which a nonlinear entropy is interchanged with
clock disintegration. The improved square-root normalization in the
L2(Q-label) version is simply the weighted Jensen estimate above.

For every fixed h, MSF5 is an averaged conditional spatial Fourier
bound for the exact moving-source experiment. It is compatible with
singular positive-dimensional conditional output fibers and does not
bound their mutual information with B.

## MSF5. Kinetic rescaling exposes the exact remaining loss

In the global stable-bound case the h-dependence in MSF2 can be made
explicit. In each conditional anchor law subtract its known clock path
and its known source ballistic path, then scale time by h, velocity by
h^(1/sigma), and position by h^(1+1/sigma). The scaled actual row has
the SAME structural bounds, and the terminal block lies at elapsed
times [1/2,3/4]. Applying RTA on that fixed strip, with the trivial
bound at low frequencies, gives

    integral_(J_l)|m_l(t,xi)|^2dt
       <=C h min(1,(|xi|h^(1+1/sigma))^(-2delta)).            (MSF6)

Known ballistic and selected-clock phases do not change the modulus.
The local-lower-floor version has the same bound for sufficiently
small h: its normalized lower cutoff R_*/h^(1/sigma) is then large
enough for CPC's fixed-horizon escape construction, uniformly in h.

Consequently the RIGHT side of MSF5 can be sharpened to

    C N h/(Mp) min(1,(|xi|h^(1+1/sigma))^(-2delta)),          (MSF7)

where Nh<=h+4|I|. For the TGI scaling h=a r^sigma and any label that
retains its known ballistic center y0, the normalized residual
R=(X_t-y0)/(hr) therefore obeys

    integral |E_(Q_h)[exp(i zeta.R)|t,L_t]|^2d(Q_h)_(t,L)
       <=C N h/(Mp)
                      min(1,(|zeta|a^(1/sigma))^(-2delta)).  (MSF8)

This is uniform in r at fixed a and fixed source-band mass. It retains
the event normalization p~a^2 and acts only beyond the natural residual
frequency a^(-1/sigma). The small-information Cauchy observation in
TGI/CIS instead has width delta_obs hr with delta_obs much larger than
a^(1/sigma); MSF8 does not control raw/noisy stability at that coarser
observation width. The scale distinction is explicit, not hidden in C_h.

## MSF6. What has and has not been paid

The earlier CFA note left a moving-source interface because a source
such as W_(t-h) cannot be differentiated as a smooth current-state
test. The earlier anchor resolves that particular FIXED-h Fourier
problem: it makes the whole moving source and selected event an
already known bounded temporal multiplier under conditioning.

The constants C_h, the block count N, and the normalization p_r(h)
remain. This note gives no uniform h->0 estimate, no spatial density,
no source-time averaged raw-information cap, and no strict contraction
for the rational physical entropy current. In particular MSF5 cannot
be substituted for such an entropy estimate merely because it retains
the same labels. It is a new paid chronological Fourier premise, with
the exact remaining diagonal/uniformity problem exposed.

Inputs: lower_activity_full_clock_fourier_averaging.md;
root_temporal_resolvent_fourier_averaging.md (audited f8ff3ef9);
carrier_packing_two_gaussian_hidden_innovation.md, TGI1--2;
lower_activity_clock_conditional_power_concentration.md for local floors.
