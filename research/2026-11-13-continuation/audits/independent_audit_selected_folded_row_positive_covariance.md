# Independent audit of positive covariance for a selected folded row

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND**, in the precise local frozen scope.

Source audited:
research/2026-11-13-continuation/notes/selected_folded_row_positive_frozen_covariance_at_product_birth.md,
PRC-S v2, blob a2fa538586a985a5fd984c9af00d4bddefb30d23.

I first reconstructed the complete v1 source
7734dfc6cc30e97a35e8cd012b949f387ab3a186. I requested an explicit
local PDE sign-convention clarification. The author supplied v2,
which I fetched and checked; it explains both the original target
and CPB/GSM backward conventions without changing the calibration.
I used the exact PRC v1 bcc24c5be9d723a0ef1df376fb913221e30739fc
and GSM v2 56bc611c05c4d75045a0b37a1f0ff2e354fced1a formulas.

## 1. Actual product birth and negative posterior curvature

The source has binary tag I, distinct deterministic positions +/-a,
and one common velocity receiver r(v), independent of I.
The auxiliary receiver is the stated fixed even rho. With tau=1 and
epsilon=0 only for the preliminary calculation, the change of variables
v=f-x_i and y=v-d gives PCS2 with its exact Jacobian one.
On d=f the two rho factors equal rho(a), so they cancel from the
posterior. The h(f) factor cancels as well.

For l=log[r(v)g(v)], expansion at zero gives
l''(0)=-(1+sigma+beta) and
l''''(0)=6(1+sigma)+3 beta(2-beta).
The latter is strictly positive for every stated
0<sigma<2 and 0<beta<1. The log-odds and logistic chain rule give
\[
 u_0'''(0)=-\tfrac12[6(1+\sigma)+3\beta(2-\beta)]a+O(a^3)<0,
\]
whereas u_0''(0)=0. Thus u_0'' is strictly negative just to the
positive side of zero.

Continuity in both output coordinates supplies a fixed rectangle
around a suitable (s_0,s_0). Choose w_2 small enough that all
physical diagonal segments stay within that negative-Hessian
neighborhood, and then 0<w_1<w_2<1. The integral second-difference
formula proves PCS5 on the entire rectangle and symmetric mark
annulus. These choices can simultaneously keep the source-conditioned
limiting velocities f +/- a inside a small cosine-positive box.

## 2. Positive epsilon is fixed before alpha

The positive Gaussian width convolves each UNWEIGHTED color density
in f, leaving the common h(f) outside. The unweighted densities and
their first two output derivatives converge on compact sets as
epsilon decreases to zero. Their common denominator has a strictly
positive compact lower bound. Hence the negative physical second
difference survives for one fixed positive epsilon.

For each conditional color and output in the fixed box, the velocity
density is proportional to
A(v)rho(v-d)phi_epsilon(f-x_i-v).
Its Gaussian center lies a fixed distance inside the chosen velocity
box. The numerator outside that box is exponentially small in
epsilon^(-2), while the compact denominator stays positive.
This proves the uniform conditional tail estimate PCS6.
The output prior and posterior then remain independent of alpha.

No zero-Gaussian limit is subsequently inserted into the claimed
covariance lower bound.

## 3. Exact selector signs and stability under smoothing

At x=-a and x=a the field takes its respective near-bit branch for
EVERY v. With c=b+1, both phi_i are in [1,2b+1], so for small alpha
the global convex combination W_alpha stays in [0,1] and the source
fold is exactly alpha^2 phi_i.

Centered cosine differences give
delta^2 phi_0=-2b cos(v)(1-cos w) and
delta^2 phi_1=+2b cos(v)(1-cos w).
Substitution into GSM's exact alpha^2/(1+t_0)^2 selector yields PCS9
with the displayed opposite signs. Alpha cancels exactly.

For fixed sufficiently large b and small fixed v_0,w_2, psi(B)>=0.9.
The two permitted lambda/8 approximation errors still leave a gap:
the difference of upper-color and lower-color rows inside the box
is at most -0.9 Lambda+lambda/4<=-0.65 Lambda.
Since the total structural row interval is bounded, the two small
conditional velocity tails can only change this by C delta_0 Lambda.
Choosing delta_0 sufficiently small proves the uniform negative
conditional row difference PCS10.

The smoothing assertion is limited to the GSM approximation condition
on the good sender region. The displayed smooth bounded field has the
uniform local derivatives needed there. No global CPB model is inferred.

## 4. Positive covariance on exactly the asserted box

PRC's binary conditional identity gives
c_alpha=u(1-u)(q_1-q_0). Both colored output densities and the total
density have positive compact lower bounds at the fixed epsilon.
Thus c_alpha is uniformly negative on the output/mark box.
Its product with the uniformly negative symmetric posterior
second difference is at least c w^2.

The mark annulus stays away from zero and has positive finite
stable measure for every sigma in (0,2). Integrating over the
fixed positive-density output rectangle proves PCS11 with a
strictly positive constant independent of alpha and of the allowed
row smoothing. This is a signed contribution, not an absolute
coefficient-distance statement.

The construction makes NO assertion that the full covariance over
all outputs and all marks is positive. Cancellation elsewhere
remains available, and no posterior PV passage is needed here.

## 5. Full local work and the convention clarification

At either source position all velocity increments come from an
alpha^2 times cosine profile. Centered increments are bounded by
C alpha^2 min(w^2,1), and first increments by
C alpha^2 min(|w|,1). Their full stable integrals give
A_W<=C alpha^2 and the full jump square<=C alpha^4,
uniformly over all parent velocities and all bounded original rows.

The spatial profile is flat in each source neighborhood and is time
independent, so its kinetic transport is zero there. In the original
target convention T W-L_q W the source is O(alpha^2); in CPB/GSM's
backward convention T W+L_q W the absolute residual has the same
bound. Version 2 records this explicitly. No small global residual
through the spatial interpolation is claimed.

## 6. Scope of the finding

The local positive covariance cannot be bounded solely by a vanishing
multiple of the displayed local selector-field work. This does not
contradict the product-source C R clock: the risk on the frozen box
is of fixed positive size. It does not disprove absorption by negative
physical forms, a whole-output cancellation, or a signed spacetime
estimate.

The construction does not supply the native fixed-future common
harmonic/Bellman field or a globally small-source kinetic profile.
Those chronology and communication premises remain available to a
valid full proof. No target counterexample or general current
counterexample is established. No material gap was found within
the stated local calibration.
