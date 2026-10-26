# Actual branchwise current bounds and the reveal-defect boundary they leave

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: complete auxiliary derivation, author checked; separate review
requested. This derives a genuine small branchwise current estimate and
an exact actual-time reveal balance. It explains why that estimate alone
does not contradict EBG's positive mixed-population boundary gap.

Inputs read: `near_extremal_entropy_boundary_gap_20261026b.md` (EBG),
hash `f6936c1532288f2f5ee5a8e4830979e04d048ea3`;
`constant_initial_color_positive_current_bound_20261026b.md` (CIC),
hash `826878cff0d1f02d94e7feb541be68d03bc4fb18`; and PRO1/PRO5 in
`passive_prior_reveal_and_rare_label_obstruction_20261026b.md`, local
hash `685c4d326f9653e11df9bfd1646c4dcc7c7331da`. The localized actual
identity is LUC at `e0123876ccc4c6439038930739f4d0b5b178e521`, previously
reconstructed by this author. EBG's boundary lower bound is used as an
input and is being audited separately by `/root/alternative_analysis`.

Provenance: `/root` posed the branchwise-CIC/EBG question. This author
derived the reveal-current and rectangle cancellation; the parent
independently obtained the same algebra and supplied matching suggested
quantitative bounds. PRO1 already supplies the fixed-channel reveal
derivative identity. The parent also identified the stronger uniform
SIGNED branch consequence of the branchwise LUC identities, recorded
in ARE4 below. The contribution here is to keep ONE fixed initial
branch partition along the actual continued populations, including its
copied insertion and true physical-time/BV balance. No blind independent
method claim is intended. The parent's separate review also supplied the
absolute-current consequence (ARE4.2b) and the integrated-current
notation clarification.

## ARE1. The actual fixed partition and normalized entropies

Use EBG/LUC's continued phase, reset color b_t, and equiprobable initial
label I in {0,1}. Both branches use the same physical time and retain
full phase mass after exit. Let P_t^i be the actual unconditional latent
law conditional only on the INITIAL label I=i. The weights w_i=1/2
are fixed for all t; there is no survival normalization and no freshly
resampled partition at later times.

Write

    delta_i=E[|b_0-i| | I=i]+Te,
    delta=sum_i w_i delta_i.

NCL implies, uniformly in 0<=t<=T,

    E_i|b_t-i|<=delta_i,
    Var_i(b_t)<=E_i|b_t-i|^2<=delta_i,
    E_i int_0^T Gamma_b dt<=8delta_i.             (ARE1.1)

Normalize the fixed log-amplitude average to mass one, as EBG does.
For each positive copied horizon define

    u_i(t,h)=E_copy average_a R(P_t^i,b_t;aC_h),
    v(t,h)=sum_i w_i u_i(t,h),
    u(t,h)=E_copy average_a R(P_t,b_t;aC_h),
    D(t,h)=v(t,h)-u(t,h).

Here P_t is the original MIXTURE law, and both observations see phase
plus independent Gaussian noise. v additionally reveals the initial
branch I. Exact conditional variance gives D>=0.

Conditional color comparison with the constant i yields

    |u_i(t,h)-i|<=2E_i|b_t-i|,
    |v(t,h)-E I|<=2delta.                         (ARE1.2)

This is uniform down to arbitrarily small h; it is not a derivative
estimate. For the hypothetical constant color I on the same phase law,
its reveal defect is E Var(I|observation). Replacing I by b changes this
defect by at most 4delta. Thus revealing I can have an order-one
information effect even when every within-branch variance is small.

## ARE2. A genuine all-dimensional branchwise CIC bound

At a fixed branch prior, covariance and passive current, let m be the
PRE-posterior and let J be the current phase displacement. Using the
same independent observation Gaussian before and after the displacement,
the exact identity is

    T_i=E_i(b-m(O))^2-E_i(b-m(O+J))^2.

Hence (T_i)_+<=E_i Var(b|O)<=Var_i(b). No independence of J from the
hidden state or color is assumed.

For a directional centered stable-clock current, Gaussian L1 Taylor
bounds give |T_i|<=C min(1,q/A_h(theta)). Indeed both the state-density
increment and the attached-colored-density increment have L1 norm
O(q ell); the attached label is held fixed when differentiating the
translated Gaussian, so no label derivative is needed. The perspective
first variation is bounded by these L1 norms. Its large-current bound
is universal. Here ell=(2aA_h(theta))^(-1).

Combining the two bounds and splitting at q=A_h(theta)Var_i(b),

    int_0^infinity (T_i)_+ nu(dq)
             <=C A_h(theta)^(-alpha)Var_i(b)^(1-alpha).

SCM's uniform directional inverse moment gives
E_copy A_h(theta)^(-alpha)<=C/h. After directions, amplitude, physical
time, and h_0<=h<=1 are integrated, (ARE1.1) and Jensen yield

    sum_i w_i int_0^T dt E_copy average_a
       int_(h_0)^1 dh int_S m(dtheta)int nu(dq)(T_i)_+
       <=C T log(1/h_0) sum_i w_i delta_i^(1-alpha)
       <=C T log(1/h_0) delta^(1-alpha).             (ARE2.1)

This extends CIC's mechanism to every velocity dimension and applies
directly to the actual NCL continued branches. It uses their small
within-branch variance, not an unjustified constant-color claim for the
mixed population.

The nonnegative Gaussian insertion loss L_i has a still better
branchwise bound. At each physical time, the all-dimensional fixed-prior
AVI estimate integrates ALL h>0 and ALL current sizes at cost
C Var_i(b_t). Therefore

    sum_i w_i int_0^T dt E_copy average_a
        int_0^infinity dh int_S m(dtheta)int nu(dq)L_i
                                                   <=C T delta. (ARE2.2)

For the complete passive residual P_i=T_i+L_i, these give

    int_rectangle sum_i w_i (P_i)_+
       <=C T log(1/h_0)delta^(1-alpha)+C T delta.     (ARE2.3)

The positive part can be taken before the copy/current average. All
current sizes are retained. This is a real small upper estimate, but
only for the revealed branches and only above a positive h_0 for its
first-variation portion.

## ARE3. Exact reveal relation INCLUDING the copied insertion

Work first at one fixed actual pre-prior and one fixed covariance C.
Let d_C be its UNAVERAGED reveal defect

    d_C=sum_i w_i R_i(C)-R(C)>=0.

Run each branch's actual passive endpoint channel, retaining b_pre
and preserving I. Under the infinitesimal Poisson mixture parameter,
let d_dot_pass be the first variation of this reveal defect. PRO1's
exact differentiation gives

    T_mix=sum_i w_i T_i-d_dot_pass.                 (ARE3.1)

Now set C'=C+q e_theta e_theta^T, with the common amplitude included
in the entropy arguments. The insertion losses satisfy a SECOND exact
relation,

    L_mix=sum_i w_i L_i-[d_C-d_(C')].                (ARE3.2)

Consequently

    P_mix=sum_i w_i P_i-R_D,
    R_D=d_dot_pass+d_C-d_(C').                     (ARE3.3)

The last two terms are minus the copied covariance generator's
per-channel change of the reveal defect. Omitting them would mistake a
channel-mixture derivative for a copied-h derivative. They are retained
here with their exact sign.

In the evolution identities and rectangle formulas that follow, P_mix,
P_i and R_D denote these quantities AFTER integration over all theta,q,
the independent copied covariance, and the normalized amplitude average.
Whenever a positive part or absolute value is explicitly placed INSIDE
those integrations, it instead refers to the raw per-channel quantity.

The fixed initial I partition is crucial. Because its weights and
meaning persist along the actual process, it has a genuine physical
reveal balance, unlike rebuilding a fresh ordered pair at each time in
PRO5. Let E_mix and E_rev denote LUC's signed paid-error measures for
the mixed law and the weighted sum of its branch laws. Then

    (partial_t-partial_h)u=P_mix+E_mix,
    (partial_t-partial_h)v=sum_i w_i P_i+E_rev,
    (partial_t-partial_h)D=R_D+E_rev-E_mix.          (ARE3.4)

These are distributional/BV identities on positive-h rectangles,
including the actual nonjump reset atoms. The comoving transport
cancellation is common to both populations. The same original energy
and deficit bounds, followed by weighted Cauchy--Schwarz, give

    ||E_mix||TV+||E_rev||TV
                             <=C sqrt(T delta)+C delta. (ARE3.5)

The constants use copied upper horizon one. Thus the reveal defect
DOES telescope on these actual populations, but its boundary cannot be
discarded because the defect itself is nonnegative.

## ARE4. The reveal boundary carries EBG's order-T gap

For any entropy field f define its complete rectangle boundary by

    B_f(h_0)=int_(h_0)^1[f(T,h)-f(0,h)]dh
                 +int_0^T[f(t,h_0)-f(t,1)]dt.

The pointwise identity D=v-u gives EXACTLY

    B_D(h_0)=B_v(h_0)-B_u(h_0).                    (ARE4.1)

By (ARE1.2),

    |B_v(h_0)|<=4delta[(1-h_0)+T].                 (ARE4.2)

There is a constructive bound stronger than CIC for the COMPLETE SIGNED
revealed expression. Its own actual LUC balance gives

    P_rev(h_0):=sum_i w_i int_rectangle P_i
                         =B_v(h_0)-int_rectangle E_rev,
    |P_rev(h_0)|<=C sqrt(T delta)+C delta,          (ARE4.2a)

UNIFORMLY as h_0 decreases to zero. For a general upper copied horizon
H the explicit bound is
C delta[(H-h_0)+T]+C sqrt(H T delta)+C H delta. Each branch's zero-noise
Gaussian trace exists by the same bounded-label approximation argument,
so B_v has a limit; E_rev has finite total variation down to h=0.
Consequently P_rev has a finite signed limit as well. Its insertion
portion has the nonnegative all-h bound CT delta in ARE2.2. Subtracting
that portion also gives a uniformly small SIGNED integral and finite
signed limit for the revealed passive first variation itself.

This assertion first concerns the signed complete integral (or its
signed first-variation portion), not its pointwise positive or absolute
parts. Combining it with the positive-part bound gives a further ACTUAL
absolute estimate. Indeed |x|=2x_+-x yields

    sum_i w_i int_rectangle |P_i|
       <=2 sum_i w_i int_rectangle (P_i)_+ +|P_rev(h_0)|
       <=C T log(1/h_0)delta^(1-alpha)
                              +C sqrt(T delta)+C delta. (ARE4.2b)

The positive and absolute values here are taken before copy/current
averaging. Since T_i=P_i-L_i and L_i>=0 has the all-h bound CT delta,
the SAME displayed upper bound holds for sum_i w_i int|T_i|, after
changing C and using T<=1. This absolute consequence uses both CIC's
positive estimate and the actual signed LUC identity; CIC alone did not
bound absolute values. No absolute estimate uniform as h_0->0 follows
from (ARE4.2b). Microscopic positive and negative currents may still
cancel in the finite signed limit.

Therefore, whenever a finite-h_0 mixed boundary gap has been established,
the reveal boundary is negative by essentially the SAME amount. In
particular, if B_u(h_0)>=cT-err, then

    B_D(h_0)<=-cT+err+4delta[(1-h_0)+T].           (ARE4.3)

Integrating (ARE3.4) gives

    int P_mix=sum_i w_i int P_i-B_D+int(E_rev-E_mix). (ARE4.4)

Thus (ARE2.3) does not upper-bound the mixed residual by a small number:
it still contains -B_D, which (ARE4.3) makes positive of order T.
Substituting B_D=B_v-B_u into (ARE4.4) and then the revealed balance
recovers exactly the original mixed LUC identity. There is no extra
inequality or contradiction left after this substitution.

Equivalently the actual reveal residual must have substantial NEGATIVE
production whenever EBG has its positive boundary gap:

    -int R_D >= cT-err-C sqrt(T delta)-C delta,

using (ARE3.4), (ARE4.2), and (ARE3.5). Its negative-part integral is
at least this quantity. This is an exact actual-evolution consequence,
not merely the frozen-prior counterexample from PRO2/PRO6.

The idealized algebra is especially transparent when b=I exactly on
each branch: v=E I, every branch T_i and L_i vanish, and

    D=E I-u,    P_mix=-R_D.

This identity is valid for such passive labels on arbitrary phase
evolutions. It is NOT an assertion that a zero-deficit opposite-color
configuration is realizable by the target PDE. It shows what the reveal
term does and why its size is not paid by within-branch variance alone.

## ARE5. A separate finite-h_0 choice problem remains

EBG gives a limit as h_0 decreases to zero. Define the actual trace
error

    zeta(h_0)=int_0^T[u(t,0)-u(t,h_0)]dt>=0.

Gaussian data processing gives its sign and NCL/LUC trace convergence
gives zeta(h_0)->0 for each individual evolution. Boundedness of u yields

    B_u(h_0)>=B_u(0)-h_0-zeta(h_0).                (ARE5.1)

The present inputs supply no structural rate for zeta in terms of
delta and the initial spatial scale. In particular choosing
h_0=exp(-delta^(-beta)), 0<beta<1-alpha, makes (ARE2.1) small through
delta^(1-alpha-beta), but does NOT ensure that zeta(h_0) is small.
An individual trace threshold could be much smaller. Selecting that
threshold first and then declaring its CIC logarithm affordable would
be circular without another uniform estimate.

Within-branch variance by itself cannot provide such a Gaussian trace
rate. As a static benchmark, take two deterministic distinct phase
points with velocity separation epsilon, labels approximately 0 and 1,
and no within-branch variance. At every fixed h_0>0 the copied inverse
moment bounds make their smoothed mixed information tend to zero as
epsilon tends to zero, while the zero-noise observation still determines
the label exactly. This benchmark concerns the available prior data;
it is not a bounded-source target solution or a counterexample to a
possible additional actual-evolution estimate.

Even if a structural trace threshold were supplied and the finite-h_0
boundary gap established, the EXACT cancellation in ARE4 would remain.
Thus there are two separate obligations: making a finite-h_0 trace choice
uniform, and controlling the signed reveal residual on the evolving
mixed populations. Solving only the first does not make branchwise CIC
close EBG.

## ARE6. Supported conclusion and next mathematical obligation

The positive results are the all-dimensional positive-current bound
C T log(1/h_0)delta^(1-alpha)+C T delta, the all-h insertion payment,
and the stronger actual SIGNED revealed bound
C sqrt(T delta)+C delta uniformly in h_0, with a finite signed limit.
Together they also give the actual ABSOLUTE finite-h_0 bound
C T log(1/h_0)delta^(1-alpha)+C sqrt(T delta)+C delta.
The exact physical reveal identity shows
where its missing mixed-population contribution goes: the reveal-defect
boundary carries the order-T entropy gap, up to the already paid errors.

No monotone upper domination by revealed branches follows. A useful next
estimate must control the signed complete reveal residual R_D (its
passive derivative together with its copied insertion), or bound the
mixed passive current directly using an additional property of the
actual near-extremal evolution. A uniform trace rate alone is insufficient.
The full target and this signed evolving-prior estimate remain open.
