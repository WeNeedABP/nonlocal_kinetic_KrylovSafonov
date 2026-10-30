# A literal receiving channel gives nonlocal Doblin--Fourier cancellation

Date: 2026-10-30. Author: /root/sharp_current.
Status: DUPLICATE INDEPENDENT RECONSTRUCTION of inherited NDF, followed
by source reconciliation in DFR9. This is NOT a new proper-class theorem.
This is a theorem for a common velocity Markov family whose coefficients
are independent of position. It is not asserted for the full target
class of position-dependent predictable rows.

## DFR0. Source mechanism and the reconstructed nonlocal step

Primary source inspected: A. Loher, C. Mooney and C. Mouhot,
*Doblin--Fourier cancellation and kinetic Aleksandrov estimates*,
arXiv:2610.03083v2 (7 October 2026), Section 2,
<https://arxiv.org/pdf/2610.03083>.
That section uses two velocity excursions with opposite accumulated
spatial Fourier phases, followed by a common velocity minorant. The
paper treats local diffusion with position-independent coefficients;
its minorant uses parabolic Harnack. Here a finite receiving channel
and a common Markov continuation give that minorant directly for jumps.
No velocity density or nonlocal Harnack theorem is imported.

The actual small-jump and finite-likelihood estimates used below are
the same elementary estimates written out in CEG2 and LCG2--3. Their
relevant finite constructions are repeated to expose the scope.

## DFR1. Exact hypotheses and theorem

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. Suppose a conservative
time-inhomogeneous strong Markov family for V is supplied, from every
starting time and velocity, with predictable jump compensator

    k(t,V_(t-),w)|w|^(-d-sigma)dw dt,
    lambda<=k(t,v,w)<=Lambda,
    k(t,v,w)=k(t,v,-w).                              (DFR1.1)

There is no continuous martingale part and the symmetric-truncation
velocity drift is zero. The same supplied transition family is used
after every stopping time. In particular the future velocity law does
not retain a hidden dependence on initial position or earlier history
once the current time and velocity are given.

Let X_t-X_s=int_s^t V_u du. Define the complex terminal-velocity kernel

    Khat^xi_(s,t)(v,A)
      =E_(s,v)[exp(i xi dot int_s^t V_u du)1_(V_t in A)].

Then structural constants c,C>0 satisfy

    sup_v ||Khat^xi_(s,t)(v,.)||_TV
       <=C exp[-c(t-s)|xi|^(sigma/(1+sigma))].        (DFR1.2)

The constants depend only on d,sigma,lambda,Lambda. They are independent
of all state/time/mark moduli of k and of the supplied family's terminal
velocity densities, which need not exist.

For arbitrary initial phase probability, at every positive age T the
spatial marginal has a smooth density p_T with

    ||D_x^m p_T||_infinity
       <=C_m T^(-(d+m)(1+sigma)/sigma),              (DFR1.3)

for each nonnegative integer m, with tensor components understood.
The full phase measure has a stronger measure-valued spatial density
described in DFR7.

## DFR2. Two phase-separated subpopulations at unit frequency

Fix a unit vector e, starting time s and velocity v. All constants
below are fixed structural constants; no small parameter will later
depend on k. Let L_0=pi+1. Choose small error parameters eta and zeta.
Two reference velocity paths relative to v are:

    gamma_0(u)=0,
    gamma_1(u)=e 1_(1/2<=u<pi+1/2),    0<=u<=L_0.

Their accumulated e-components are a_0=0 and a_1=pi, and both end
at zero. We claim that the actual law admits two positive phase
submeasures R_i at time S=s+L_0 with masses at least m_0>0, supported
on

    |V_S-v|<eta,
    |e dot [X_S-X_s-L_0 v]-a_i|<zeta.              (DFR2.1)

Here eta,zeta may be prescribed fixed positive numbers, and m_0 then
depends on them and the stable parameters only.

For i=0, remove all jumps larger than epsilon through a finite-jump
change of probability. For i=1, replace their intensity by a
deterministic EVEN intensity concentrated in two short time windows
about 1/2 and pi+1/2. In each window its integrated total rate is one;
its mark law is the equal mixture of small uniform balls about e and
-e. Choose windows and mark balls sufficiently small that the desired
signs (+e,-e), one jump in each window, have terminal-velocity and
integral-position errors below eta/2 and zeta/2.

The finite intensity ratio is bounded and nonnegative, with zero
allowed. Its stochastic exponential is a true mean-one martingale:
the old large-jump rate is at most C Lambda epsilon^(-sigma), and
bounded-rate exponential moments give uniform integrability of the
localized finite-point-process likelihoods. Under this auxiliary law,
the large-jump measure has the prescribed deterministic compensator,
hence the corresponding Poisson law. The desired two-jump event has
probability exp(-2)/4. In the zero-jump case its probability is one.

The compensated jumps of size at most epsilon remain a martingale
under the change of probability, since the likelihood uses disjoint
large-jump marks. Their expected squared supremum on this fixed
interval is at most C Lambda L_0 epsilon^(2-sigma). Choose epsilon
last so that their velocity and integral-position errors exceed the
remaining margins with probability smaller than half the respective
desired-event probability. No independence of these errors and the
large-jump event is used.

Evenness of both old and auxiliary intensities makes the exact path
decomposition small compensated martingale plus uncompensated large
jumps; no omitted annular drift is present. On a successful event the
likelihood is bounded above by a structural finite number: there are
zero or two jump factors, the old density is bounded below on the
steering balls, and the integrated old large-jump rate is bounded.
Transferring that event back to the original law proves (DFR2.1).

If m_i is the resulting mass, replace R_i by m_0 R_i/(2m_i), with
m_0 no larger than both lower bounds. Each new R_i has mass m=m_0/2,
and

    R_0+R_1 <= the full phase law at time S.         (DFR2.2)

This follows even without disjointness of the original events, since
each rescaling factor is at most 1/2. We retain the notation R_i for
these equal-mass subpopulations and their corresponding path weights.

## DFR3. A common receiving source on a short final interval

Choose a fixed small R>0 and take eta<=R/8 in DFR2. Let gamma_R be
the uniform probability density on B_(R/8)(v). For a pre-jump velocity
u in B_R(v), the kernel lower bound dominates

    q gamma_R(v')dv',       q=c_* lambda R^(-sigma), (DFR3.1)

for a sufficiently small dimensional c_*>0. Indeed |v'-u|<=9R/8,
while gamma_R<=C_d R^(-d). Mark original jumps with the corresponding
independent acceptance probabilities. This creates a literal selected
channel of CONSTANT total rate q while the pre-jump velocity lies in
B_R(v); it does not change the original paths or their jump row.

Let tau_R be the first exit from B_R(v), and tau be the first selected
jump after S. Before exit, the selected compensator is q dt. For every
starting u in B_(R/8)(v) and every 0<a<=L_1,

    P(tau_R<=S+a)<=C a R^(-sigma),
    P(tau<=S+a, tau<tau_R)<=q a.                   (DFR3.2)

The first bound is the stable maximal estimate from the original law,
using distance at least 7R/8 to the boundary; the second is simple
compensation. Put L_1=c_1 R^sigma with a sufficiently small structural
c_1. Then uniformly over these starting velocities,

    P(S+a<tau_R, S+a<tau)>=1/2,
                               0<=a<=L_1.          (DFR3.3)

For either mass-m subpopulation R_i, compensation of its FIRST selected
jump while alive shows that its birth measure on
[S,S+L_1/2] x B_(R/8)(v) dominates

    (mq/2) dt gamma_R(v')dv'.                       (DFR3.4)

The pre-birth spatial locations are different and are retained in the
phase populations. They disappear only when taking the velocity
marginal, because the future VELOCITY family is independent of position.

## DFR4. The common continuation and terminal minorant

Write T=S+L_1, and let P^R_(r,T)(v',dw) be the supplied velocity
transition killed at its first exit from B_R(v). Its mass from
v' in B_(R/8)(v) is at least 1/2 for r in [S,S+L_1/2], after the
same choice of c_1. Continue each birth through this killed transition.

The strong Markov property, also after the independent marking, makes
this the ACTUAL conditional future of each birth. Consequently the
terminal velocity marginals nu_i of the resulting subpopulations E_i
both dominate the same positive measure

    Theta(dw)=(mq/2) integral_S^(S+L_1/2)
                integral gamma_R(v')P^R_(r,T)(v',dw)dv' dr.

In particular

    Theta(R^d)>=mq L_1/8=:theta_0>0.               (DFR4.1)

The entire extra path remains in B_R(v), before and after its birth,
so its additional spatial phase differs from L_1 e dot v by at most
R L_1. Thus E_i is supported where

    |e dot (X_T-X_s)-Phi_i|<=epsilon_0,
    Phi_i=(L_0+L_1)e dot v+a_i,
    Phi_1-Phi_0=pi,
    epsilon_0=zeta+R L_1.                          (DFR4.2)

Choose R small and zeta small enough that epsilon_0<1/4. Positivity,
(DFR2.2), and first-birth selection imply

    E_0+E_1 <= the full phase law at T.             (DFR4.3)

There is no repeated-birth sum in this construction and no loss from
double counting a later selected jump.

## DFR5. Exact cancellation in terminal-velocity total variation

Since Theta<=nu_i, multiply E_i by the bounded density dTheta/dnu_i
of its terminal velocity. This gives F_i<=E_i, each with terminal
velocity marginal exactly Theta. Also F_0+F_1 remains dominated by
the full phase law M at T. The phase support in (DFR4.2) gives

    ||Fhat_i^e-exp(i Phi_i)Theta||_TV
                                  <=epsilon_0 Theta(R^d).

The central phase factors sum to zero. The positive remainder
M-F_0-F_1 has mass 1-2Theta(R^d). Therefore

    ||Khat^e_(s,T)(v,.)||_TV
       <=1-2(1-epsilon_0)Theta(R^d)
       <=1-2(1-epsilon_0)theta_0=:1-delta<1.        (DFR5.1)

This estimate is uniform in s,v,e and k. It uses a common minorant
only between two selected pieces of ONE velocity Markov family.
It makes no assertion of overlap between arbitrary distinct rows.

## DFR6. Kinetic scaling and iteration

Put beta=sigma/(1+sigma). For xi!=0, rescale velocity by
r=|xi|^(-1/(1+sigma)), time by r^sigma, and relative position by
r^(1+sigma), after subtracting the free flight of the starting velocity.
The normalized jump row is

    k_r(u,z,w)=k(s+r^sigma u,v+r z,r w),

with exactly the same stable bounds and increment evenness. The
normalized spatial frequency is e=xi/|xi|. The deterministic free-flight
phase has modulus one. Thus (DFR5.1) holds on every interval of length

    (L_0+L_1)|xi|^(-beta).

Position independence and the common Markov family give the exact
complex-kernel composition law

    Khat^xi_(s,t)(v,A)
      =integral Khat^xi_(r,t)(u,A) Khat^xi_(s,r)(v,du).

Its TV norm is submultiplicative. Iterate the contraction over complete
blocks and use norm at most one on the remaining block. This proves
(DFR1.2), with C=(1-delta)^(-1) and
c=-log(1-delta)/(L_0+L_1). The zero frequency is immediate.

## DFR7. Spatial smoothing without a velocity density

For a fixed starting phase, xi -> Khat^xi is continuous in TV, because
its difference is bounded by the expected difference of the two phase
factors. The right side of (DFR1.2) is integrable, even after multiplication
by any polynomial in xi. The inverse Fourier integral therefore defines
a smooth finite-measure-valued density in x. Testing against a bounded
continuous velocity function identifies it with the original joint
phase measure by ordinary Fourier uniqueness.

More explicitly, define a finite positive velocity measure

    nu_*(dv)=(2pi)^(-d) integral |Khat^xi|(dv) dxi.

The joint phase law satisfies

    law(X_T,V_T)(dx,dv) <= dx nu_*(dv),
    nu_*(R^d)<=C T^(-d/beta).                       (DFR7.1)

This follows first on rectangles by Fourier inversion and then by
monotone classes. Each |Khat^xi| is absolutely continuous with respect
to the terminal velocity law, so nu_* is too. No assertion that either
velocity measure is absolutely continuous relative to Lebesgue is made.

Taking the velocity marginal in the inverse Fourier integral, and
integrating |xi|^m exp(-cT|xi|^beta), gives (DFR1.3). Arbitrary initial
phase probabilities are handled by mixing the point-start kernels;
the constants are uniform over initial phase.

If one additionally uses the inherited terminal scalar-projection
nonatom theorem PTC, (DFR7.1) excludes every Borel scalar velocity graph
e dot V=g(X), without any modulus assumption on g: the scalar projection
of nu_* is nonatomic and the product measure of that graph is zero.
This is a consequence for this position-independent Markov class only.

## DFR8. Exact realizations and the missing full-class interface

For every fixed cutoff delta>0, replace k(t,v,w) below delta by a
constant a in [lambda,Lambda], leaving k unchanged above delta.
The resulting family is explicitly constructed by the additive
small-jump Levy process plus a finite dominating Poisson measure for
larger jumps, accepting each proposal using the Borel current-state
coefficient. Recursive interlacing gives a conservative strong Markov
family and the exact common continuation used above. The lower and
upper stable bounds and evenness are unchanged. All DFR constants
are therefore uniform in delta.

When a full-law family is already supplied, DFR1 applies to it directly.
When passing cutoff laws to a limit, a separate identification argument
is required to call the limit a solution of the chosen Borel generator.
The Fourier/spatial estimates themselves pass to weak limits by testing
the complex measures and lower semicontinuity of total variation. This
note does not silently supply rough martingale-problem uniqueness.

For a full k(t,x,v,w), the future velocity law after the same receiving
time and velocity can still depend on the different birth positions.
Then (DFR3.4) does not propagate to one common measure Theta. Likewise,
an arbitrary history-dependent law can retain different future choices
after matching the visible velocity. The failure is exactly at DFR4;
neither a common one-time coefficient nor a source product erases it.

This reconstructed theorem permits arbitrary stable mark profiles and
singular terminal velocity laws, while retaining the full target's
spatial/conditional-state obstruction explicitly. These proper-class
conclusions were already proved in the inherited sources below.

## DFR9. Inherited-source reconciliation: no new proper-class claim

After this reconstruction was first written, /root identified two
relevant sources that had not been materialized in this agent's local
selected-source tree. Both were then fetched at the pinned original
head and read IN FULL:

- ../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md (NDF),
  0f184cb691962419934f90accfa723bed27e1a36.
- ../2026-10-28-continuation/position_independent_exact_holder.md (XIH),
  94d5aba1342b871016686e06c4137afea11b685e.

NDF already contains the literal finite receiving channel, the common
killed velocity continuation, tube control, opposite-phase trimming,
Fourier TV contraction, scaling and cutoff-uniform spatial smoothing.
It even tracks the sharp lower-intensity normalization omitted from
the constants in DFR1. XIH already carries those bounds through the
original classical realization, the fixed channel removal, both weak
limits and the spatial full-support contradiction, proving the exact
position-independent Holder theorem in every dimension and order.

Therefore DFR2--8 do not enlarge the established kernel class and must
not be reported as new progress toward the unrestricted target. They
are a separate reconstruction of the same valid mechanism. The explicit
measure-valued Fourier inversion in DFR7 is an immediate corollary of
NDF's existing TV bound, not a new regularization mechanism.

The remaining new research task is a legitimate replacement for the
common velocity continuation when the coefficient depends on position.
Equal receiving velocity and birth time do not pay that replacement.
