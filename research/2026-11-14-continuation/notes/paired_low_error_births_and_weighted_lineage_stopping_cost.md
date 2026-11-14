# Paired low-error births and their weighted lineage stopping cost

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PKS**, version 1.
Status: positive accepted-source/stopping-current estimate, with
explicit rejected reaction and decoder obligations. The population
construction first uses bounded killing penalties at finite
classical stages; no unproved limiting hard-stop trace is asserted.
Independent audit requested.

This implements the proposed Bellman-error gate without deleting
its rejected source. A moving stop level h(z)=h_0 z is useful:
the z-weighted exit current can be absorbed by a structural reserve
of the accepted balanced birth gain. Uniform cloning of the current
survivors restores each color's g mass, and its error and risk
currents are included. The unresolved term is the actual rejected
reaction, not an unspecified cost of stopping.

## 1. Native field and population conventions

Use the CRR centered observation and its reaction risk

    T_chi=int a_post lambda=E_N[chi(Y)r_I(F)^2],
    F=X+tau(V+Y),   C_tau=K_(A tau)k/z,
    P_0=P_1=P/2,  tau=T_hor-t,  z=log(tau_*/tau).

Let H_i be the SAME nonnegative bit-specific Bellman error field
with its established original-natural-law supermartingale property
on the prereward strip. For example NCG/BER's complementary upper
envelopes have this property; no present-time theta majorant is
included in this input. At a classical stage write

    D_Q H_i<=0,  0<=H_i<=C_H.                         (PKS1)

Any established nonnegative curvature drift may be retained, but
is not needed for the estimate below. One can equivalently use
the associated nonpositive Doob--Meyer compensator.

For mu_i=g M_i, the original physical q continuation is Q plus
the ground potential c_g=L_qg/g. Its color normalization subtracts
the scalar mean c_i. Thus the remaining potential is bounded by
a structural B_0. All true exit/overshoot receivers in H_i and in
the physical current are retained.

Fix a finite positive prefix and a fine starting strip on which

    h(t)=h_0 z(t),    h'(t)>=B_0 h(t),                 (PKS2)

with h_0>0 and h<C_H. Since h'/h=1/(tau z), this restriction starts
at a structural positive floor. It is not a native limit. Choose
0<kappa<1/4. Initial color laws are supported on H_i<kappa h(t_0)
and their normalized means obey the same inequality.

An original law with integral H_i=O(d_j) can be restricted to
this set at mass cost at most C d_j/(kappa h_0 z_0); the removed
initial face is retained. Taking h_0 a sufficiently large fixed
multiple of alpha, followed by the native j limit at fixed alpha,
can make that initial loss a prescribed small structural fraction.
This is not an assertion that a sharp theta stopping trace is paid.

## 2. Actual coupled acceptance preserves raw output balance

Disintegrate the two original RWB receiving laws at a common raw
focal output f. Let pi_i^f be the conditional law of (X,W) under
N_i with W=V+Y, given F=f, and let

    b_i(f)=pi_i^f{H_i(t,X,W)<=kappa h(t)}.              (PKS3)

Use zero conventions where the relevant color output is zero.
The unfiltered paired birth intensity is

    beta a_post(f)lambda(f)df pi_0^f(dz_0)pi_1^f(dz_1).

Accept the pair only when BOTH receivers pass PKS3. The accepted
physical marginal for color i is therefore

    g(W)B_i^acc(dx,dW)
      =beta int mu_i(dx,dv) C_tau(W-v)r_i(F)lambda(F)
          1_{H_i(t,x,W)<=kappa h(t)} b_(1-i)(F)dW.     (PKS4)

This is a current-state randomization or deterministic source
measure, not conditioning the later q continuation on a future
event. Both raw focal output marginals are EXACTLY

    beta a_post(f)lambda(f)b_0(f)b_1(f)df.

Define

    T_acc=int a_post lambda b_0 b_1,
    T_rej=T_chi-T_acc>=0.                             (PKS5)

Each accepted color has g mass beta T_acc. A fresh independent
reference keeps the two output source vectors equal, so its
SAME-current Brier loss is at least beta m_tau T_acc/2.

The exact rejected reaction remains visible. The union bound and
Markov give the valid, but not automatically small, upper bound

    T_rej<=int a_post lambda[(1-b_0)+(1-b_1)]
          <=1/(kappa h) int a_post lambda
                                      [H_0^rec+H_1^rec]. (PKS6)

Here H_i^rec is the UNFILTERED RWB conditional receiver value.
PKS6 is not replaced by an original-population budget for the new
feedback family.

## 3. Stopping, uniform deaths, and compensating clones

At a finite classical stage, continue every live lineage under
the original Q and add the bounded killing penalty

    n 1_{H_i(t,z)>=h(t)},

where n<infinity is fixed. Let K_i(dt,dz) be the corresponding
killed receiving-g mass measure and k_i(dt) its total mass. They
are absolutely continuous in t at this stage, and

    int H_i dK_i>=h(t)k_i(dt).                        (PKS7)

Every physical jump is still included in the full generator and
receiver current; the penalty is a separate kill at its actual
current state. No mark is removed from q or a negative form. The
estimates below are uniform in n. A justified n-to-infinity limit
may give first-exit stopping, but is not required for the finite-n
theorem and is not silently assumed here.

The accepted births are offset by the uniform per-color death
delta_i=beta T_acc/P_i. Restore the mass k_i of the additional
stopping deaths by uniform clones of the CURRENT surviving color
law mu_i/P_i. Their exact native H_i work is

    e_i(t)k_i(dt),    e_i(t)=E_i(t)/P_i,
    E_i(t)=int H_i dmu_i.                             (PKS8)

Their exact Brier source loss is (R_i/P_i)k_i. The stopping death
loss is the actual integral of the observation loss over K_i.
It is bounded above by m_tau k_i, whereas the clone source has
the favorable opposite sign in the reverse current. Both are
retained, and the bound on their net adverse risk cost is

    dC_stop<=m_tau sum_i k_i.                         (PKS9)

At each finite n and classical stage these bounded source/death
rules give the positive mild evolution with constant P_i. The
usual weighted variation Picard construction applies; the
indicator in the penalty and the acceptance event are fixed
Borel functions of the native field, not new unknown derivatives.
The energy estimate below bounds the total killing measure
uniformly in n. A later hard-stop limit additionally requires
killed-source convergence and a literal receiving H_i trace;
PKS does not assume them. There is no atomic cloning formula
being substituted for the infinitesimal finite-n identity PKS8.

## 4. A preserved mean-error barrier

Using PKS1, the bounded ground potential, PKS4, the uniform main
death, and the exact cloning term, the forward mean inequality is

    de_i<=B_0 e_i dt
        +delta_i[kappa h-e_i]dt
        -[h-e_i]k_i(dt)/P_i.                         (PKS10)

The full nonnegative native curvature work, if present, appears
additionally with a minus sign. At the barrier e_i=kappa h the
middle term vanishes and the last term is nonpositive. PKS2 and
the first-crossing argument therefore prove

    e_i(t)<=kappa h(t)                                (PKS11)

throughout the prefix. Thus the cost of the compensating clones
does not erase the error removed by stopping:

    int H_i dK_i-e_i k_i
                          >=(1-kappa)h(t)k_i.         (PKS12)

This is why restoring the color masses is compatible with the
weighted stopping estimate. Omitting the clones would give a
different population and would not prove PKS11 for fixed P_i.

## 5. The z-weighted stop current is absorbable

Integrate the unnormalized version of PKS10 and drop only its
favorable final mean, main death, and native compensator. By
PKS11 and h=h_0 z,

    (1-kappa)h_0 sum_i int z k_i
       <=sum_i E_i(t_0)
          +B_0 kappa h_0 P int z(t)dt
          +2kappa h_0 int z beta T_acc dt.            (PKS13)

The physical integral int z(t)dt is uniformly bounded as the
positive floor tends to zero. Consequently

    sum_i int z k_i
       <=C {E_initial/h_0+kappa P
                          +kappa int z beta T_acc dt}. (PKS14)

The same estimate holds with the structural bounded multiplier
exp(-C tau) used in the risk integrating factor. It is an actual
location-sensitive stop-current estimate, not an expected count
bound with a worst-case z_f prefactor.

Choose now

    beta=8/(m_tau tau).                               (PKS15)

In the low-risk region R<=m_-P/8, the accepted births minus their
uniform main deaths have gain at least 2 T_acc/tau. The full
reaction is T_chi/tau=(T_acc+T_rej)/tau. Thus one accepted copy
of T_acc/tau cancels the accepted reaction and the second is a
reserve for PKS9. Since beta tau is structural, PKS14 gives

    int z dC_stop
       <=C {E_initial/h_0+kappa P}
          +C kappa int z T_acc dt/tau.                (PKS16)

Choosing kappa sufficiently small absorbs the last term into
that reserve. The full current still retains the physical square,
large receiver form, lower reference-age face, and the exact
UNPAID positive residual

    T_rej/tau.                                       (PKS17)

The initial error term E_initial/h_0 is explicit. It can be made
a small structural fraction of the coarse risk by choosing the
constant in h_0=C alpha sufficiently large before the native
limit. This choice does not prove a theta fine-face estimate.

The argument is an integrated low-risk/current estimate. It does
not assert that the stopping current is pointwise bounded by the
accepted gain, nor that an arbitrary later high-risk excursion
has zero endpoint cost. The usual first-crossing localization may
be applied only with its actual entry and error faces retained.

## 6. The two remaining obligations are explicit

First, PKS6 must be bounded in the weighted current norm

    int z T_rej dt/tau.                              (PKS18)

The unfiltered receiving inequality available from CBR is only

    W_birth(H)<=C beta int mu[H_I+K_I/z],              (PKS19)

where K_I denotes the established native curvature-work field.
After division by beta kappa h, this does not make PKS18 small.
Moreover the effective original-even channel amplitude after
multiplication by beta is of order 1/(tau z), beyond the fixed
native Bellman control radius. The same original curvature budget
cannot simply be reused under this larger controlled dynamics.

Second, the mean bound PKS11 (and, after a justified hard-stop
passage, a surviving bound H_i<=h_0 z) concerns the SAME future
Bellman error. Neither bound implies
|theta_alpha(t,X)-i|<=b alpha z at the current spatial decoder.
Nor do they supply the common-prior horizon layer cake for the
new T_hor-dependent physical family. That theta-versus-H conversion,
or a direct sharp-decoder budget, remains a separate obligation.

Thus paired rejection and actual stopping can be implemented with
an absorbable weighted killing/cloning cost. The accepted raw
balance is exact. This alone does not pay the rejected reaction
or complete the native fine argument.

Exact dependencies: CRR `746615eb0613fe12b861fc2901f33e0bea924a6e`;
RWB `f1dcea6c868fc8876b22889db10fe117d922fe9a`;
BUD `a0e42f909d24d5f7b7c0df864ca3932d45220224`;
BER `a415e483b57b8bf4e1ccfda5c5bce4915054e92a`;
NCG `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`.

Provenance: /root proposed common-raw-output paired acceptance
and Bellman-error stopping. The moving z threshold, the exact
uniform-survivor clone compensation, and the weighted absorption
calculation were derived here in response. No generic all-prior
claim or counterexample to the mathematical target is asserted.
