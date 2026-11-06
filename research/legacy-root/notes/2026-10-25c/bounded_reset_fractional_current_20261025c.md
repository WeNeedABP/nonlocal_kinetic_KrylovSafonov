# Fractional clock tensors on the same full bounded-reset law

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary extension, author checked; independent review requested.

This supplements FGC's quadratic extension with the precise extra receiving-
moment hypothesis needed for FGR/GCT. It does not apply to an arbitrary
finite-rate added kernel with uncontrolled receiving tails.

Assume the actual backward comparison keeps the full original even K and
adds a predictable nonnegative J of total rate <=J_max whose receiving
velocities lie in one fixed bounded interval [-R_J,R_J]. Stop before the
source leaves |V|<R and the physical cylinder. Caps and past-dependent
activation are permitted. This includes continued bounded H resets and
the canonical convex-flux reset of CFR.

## BFC1. The shifted inverse-velocity estimate survives

Fix external receiving u in [-r_*,r_*]. In the VS/SVB barrier proof use
the same original positive-power test phi_epsilon(V-u). On the bounded
source and bounded J receiving ranges,

    |J phi_epsilon(V-u)|<=C J_max,

uniformly in 0<epsilon<=1 and u. The original K lower barrier estimate is
unchanged; the added term is an explicit bounded error. The higher stable
Lyapunov exponent used for endpoint uniform integrability also has bounded
J generator on these ranges. Consequently the same stopped-Dynkin proof
gives the original shifted inverse occupation exponent, with constants
enlarged by the fixed J bounds. The stopping jump and any original stable
overshoot remain included.

Choose p_0<beta<min(1,sigma), p=1+beta as in FGR. Its odd regularized test
h_epsilon has

    |J h_epsilon(V-u)|<=C_beta J_max

on the same ranges, independently of epsilon. Thus FGR's pressure BV,
regularized total-variation limit, and receiving-parameter derivative are
valid on THIS full K+J law. In particular its p-pressure Galilean record
has uniformly bounded joint phase density and BV norm.

## BFC2. The clock tensor and ordinary record are on that same law

GCT's clipped integrated h_beta observable is bounded. Its added generator
J A_F is an explicit bounded signed phase source, exactly as in FGC1.
Construct the positive flux A_beta using only the original even K. The
two current identities and the subtraction of the now-available full-law
BV pressure still give the same positive clock-moment tensor with bounded
row divergence. Its bounded y-mass and the elementary interaction proof
are unchanged. Hence the clock-variance pressure estimate holds on this
same full K+J law.

The sharpened ordinary Galilean phase record estimate also uses this same
law: near the receiving diagonal its mass is O(delta), and off the diagonal
it is bounded by delta^(-p) times the bounded p-pressure density. It has
weak L^((p+1)/p) phase density, with p<2, while physical clock is still
integrated out. No comparison between different retained/killed laws is
made in any of these steps.

## BFC3. Actual solution-energy weighting

For GCT's bounded monotone clipped h_beta, its integrated observable obeys

    ||A_F||_infinity<=||h_beta||_infinity||F||_infinity,
    |partial_v A_F|<=TV(h_beta)||H||_infinity||F||_infinity.

Thus Gamma_K(A_F)<=C||F||_infinity^2, including full original tails, and
Gamma_J(A_F)<=C J_max||F||_infinity^2. Every bounded-source receiving
current weight is dominated by C K(v,u), because h_beta and A_beta are
bounded there and K has the original stable lower bound.

FGC's exact product decomposition therefore applies to this fractional
convex-primitive current as well: retain f J A_F in the source, pay
A_F Jf and Gamma_(K+J)(f,A_F) by the same actual total Gamma energy, and
replace outgoing f(v) by receiving f(u) with an energy-paid weak defect.
The gradient-test error and the true boundary record remain present.

This gives one lawful full comparison process carrying the fractional
phase bounds, positive clock tensor, and near-extremal solution-energy
identity simultaneously. It does not prove the still-missing clock-label
observability estimate. All constants may depend on the fixed bounded
reset rate and receiving range in addition to the original structural
parameters and source geometry.
