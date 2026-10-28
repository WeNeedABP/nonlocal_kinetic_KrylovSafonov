# Temporal approximate traces: the exact crossing-kernel requirement

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: proved conditional criterion and scoped diagnostic. This does not prove
that the actual stable law satisfies the criterion. Inputs inspected in full:
OSD1--7 in `label_rigidity_original_law_spatial_domination.md` (blob
40a62e217e9118f54d889d1f7dd9528051782d2c), and OJS1--4 in
`entropy_approximation_original_jump_skeleton.md`.

## TCK1. A uniform-integrability criterion for approximate right traces

Work in the exact one-dimensional original-law setting of OSD. Suppose both
tags have positive probability and I=chi(t,X_t) almost everywhere in physical
time and probability. Fix an interior time s, a bounded positive-measure set E,
and delta_n decreasing to zero. Suppose that for almost every x in E the ACTUAL
binary section has a temporal approximate right limit ell(x):

    delta^(-1) int_s^(s+delta) |chi(t,x)-ell(x)| dt -> 0.

The limit is binary. Restricting E if necessary, assume ell=j is one common
binary value on E. For each tag i and n take the OSD successful-crossing
suboccupation on [s,s+delta_n], and disintegrate as in OSD7. Its positive spatial
density on a bounded interval containing E makes its conditional crossing-time
probability k_i,n(x,dt) well-defined for almost every x in E. Let K_i,n be the
probability on E x (0,1) given by choosing x uniformly in E and then taking
r=(t-s)/delta_n under k_i,n(x,dt). Let

    m(dx,dr)=|E|^(-1) 1_E(x) dx dr.

If the probabilities K_i,n for i=1-j are uniformly absolutely continuous with
respect to m, exact immutability is impossible. Equivalently, it is sufficient
that K_i,n have densities whose family is uniformly integrable in L1(m).
A uniform Lp bound for one p>1 is one stronger sufficient condition.

Proof. Define

    D_n={(x,r): chi(s+delta_n r,x)!=j}.

Temporal approximate convergence and bounded convergence in x give m(D_n)->0.
Exact tag visibility and the inverse-path substitution give K_(1-j),n(D_n)=1.
This contradicts uniform absolute continuity. The argument uses the actual
representative and exact crossing disintegration; it assumes no phase density.

The same proof gives a quantitative necessary entropy divergence. With relative
entropy defined as infinity when absolute continuity fails,

    D(K_(1-j),n || m) >= log(1/m(D_n)) -> infinity.       (TCK1.1)

For m(D_n)>0 this is binary data processing, since the first probability of D_n
is one; if m(D_n)=0, the entropy is infinite. Thus an entropy bound uniform in n
would also suffice. A bound on the time density alone for each fixed n does NOT
suffice if its concentration is allowed to grow arbitrarily with n.

## TCK2. Even uniformly good crossing barycenters do not supply this property

The following explicit geometric construction strengthens the single-endpoint
rounding diagnostic to entire positive-speed crossing segments. It is not an
actual stable kinetic law and does not refute a theorem using the remaining
stable residual dynamics.

Take J=[0,1], h_n decreasing strictly to zero, and epsilon_n in (0,1/16)
decreasing as fast as desired. For each n let U be uniform on [1/4,1/2]. For
i in {0,1}, round U randomly to the neighboring points of

    G_i,n=epsilon_n (Z+i/2),

with the unique mean-preserving two-point probabilities. Denote the rounded
value by R_i,n. Conditional on U=u,

    E R_i,n=u,  |R_i,n-u|<=epsilon_n,
    E[(R_i,n-u)^2]<=epsilon_n^2/4.

On the physical interval (s,s+h_n), define affine kinetic paths

    X_i,n(t)=4(t-s)/h_n-4R_i,n,  V_i,n(t)=4/h_n.

Every such path crosses J strictly inside that time interval. Its inverse is

    tau_i,n(x)=s+h_n(x/4+R_i,n),   x in J.

The inverse reference tau_bar,n(x)=s+h_n(x/4+U) has, at every fixed x, an absolutely continuous
uniform time law with density 4/h_n on its support. Nevertheless the actual conditional inverse-time
laws are supported on countable sets. Moreover, simultaneously for every x,

    E[tau_i,n(x)|U]=tau_bar,n(x),
    |tau_i,n(x)-tau_bar,n(x)|<=h_n epsilon_n,
    E[|tau_i,n(x)-tau_bar,n(x)|^2|U]<=h_n^2 epsilon_n^2/4.

The actual spatial occupation density on J is exactly h_n/4 for every path.
There is therefore no loss of spatial averaging or monotonicity here. Even the
whole phase paths have exact conditional reference barycenters: the position
error is the same centered constant -4(R_i,n-U) at every t, and the velocity
error vanishes.

Define chi(t,x)=1 on the countable union, over n and r in G_1,n, of the full
affine graphs

    t=s+h_n(x/4+r),

and chi=0 elsewhere. This is one jointly Borel binary field. Every temporal
section {t:chi(t,x)=1} is countable, so chi has temporal approximate value zero
at EVERY (s',x). Every tag-1 path above lies in {chi=1}. Every tag-0 path meets
a tag-1 graph for the same n nowhere, and for each different n at at most one
point, because the slopes h_n/4 differ. Consequently chi(t,X_0,n(t))=0 for
almost every t. Thus these two families have exact opposite labels on their
whole crossing intervals while both enjoy the displayed centered, arbitrarily
small conditional errors and absolutely continuous reference crossing-time laws.

The construction has no stable velocity noise, no genuine selected original
jump skeleton, and no common initial phase distribution. Its purpose is only
to identify the logical gap: OSD's exact pathwise geometry together with absolutely continuous
reference crossing times and centered small errors cannot prove TCK1's uniform
absolute continuity. The still-valid OJS residual compensator is additional
information; a successful proof must use it beyond its conditional first and
second moments.

## TCK3. Consequence for the current route

OJS legitimately allows conditioning on the full selected skeleton and retains
residual martingales. That is stronger than an unjustified independence claim,
but neither its conditional kinetic covariance bound nor a small inverse-time
perturbation estimate controls the mass of arbitrary dense small-measure time
sets. TCK1 isolates the missing trace estimate, and TCK2 rules out deriving it
from the presently available crossing/barycenter information alone. No
endpoint-density inference or replacement of the actual representative is used.
