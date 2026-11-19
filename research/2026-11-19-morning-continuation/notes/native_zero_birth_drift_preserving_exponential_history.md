# Zero-birth exponential resources on the actual drift-preserving law

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **ZDH32**, version 1. Status: actual-law source/current
refinement and a full-receiver capacity consequence. Independent audit
requested. The spatial communication and endpoint gates remain open.

ODP preserves the drift of W itself. Its law therefore supports the
exact opposite-anchor slacks of MAP/ZBU, even though their two barriers
are different. The resulting exponential source error is a bounded
physical-time MULTIPLICATIVE clock, not an additive error that must
vanish with alpha. The normalized birth debit is zero.

## 1. Sources, fields, and actual law

Read completely at this use point:

- ODP32 v1.1, `alternative_original_drift_preserving_feedback_history.md`,
  `9edd85a43b8cd33bbb186cfeefc1c6de509875ac`;
- ZBU32, `native_zero_birth_union_source_budget.md`,
  `13364903477669cc33c67f721b252a011b191c57`, and its independent
  audit `8cdb95cbcb92dc3cb72bc585b2434829d8358900`;
- MAP29, `../../2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
  `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, with audit
  `a58028c2d0efe333b45b133ed3beffce84c4996d`, as read and used in ZBU;
- ECF32, `receiving_endogenous_exponential_full_curvature_feedback.md`,
  `3a84d5367bb3d220339101375361627eabb25540`; and STC32,
  `b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`.

Use their exact common native W, original same-time unit-sharp metric,
two anchors z_i with W(0,z_i)=i, full classical W_j, source box,
and limiting order j first at fixed alpha and positive observation
age floor. Let G_i and E_j be EXACTLY ZBU3--6, and set

    F_i,j=i+(1-2i)W_j+G_i+E_j=alpha h_i,j,
    kappa=theta/alpha,  g_i,j=exp(-kappa F_i,j),
    s_alpha=2exp(-c0 alpha)-1.                       (ZDH1)

Take alpha small enough that s_alpha>0. ZBU gives globally

    F_i,j>=0, F_0,j+F_1,j>=s_alpha,
    G_i>=-c0 alpha, E_j>=0,
    F_i,j(0,z_i)<=2delta_j.                          (ZDH2)

In particular 0<g_i,j<=1 and

    g_0,j+g_1,j<=1+exp(-kappa s_alpha).              (ZDH3)

The latter follows by fixing the nonnegative sum F_0+F_1 and maximizing
the convex function exp(-kappa F_0)+exp(-kappa F_1) at an endpoint.

The following conclusions first hold on ANY actual ODP law satisfying

    (T+L_q)W_j=f_j+d_j, |f_j+d_j|<=e_j ->0,
    ell<=q<=U, ell=lambda/2, U=Lambda+lambda/2,       (ZDH4)

up to its true source-box exit tau_j. The row can already have been
chosen for another declared posterior functional. No claim about a
new posterior gain is made on such an old law.

Alternatively, construct the actual posterior feedback using these
new g_i,j from the outset: replace only ECF's feature pair by ZDH1
in its complete same-output/same-age coefficient c_M, and use ODP's
same original-curvature equality constraint int u delta_w^2 W_j nu=0
on its controlled annulus. Its fixed-stage projection contraction and
positive renewal proof apply unchanged: the g_i,j are bounded, have
the required local classical derivatives, and the output is positively
padded before the limiting passage. The full constant-ell baseline
and all true receivers are retained. Choose the deterministic annular
exterior debts, output padding, and selector regularization to vanish
first in j, at the declared fixed alpha/age floor. This constructs one
genuine feedback law for the new functional; it is not a transfer of
an old law's curvature gain.

## 2. Actual zero-birth source, at every bounded stop

The ZBU4 barrier action is O(alpha) for every row bounded by U. In the
original source box the common cutoff has full generator bound
C M_j R_j^(-sigma) and zero material contribution. Consequently (ZDH4)
gives the ACTUAL-row inequalities

    b_q F_i,j <= A alpha + eps_j,
    eps_j=e_j+C M_j R_j^(-sigma) ->0,                (ZDH5)

with A structural and independent of alpha and T<=1/2. Put

    a_j=A alpha+eps_j,   c_j=kappa a_j.

For the true two-anchor birth with an immutable analysis-only label I,
each bounded stop rho<=T wedge tau_j satisfies

    E F_I,j(rho,Z_rho)<=2delta_j+a_j E rho.          (ZDH6)

The label does not enter the feedback. Localization is removed using
the same small-power growth and upper-row moments as ZBU. The literal
unbounded exit value of F_I,j is kept. Thus at fixed T and alpha,

    limsup_j E F_I,j(T wedge tau_j,Z_(T wedge tau_j))
                                                  <=A alpha T. (ZDH7)

This controls the nonnegative opposite-anchor slack. It does NOT say
that raw |W_j-I| has the same zero-birth bound: G_i can be negative.
The exact raw relation W_j-I=(1-2I)(F_I,j-G_I-E_j) must be retained.
No absolute original paired-curvature or material-derivative budget
is inferred from this source alone.

## 3. Persistent masses and a short-time full convex capacity

The genuine exponential jump formula gives

    b_q g_i,j >= -c_j g_i,j
                    +g_i,j int q Phi(g_i,j'/g_i,j)nu(dw),
    Phi(r)=r-1-log r>=0.                            (ZDH8)

Every receiver in this formula is the original F_i,j evaluated at the
actual physical velocity jump. Denote the displayed nonnegative full
mark remainder by C_i,j. Applying the formula to exp(c_j t)g_i,j
and stopping honestly yields

    E int_0^(T wedge tau_j) exp(c_j t)(C_0,j+C_1,j)dt
       <= exp(c_j T)[1+exp(-kappa s_alpha)]
                                -E[g_0,j(0)+g_1,j(0)].         (ZDH9)

The initial sum is at least exp(-2kappa delta_j), because at every
anchor its OWN feature has that lower bound. Therefore the fixed-alpha
classical limit of the right side is at most

    exp(A theta T)-1+exp(A theta T-kappa s_alpha).   (ZDH10)

For fixed theta and theta T<=1, this is C A theta T plus the
exponentially small overlap exp(-theta s_alpha/alpha). It removes
ODP16's fixed positive normalized birth capacity. The estimate is a
positive-work bound, not a signed endpoint payment.

For the live untagged feature masses m_i,j(t)=E[1_(t<tau_j)g_i,j(t,Z_t)],

    m_i,j(t)>=exp(-c_j t)m_i,j(0)-P(tau_j<=t).       (ZDH11)

If the initial anchor weights are p_0,p_1>0, their fixed-alpha
classical lower limits are at least p_i exp(-A theta t). In particular
the source retains both populations on the SAME feedback history.

The bounds ZDH5--11 hold for EVERY fixed testing theta>0 on a law
already satisfying ZDH4, whether or not that law was optimized using
that theta. This is because the original drift equality, not a chosen
exponential mass constraint, supplies the source. A curvature comparison
gain still belongs only to the functional actually used to select q.

## 4. Honest exits and the exact observed current

The actual upper stable bound gives P(tau_j<=T)<=C_T R_j^(-beta)
for the growing source boxes, with any inherited beta<min(1,sigma).
No feature is declared zero at an exit. Its actual value lies in [0,1],
so removing the two feature populations costs at most 2P(tau_j<=T)
in a homogeneous Brier secant. Any fixed-alpha horizon weight is fixed
before j tends to infinity, and therefore this exact exit debit
vanishes in that first limit.

Let P_i=K_r*(g_i,j mu_t), P=P_0+P_1, u=P_1/P, and
E=int P_0P_1/P, with the declared output padding retained if used.
Using the ACTUAL-q source organization, the complete STC current has
the form

    (partial_t-partial_r)E
       >=-(gamma/r+c_j)E + Res_q +(m/r)D_(M_r)E
                                 -E_(b_r)-exit-padding debts.  (ZDH12)

Here Res_q is the actual nonnegative product-chain remainder: at each
source, output and physical mark it contains
beta_i K_r g_i,j q Phi(R g_i,j'/g_i,j), where R is the true kernel
receiving ratio. The full stable log-kernel contribution is bounded
by gamma E/r as in STC/ECF. For unpadded real populations the term
-c_j E is exact because sum_i beta_i P_i=E. With external output
padding the real source is instead -c_j E_total plus the nonnegative
correction c_j sum_i beta_i P_i^pad; dropping that correction gives
the same displayed lower bound. The adverse endpoint is the TRUE same-output
Brier decision regret, not a kernel relative-ratio surrogate.

The original-k_* organization instead retains ODP's constrained gain
in distance from span{delta^2 W_j}. It can be used with these new
features and ZDH5, but that gain must not be added a second time to
the already reorganized actual-q source remainder in ZDH12.

After j tends to infinity, c_j tends to A theta. This is a finite
physical-time multiplicative clock. Along r=T-t, multiplying by
exp(+A theta t), together with r^(-gamma), accounts for it; it imposes no new restriction on the fine power of
r and is not an additive alpha error amplified by the fine age floor.

## 5. Coarse and fine faces keep their useful scopes

At the two anchors the own features tend to one and the opposite
features are at most exp(-kappa s_alpha)+o_j(1). The coarse observed
overlap therefore has the usual structural positive lower bound at
every fixed positive coarse age, without an exp(-C_H theta) own-birth
factor. This is a statement about the declared two-anchor birth, not
an arbitrary later coarse slice.

For any two original phase points,

    g_0,j(z)g_1,j(z')
       <=exp(2c0 theta)
              exp{(theta/alpha)[W_j(z')-W_j(z)-1]}. (ZDH13)

It follows directly from the separate global lower bounds on G_i
and the nonnegative common cutoff. Thus the exact same-input-pair
native fine-face argument of ECF20 survives, with only the fixed
factor exp(2c0 theta). In particular for r_f=alpha^(sigma K), the
same permitted slow localization gives an upper bound of the form

    C_theta alpha^(theta K/4+o(1))+o(alpha^N),       (ZDH14)

for each fixed desired N after choosing the corresponding soft-noise
moment cutoff, with the classical box limit first. The full soft
observer remains present. Choosing theta>4 sigma gamma permits the
fine weighted face to vanish. Unlike an additive native source error,
the new bounded physical-time factor exp(+A theta t) does not impose
sigma K gamma<1. No endpoint absorption follows from these faces.

## 6. A direct full-receiver consequence on this history

The capacity also controls actual original receiver heights on every
fixed finite mark channel. Write F_i'=F_i,j(t,z+D0w). The identity

    kappa g_i(F_i'-F_i)=g_i Phi(g_i'/g_i)-g_i'+g_i

implies, on a symmetric finite channel C,

    E int_0^(T wedge tau_j) int_C q g_i F_i' nu dt
      <=kappa^(-1)[E int C_i,j dt
           +(1+1/e) U nu(C)T],                     (ZDH15)

because g_i F_i<=1/(e kappa). All quantities belong to the same
actual law. After the ordered limit, ZDH10 gives an O(alpha T)
bound for fixed theta with theta T<=1, plus the explicit
kappa^(-1)exp(-kappa s_alpha) term. This is a RECEIVING first-height
bound, stronger in this finite-channel use than merely discarding a
bad set by an O(alpha) unweighted squared-increment estimate.

Here is a precise spatial consequence, not a communication lower
bound. Restrict live source velocities to |v|<=R and define

    lambda_i(dt,dx)=dt int_(|v|<=R) g_i,j(t,x,v)mu_t(dx,dv).

Choose a fixed velocity ball B separated by distance at least one
from B_R. Its receiving marks from those senders lie in one fixed
finite annulus, and q|u-v|^(-1-sigma) has a positive uniform lower
bound there in d=1 (use exponent d+sigma in higher d). By ZDH15,

    int lambda_i(dt,dx) int_B F_i,j(t,x,u)du
                                <=C_R alpha T+o_j(1)+O(exp(-c/alpha)).

Let eta=lambda_0 wedge lambda_1 be the common part of these ACTUAL
time-retaining original-position measures. Since F_0+F_1>=s_alpha,

    s_alpha |B| eta(total)
       <=C_R alpha T+o_j(1)+O(exp(-c/alpha)).         (ZDH16)

This provides a rigorous obstruction which a genuine communication
lower bound would contradict. The measures themselves retain positive
mass for large fixed R by ZDH11 and upper-row velocity tightness.
That fact alone does not imply a common part: two positive spatial
measures may be mutually singular. No generic occupation theorem,
contact-image density, or separately selected law is substituted here.

## 7. Exact remaining action

The new actual history has zero normalized own birth, both persistent
bounded feature populations, O(theta T) full convex capacity, the
original drift equality, and the original receiving-fiber estimate
ZDH16. The live tasks are to prove positive common ORIGINAL-position
occupation for this same feedback family, or to pay the exact
same-history endpoint in ZDH12 by its actual product/source reserves.
OAC32 shows that the isolated own-amplitude term cannot do that for
arbitrary priors. Whether the stronger zero-birth/native resources
exclude its bad populations in the required integrated way remains
open. No complete target resolution is claimed.
