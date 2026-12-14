# An actual source-feasible optimizer for filtered Brier overlap

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **FSL37**.
Status: proved fixed-stage, finite-annulus, positive-age actual-law
construction; independent audit requested. No current/copy domination
or propagation estimate is asserted.

## 1. Exact antecedents and the denominator issue

Read the complete SLO35 source
`../../2026-11-22-rigorous-transfer/notes/communication_self_consistent_height_constrained_annular_law.md`,
exact `4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, and its complete
matching audit `21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`. Read also
QKO37, `111ac9a40127c5d79e377ffae7a4770a8d177a1e`, and FBO37,
`potential_filtered_brier_overlap_complete_current_and_endpoints.md`,
exact `166b2fe9a732d3364fcf53deaa3ccc0375588b5e`, with audit
`ee5e61683cc9106571fe60f153240ece1652e315`.

SLO's generic theorem needs a bounded, jointly locally continuous
raw annular objective. FBO's filtered denominator need not be positive
on every trial probability: a measure can be supported entirely where
both filtered features vanish. The proof below regularizes the
objective globally, constructs genuine laws first, and removes that
regularization only on the positive-feature-mass band forced by their
ACTUAL source inequalities. It does not normalize the physical prior
or add artificial physical cohorts.

## 2. Fixed data and the raw objective to be attained

Fix one finite classical native cap stage, one symmetric controlled
annulus E, one terminal T, and one strictly positive observation-age
cutoff epsilon_obs<T. The optimized interval is [0,S], S=T-epsilon_obs.
Fix H,L with u_0<L<H/2, all observer parameters, and either the Gaussian
kernel or the universal corrected kernel rule from FBO. Any potential
cutoff is also fixed at this point. None of these data is retuned after
constructing the law.

Retain SLO's full background row a>0, upper row b>a, Q=b-a, and
positive source slack eta. The controlled row is a+theta 1_E, with
theta even and 0<=theta<=Q. Every small and large background stable
mark remains. The original strict reference row and both source
constraints are precisely those of SLO:

    (Y+L_q)f_i+delta_src J_i<=C(t)+eta, i=0,1.           (S1)

Use the genuine buffer u'=-C-2eta, so h_i=f_i+u satisfy
`A_q h_i+delta_src J_i<=-eta` for every feasible row. Define

    a_i=(1-h_i/L)_+, g_i=a_i^2, G=g_0+g_1<=1.           (S2)

Assume each entrance feature mass is positive:

    m_i,0=int g_i(0,z)mu_0(dz)>0.                       (S3)

The native two-anchor entrance ensures this for L>u_0 and a sufficiently
accurate later classical stage. If desired L>=2u_0 and sufficiently
small own births give a structural positive lower bound for both masses.

For the actual independent observer N and a trial probability mu, put

    b_i,N=k_N*(g_i mu), p_N=b_0,N+b_1,N,
    r_N=b_1,N/p_N,
    Psi_0,N(t,z;mu)=int k_N(t,y-z)
              [g_0(t,z)r_N(t,y)^2+g_1(t,z)(1-r_N(t,y))^2]dy. (S4)

At zero filtered mass one may assign r_N=1/2 to define a bounded
Borel extension; no continuity there is claimed or used in the final
limit. The raw annular objective to be optimized is

    Abar_0(t,z,w;mu)=E_N delta_w^2 Psi_0,N(t,z;mu).       (S5)

All source translations in S5 are the true current physical velocity
receivers (L_t w in the common free chart). The average over N is
taken BEFORE optimization. The final row never sees realized N.

## 3. A universally continuous objective regularization

Choose once a smooth strictly positive probability density rho(y)
in the common output chart, independent of mu and N. For zeta>0
define

    b_i,N^zeta=b_i,N+zeta rho,
    p_N^zeta=b_0,N+b_1,N+2zeta rho,
    r_N^zeta=b_1,N^zeta/p_N^zeta.                        (S6)

These are auxiliary OUTPUT arrays only. The actual source measure
and its constraints are unchanged. They are the arrays of the
regularized concave objective

    F_N^zeta=int b_0,N^zeta b_1,N^zeta/p_N^zeta dy,

whose first variation in the original mu is exactly S4 with r_N
replaced by r_N^zeta; the fixed zeta rho terms have zero variation.
Write that test as Psi_zeta,N and its averaged second difference as
Abar_zeta. Uniformly over every mu,N,zeta,

    0<=Psi_zeta,N<=1, |Abar_zeta|<=4.                    (S7)

For every fixed zeta>0, Abar_zeta satisfies SLO's global local-
continuity premise. To check this, let (t_n,z_n,w_n,mu_n) converge
with weak convergence of probabilities and t_n,t<=S. For almost
every fixed N there is no covariance jump at the deterministic limit
t, and the positive-age covariances have finite upper and positive
lower bounds on a neighborhood. The same realized potential rule
is continuous on that neighborhood as in QKO. The kernels therefore
converge locally uniformly and in L1 there, with Gaussian tail bounds.

Bounded continuity of the current-time g_i and weak convergence
give locally uniform convergence of b_i,N. The denominator in S6
is at least 2zeta rho on every output compact, even when the trial
filtered mass is zero. Thus r_N^zeta and the backprojection converge
locally uniformly after an output-tail split. The uniform bound S7
permits dominated convergence over N, proving the required averaged
joint continuity. No lower observed density over the entire output
space or uniformly over N is assumed.

## 4. First construct the genuine regularized laws

For each fixed zeta>0 apply SLO's generic theorem to Abar_zeta.
The feasible control sets, strict reference margin and both original
height constraints are unchanged. Its quadratic control regularizer
and lagged-marginal construction therefore give a deterministic Borel
even row q_zeta=a+theta_zeta 1_E and an ordinary conservative Markov
law mu_t^zeta, satisfying S1 everywhere after the usual null-set
reference replacement. For its ACTUAL marginal,

    theta_zeta maximizes int_E theta Abar_zeta(t,z,w;mu_t^zeta)m(dw)
                                            for mu_t^zeta dt-a.e. (t,z), (S8)

where m=nu/2 on E. The physical process is still the exact constant-a
stable kinetic background plus finitely many annular proposals; all
initial cohorts use the same phase row.

This first step can be performed separately for each zeta. Uniform
continuity moduli as zeta decreases are unnecessary: the inner SLO
mesh/control-regularization limit is already completed before removing
zeta. Its physical compact-containment and time-modulus bounds depend
only on the fixed row bounds, stage, annulus and initial law, not on
the objective or zeta.

## 5. The positive-mass band is supplied by the actual source ledger

For EVERY feasible row, the exact convex receiving inequality from
FBO gives

    A_q g_i>=(2a_i/L)(eta+delta_src J_i)+Gamma_q(a_i)>=0. (S9)

The C^{1,1} cutoff square has its legitimate full stable generator;
smooth approximation with bounded second differences justifies the
bounded Dynkin formula. Therefore, on each actual regularized law,

    int g_i(t,z)mu_t^zeta(dz)>=m_i,0, 0<=t<=S.          (S10)

This is an independent source-feasibility fact, not a property of an
observer-conditioned or normalized filtered law.

The lagged objectives in the inner SLO construction keep g_i at the
CURRENT time t, not at the old mesh time t_j. At this fixed classical
stage g_i is globally uniformly continuous in time; indeed its stage
derivative bounds and common exterior plateau give

    ||g_i(t,.)-g_i(t_j,.)||_infinity<=C_stage |t-t_j|.

Every finite lagged law is itself source feasible, so

    int g_i(t,z)mu_(t_j)^zeta(dz)
                 >=m_i,0-C_stage mesh>=m_i,0/2          (S11)

for small enough mesh. This checks the current-field/lagged-prior
compatibility explicitly. The two-stage proof does not need a rate
uniform in the classical stage; those implementation parameters are
chosen after the stage is fixed, as in SLO.

## 6. Remove output regularization on the actual positive-mass histories

Take zeta_n decreasing to zero. SLO's objective-independent tightness
gives a subsequence with

    mu_t^n -> mu_t weakly, uniformly in t in bounded-Lipschitz distance,
    theta_n mu_t^n dt m -> rho_control,
    0<=rho_control<=Q mu_t dt m.                         (S12)

The original fields g_i(t,.) are bounded continuous and uniformly
time-continuous at this stage. Tightness and S10 imply

    int g_i(t,z)mu_t(dz)>=m_i,0, for every t.             (S13)

On this limiting band each unregularized b_i,N is strictly positive
at every output, for almost every N. Thus the raw test S4 is well
defined on the entire actual marginal curve.

More precisely, if zeta_n->0 and (t_n,mu_n) converge while
`int g_i(t_n)dmu_n>=m_i,0/2`, the same fixed-N continuity proof as
section 3 now uses positivity of the LIMITING b_i,N on each output
compact instead of 2zeta rho. It proves

    Abar_(zeta_n)(t_n,z_n,w_n;mu_n)
                  ->Abar_0(t,z,w;mu)                    (S14)

for convergent compact source/mark parameters. The bound S7 again
permits observer dominated convergence. Sequential compactness then
makes this convergence uniform on every compact source/mark set and
on the compact family of actual tight positive-mass parameters arising
in S12. The same argument proves local continuity of Abar_0 on that
band. No continuity at zero filtered mass is asserted.

## 7. Pass the RAW value gap, all constraints and the actual law

Let F(t,z) be SLO's unchanged feasible even box with both full-tail
height inequalities. On the positive-mass band set

    V_0(t,z,mu)=max_(theta in F(t,z)) int_E theta Abar_0 dm.

Strict-reference mixing proves its local continuity just as in SLO.
Also at fixed t,z,

    |V_zeta-V_0|<=Q int_E |Abar_zeta-Abar_0|dm.          (S15)

Since theta_n is exactly optimal for its regularized actual objective,
the nonnegative raw value gap on mu_t^n is bounded by twice the
right side of S15. Equations S14--S15 make its integral tend to zero
on compact source sets. Outside them, S7 and uniform physical tightness
control the error. Passing the resulting zero integrated value gap
through S12 yields

    theta_*(t,z,.) maximizes int_E theta Abar_0(t,z,w;mu_t)m(dw)
                                              for mu_t dt-a.e. (t,z). (S16)

Here theta_* is the Borel even Radon--Nikodym density of rho_control.
Both source constraints pass to this occupation limit by testing their
continuous finite-stage coefficients. Replace theta_* by the reference
row on the Borel occupation-null exceptional set; it is then feasible
at every source without altering the limiting equation or S16.

The weak forward equation retains the SAME full constant stable
background and a bounded annular perturbation. SLO's fixed-row mild
equation and total-variation Gronwall uniqueness identify its marginal
curve with the ordinary conservative Poisson-thinning Markov law for
q_*=a+theta_*1_E. This is an actual self-consistent phase feedback,
not merely a formal control occupation. No uniqueness of the nonlinear
optimizer evolution is claimed.

## 8. Conclusion and limits of the construction

There is a genuine conservative common law, independent of realized
observer N, on which both original cap source constraints hold and
the raw AVERAGED FBO annular objective is maximized almost everywhere.
Its actual feature masses obey S13, and the full source/receiving
ledgers of FBO apply. The auxiliary zeta rho arrays have disappeared
from the final functional, law and objective.

The statement is for the declared finite classical stage, controlled
annulus, positive slack and positive observation-age band. It supplies
no singular observation-face or zero-slack limit and no uniform
classical-stage current estimate. A feasible reference continuation
may be attached after S, but the raw optimization statement is only
on the predetermined strip. Changing the terminal, potential or
feature level afterward would require another argument.

In particular S16 is optimization of the RAW second difference of
S4, including all true receiving feature values. It is not optimization
of a source-completed coefficient, and it does not imply that the
unpaid feature/kernel cross or the entire FBO current is nonnegative.
