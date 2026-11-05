# Finite native lower contacts exist in every buffered future interval

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: FCE. Status: elementary consequence of the audited
FLR/NET interface; audit requested. This provides starting contacts
for CFE, not overlap of the two colors' contact projections.

Use one of FLR's common epigraph limits h>=1, obtained from the
positive native family h_j. Suppose its original anchor at native
time zero has uniformly bounded prelimit height and compact phase
location. Fix a finite future strip with buffer and an open interval
I strictly inside that strip, with positive times.

Then h has at least one genuine finite smooth lower contact at a
spacetime/phase point whose time lies in I. Its height and jet are
finite. The same is true separately for both native colors. The
contacts need not occur at the same time or spatial point.

## 1. A finite point at a prescribed positive time

Fix tau in I. Start NET at the actual prelimit anchor, with fixed
quadratic center equal to its velocity and fixed normalized strength
b=1. The initial envelope deficit is at most the anchor height.
The source inequality `Th_j+Lh_j<=C_H h_j+o_j(1)` and the NET
Bihari estimate give a bound

    D_j(t)<=M_H<infinity,       0<=t<=tau,

uniformly for large j. LPB's stronger additive source also satisfies
this bound. The active velocities stay within `sqrt(M_H)` of the
compact initial centers, and their spatial paths stay in a fixed
compact. The native classical index is taken after this compact
and the finite horizon, as required by NCI/NET.

At time tau choose an actual active input, whose original h_j
height is at most M_H. After a subsequence its phase point converges
to a finite point z_tau. The common epigraph lower bound gives

    h(tau,z_tau)<=liminf_j h_j(tau,z_(j,tau))<=M_H.

Only a single selected path is needed here. No continuity in its
center, degree theorem, or assertion about every active flow is used.

## 2. A genuine interior lower test

Choose a bounded open interval `(a,b)` with closure in I and
`tau in (a,b)`. For a fixed epsilon>0 minimize the extended lsc
function

    h(t,z)+epsilon|z-z_tau|^2
                  +epsilon/(t-a)+epsilon/(b-t),
        a<t<b, z in R^(2d).

It is finite at `(tau,z_tau)`, bounded below, coercive in z, and
tends to infinity at both time boundaries. Hence it attains a
finite minimum at an interior point `(t_*,z_*)`.
Subtract the smooth penalty from the attained minimum to obtain
a smooth lower test phi for h there. Subtracting also
`eta(|z-z_*|^4+(t-t_*)^2)`, with eta>0, makes the contact strict
without changing its value or its first transport/second velocity
jet at the contact except for an optional finite time second derivative.

FLR's strict lower-contact recovery now supplies actual classical
prelimit contact sources. CFE therefore gives the common-fiber
receiving L1 and center-initialization bounds at this contact.

## 3. Scope of the conclusion

The fact that an arbitrary finite point may have no lower jet is
still true; the construction chooses a nearby minimizer with a
finite jet. The contact can move within the chosen interval and
spatial compact, and its quantitative jet bound can deteriorate
when that interval or the localization is tightened.

FCE shows that CFE's genuine-contact starting condition is nonempty
in every buffered future time interval. It does not put the two
colors above a common spacetime point, bound the height of an
infinite sequence of resets, or give finite-height endpoint coverage.
Those remain the precise FLR propagation obligations.
