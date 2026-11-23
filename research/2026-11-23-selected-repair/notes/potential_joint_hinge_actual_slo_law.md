# An actual source-feasible optimizer for the joint hinge loss

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **HSL37**.
Status: proved fixed-stage, finite-annulus, positive-age law construction;
independent audit requested. No complete current or copy comparison is
asserted.

## 1. Scope and exact antecedents

This is an extension of FSL37,
`potential_filtered_overlap_actual_slo_law.md`, exact
`836c321104cd17a642b13a2b1773b20de99a2913`, with independent audit
`a9dc3842eee1e6ca0a8eb9264ef28cce6adf56ce`. Its full actual-law
construction uses SLO35, exact
`4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, and audit
`21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`. Those fixed-stage
assumptions, true receivers, unchanged source constraints, and order
of limits are retained here. The new ingredient to check is the
continuity and uniqueness of the bounded hinge decision, including
its removal from an auxiliary output regularization.

Fix a classical native stage, symmetric controlled annulus E, strict
source slack eta, terminal T, positive observation-age cutoff, and
one observer rule before constructing the law. Use the Gaussian
kernel or the unnormalized USP kernel from FSL, denoted k_N(t,e)>0,
with integral at most one. Its observer N is independent of the
physical process. Let h_i=f_i+u>=0 with the genuine buffer, and fix
u_0<L<H/2. The feasible full rows are exactly those of FSL:

    A_q h_i+delta_src J_i<=-eta, i=0,1.                  (H1)

The full stable background and every source and receiving term are
unchanged. Put

    c_i(t,z)=1-h_i(t,z)/L,
    g_i(t,z)=(c_i(t,z)_+)^2,
    int g_i(0,z)mu_0(dz)=m_i,0>0.                      (H2)

Since max(h_0,h_1)=H+u>2L, at most one of the two hinge slots below
can be active at any source for any theta in [-1,1].

## 2. The bounded decision and its positive-band uniqueness

For fixed N,t,y and a trial probability mu define

    Phi(theta)=int k_N(t,y-z)[(c_0(z)-theta)_+^2
                                 +(c_1(z)+theta)_+^2]mu(dz),
    theta in [-1,1].                                   (H3)

The integrand is continuous, convex in theta, and between zero and
four. Write B_0(theta)=int k(c_0-theta)_+ dmu and
B_1(theta)=int k(c_1+theta)_+ dmu. Then

    Phi'(theta)=2[B_1(theta)-B_0(theta)].                (H4)

Assume the positive band int g_i dmu>0 for both i. Positivity of k
then implies

    M_i(y)=int_{c_i>0} k_N(t,y-z)mu(dz)>0.              (H5)

For theta<0, the first slot is active on {c_0>0}, so Phi' increases
with slope at least 2M_0. For theta>0, the second is active on
{c_1>0}, giving slope at least 2M_1. Integrating these inequalities
across zero yields, for any theta_1<theta_2 in [-1,1],

    Phi'(theta_2)-Phi'(theta_1)
        >=2 min(M_0,M_1)(theta_2-theta_1).              (H6)

This also follows directly from the absolutely continuous squared
hinge derivative; no pointwise second derivative at a threshold is
needed. Moreover h_i>=0 gives Phi'(-1)<0<Phi'(1). Thus the
unregularized minimizer theta_N(t,y;mu) is unique and interior on
this band, and satisfies the balanced equation B_0=B_1. The
constant in H6 may depend on N,y and mu; no global positive lower
observed density is required.

For this unique minimizer define the old-loss backprojection

    Psi_0,N(t,z;mu)=int k_N(t,y-z)
       [(c_0(t,z)-theta_N(t,y;mu))_+^2
        +(c_1(t,z)+theta_N(t,y;mu))_+^2]dy,
    Abar_0(t,z,w;mu)=E_N delta_w^2 Psi_0,N(t,z;mu).     (H7)

The second difference in H7 includes both true receiving height
fields. The observer average is taken before maximizing a row.
It is the raw first variation of the integrated minimum H3.

## 3. A globally continuous trial objective

A trial probability may lie where both c_i<=-1. H3 then has a
zero-loss decision interval, so positive-band uniqueness must not
be assumed globally. Choose one smooth positive probability density
rho(y), independent of mu,N, and for zeta>0 minimize instead

    Phi_zeta(theta)=Phi(theta)+zeta rho(y)theta^2.      (H8)

This has a unique minimizer theta_zeta in [-1,1] for every trial
probability. The added term is only an auxiliary output objective;
it creates no physical particles, cohorts or source terms. Define
Psi_zeta,N by H7 using theta_zeta. Its source first variation has
no derivative of the fixed term in H8. Uniformly,

    0<=Psi_zeta,N<=4, |Abar_zeta|<=16.                 (H9)

At fixed zeta, Abar_zeta is jointly locally continuous in source,
time, annular mark and weak trial probability, by the same
positive-age kernel continuity used in FSL section 3. For almost
every fixed N at a deterministic limiting time, kernel and current
height fields converge locally uniformly. The scalar convex
objectives H8 then converge uniformly in theta on every output
compact. Uniqueness and compactness of [-1,1] imply convergence of
their minimizers. The bound H9, an output-tail split, and dominated
convergence over N prove the asserted averaged continuity.

For every fixed zeta, SLO therefore constructs a genuine common
conservative Markov law mu_t^zeta whose even row q_zeta optimizes
Abar_zeta on its own actual marginal and satisfies both original
constraints H1. All initial cohorts share that row, and it is
independent of realized N. The inner lagged-marginal and quadratic
control-regularizer limits are completed at this fixed zeta before
zeta is removed.

## 4. The actual positive band and removal of regularization

For every feasible row, convex receiving calculus and H1 give

    A_q g_i >=(2(c_i)_+/L)(eta+delta_src J_i)
                         +Gamma_q((c_i)_+)>=0.         (H10)

Consequently bounded Dynkin calculus gives
int g_i(t)dmu_t^zeta>=m_i,0 for every t. For the current-time
fields evaluated on a lagged actual law,

    int g_i(t)dmu_(t_j)^zeta
       >=m_i,0-C_stage |t-t_j|>=m_i,0/2                (H11)

once the mesh is small at this fixed classical stage. This is the
same current-field check as FSL, not a freezing of h_i at t_j.

The physical compact-containment and time-modulus bounds are
independent of zeta. Along a subsequence zeta_n decreasing to zero,
SLO's laws and excess-control occupations converge to mu_t and a
bounded even occupation density. The feature masses pass to the
limit and remain at least m_i,0. On this actual band H6 applies.

If zeta_n->0 and (t_n,mu_n) converge in any tight positive-feature
band, the output scalar objectives converge uniformly on [-1,1]
on output compacts. Their LIMIT has the unique minimizer H6.
Hence theta_zeta_n converges to theta_0, even though no curvature
constant uniform in N or over all outputs was imposed. Kernel
tails and H9 give convergence of Abar_zeta_n to Abar_0. The same
sequential argument gives local uniformity on compact source and
mark sets and on the compact tight parameter family supplied by
the actual laws.

Pass the RAW value gap as in FSL section 7. If V_zeta is the
maximum of int_E control Abar_zeta dm over the original feasible
box, then

    |V_zeta-V_0|<=Q int_E |Abar_zeta-Abar_0|dm.         (H12)

Exact regularized optimality, compact convergence and physical
tightness make the integrated nonnegative raw value gap vanish.
Both full source constraints pass to the occupation limit. The
usual reference-row replacement on an occupation-null set restores
everywhere feasibility. SLO's bounded-annular forward uniqueness
then identifies the limiting marginals with the ordinary
conservative Poisson-thinning Markov law of the limiting row.

## 5. Conclusion and scope

There exists an actual common source-feasible phase law whose row
maximizes the raw observer-AVERAGED second difference H7 on its own
marginal, almost everywhere in source and time. Its hinge decision
is unique and interior at every output for almost every observer;
the balancing identity H4 is exact. No auxiliary output penalty
remains in the final law or objective.

The construction is at fixed classical stage, controlled annulus,
strict slack, feature level and positive observation age, with the
same full stable background and true receiving values. It neither
proves uniqueness of the nonlinear feedback evolution nor passes
the singular observation face, removes slack, or establishes a
uniform-stage propagation estimate. In particular it does not
show that the new joint receiving Bregman reserve pays the actual
removed covariance copy.
