# Actual terminal hidden-innovation instability under one common stable field

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: independent reconstruction of the same consequence recorded in
`lower_activity_common_field_pointwise_information_separation.md` (CIS),
git blob `0c78d71ddbe659a3816aba7415184088446fd7b1`. I read that source
after deriving the argument below and found NO_GAP_FOUND in CIS1--7;
the proofs agree. This is one shared diagnostic, not an additional gate.
It uses JFG and the audited TGI selected-clock identities. The source
times below concentrate at ONE terminal time.
They are not the fixed occupation-source experiment required by TGI.

## TTI1. Keep the actual JFG law and its field fixed

Use JFG's one existing real kinetic law and its one common deterministic
state field, with fixed stable lower and upper bounds, terminal T, and
a Borel circle-valued map b satisfying

    exp(i V_T)=b(X_T) almost surely.                   (TTI1)

Neither the field nor this terminal time changes with an information
label or with the scale index below.

Take any r_j decreasing to zero and a_j decreasing to zero, and set

    h_j=a_j r_j^sigma, s_j=T-h_j.

Restrict to large j so s_j>=0. The source is the actual state at the
DETERMINISTIC time s_j; its full incoming state is retained. This
source time changes with j, unlike the fixed positive-mass
occupation-source measure in TGI.

Because JFG has a global stable lower bound, one may select the
UNTRUNCATED finite Gaussian channel

    J_r(w)=kappa r^(-sigma) gamma_(r^2)(w)

with sufficiently small structural kappa. Its density is bounded
above by one half of the actual stable lower floor, since
sup_z gamma_1(z)|z|^(1+sigma)<infinity. Thin the original jumps with
fresh marks as in TGI1. The selected marked clock is Poisson with
deterministic rate kappa r^(-sigma), and the actual remainder retains
both a stable upper bound and a positive stable lower floor.

Condition on exactly one selected jump in each of

    (s+h/8,s+h/4], (s+3h/4,s+7h/8],

and no other selected jump in (s,T]. The event has probability

    exp(-kappa a)(kappa a/8)^2>0

conditional on EVERY source history. Thus the source marginal is
unchanged. Its rarity as a decreases is recorded explicitly; it is
not used to tilt the source distribution.

## TTI2. Exact hidden Gaussian coordinate and remainder bound

Write W_i=r G_i for the two selected marks, with G_1,G_2 independent
standard Gaussians. Let

    theta_i=(T-tau_i)/h,
    e=(theta_1,theta_2)/sqrt(theta_1^2+theta_2^2),
    A=e_1 G_1+e_2 G_2,
    B=-e_2 G_1+e_1 G_2,
    c_theta=e_1-e_2.

The separated time bands imply c_theta>=c_*>0. Under the conditioned
experiment, B is EXACTLY standard normal and independent of

    L=(s,X_s,V_s,theta_1,theta_2,A).

The complete source history may replace the displayed phase state in
this label, as in CIS. The selected Poisson clock is independent of
that past, and the remainder estimates hold conditional on it, so
every proof below remains valid with that stronger retained label.

No radial truncation error is needed in this global-floor example.
The hidden innovation and the label use the same orthogonal
coordinates as TGI.

Let M be the actual velocity with the selected jumps removed.
The conditional-compensator argument TGI2 applies to this finite
Gaussian channel as well. After retaining the complete selected
clock and source history,

    P(sup_(0<=u<=h)|M_(s+u)-M_s|>z)
        <=min(1,C h z^(-sigma)).                     (TTI2)

This is the actual future remainder; it is not independently replaced.
Averaging over omitted source information preserves the bound.
In particular (M_T-M_s)/r tends to zero in probability as a tends
to zero, even under the selected-clock event.

## TTI3. The terminal graph decodes the hidden scalar

Let Arg take values in [-pi,pi), and define the Borel real lift

    Lift(v,zeta)=v+Arg(exp(-i v)zeta),  |zeta|=1.

If |V_T-V_s|<pi, then TTI1 gives Lift(V_s,b(X_T))=V_T.
The exact velocity decomposition is

    V_T-V_s=r[(e_1+e_2)A+c_theta B]+M_T-M_s.          (TTI3)

The selected Gaussian vector is tight, r tends to zero, and TTI2
controls the remainder. Therefore this correct-branch event has
probability tending to one.

Define the endpoint-and-label estimator

    Bhat(L,X_T)=
      [Lift(V_s,b(X_T))-V_s-r(e_1+e_2)A]/(r c_theta).

It is Borel and tests neither an unobserved terminal velocity nor
carrier membership. On the correct branch,

    Bhat-B=(M_T-M_s)/(r c_theta).

Consequently Bhat-B tends to zero in probability. For every fixed
integer m, quantize the standard Gaussian B into m equal-probability
intervals. The conditional entropy of this quantizer given L is
exactly log m, and the estimator's quantization error tends to zero.
The finite-alphabet entropy bound and conditional data processing
therefore imply

    I(B_j;X_T | L_j) ->infinity.                       (TTI4)

No differential entropy or endpoint density is used. TTI1 holds
almost surely under the original law, hence also after each of
the positive-probability clock conditionings, however small those
probabilities are.

## TTI4. Independent observation destroys that information at a vanishing scale

The kinetic position identity is exact:

    X_T=y0(L)+R,
    y0(L)=X_s+h V_s+h r sqrt(theta_1^2+theta_2^2) A,
    R=integral_0^h[M_(s+u)-M_s]du.

Thus TTI2 gives

    P(|R|/(h r)>z | complete selected clock, source)
        <=min(1,C a z^(-sigma)).

Add an independent standard real Cauchy C and observe

    Y^delta=X_T+delta h r C.

The same shift-KL and mixture argument as TGI8, applied to this
actual experiment, gives

    I(B;Y^delta | L)<=C_sigma a delta^(-sigma).        (TTI5)

Explicitly, conditional on the actual remainder R, compare the
shifted Cauchy observation to the Cauchy centered at the known
y0(L). Its KL is at most C log(1+|R/(delta h r)|^2).
The mixture/data-processing inequality and integration of the
displayed remainder tail yield TTI5; sigma<2 makes the resulting
integral finite. No replacement of the actual remainder law occurs.

For example delta_j=a_j^(1/(2sigma)) tends to zero and gives

    I(B_j;Y_j^(delta_j)|L_j)<=C_sigma sqrt(a_j)->0,

simultaneously with the raw divergence TTI4.

## Exact diagnostic boundary

This is an actual common-field, lower-active example where exact
terminal position recovers a hidden Gaussian innovation, yet a
vanishing independent observation noise removes that information.
It rules out a general raw/noisy information-stability principle
uniform over arbitrary deterministic sources approaching a special
terminal time, even with the same retained incoming state, selected
times, and Gaussian spatial-sum label.

It DOES NOT realize the original TGI occupation-source experiment.
Here s_j=T-h_j concentrates at T and varies with j. The terminal
graph is available at that one time only, not at a positive-measure
set of source and receiving times. There is no fixed positive-mass
spacetime carrier, no Borel-return assertion, and no counterexample
to the authoritative Holder estimate.

To address the unresolved target route, one must still use the
fixed occupation-source chronology or prove an information statement
that explicitly exploits it. JFG/TTI show why lower stable activity,
a common field, and the retained source/clock label alone are not
sufficient for a general terminal information bound.

