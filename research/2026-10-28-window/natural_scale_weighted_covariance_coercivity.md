# Natural-scale coercivity of spatially observed velocity covariance

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: new actual-law quantitative candidate; independent reconstruction by
`/root/reset_trace` is underway. This note establishes coercivity at the
natural kinetic scale in dimension one when 1<sigma<2. It does not yet prove
the degenerate-adjoint communication step needed for an unconditional Holder
theorem, even in this range.

The main advance over TFS6 is a POWER lower bound for the observed covariance,
rather than a stretched-exponential one. The observation kernel must have a
polynomial tail exponent strictly between spatial dimension 1 and sigma.

## NVC1. Law, weights, and statement

Let an existing conservative one-dimensional kinetic law satisfy X'=V and
have no continuous velocity martingale, zero symmetric-truncation drift, and
predictable even jump density

    lambda |w|^(-1-sigma)1_(|w|<=R)
          <=K_t(w)<=Lambda |w|^(-1-sigma)1_(|w|<=R),
    1<sigma<2,       0<R<infinity.                           (NVC1.1)

History dependence is allowed. Fix 1<p<sigma and an integer m>=1. Set

    W(v)=(1+v^2)^(-m),
    phi_r(z)=c_p r^(-1)[1+(z/r)^2]^(-p/2),

where c_p normalizes phi_r to have integral one. The spatial score is bounded
by p/r, but this heavy-tailed kernel does not have the finite third moment
used in WVP's separate Holder-predictor comparison. No such moment is used
here.

For each deterministic t>0 and y in R, define actual-moment observations

    rho_r=E[W(V_t) phi_r(y-X_t)],
    b_r=E[W(V_t)V_t phi_r(y-X_t)]/rho_r,
    C_r=E[W(V_t)(V_t-b_r)^2 phi_r(y-X_t)]/rho_r.              (NVC1.2)

All displayed moments are finite and rho_r>0. For sufficiently small epsilon
depending on R, with

    delta=epsilon^sigma<=t,       r=delta epsilon,

one has the pointwise bound

    C_r(t,y)>=c epsilon^2=c r^[2/(1+sigma)]                  (NVC1.3)

for EVERY y and every such t. The constant depends only on
sigma,lambda,Lambda,R,p,m (and a fixed upper bound for the time interval in
the elementary moment estimates), not on the past coefficient or the initial
law. No boundedness of V_(t-delta) is assumed.

If the initial phase lies in a fixed compact set, then on every compact
observation region with t bounded away from zero,

    E[W(V_t)V_t^2 phi_r(y-X_t)]/rho_r
                            <=C[1+log(1/r)]^2,              (NVC1.4)

and therefore the normalized weighted block matrix satisfies

    [[1,b_r],[b_r,b_r^2+C_r]]
       >= c r^[2/(1+sigma)]/[1+log(1/r)]^2 I.               (NVC1.5)

The exponent 2/(1+sigma) is strictly less than one in the stated range.

## NVC2. Conditional increment moments under a bounded-jump law

Write s=t-delta and

    Z=sup_(s<=u<=t)|V_u-V_s|,
    D=X_t-X_s-delta V_s.

Then |D|<=delta Z. The original stable-upper stopping-time maximal estimate
gives, conditionally on F_s,

    P(Z>a|F_s)<=min(1,C delta a^(-sigma)),
    E[Z^p|F_s]<=C delta^(p/sigma)=C epsilon^p,    p<sigma.    (NVC2.1)

The estimate follows by splitting jumps at a/2, paying the large-jump rate,
and applying the small-jump square-martingale maximal inequality; it remains
valid with the upper cutoff R.

For every fixed q>=2, bounded-jump martingale inequalities give

    E[Z^q|F_s]
       <=C_q[(delta int_(|w|<=R)w^2 Lambda|w|^(-1-sigma)dw)
                    ^(q/2)
             +delta int_(|w|<=R)|w|^q Lambda|w|^(-1-sigma)dw]
       <=C_(q,R) delta,                 delta<=1.            (NVC2.2)

This is the conditional Burkholder--Davis--Gundy/compensated-jump moment
estimate. Both integrals are finite. It applies to the increment martingale,
so no moment of V_s is required. We use it only for q=2m and q=p+2m.

## NVC3. Pointwise upper comparison with the ballistic parent weight

The algebraic velocity weight and polynomial observation kernel satisfy

    W(v+z)<=C_m W(v)(1+|z|)^(2m),
    phi_r(a-d)<=C_p phi_r(a)(1+|d|/r)^p.                    (NVC3.1)

These follow directly from
`1+u^2 <=2[1+(u+z)^2](1+z^2)` and its reversed form.
Since |D|/r<=Z/epsilon, (NVC2.1)--(NVC2.2) imply

    E[(1+Z)^(2m)(1+Z/epsilon)^p|F_s]
      <=C[1+E Z^(2m)+epsilon^(-p)E Z^p
                              +epsilon^(-p)E Z^(p+2m)]
      <=C[1+epsilon^(sigma-p)]<=C.                          (NVC3.2)

The inequality p<sigma is essential here. Consequently, pointwise in y,

    E[W(V_t)phi_r(y-X_t)|F_s]
       <=C W(V_s)phi_r(y-X_s-delta V_s).                    (NVC3.3)

Define the deterministic parent observation density

    Q_r(t,y)=E[W(V_s)phi_r(y-X_s-delta V_s)].

Then rho_r(t,y)<=C Q_r(t,y). The residual trajectory remains adapted; this
comparison uses its conditional moments, not independence or differentiability
with respect to selected marks.

## NVC4. A local selected jump supplies a quadratic lower bound

Take epsilon<=min(1,R/4), and select the fixed even original channel

    J_epsilon(w)=lambda |w|^(-1-sigma)
                     1_{2epsilon<|w|<3epsilon}.             (NVC4.1)

Its rate q_epsilon obeys q_epsilon delta=c_(sigma,lambda)>0, independent of
epsilon. Fix one small constant zeta in (0,1), chosen below. On [s,t],
suppress ONLY unselected residual jumps with |w|>zeta epsilon, retaining
the selected channel and all original jumps with |w|<=zeta epsilon. The
bounded likelihood is

    L=exp(int_s^t int_(|w|>zeta epsilon)(K_u-J_epsilon)dw du)
                  1_{no residual jump with |w|>zeta epsilon},
    0<=L<=exp(C zeta^(-sigma))=:L_* .                       (NVC4.2)

It has conditional mean one given F_s. The removed density is even, so the
truncation drift does not change. Under the changed law the selected channel
still has its deterministic compensator, while the small residual martingale
M has jump sizes at most zeta epsilon. OJS, applied conditionally on F_s,
preserves M after revealing the entire selected skeleton. Thus

    P_changed(sup_(s<=u<=t)|M_u-M_s|>epsilon/4
                                    |selected skeleton,F_s)
                       <=C zeta^(2-sigma).                 (NVC4.3)

Choose zeta once so that this is <=1/2. The likelihood bound L_* is then a
fixed constant independent of epsilon and of the initial state.

Fix ANY real b. Conditional on F_s, prescribe exactly one selected jump,
occurring in the first half of [s,t], and no other selected jump there. Choose
its sign to agree with V_s-b, using the positive sign if that difference is
zero. This is a choice measurable in F_s; the even channel itself has not
changed. The selected event has a fixed positive conditional probability
depending only on sigma,lambda. Multiplying by the conditional good-noise
probability in (NVC4.3) retains a fixed positive probability. No rare-event
probability is reduced by subtracting an unconditional noise estimate.

On this event,

    |V_t-b|>=|V_s-b|+7epsilon/4,
    sup_(s<=u<=t)|V_u-V_s|<=13epsilon/4,
    |X_t-X_s-delta V_s|<=13r/4.                             (NVC4.4)

The weight and kernel are therefore bounded below by fixed multiples of
their parent values, by the two-sided versions of (NVC3.1). Transferring back
through the bounded likelihood proves, conditionally on F_s,

    E[W(V_t)phi_r(y-X_t)(V_t-b)^2|F_s]
      >=c W(V_s)phi_r(y-X_s-delta V_s)
                                      [(V_s-b)^2+epsilon^2]. (NVC4.5)

The same constant works for all b and y. The event used to prove the lower
bound may depend on b and the known past; it need not be one simultaneous
steering event for all b.

Take expectations and put b=b_r(t,y). Dropping the nonnegative parent-square
term gives

    rho_r C_r>=c epsilon^2 Q_r>=c' epsilon^2 rho_r,

where the last step is (NVC3.3). This proves (NVC1.3) with no velocity-weight
mismatch. The earlier apparent mismatch disappears by taking the Schur
complement, i.e. the centered variance, before asking for a full Gram bound.

## NVC5. Bounded initial data pay the posterior mean through exponential tails

Assume now the initial phase is bounded. Since jumps are bounded by R, for
each fixed a>0 the even predictable generator applied to exp(+/-aV) is at
most a structural constant times that exponential:

    int_(|w|<=R)(cosh(aw)-1)Lambda|w|^(-1-sigma)dw<infinity.

Localization, the exponential test supermartingale, and Fatou therefore give

    sup_(0<=u<=T) E exp(a|V_u|)<=C_(a,R,T).                  (NVC5.1)

The conditional version is equally available, but the unconditional bound
suffices here. Compact containment of X and V supplies B<infinity such that

    inf_(0<=u<=T) P(|X_u|+|V_u|<=B)>=1/2.

For y in a fixed compact interval and 0<r<=1, on this event
`W(V_u)>=c_B` and `phi_r(y-X_u)>=c_B r^(p-1)`. Thus

    rho_r(u,y)>=c r^(p-1).                                 (NVC5.2)

On the other hand phi_r<=C/r and (NVC5.1) imply

    E[W(V_u)V_u^2 phi_r(y-X_u)1_(|V_u|>L)]
                                         <=C r^(-1)exp(-cL).

After division by (NVC5.2), choose
`L=C_0[1+log(1/r)]`, with C_0 fixed sufficiently large. The posterior tail
contributes at most a constant, while its complementary second moment is
at most L^2. This proves (NVC1.4).

The normalized Gram matrix in (NVC1.5) has determinant C_r and trace
`1+E[W V^2 phi_r]/rho_r`. For a positive 2 by 2 matrix, its smallest
eigenvalue is at least determinant/trace. Combining (NVC1.3)--(NVC1.4)
proves (NVC1.5).

## NVC6. The true current sources are bounded relative to weighted mass

For f_0=W and f_1=vW, the ratios |f_j''(v)|/W(v) are bounded. On bounded
increment ranges |w|<=R, W(v+theta w)<=C_R W(v), uniformly in theta in [-1,1].
The centered second difference and the finite stable second-moment integral
therefore give

    |L_K f_0(v)|+|L_K f_1(v)|<=C_R W(v).                   (NVC6.1)

Let nu(dt,dx)=dt E[W(V_t)delta_(X_t)(dx)], and let M be its unnormalized
weighted block moment matrix current. The exact conservative moment equations
on the time interior have the form

    Div M=G nu,                 |G|<=C_R.                   (NVC6.2)

This statement is valid even though conditional unweighted velocities need
not be bounded. Both tagged currents satisfy the same equation before
smoothing when their exact label is visible from (t,x). The bounded source
relative to WEIGHTED mass is stronger than merely bounding it relative to
the original unweighted spatial occupation.

After spatial convolution the positive matrix M_r has the lower bound

    M_r(t,y)>=c r^[2/(1+sigma)]/[1+log(1/r)]^2 rho_r(t,y) I  (NVC6.3)

on compact observation regions, and its row source is bounded by C_R rho_r.
All these are properties of actual convolved currents. Each color has its
own convolved matrix, so the shared-coefficient defect from TFS6/BTC remains.

## NVC7. Relevance to an original LSP failure law and exact remaining step

Starting with the original stable law, suppress all jumps |w|>R by the
bounded likelihood

    exp(int_0^T int_(|w|>R)K_t(w)dw dt)
                                  1_{no such jump on [0,T]}.

This preserves the initial tagged law, every almost-sure exact spatial-label
identity, and the small-jump lower bound. Restricting first to a bounded
initial phase event with both label masses positive is also legitimate,
because it belongs to F_0. Thus an LSP failure would yield an actual law to
which all of NVC1--6 applies. No global stable lower bound is used after the
truncation.

If needed, tagged topological full support survives this finite upper jump
cutoff: replace each of TFS's two steering marks by a finite packet of
nonzero marks of size <R, placed in a small window around its reference
time. Retain their fixed finite even channel, suppress other larger residual
jumps, and use OJS conditional small-noise control exactly as in TFS3. The
reference packet endpoint approaches the two-mark endpoint as the windows
shrink. Its probability is positive. This gives full support, not an endpoint
density claim.

Update on 2026-10-28: the averaged closing question has been answered
NEGATIVELY by `sublinear_observed_coercivity_free_law_obstruction.md` (SOC),
source `765f0b13ebfb46cf04fefff97ab0bd4f795ab44b`, with a separate successful
audit. Two mutually singular tagged free-transport populations can have full
phase support, zero relative current sources, and observed Gram coercivity
`c r^a I` for an arbitrarily small positive a. Thus averaged power coercivity
and bounded sources alone cannot force communication. The SOC law has K=0
and does not contradict the present stable-law estimates.

The remaining usable input is the stronger CONDITIONAL parent-to-child
quadratic production (NVC4.5), or the actual strictly positive quadratic jump
source in the next velocity-moment equation. SOC fails these: given its past,
the velocity never changes. A closing argument must retain this temporal
renewal information rather than only (NVC6.3). Ordinary CAO cannot be applied
with a scale-independent ellipticity constant, because the displayed lower
bound still tends to zero with r.

The condition 1<p<sigma is why this argument is presently one-dimensional
and restricted to sigma>1. In d dimensions, an integrable polynomial spatial
kernel with the required translation moment would need d<p<sigma. The
present calculation makes no claim for d>=2 or sigma<=1.
