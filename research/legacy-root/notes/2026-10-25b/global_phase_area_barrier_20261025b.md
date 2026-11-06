# A global terminal phase-area barrier from a backward Gram regularizer

Date: 2026-10-25. Author: `/root/direct_regularization`.
Status: complete auxiliary candidate, author checked; separate review requested.
This removes the positive spatial-span stopping condition from TPA for the actual simultaneous directional-tail coupling. A Gaussian perspective argument also gives a bound for iid samples of its actual one-coordinate marginal. It does not prove projected uniform integrability or the target Holder estimate.

Dependencies: the frozen-direction heat interpolation in `tail_transport_all_dimensions_20261025b.md` (TAD); the actual all-q baseline construction in `linear_tail_all_dimensions_20261025b.md` (LTA); and the phase-area calculation in `tail_coupled_phase_area_20261025b.md` (TPA). The calculations needed here are repeated. All dimensions d>=1 and all 0<sigma<2 are allowed.

## GPA1. Centered phase scatter and the exact regularizing matrix

For N states (x_i,v_i) in R^d times R^d, let X_i=x_i-xbar and V_i=v_i-vbar. Regard X,V as vectors in (R^d)^N and put

    A=|X|^2, B=|V|^2, C=X dot V,
    S=[[A,C],[C,B]],       Delta=det S=AB-C^2>=0.

For positive physical transport x_i'=v_i, define J=[[0,1],[0,0]]. Then

    T S=J S+S J^T,            T Delta=0.            (GPA1.1)

Set a_0=2/sigma>1 and choose a positive constant kappa later. For h>0 let

    C_h=kappa [[2h^(a_0+2)/(a_0(a_0+1)(a_0+2)),
                     -h^(a_0+1)/(a_0(a_0+1))],
                [-h^(a_0+1)/(a_0(a_0+1)), h^a_0/a_0]],
    g(h)=kappa h^(a_0-1).

Direct differentiation gives the exact Lyapunov equation

    C_h'+J C_h+C_h J^T=g(h)e_v e_v^T.             (GPA1.2)

Equivalently,

    C_h=integral_0^h g(r)exp[-(h-r)J]e_v e_v^T
                                      exp[-(h-r)J^T]dr.

Its determinant and vertical inverse entry are

    det C_h=kappa^2 h^(2a_0+2)
                         /[a_0(a_0+1)^2(a_0+2)],
    (C_h^(-1))_(vv)=2(a_0+1)/(kappa h^a_0).       (GPA1.3)

Thus C_h is positive definite for every h>0. For beta>0 define

    F_h(S)=det(S+C_h)^(-beta/2),
    eta_h(S)=e_v^T(S+C_h)^(-1)e_v.

Since S is positive semidefinite, inverse-order monotonicity gives

    0<eta_h(S)<=2(a_0+1)/(kappa h^a_0).           (GPA1.4)

Trace(J)=0 and GPA1.2 imply

    (T-partial_h)F_h
                   =(beta/2)g(h)eta_h F_h.        (GPA1.5)

Indeed (T-partial_h)(S+C_h)=J(S+C_h)+(S+C_h)J^T-g e_v e_v^T; apply the log-determinant derivative. The sign of the h derivative is essential: h will be remaining physical time. Negative physical transport has the same statements with J replaced by -J and the off-diagonal entries of C_h positive.

## GPA2. Frozen-direction collision estimate with a general positive matrix

Fix a positive definite 2 by 2 matrix C_0=[[c,e],[e,d_0]], c>0, and set

    M_x=A+c,       Q=P-X X^T/M_x,
    W=V-(e/c)X,
    Z=det(S+C_0),

where P removes the block mean in (R^d)^N. On the centered subspace, 0<Q<=I and

    Z=M_x W^T Q W+M_x(d_0-e^2/c)>0.              (GPA2.1)

The covariance used below is allowed to be singular; no uniform full-rank diffusion at one direction is assumed.

At a frozen directional event (theta,q), interpolate its independent scalar tail marks as in TAD:

    dM_i(s)=a_i(s)dB_i(s),
    ell sqrt(q)<=a_i(s)<=L sqrt(q),       0<=s<=1.

The uncentered velocity covariance is D=diag_i(a_i^2 theta theta^T). Since Q is positive semidefinite,

    tr(QD)>=ell^2q[(N-1)-sum_i|X_i dot theta|^2/M_x]
                          >=ell^2q(N-2),
    (QW)^T D(QW)<=L^2q |QW|^2<=L^2q W^T QW.      (GPA2.2)

Direct Hessian differentiation of Z^(-beta/2), using GPA2.1, therefore gives the interpolation drift bound

    (1/2)tr[D D_V^2 Z^(-beta/2)]
       <=-(beta/2)q M_x
           [ell^2(N-2)-(beta+2)L^2]Z^(-(beta+2)/2). (GPA2.3)

Choose once and for all

    ell^2(N-2)>=2(beta+2)L^2.                      (GPA2.4)

Every theta,q averaged increment then has nonpositive sign. The martingale square identity also gives

    E Z(V+M(s)theta)<=Z(V)+M_x N L^2 q s.

Integrate GPA2.3 in s and apply Jensen to its negative power. Retain the q annulus

    [Z/(N M_x), 2Z/(N M_x)]

in the complete stable intensity (c_sigma/2)dtheta q^(-1-sigma/2)dq. All other scales are nonpositive. The same annular substitution as TPA gives

    L_joint Z^(-beta/2)
       <=-c_(beta,d) N^(sigma/2)
                   (M_x/Z)^(sigma/2) Z^(-beta/2). (GPA2.5)

The constant is positive and depends only on beta,d,sigma,ell,L. It is independent of N subject to GPA2.4, of C_0, and of the configuration. The all-q actual LTA construction is essential: its small-q linear slope lies in [ell,L], so this annulus is always present. A finite clock alone would require a regularization/cutoff condition.

For C_0=C_h, M_x/Z=eta_h. Thus GPA2.5 reads

    L_joint F_h<=-c_(beta,d)N^(sigma/2)eta_h^(sigma/2)F_h. (GPA2.6)

At fixed positive h all tests and their velocity Hessians are bounded globally. One can see this directly from GPA2.1 and d_0-e^2/c>0. The averaged small-q increment is O(q), the large-q rate is finite, and the displayed generator integral is well defined.

## GPA3. Absorbing the remaining-time derivative

By GPA1.4 and a_0 sigma/2=1,

    g(h)eta_h
      <=[2(a_0+1)]^(1-sigma/2) kappa^(sigma/2)
                                      eta_h^(sigma/2).        (GPA3.1)

Choose kappa>0, depending only on beta,N and the structural parameters, so small that

    (beta/2)[2(a_0+1)]^(1-sigma/2)kappa^(sigma/2)
                                  <=c_(beta,d)N^(sigma/2)/2.

Combining GPA1.5 and GPA2.6 gives the pointwise full backward-barrier inequality

    (T+L_joint-partial_h)F_h
       <=-(c_(beta,d)/2)N^(sigma/2)
                                 eta_h^(sigma/2)F_h<=0.       (GPA3.2)

No spatial span lower bound, stopping interval, velocity moment, or coefficient regularity enters this calculation. The coefficient maps may depend predictably on the full pre-event configuration, as permitted by the actual coupled construction.

## GPA4. Actual terminal inverse-area moments, uniformly in the approximation

Run any actual LTA coupled process with approximation parameter a>0 and arbitrary initial joint law. Fix a deterministic horizon t>0. For 0<delta<t, apply time-dependent bounded-test Dynkin to

    r -> F_(t-r)(S_r),          0<=r<=t-delta.

The source generator is GPA3.2. On h>=delta the test, its transport derivative, its h derivative and its jump generator are bounded; localization introduces no velocity moment requirement. Therefore

    E F_delta(S_(t-delta))<=E F_t(S_0)
                                  <=(det C_t)^(-beta/2).       (GPA4.1)

The last inequality follows from S_0>=0 and monotonicity of determinant on positive definite matrices. The actual process has no jump at a fixed deterministic time almost surely. Thus S_(t-delta)->S_t almost surely as delta->0. Fatou and C_delta->0 prove

    E Delta_t^(-beta/2)
       <=[a_0(a_0+1)^2(a_0+2)]^(beta/2)
                     kappa^(-beta)t^(-beta(1+2/sigma)).        (GPA4.2)

The left side uses the extended nonnegative inverse at Delta=0. The estimate in particular excludes a positive-probability collinear configuration at deterministic positive time for this sufficiently large coupled population. It is uniform in the actual approximation parameter a and in the initial law. No limiting raw measurable martingale problem is needed.

This is stronger than TPA5: its unregularized terminal estimate now holds globally, including starts with all positions and velocities identical, with no lower spatial-span stop. It still concerns a particular simultaneous-jump coupling until the next section's additional iid assumptions are imposed.

## GPA5. Convex Gaussian perspective transfers the area bound to iid samples

For now let beta=m be an integer at least 2. For every positive definite 2 by 2 matrix M, ordinary Gaussian integration gives

    det M^(-m/2)=pi^(-m) integral_(Y in R^(m by 2))
                                             exp[-tr(Y M Y^T)]dY. (GPA5.1)

Put Q_0=Y^T Y. It is positive definite for almost every Y when m>=2. For phase points z_i=(x_i,v_i) in R^(2d), centered as above, direct Gaussian completion of the square gives

    exp[-tr(Q_0 S)]
      =(N/pi)^d (det Q_0)^(d/2)
         integral_(b in R^(2d))
             product_i exp[-(z_i-b)^T(Q_0 tensor I_d)(z_i-b)]db. (GPA5.2)

For a finite nonnegative phase measure mu, define

    Psi_h(mu)=mass(mu) E_(normalized mu)^N F_h(S),
    Psi_h(0)=0.

Combining GPA5.1--2 and Tonelli represents Psi_h as a positive integral of

    mass(mu)^(1-N) [integral g_(Y,b)(z)dmu(z)]^N.

Each expression is the perspective of the convex function r->r^N, and is convex in mu. Therefore Psi_h is convex and degree-one homogeneous. At h>0 the kernel F_h is bounded and continuous, so this convexity also applies to arbitrary probability mixtures. No matrix-Gamma theorem or unproved complete-monotonicity statement is being invoked.

Now assume the actual one-coordinate coefficient rule uses only its own state, with iid initial states in the coupled system. LTA's conditional iid property gives, conditional on the entire common marked clock, one common conditional law mu_t^clock for every coordinate. Let mu_t=E mu_t^clock be the original actual one-coordinate marginal. Jensen and GPA4.1, followed by Fatou as h decreases to zero, give

    E_(mu_t^N) Delta^(-m/2)
       <=E_clock E_((mu_t^clock)^N) Delta^(-m/2)
       <=C_(m,d,N)t^(-m(1+2/sigma)).               (GPA5.3)

For the first inequality one can keep h>0, apply convexity, and then decrease h to zero along the explicit positive matrices using Fatou on the left and domination F_h(S)<=Delta^(-m/2) on the right. GPA4.2 provides the latter bound integrably. No monotonicity of C_h in positive-semidefinite order is assumed.

Any real beta>0 follows by choosing an integer m>=max(2,beta), choosing N for m, and applying Holder/Jensen to Delta^(-beta/2)=(Delta^(-m/2))^(beta/m). Thus the actual marginal's iid phase-area moment has the same beta scaling, with a possibly larger structural N. This averaged assertion must not be confused with a pointwise independent-coordinate generator inequality, which remains false in the previously identified singular-axis regime.

## Exact remaining gap

High inverse-area moments do not directly imply projected density uniform integrability. For example, on the event that all N positions lie in a spatial ball of radius r and all velocities in a fixed ball of radius R, Delta<=C N^2 r^2 R^2. The resulting marginal small-ball power is proportional to beta/N. Condition GPA2.4 requires N at least a structural multiple of beta, and this argument alone need not reach the spatial density exponent. It also controls fixed iid populations, not populations selected by current spatial rank.

The new global Gram barrier removes the span stopping loss and supplies a genuine terminal phase-area estimate for actual full-class approximants. A mechanism converting that estimate to sufficient local spatial concentration control, or to backward solution oscillation reduction, remains unproved.
