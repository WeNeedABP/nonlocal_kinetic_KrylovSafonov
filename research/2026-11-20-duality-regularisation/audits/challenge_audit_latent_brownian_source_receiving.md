# Audit of the latent Brownian source/receiving interface

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `notes/mollification_latent_brownian_source_receiving_interface.md`,
LBC34, exact Git blob **9efd75d1130263e5d432329b31af52d4c7936966**.
Outcome: **NO_GAP_FOUND in its stated conditional construction and weak
equation scope.**

The candidate, PMG34 blob **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**,
GAP34 blob **1d0b18639888913d2b5d41dc89ba2df8a4af8664**, and PSR34 v2
blob **02947652f34eff564b9bf1f3a42023f5bc3865c5** were read completely.
The historical OBC same-endpoint attachment is an input through these
sources and their separate audits, not newly re-audited here. GAP's
literal global barrier was independently audited by this reviewer in
`challenge_audit_global_arithmetic_pair_barrier.md`, blob
**6aa6ea548eb46e7e8e672be7674e597019a208e8**.

## 1. Actual curvature and the deliberate latent observer

Under the endpoint-tilted Brownian law the C coordinate has diffusion
matrix theta I and Doob drift theta grad_c log h. The conditional
receiving height is a martingale in the C filtration. Since the PMG
map F_s is invertible, this is the same filtration and the same
martingale as in the V coordinate, not a projected substitute.
Its actual quadratic variation is theta|grad_c U|^2 ds, and hence
L4 is exactly its projected convex birth. For bounded endpoint heights,
martingale convergence reaches the actual endpoint with no lost
revelation jump.

The conditional receiver kernel is the explicit bounded tilt of
gamma_(theta(1-s)) centred at C_s. The global GAP barrier therefore
transfers on the LATENT C carrier exactly as L6 states. No assertion
that C_s is the physical posterior-mean martingale is made.

## 2. Posterior/source constants

The raw C marginal is a bounded tilt of gamma_(theta s). Completing
the square against the affine Gaussian observation gives covariance

    R=[(theta s)^(-1)I+D^T Sigma^(-1)D]^(-1).

The upper/lower tilt ratio is M/m after normalization. The Gaussian
Poincare and logarithmic Sobolev constants in L9 follow by bounded
density comparison. The identity

    |grad sqrt(F(U))|^2=p F''(U)|grad U|^2/[4(p+1)]

and B=(theta/2)p_j F''|grad U|^2 give exactly L11. In particular the
factor theta s kappa/(1+theta s kappa) is present and at most one;
Q/theta is bounded by 1/c_theta, with no Q moment taken.

PSR's scalar power-mean gap is at most (1-beta)Ent(g)/beta. Its
positive-subpopulation Hellinger inequality supplies the factor two
after incoming-history mixing. Thus the coefficient in L13 is
2(M/m)p/[(p+1)c_theta] times (1-beta)/beta. Multiplication by the
ACTUAL nonlinear output test occurs before integration over histories,
so the source remains exactly L12. The candidate does not apply this
raw conditional Gaussian inequality to the mixed-history posterior.

## 3. Reverse heat and the full incoming current

Starting from the honest product equation L14, one has

    theta grad a=theta p F'(U)grad U
                      +[theta grad log h-(c-v_pre)/s]a.

The entire forward current is therefore
theta grad a+(c-v_pre)a/s. Substitution into the forward diffusion
gives L15, with NEGATIVE one-half theta Laplacian. This checks both
the reverse-heat sign and the displacement-divergence sign.

As an independent check, for constant height the tilted marginal
a=constant*gamma_(theta s)h_s obeys this same equation, using the
forward equation for gamma_(theta s) and backward equation for h_s.
It is consequently not a forward positivity semigroup on arbitrary
initial data; the candidate correctly retains that distinction.

Differentiating the actual observer covariance contributes precisely
-bQ D^2 n. Twice integrating the second derivatives and once the
current divergence gives all three terms of L17 with the displayed
signs. There is no hidden coefficient derivative in that calculation.

The Gaussian identity in L18 is the ordinary conditional-centre
identity E[C K]=y_v n+Sigma_(v,all)grad n. Subtracting the actual
incoming velocity gives sJ. With Hellinger,

    DT0=(T0/2)d_v,       DT1=-(T1/2)d_v,

and T_i n_i=e/2. The common y_v term cancels, leaving exactly

    (1/(4s))int e d_v .
          [vbar_pre,1-vbar_pre,0-Sigma_(v,all)d_all].

Thus L19's negative mixed-score term and positive incoming-posterior
difference are correct. The candidate's localization convention is
essential if original stable velocities have no first moment: the
increment current is the primary integrable object, not the formal
difference of two potentially nonintegrable measures.

## Scope

LBC combines global receiving and a tunable within-row source
regularization on ONE actual auxiliary carrier. It pays for that
choice with the exact reverse-heat and incoming-displacement terms.
Neither the old PMG martingale matrix completion nor AGR's physical
Gaussian action can simply replace those terms without a new common-
carrier estimate. This audit does not establish such an estimate or
a completed native signed rectangle for the latent observer.
