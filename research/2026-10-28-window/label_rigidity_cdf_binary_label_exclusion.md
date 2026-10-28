# CDF coordinates exclude an immutable label when mass and current are locally L2

Date: 2026-10-28. Author: /root/label_rigidity, extending /root's CDF-rank
mechanism in `label_rigidity_cdf_rank_renormalization.md` (CRR).
Status: complete conditional all-time-label theorem; independent audit requested.
Unlike CRR, monokineticity is NOT an assumption here.

## CBL1. Hypotheses and conclusion

Let X'=V on an open time interval I=(a,b), where X is continuous and V
is a cadlag square-integrable martingale. Let I_tag in {0,1} be measurable
at the initial time, with both tag probabilities positive. Suppose

    I_tag=chi(t,X_t),  dt times P-almost everywhere,

for one Borel binary chi. Assume the WHOLE spatial mass and momentum
occupations have ordinary-coordinate densities

    rho,j in L2_loc(I times R).                         (CBL1.1)

Finally assume that at every deterministic t in I (it suffices at one of
the good times selected below), each tagged spatial law has full support
in R. In the actual stable-comparable law this support premise is supplied
by TFS, including its bounded-jump packet version.

Then V is almost surely constant on I. Consequently these hypotheses are
incompatible with the strictly positive quadratic-variation rate of an
actual bounded-jump stable-comparable kinetic martingale.

Neither the target assumptions nor the LSP failure reduction are claimed
to imply (CBL1.1). The theorem gives an exact sufficient integrability
criterion for excluding the general time-dependent Borel label.

## CBL2. Both tagged rank distributions are independent of time

Let F(t,x)=P(X_t<=x). As proved directly in CRR2,

    F_x=rho,  F_t=-j

distributionally, with the actual cumulative normalization. The tagged
mass and current densities satisfy

    rho_i=chi_i rho,  j_i=chi_i j,
    partial_t rho_i+partial_x j_i=0,

where chi_1=chi and chi_0=1-chi. These statements use that the tag is
initially measurable and immutable; conditional velocities need not be
single-valued.

Fix a compact time buffer J inside I. Let F_epsilon be the bounded
space-time mollification used in CRR2, so its derivatives are
-j_epsilon,rho_epsilon on J. For psi in C_c^infinity((0,1)), use
psi(F_epsilon) as a test in the tagged continuity equation. It is smooth
and spatially compactly supported uniformly for small epsilon: continuous
paths on a compact time buffer make their spatial marginals uniformly
tight, and psi vanishes near CDF levels 0 and 1. Thus

    d/dt integral psi(F_epsilon) rho_i dx
      = integral psi'(F_epsilon)
                    [-rho_i j_epsilon+j_i rho_epsilon] dx.

The time-integrated absolute value of the right side is at most

    ||psi'||_infinity integral
       [rho |j-j_epsilon|+|j| |rho-rho_epsilon|] dt dx
      ->0.                                             (CBL2.1)

The integral is over a fixed compact spatial buffer, and L2 convergence
pays it exactly. Bounded convergence against rho_i dt dx passes the left
side to its limit. Therefore the measure

    nu_i(t) = law of F(t,X_t), weighted by 1_(I_tag=i),

is independent of t for almost every deterministic t in I. To formalize
simultaneity, first use a countable determining family of psi and then
intersect the corresponding full-measure time sets.

At those good times X_t has density rho(t,.) and is nonatomic. The
probability-integral transform gives nu_0+nu_1=Lebesgue measure on (0,1).
Because F(t,X_t) determines X_t almost surely via the generalized inverse
of this nonatomic CDF, the tag is also an exact function of the rank at
each such time. It follows, by fixing one good time, that there is one
Borel binary theta on (0,1) such that

    nu_1=theta(m)dm,  nu_0=(1-theta(m))dm,
    I_tag=theta(F(t,X_t)), dt times P-almost everywhere. (CBL2.2)

Only a fixed-time generalized inverse is used to choose theta; no joint
measurability of a family of inverses is assumed.

## CBL3. The actual rank has an absolutely continuous path version

The smooth path Y_epsilon(t)=F_epsilon(t,X_t) obeys

    Y_epsilon'(t)=-j_epsilon(t,X_t)+V_t rho_epsilon(t,X_t).

For k,B finite let

    A_(k,B)={sup_(t in J)|X_t|<=k, sup_(t in J)|V_t|<=B}.

On this event the derivative errors, compared with
D(t)=-j(t,X_t)+V_t rho(t,X_t), satisfy

    E[1_A integral_J |Y_epsilon'-D|dt]
      <= integral_(J times [-k,k])
            [rho |j_epsilon-j|+B rho |rho_epsilon-rho|]
      ->0.                                             (CBL3.1)

Also E[1_A integral_J |D|dt]<infinity, by the local L2 bounds. As in
CRR3, bounded mollification gives

    Y_epsilon -> F(t,X_t) in L1(dt times P on J).

These two convergences yield an absolutely continuous path version M_t
of F(t,X_t) on A. One explicit justification is to take a subsequence
converging in L1(P restricted to A) at one deterministic time in J, and
use (CBL3.1) in the identity
Y_epsilon(t)=Y_epsilon(t0)+integral_(t0)^t Y_epsilon'(s)ds.
The limiting formula has derivative D and agrees with F(t,X_t) for
dt times P-almost every point on A.

The events A_(k,B) exhaust probability one as k,B increase, since X is
continuous and V cadlag on J. The resulting continuous versions agree
on overlaps, as they agree almost everywhere in time. Countably many
overlapping time buffers therefore give one locally absolutely continuous
rank path M on I, with

    M_t=F(t,X_t),  I_tag=theta(M_t), dt times P-a.e.     (CBL3.2)

No boundedness of the conditional absolute-velocity density is needed;
localization on the actual bounded path suprema is what pays V in
(CBL3.1).

## CBL4. Full support makes both rank colors dense in measure

Choose a good deterministic time t*. Both tagged spatial laws have full
support. Hence their sum has full support and is nonatomic. Its CDF
F(t*,.) is continuous and strictly increasing from 0 to 1. Every open
rank interval (c,d) inside (0,1) is the image of a nonempty open spatial
interval between the corresponding quantiles. Both tags give that
spatial interval positive mass. By (CBL2.2),

    integral_c^d theta(m)dm>0,
    integral_c^d [1-theta(m)]dm>0                       (CBL4.1)

for every 0<c<d<1. The rank partition is thus fixed in time and neither
color vanishes in measure on any interval.

For almost every actual path, (CBL3.2) holds at almost every time. If its
locally AC rank path were nonconstant, on some compact subinterval its
range would contain a nonempty open interval J_rank inside (0,1).
An absolutely continuous real function maps a time-null set to a
Lebesgue-null set. Every rank in J_rank outside that null image is
attained at a good time, so theta equals the path's fixed tag at
Lebesgue-almost every rank in J_rank. This contradicts (CBL4.1).
Consequently M_t is constant along almost every path.

## CBL5. Quantile reconstruction finishes the contradiction

At a good deterministic time t0, the constant M is F_t0-measurable.
At every later good deterministic t, X_t=Q_t(M) almost surely. Choose a
countable dense family of those times. Continuity makes the entire
future X path F_t0-measurable, and its right derivatives make V_s
F_t0-measurable for each s<b. Martingality forces V_s=V_t0. Letting
good t0 decrease to a proves constancy on I, exactly as in CRR4.

The actual stable quadratic source is uniformly positive, so its
martingale isometry contradicts this conclusion on any positive
subinterval. This is a conditional exclusion of the full Borel
time-dependent label, not merely a regularity exclusion for its sections.
The remaining mathematical payment is the ordinary-coordinate
integrability (CBL1.1), or another hypothesis strong enough to license
the two displayed CDF commutators.
