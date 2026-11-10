# Curvature-adapted safe resets and quantitative accepted velocity volume

Date: 2026-11-10 UTC. Authors: /root and /root/old_prior_current.
Abbreviation: **CAV**.
Status: new auxiliary native and geometric lemma; independent audit requested.
Version 2 adds an explicit fixed Lévy-normalization convention. Version 1,
blob d8cf3a20fc9aec359b34244e76e67cdf4679f805, is preserved at
../versions/curvature_adapted_safe_resets_and_accepted_velocity_volume_v1.md.

A tolerance proportional to the native raw absolute curvature can be
absorbed directly into the original folded loss. This gives safe finite
resets with no additional native error. A separate rearrangement argument
bounds the Lebesgue volume of their accepted velocities. On specified
interior, branch-separated senders it yields a conditional receiver
density cap independent of the field's small amplitude and of its
classical derivatives.

The cap deteriorates with the reset rate. It is not a uniform broad
product minorization, and it is not a covariance bound for the actual
phase occupation.

## 1. An elementary velocity-sublevel volume lemma

Let W be a bounded classical velocity function, fix an incoming v,
and write

    A(v)=int |W(v+w)+W(v-w)-2W(v)| |w|^(-d-sigma)dw,

with 0<sigma<2. This displayed A and the exact constants in CAV1 use
unnormalized Lebesgue density |w|^(-d-sigma). If the native convention is
nu(dw)=c_nu |w|^(-d-sigma)dw, then A=A_W/c_nu when applying CAV1.
All subsequent structural inequalities absorb this fixed positive factor;
the adaptive tolerance in the actual-law section is defined using the
native A_W itself. In the final cosine calibration, A_W and kappa use
the SAME native normalization, so A_W(0)=2kappa times its amplitude.

For r>0 and delta>0 define

    E_delta={w in B_r:
                 W(v+w)<=W(v)+delta},
    e=|E_delta|.

Let omega_d be the volume of the unit ball. Then

    e >= (omega_d/2)
        [r^(-sigma)+sigma A(v)/(2d omega_d delta)]^(-d/sigma).
                                                               (CAV1)

The same assertion holds for the superlevel set
W(v+w)>=W(v)-delta, by replacing W with -W.

### Proof

Outside E_delta union (-E_delta), both receiving values exceed
W(v)+delta. Their centered second difference is therefore greater
than 2delta. Consequently

    A(v)>=2delta
       int_(B_r \ (E_delta union -E_delta))
                         |w|^(-d-sigma)dw.                    (CAV2)

The excluded set has volume at most 2e. For a radially decreasing
weight, removing a centered ball of that volume minimizes the
remaining integral. If 2e<=omega_d r^d, put
s=(2e/omega_d)^(1/d). Rearrangement gives

    A(v)/(2delta)
       >= (d omega_d/sigma)[s^(-sigma)-r^(-sigma)].

Solving for e proves CAV1. If 2e is larger than the full ball
volume, CAV1 follows immediately because its right-hand side is
at most omega_d r^d/2.

No derivative norm enters this argument. The whole original
absolute curvature is used, although only its contribution on
B_r is needed in CAV2.

### The zero-curvature case

If A(v)=0, the centered difference is zero for almost every w,
and continuity makes it zero on every nonzero mark. At least one
of W(v+w),W(v-w) is then at most W(v). Thus

    |{w in B_r: W(v+w)<=W(v)}| >= |B_r|/2,                    (CAV3)

and likewise for the opposite inequality. This handles the
adaptive tolerance delta=0 at A=0 directly; an artificial positive
regularizer is not needed for this local volume statement.
A bounded function can have A(v)=0 at one incoming point without
being constant; an odd perturbation about that point is an example.

## 2. Use the actual raw branch, including the cusp

Return to the raw fold H=min(W,1-W). The safe PFA filter accepts y
when

    (W_v-1/2)(W_y-1/2)>=0,
    H_y<=H_v+delta.                                         (CAV4)

If W_v<1/2, its accepted set is exactly the sublevel set

    W_y<=W_v+delta_eff,
    delta_eff=min(delta,1/2-W_v).

If W_v>1/2, it is exactly the superlevel set
W_y>=W_v-delta_eff with delta_eff=min(delta,W_v-1/2).
The equalities at the branch endpoint are allowed.

At W_v=1/2, every receiver is accepted: H_y<=1/2 and the branch
product is zero. This case is handled separately rather than
dividing by its zero branch gap.

For an incoming velocity admitting the symmetric receiver ball
B_r(v), CAV1 therefore gives the exact off-cusp lower bound with
delta_eff in place of delta. The branch condition is not silently
discarded.

For A(v)>0 choose the curvature-adapted tolerance

    delta(v)=c A(v)/M,                                      (CAV5)

where M>0 is a finite rate and c>0 will be fixed structurally.
Writing gap(v)=|W_v-1/2|, the off-cusp bound becomes

    |accepted receivers in B_r(v)|
       >= c_(d,sigma)
        [r^(-sigma)+C_(d,sigma)
                 max{M/c,A(v)/gap(v)}]^(-d/sigma).           (CAV6)

In particular, if

    A(v)<=M gap(v)/c,                                       (CAV7)

the bound is structural:

    |accepted receivers in B_r(v)|
        >= c_(d,sigma)
                [r^(-sigma)+C_(d,sigma)M/c]^(-d/sigma).
                                                               (CAV8)

At A=0 use delta=0 and CAV3; the correct branch is automatic
for the chosen sublevel or superlevel set. At the exact fold
cusp the full receiver is accepted, as already noted.

The high-curvature/near-cusp factor A/gap in CAV6 is real. CAV8
must not be claimed at every noncusp sender without CAV7.

## 3. A normalized receiver density cap

Let the fixed reset density rho_R be supported in B_R. Suppose
the incoming v satisfies B_r(v) subset B_R, and

    rho_R>=rho_* >0 on B_r(v),
    rho_R<=rho^* on B_R.

Normalize rho_R on the actual accepted set. If p_delta is its
acceptance probability, then

    p_delta>=rho_* |accepted receivers in B_r(v)|.

Under CAV7, its normalized density is therefore at most

    K_(M,r,rho)
      =C_(d,sigma)(rho^*/rho_*)
          [r^(-sigma)+C_(d,sigma)M/c]^(d/sigma).             (CAV9)

For a uniform receiver on B_R the ratio rho^*/rho_* is one.
The sender condition |v|<=R-r then supplies the required symmetric
ball. For a smooth positive receiver, a uniform lower bound must
be supplied on the specified interior balls; positivity alone
without a fixed interior margin is not a quantitative bound.

The cap is independent of alpha, the overall amplitude of W,
and its individual classical derivative norms. It depends on
the prescribed rate M, receiver geometry and branch/curvature
conditions. The full noncusp formula uses the extra A/gap term
from CAV6.

Every conditional mixture of normalized receivers satisfying
the SAME cap K still has density at most K. Thus CAV9 survives
conditioning on coarser retained information, or mixing incoming
states, provided the mixture is restricted to the stated good
senders. It does not identify such a mixture with the phase law
at a later positive age.

## 4. Quantitative nonconcentration and covariance

A probability density p supported in B_R and bounded by K obeys

    P(Y in A)<=K |A|

for every measurable velocity set A. In particular,

    sup_a P(|Y-a|<=s)<=K omega_d s^d.                        (CAV10)

It also has a quantitative covariance bound. Its covariance
Sigma is positive definite, since an absolutely continuous
probability cannot be supported on a proper affine hyperplane.
Chebyshev gives

    P((Y-EY)^T Sigma^(-1)(Y-EY)<=2d)>=1/2.

That ellipsoid has volume
omega_d (2d)^(d/2) sqrt(det Sigma), so

    det Sigma
      >= [4 K^2 omega_d^2 (2d)^d]^(-1).                     (CAV11)

Since every covariance eigenvalue is at most 4R^2,

    lambda_min(Sigma)
       >= c_d K^(-2) R^(-2d+2).                            (CAV12)

The same directional conclusion follows directly by bounding
the mass of any thin slab. It is a statement for the accepted
receiving velocity, including its conditional mixtures just
described.

For CAV9 at fixed interior geometry and large M, this gives

    det Sigma >= c M^(-2d/sigma),
    lambda_min(Sigma)>=c_R M^(-2d/sigma).                   (CAV13)

These are quantitative lower bounds, but they decrease as M
increases. They do not assert a positive variance independent
of a growing reset rate.

## 5. The adapted tolerance is absorbed on its own actual law

Use the exact CPB classical field and one controlled even RRP
base with folded coercivity c_lambda=lambda/8. Reserve a fixed
bounded receiving ball B_R. At fixed alpha,j and finite M,
form either PFA's normalized or unnormalized finite reset using
CAV4 and CAV5, with delta=0 at A_W=0.

Choose

    0<c<c_lambda/4.

The PFA raw identity remains valid pointwise for this state-dependent
tolerance:

    JH + J|Delta W| <= 2 delta rate(J)
                     <=2c A_W.                            (CAV14)

The normalized kernel is Borel. At an interior sender it has
positive accepted mass even when A_W=0, by CAV3. At a zero-mass
state outside that scope it is defined to be zero, as in PFA.
Its rate is always at most M.

Finite interlacing constructs an actual common law at each
fixed finite M. It uses the same raw field and no unobserved
tag. Every receiver remains in B_R. PFA's complete even base
driver and last-reset identity therefore give maximal beta
moments and true-overshoot estimates uniform in M.

Now combine CAV14 directly with the base folded inequality:

    (T+L_base+J)H
       <=h_j+eta(t)
          -(c_lambda-2c) A_W-J|Delta W|.                    (CAV15)

Thus the new increasing folded clock has

    dK>= (c_lambda-2c) A_W dt+J|Delta W|dt,                 (CAV16)

with NO additional deterministic forcing delta M.
Equivalently subtract the literal JH drift from the base
clock; CAV14 and its remaining coercivity show the resulting
clock is increasing.

Taking expectation with the same true terminal overshoot gives

    E K_T<=C_(T,R) alpha+o_j(1),                            (CAV17)

uniformly in finite M. The original pointwise equation pays
|T W|, the even base pays its own collision term, and CAV16
pays the added raw drift. PFA's two clipping identities and
bounded-square calculation then prove

    sup_t E|F_t-I|+E TV(B^F)+E[M^F]_T
      +E int (A_W+A_f+|T W|+|L_base W|)dt
      +E int J|Delta W|dt
          <=C_(T,R) alpha+o_j(1).                          (CAV18)

This is on the NEW adaptive-reset law. All later base jumps,
all accepted resets and every true exiting receiver are retained.
No likelihood or pointwise bound for a copied receiver is used.

The unfiltered small even product source still reserved inside
the base gives PFA12 on this law. Its unweighted spatial
consequence remains the separately proved rate

    E int |theta_r(t,X_t)-I|dt
       <=C_(T,R) alpha^(beta/(m+beta))+o_j(1).               (CAV19)

A linear spatial rate is not inferred.

The native order is unchanged: fix alpha, its finite M and
the bounded receiver geometry, then remove the classical and
true-exit errors. Uniformity of the displayed estimates permits
a later finite choice M=M(alpha). It does not construct an
infinite-rate limit or a limiting common row automatically.

## 6. Exact cost of excluding high curvature and the cusp region

For clarity fix 0<g_0<=1/4 and an interior margin r_0>0.
Consider good live senders satisfying

    |V|<=R-r_0,
    |W-1/2|>=g_0,
    A_W<=M g_0/c.                                         (CAV20)

For these senders CAV7 holds and the density cap CAV9 has
fixed interior constants.

On the adaptive law, CAV18 gives the integrated time bounds

    E int 1_{|W-1/2|<g_0} dt <= C alpha+o_j(1),
    E int 1_{A_W>M g_0/c} dt
                 <= C c alpha/(M g_0)+o_j(1),              (CAV21)

on the live interval. The first follows because the clipped
field then lies in [1/4,3/4], so its distance to either bit
is at least 1/4. The second is Markov's inequality against
the paid raw curvature.

At reset intensity at most M, the corresponding expected
bad-event count costs are at most

    C M alpha   and   C alpha,                             (CAV22)

after the fixed-parameter classical limit. The first cannot
be discarded absolutely on a diagonal with M alpha unbounded.
One can instead define the fast channel to be zero on those
bad senders; CAV14--18 still hold, but the actual active clock
then has that restriction and cannot be declared constantly M.

The velocity boundary is a SEPARATE exception. PFA's moment
bound does not imply that every sender stays a fixed distance
inside the receiving ball. This note supplies no uniform
bound for the rate of that boundary exception. The estimates
above must retain the prescribed interior restriction.

## 7. Calibration and the limits of the new gain

Apply CAV5 to PFA's exact original-PDE cosine field

    W_alpha(t,v)
       =2alpha^2-alpha^2 exp(kappa(t-T)) cos v

in d=sigma=1. At v=0 its raw absolute curvature is

    A_W(0)=2kappa alpha^2 exp(kappa(t-T)).

The adaptive filter therefore reads exactly

    1-cos y<=2c kappa/M.

For the fixed receiver on [-1,1] and large M, its accepted
radius is comparable to M^(-1/2), and its normalized variance
is comparable to M^(-1). Thus at FIXED M it no longer collapses
as alpha tends to zero merely because the field amplitude is
small. As M grows it still collapses. This is consistent with
CAV13 and with the uniform native work CAV18.

A receiver density cap, even with a covariance lower bound,
also does not imply a shared positive product component for
two different conditional receivers. Two disjoint subsets
of positive volume can support bounded densities with
positive covariance. The cap is an upper density estimate;
it does not give a lower density on a fixed common set.

Finally, CAV11--13 concern the instantaneous accepted source.
They are not lower bounds for the conditional covariance
of the current phase occupation given (t,X). Transport and
later jumps remain in that latter conditional law. A
source-to-occupation comparison would have to be proved
on the same actual population.

## 8. Exact evidence and continuation point

- CPB, classical_prelimit_common_folded_transport_bridge.md,
  9c264371414cff9e6206dfe9c9abb6c36147c00d:
  pointwise original equation and actual folded coercivity.
- RRP v2, pointwise_folded_comparison_uniform_row_perturbations.md,
  af4902ae2fb3a7182a5275638cf8fa503bb8298c;
  matching independent audit
  2bc2ff726f8528f99720c5a74737627548100c76.
- PFA v2, pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  36da1038718b26d65ff5dad1977973196bf6fbf5;
  matching independent audit
  86d374c3cfbb9d0d9a2f898f46af47c1a2add81b.
  Its exact raw identity, bounded-receiver driver argument,
  clipping and cosine calibration are the inherited inputs.

The rearrangement bound CAV1, its zero-curvature case, the
explicit conditional density/covariance consequence, and
the absorbed state-dependent tolerance are the present
extension. The good-source restrictions and their exact
native costs have been retained rather than converted
into an unconditional broad reset.

A next use must either control the velocity-boundary and
source-to-occupation interfaces, or use the conditional cap
in an identity that already retains those restrictions.
No copied-current estimate or target resolution is claimed.

Written and preserved through the functioning GitHub connector
during the local executor outage. No local numerical execution
is claimed.
