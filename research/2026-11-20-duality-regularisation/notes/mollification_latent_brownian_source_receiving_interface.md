# One actual latent Brownian carrier with source regularization and global receiving

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **LBC34**.
Status: exact conditional construction, source identity, and observed weak
equation. This supplies an interface between two useful estimates on ONE
carrier; its signed incoming-displacement term is retained. It does not
assert the native rectangle closes.

## L1. Existing construction and the deliberate change of observation

Inputs are the actual posterior-mean bridge PMG34,
`duality_posterior_mean_bridge_global_receiving_kernel.md`, exact blob
**28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**, and its inherited GTC/OBC
construction. GAP34, exact blob
**1d0b18639888913d2b5d41dc89ba2df8a4af8664**, proves the literal GLOBAL
native pair barrier including every exterior receiver. PSR34 v2,
**02947652f34eff564b9bf1f3a42023f5bc3865c5**, gives the elementary Gaussian
posterior and inverse-power source inequalities used below.

For comparison, the full old UFS note
`research/2026-10-30-second-window/clock_universal_bridge_flux_score.md`,
**5f53bf5cf2693b6af3403aac5317655682e12dc7**, has been read. Its observation
is the physical posterior-mean martingale F_s(B_s), and its combined
coefficient-density score has a bounded-tilt remainder and an incoming
posterior. Here the observation is B_s itself. The remainder cancels
exactly, but a universal signed incoming-displacement term remains.

Fix ONE original mark, its actual incoming history j and exogenous size
Q. Its transported scalar variance theta_j satisfies

    c_theta Q <= theta_j <= C_theta Q.

The normalized endpoint tilt f_j is even, measurable, and obeys common
positive bounds m<=f_j<=M. Under the endpoint-tilted Brownian law,

    dP_j = f_j(B_1)/h_j(0,0) dP_B,
    h_j(s,b)=P_(1-s) f_j(b),
    p_j^B(s,b)=gamma_s(b) h_j(s,b)/h_j(0,0).         (L1)

Every statement first conditions on j,Q; neither is silently averaged
under a fresh law. The auxiliary path is attached through the ORIGINAL
endpoint, as in OBC. Define the latent physical velocity and the actual
PMG martingale velocity by

    C_s=v_pre,j+sqrt(theta_j) B_s,
    V_s=v_pre,j+sqrt(theta_j) F_j,s(B_s),
    F_j,s(b)=b+(1-s) grad log h_j(s,b).              (L2)

Since F_j,s is a deterministic diffeomorphism, the two full past
filtrations agree. They have exactly the same physical endpoints:
C_0=V_0=v_pre and C_1=V_1=v_post almost surely. C_s is generally NOT a
martingale. In particular the old PMG martingale matrix action cannot
be applied to C_s without its drift.

## L2. Actual height, curvature and conditional receivers

Let H_i be the original nonnegative receiving height after the legal
concave cap. It may depend on the fixed incoming position and physical
time, as well as on the complete receiving velocity. Put

    U_i(s,c)=1+tau E_j[H_i(v_post) | C_s=c],
    F(u)=u^(-p),  p>0,  g_i=F(U_i).                 (L3)

This is the SAME bounded arithmetic-height Doob martingale whether the
auxiliary filtration is presented by C or V. Write p_j(s,c) for the
conditional density of C_s. On 0<s<1 the heat convolution formulas make
U_i smooth in c; at s=1 use bounded martingale convergence. The Brownian
coordinate SDE and the martingale equation give

    dC_s=theta_j grad_c log h_j(s,(C_s-v_pre)/sqrt(theta_j)) ds
                              +sqrt(theta_j) dBeta_s,
    dU_i(s,C_s)=sqrt(theta_j) grad_c U_i(s,C_s) dBeta_s.

In the drift formula, grad_c acts on the composed h; equivalently the
drift is sqrt(theta_j) grad_b log h_j. Thus the actual projected convex
birth per ds is exactly

    B_i,j(s,c)=(theta_j/2) p_j(s,c)
                       F''(U_i)|grad_c U_i|^2.       (L4)

This is not a surrogate gradient energy. It is the pushforward of the
actual scalar convex curvature on the original attached bridge. Endpoint
disclosure has no additional jump because the bounded conditional
expectations converge to the endpoint height. The finite entrance
Bregman term relative to H_i(v_pre), and the original signed height mean,
remain separate in the physical mark ledger.

The conditional receiving law is explicit:

    P_j(v_post in dv | C_s=c)
      = [f_j((v-v_pre)/sqrt(theta_j))/
         h_j(s,(c-v_pre)/sqrt(theta_j))]
                         gamma_(theta_j(1-s))(v-c)dv. (L5)

Consequently it lies between m/M and M/m times that one Gaussian,
globally in c, every original Q and every fraction s. No current-state
core and no exterior-receiver truncation occurs.

Take two actual incoming histories at the same physical time and put
q=Q(1-s). The common lower variance c_theta q and a Gaussian comparison
give a structural common-increment lower component. Apply GAP's global
finite-stage barrier to the SAME increment in both receiving velocities.
For A_i=(U_i-1)/tau,

    A_0(s,c_0)+A_1(s,c_1)
       >=c_* rho_M(G_alpha(d0((x_0,c_0),(x_1,c_1)))). (L6)

The stronger spatial-only version has the factor
`c exp(-C|c_0-c_1|^2/q)` as in GAP10. Here d0,G_alpha,rho_M are exactly
GAP's original metric, finite-alpha pair barrier, and legal cap. L6 is
global on the LATENT current carrier; no claim identifies C_s with the
physical martingale V_s in the interior.

## L3. Gaussian posterior regularization uses this SAME source

Observe the latent current by ONE common Gaussian channel

    Y=z_j+D(C_s-v_pre,j)+N,
    N~N(0,Sigma),  Sigma>0,                           (L7)

where z_j includes the actual incoming position and velocity in the
chosen forecast coordinates. Retain j when computing a raw posterior.
Since p_j(s,c) is a bounded tilt of gamma_(theta_j s)(c-v_pre), the raw
posterior rho_j,y of C_s given Y=y is a bounded tilt of a Gaussian with
covariance

    R_j=[(theta_j s)^(-1) I+D^T Sigma^(-1)D]^(-1).   (L8)

The ratio of the upper and lower tilt bounds is at most M/m. This is
uniform over every y and incoming history. The nonlinear observation
F_s(B_s) in PMG would not have this property; L7 is intentional.

Let p_j^O be the uncoloured output density and let B_i,j^O be L4 convolved
through the SAME kernel in L7. Gaussian Poincare/LSI with bounded-density
comparison, proved in PSR, yields

    Var_(rho_j,y) sqrt(g_i)
      <=(M/m) int |grad sqrt(g_i)|_(R_j)^2 d rho_j,y,
    Ent_(rho_j,y)(g_i)
      <=2(M/m) int |grad sqrt(g_i)|_(R_j)^2 d rho_j,y. (L9)

For F(u)=u^(-p),

    |grad sqrt(F(U))|^2
          =[p/(4(p+1))] F''(U)|grad U|^2.            (L10)

In the isotropic kinetic leverage case D^T Sigma^(-1)D=kappa I,
L4 and L8--10 imply the exact source-relative bound

    Q kappa p_j^O Var_(rho_j,y) sqrt(g_i)
      <=[(M/m) p Q/(2(p+1)theta_j)]
          [theta_j s kappa/(1+theta_j s kappa)] B_i,j^O.
                                                               (L11)

The entropy version has twice the right side. Thus the coefficient in
L11 is bounded by (M/m)p/[2(p+1)c_theta]. A nonnegative output test T_i(y)
can be multiplied into L11 BEFORE integration in j,y. This preserves
the exact actual tested source

    S= sum_i int T_i(y) int B_i,j^O(y) d pi(j) dy.    (L12)

No output posterior is treated as a passive independent source weight.
The same Renyi reduction as PSR, for 0<beta<1,

    n_i^beta(y)=int p_j^O(y)
             (E_(rho_j,y) g_i^beta)^(1/beta) d pi(j),
    E_beta=int sqrt(n_0^beta n_1^beta)dy <=E,

therefore satisfies, with the ORIGINAL Hellinger first variations
T_i=e/(2n_i),

    Q kappa (E-E_beta)
      <=[2(M/m)p/((p+1)c_theta)]
                             [(1-beta)/beta] S.     (L13)

This follows from the same positive-subpopulation inequality and
elementary Renyi-gap estimate as PSR. In contrast to transferring PSR
directly to PMG's nonlinear observation, both L6 and L13 concern one
actual latent carrier with one actual curvature B.

## L4. Exact latent density equation: the cost of that interface

Set a_i,j(s,c)=p_j(s,c)F(U_i(s,c)). For a fixed incoming history define
the actual Doob drift

    beta_j=theta_j grad_c log h_j.

Ito and the product rule first give the honest forward equation

    partial_s a_i,j
       =(theta_j/2) Delta_c a_i,j
        -div_c[beta_j a_i,j+theta_j p_j F'(U_i) grad_c U_i]
        +B_i,j.                                      (L14)

The logarithmic derivative of the explicit marginal in L1 is

    grad_c log p_j=-(c-v_pre,j)/(theta_j s)+grad_c log h_j.

Hence the ENTIRE vector current in square brackets in L14 is

    theta_j grad_c a_i,j+(c-v_pre,j)a_i,j/s.

Substitution proves the exact universal reverse-heat equation

    partial_s a_i,j
       =-(theta_j/2) Delta_c a_i,j
        -div_c[(c-v_pre,j)a_i,j/s]+B_i,j.             (L15)

This is an equality of finite measures tested against compact smooth
functions on every closed interior fraction interval. The coefficients
are smooth in c there even for measurable endpoint tilt. Gaussian
moments and bounded g_i remove velocity cutoffs in the relevant weak
identities. Full endpoint limits are taken only after those identities
and the original finite-mark compensator have been retained.

L15 is consistent with constant height: B=0, a is a scalar multiple of
the actual tilted Brownian marginal gamma_s h, which obeys exactly this
reverse-heat/contraction equation. It is NOT a positivity-preserving
forward equation for arbitrary initial data. The endpoint tilt is
encoded in the special actual path of marginals.

For the age-r observer with

    Sigma_s=2b[Gamma_r+Q(1-s) D D^T],

write

    n_i=int a_i,j*K_(Sigma_s) d pi(j),
    A_i=int theta_j a_i,j*K_(Sigma_s) d pi(j),
    J_i=(1/s) int ((c-v_pre,j)a_i,j)*K_(Sigma_s)d pi(j),
    B_i^O=int B_i,j*K_(Sigma_s)d pi(j).

Convolving L15 and differentiating the actual Gaussian covariance gives

    partial_s n_i
       =-(1/2) D^2:A_i-bQ D^2:n_i-div_D J_i+B_i^O.  (L16)

Here D^2 denotes the projected velocity Hessian; when A_i is scalar it
means `sum_k (D e_k . grad_y)^2 A_i`. No hidden derivative of pi(j)
appears: j is the fixed incoming conditional mixture for this mark.

For any smooth concave overlap Phi(n_0,n_1), with T_i=partial_i Phi,
the exact interior action is therefore

    d/ds int Phi(n)dy
       =-sum_i int [(1/2)A_i+bQ n_i] D^2 T_i dy
         +sum_i int DT_i . J_i dy
         +sum_i int T_i B_i^O dy.                    (L17)

The first two terms in L17 cannot be deleted or replaced by the old
martingale source-completion inequality. The original signed physical
height mean, finite entrance Bregman term, material transport between
marks, and age faces remain in the full rectangle as before.

## L5. The exact remaining incoming-posterior current

In inverse forecast coordinates let D be the velocity embedding and
write y_v for the observed velocity coordinate. Gaussian integration
by parts gives

    s J_i=y_v n_i+Sigma_(v,all) grad_y n_i-Pi_pre,i,
    Pi_pre,i=int v_pre,j a_i,j*K_(Sigma_s) d pi(j).   (L18)

This identity may be used locally even if original stable velocities
have no global first moment. Globally keep the increment current J_i
itself: conditional Gaussian moments give a finite first increment
moment, and no subtraction of two nonintegrable vector measures is
needed. Test localization must precede any separate Pi_pre expression.

For Hellinger e=sqrt(n_0n_1), put

    d_v=D log(n_1/n_0),   d_all=grad_y log(n_1/n_0),
    vbar_pre,i=Pi_pre,i/n_i.

Whenever the localized pairings are justified, L18 gives exactly

    sum_i int DT_i . J_i
      =(1/(4s)) int e d_v .
            [vbar_pre,1-vbar_pre,0-Sigma_(v,all)d_all]dy. (L19)

The common observed velocity y_v cancels; the actual incoming posterior
does not. The mixed score in L19 has its displayed sign. L19 is the
precise analogue of UFS's surviving incoming current, now with no
coefficient-tilt remainder and with the literal native positive source
in L17.

There is a second useful check: conditional on the true endpoint,

    B_s/s=B_1+sqrt((1-s)/s) G,

with independent standard Gaussian G. Rescaling c-v_pre by 1/s removes
the displacement divergence in L15 and leaves pure reverse Gaussian
heat plus its rescaled positive source. Its variance diverges as s
decreases to zero, so this alternative has a different entrance face;
it does not remove L19 for free in the physical incoming rectangle.

## L6. Scope and next calculation

L6 and L13 solve a narrow but real compatibility problem: global native
receiving and a tunable, actual-source-paid Gaussian posterior reduction
are simultaneously valid on the same auxiliary observation. The original
physical endpoints, parent law, complete receivers, curvature, and mean
height are retained. The cost is the exact signed equation L17--19.

The next executable step is to pair that incoming-posterior term with the
new common-Gaussian finite-jump reserve, or with a chronological age
identity. A bound on unweighted total curvature, a generic adjoint phase
density estimate, or an all-test Poincare claim for F_s(B_s) does not pay
it. No unrestricted Holder conclusion is claimed here.
