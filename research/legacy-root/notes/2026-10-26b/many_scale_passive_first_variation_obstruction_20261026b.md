# A many-scale obstruction to an arbitrary-prior passive first-variation budget

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Status: auxiliary obstruction with complete proof below; independent audit
requested. This is a FROZEN-PRIOR result, not an actual PDE trajectory or a
counterexample to the repository's Holder target.

The binary full-rectangle theorem BFR is valid for its two deterministic
labels. It does not extend uniformly to arbitrary finite priors and bounded
labels, even in one spatial dimension with all initial velocities equal,
if the permitted scalar jump map can depend on current-clock size q.
A much finer hidden color can correlate with the current diffusivity and
produce an effect linear in each visible color increment. Bounded stopped
martingales have arbitrarily large sums of such increments while retaining
bounded terminal color.

Read inputs: `binary_passive_full_rectangle_bound_20261026b.md`
(51b0539d739d9c618ee05f22a0b23b69b049e026) and
`unconditional_clock_entropy_balance_20261026b.md`
(a356f8f9c32197264d407f4c106c30b1e9e71d20). The first variation below is
exactly UCE6's residual after the coefficient-one mixture defect is retained.

## MPF1. Statement and exact scope

Fix alpha in (0,1), nu(dq)=c_alpha q^(-1-alpha)dq, a stable copied kinetic
covariance C_h, and a fixed observation-amplitude interval
0<a_0<a_1<infinity. There are finite priors P_N supported on distinct
points (y,0), labels 0<=F_N<=1 on those points, and scalar maps

    T_(q,y)(b)=c_q(y)b,    1/sqrt(2)<=c_q(y)<=sqrt(3/2),

such that, if T_N(q,h,a) denotes the passive first variation

    T_N=integral [2m(q_1-q_col)-m^2(p_1-p)],
    m=(G_(2aC_h)*(F_N P_N))/(G_(2aC_h)*P_N),                (MPF1.1)

there are finite unions R_N of disjoint positive q/h rectangles with

    integral_(R_N) dh nu(dq) integral_(a_0)^(a_1)
                    E_copy T_N(q,h,a) da/a >= c sqrt(N)-C. (MPF1.2)

Constants c>0 and C are independent of N. In particular, none of

    integral dh nu(dq) da/a [E_copy T_N]_+,
    E_copy integral dh nu(dq) da/a [T_N]_+,
    E_copy integral dh nu(dq) da/a |T_N|                   (MPF1.3)

has a prior-uniform finite bound. These lower bounds also hold on finite
rectangles containing R_N when the displayed integrand is a positive part
or absolute value. The maps generate genuine increment-even kernels with
fixed two-sided stable comparability, as checked in MPF6.

This does NOT show divergence or unboundedness of the FULL SIGNED integral
over an entire q/h rectangle or quadrant: contributions outside R_N may
cancel it. Nor does it impose the physical equation or a small source/
energy budget on a trajectory. Those distinctions are essential.

## MPF2. A one-scale exact calculation with a hidden color

First allow a latent-label experiment with independent signs b,H in {-1,1}
and spatial means b (all velocities zero). Attach the color

    F=z_0+delta b+epsilon H,

where z_0 is an arbitrary common offset. Fix a positive definite kinetic
covariance C=[[M_2,-M_1],[-M_1,M_0]] with M_1>0. Set

    B=M_2-M_1^2/M_0>0,  mu=M_1/M_0>0,  t=2aB.

The scalar sufficient observation is w=x+mu v. Before a jump it has
conditional law b+N_t, and the posterior mean is

    m(w)=z_0+delta u(w),   u(w)=tanh(w/t).                  (MPF2.1)

The fine sign H is hidden from this pre-observation. For current size k>0
choose the variance

    c_(b,H)^2=1-eta H b,    eta=1/2.                       (MPF2.2)

After the passive jump, w has conditional law
b+N_(t+mu^2 k(1-eta Hb)). Expanding (MPF1.1) in delta gives the EXACT identity

    T=2 epsilon delta A(C,k,a)+delta^2 D(C,k,a),            (MPF2.3)

where

    A=E[H u(w_post)],
    D=E[2b(u(w_post)-u(w_pre))
                         -(u(w_post)^2-u(w_pre)^2)],
    |D|<=6.                                              (MPF2.4)

The common offset cancels because the channel preserves total mass and
mean color; E[H u(w_pre)]=0. No term proportional to epsilon^2 appears,
since the pre-posterior contains no H.

The coefficient A is STRICTLY POSITIVE for every such covariance, every
k>0 and every a>0. To see this, define

    M(v)=E tanh((1+N_v)/t),
    v_-=t+mu^2 k(1-eta),  v_+=t+mu^2 k(1+eta).

Symmetry in b gives

    A=[M(v_-)-M(v_+)]/2.                                 (MPF2.5)

For all v>0, Gaussian differentiation yields
M'(v)=(1/2)E u''(1+N_v)<0. Indeed u'' is odd and strictly negative on
(0,infinity), while for x>0 the shifted normal density satisfies
phi_v(x-1)>phi_v(x+1). Pairing x and -x in the expectation makes the sign
strict. Hence v_-<v_+ proves A>0. Also 0<A<=1.

This is a finite-jump statement, not a small-k approximation. Positive
linear production holds for every realized copied covariance, so averaging
outside a favorable compact covariance event cannot add a negative
linear term. The remaining error is globally O(delta^2).

## MPF3. A bounded terminal color with N visible increments

Let b_1,...,b_N,H be independent uniform signs. Put

    delta_N=kappa/sqrt(N),   kappa=1/32,
    S_j=delta_N sum_(i=1)^j b_i,
    tau=inf{j>=1: |S_j|>=1/4},
    L_j=S_(j min tau),    A_n=1_{tau>=n}.                  (MPF3.1)

If the threshold is never crossed before N, take tau=infinity. The
stopped process L_j is a bounded martingale, and

    L_n=L_(n-1)+delta_N A_n b_n,
    |L_N|<=1/4+delta_N,
    P(A_n=1)>=1-16 kappa^2=:p_*>0.                       (MPF3.2)

The probability estimate follows from the L2 maximal inequality for the
UNSTOPPED partial sums: P(max_(j<=N)|S_j|>=1/4)<=16 N delta_N^2.
Set epsilon=1/8 and attach the terminal color

    F_N=1/2+L_N+epsilon H.                               (MPF3.3)

It lies in [0,1], uniformly in N. Conditional on a prefix through level n,
E[L_N|b_1,...,b_n]=L_n. The fine sign H remains independent of that
conditional expectation. The essential accounting is that
N delta_N=kappa sqrt(N), while N delta_N^2=kappa^2.

## MPF4. Realize all labels at distinct spatial points

For a separation parameter r in (0,1/3), set

    Y_(N,r)=sum_(j=1)^N r^j b_j+r^(N+1)H,
    P_(N,r)=Law(Y_(N,r),0).                              (MPF4.1)

All 2^(N+1) points are distinct: at the first differing digit the leading
separation exceeds the sum of the subsequent tails. Therefore (MPF3.3)
is a single-valued bounded color on this finite prior, with no actual
coincident-state ambiguity.

Define the kinetic scales

    d_n=r^n,
    h_n=d_n^(2alpha/(1+2alpha)),
    q_n=d_n^(2/(1+2alpha)),
    R_n=[h_n,2h_n] x [q_n,2q_n].                         (MPF4.2)

Take r small enough that the q intervals are pairwise disjoint. When
q belongs to [q_n,2q_n], prescribe at the atom coded by its signs

    c_q(Y_(N,r))^2=1-eta H A_n b_n.                      (MPF4.3)

Outside these q intervals set c_q=1. Extend this definition to all other
spatial points by c_q(y)=1. This is a measurable coefficient, and its
values remain in [1/2,3/2] after squaring. Only finite sets of spatial
points and finitely many q intervals are used for each N,r.

At h=h_n u, q=q_n k, with u,k in [1,2], rescale phase observations by
(x,v)->(x/d_n,v/sqrt(q_n)). Stable covariance scaling gives the marginal
law C_u. Also

    dh nu(dq)=c_alpha du k^(-1-alpha)dk,                  (MPF4.4)

because h_n q_n^(-alpha)=1. This is the critical scale invariance.

As r tends to zero with N,n fixed, each prefix (b_1,...,b_(n-1)) becomes
an isolated cluster on this normalized scale. Its two current means tend
to +/-1, and all finer digits, including H, coalesce within those means.
Within a prefix the conditional mean of the terminal color is

    1/2+L_(n-1)+delta_N A_n b_n+epsilon H.                 (MPF4.5)

This follows from the stopped-martingale conditional expectation, not an
assumption that future increments vanish pointwise. The endpoint channel
on this q band depends only on the prefix, b_n and H, so replacing the
collapsed terminal color by that conditional mean is exact in the limit.

For completeness, convergence of the first variation follows directly
from its expectation form (MPF2.4): for fixed positive definite C_u and
finite Gaussian realizations, the Gaussian likelihoods of all other
prefix clusters vanish relative to the current cluster as their distances
diverge; the finer-digit means converge to +/-1. Hence the pre-posterior
at both the pre- and post-observation converges to the isolated-cluster
posterior. All colors/posteriors are in [0,1], so the integrands are
uniformly bounded. Dominated convergence applies first to Gaussian
observations, then to the copied covariance and the compact u,k,a ranges.
No prior density, moment uniformity or covariance tail estimate is needed.

If A_n=0, the prefix's stopped color is already constant apart from the
hidden H and the limiting pre-posterior is constant; its first variation
is zero. If A_n=1, the limit is precisely (MPF2.3). Thus

    lim_(r->0) integral_(R_n) dh nu(dq) integral da/a E_copy T
       =P(A_n=1) [2 epsilon delta_N a_*-delta_N^2 O(1)],   (MPF4.6)

where the same constant

    a_*=c_alpha integral_1^2 du integral_1^2 k^(-1-alpha)dk
                  integral_(a_0)^(a_1) da/a E_copy A(C_u,k,a)>0

works for every n and N. Strict positivity follows from MPF2 and
C_u positive definite with M_1>0 almost surely. The O(1) bound is uniform
and follows from |D|<=6 and the finite normalized parameter volume.

## MPF5. Sum the finite rectangles

Summing the finitely many limits in (MPF4.6) gives

    lim_(r->0) sum_(n=1)^N integral_(R_n) E_copy T
       >=2 epsilon p_* a_* N delta_N-C N delta_N^2
       =2 epsilon p_* a_* kappa sqrt(N)-C kappa^2.        (MPF5.1)

Here and below the q/h/a measures are as in MPF4.6. For each finite N,
choose one sufficiently small r=r_N so that the finite sum differs from
its limit by at most one. This defines an actual finite prior P_N, actual
distinct support points and actual measurable coefficients. Its union
R_N=union_(n=1)^N R_n satisfies (MPF1.2).

For any integrable real function X, [E X]_+<=E[X]_+<=E|X| and [E X]_+
majorizes E X on every set. Applying these inequalities and Tonelli to
the finite union proves every divergence assertion in (MPF1.3). The
argument proves a signed lower bound on this UNION; it does not silently
replace it by a full signed-rectangle lower bound.

## MPF6. These maps generate admissible stable-comparable kernels

The current Gaussian mixture at a fixed state y has density

    K_y(w)=integral_0^infinity nu(dq)
                 (2pi c_q(y)^2 q)^(-1/2)
                       exp[-w^2/(2c_q(y)^2 q)].           (MPF6.1)

It is even in w. Write c_-=1/sqrt(2), c_+=sqrt(3/2). Pointwise in q,y,w,

    (2pi q)^(-1/2)c_+^(-1) exp[-w^2/(2c_-^2q)]
       <= Gaussian_(c_q(y)^2q)(w)
       <=(2pi q)^(-1/2)c_-^(-1) exp[-w^2/(2c_+^2q)].       (MPF6.2)

Integrating q^(-1-alpha) and substituting z=w^2/q gives constants
0<lambda_alpha<=Lambda_alpha<infinity such that

    lambda_alpha |w|^(-1-2alpha)<=K_y(w)
             <=Lambda_alpha |w|^(-1-2alpha),  w!=0,       (MPF6.3)

uniformly over N,r and y. Thus current-size dependence has not introduced
an inadmissible radial degeneracy. The corresponding tail maps themselves
are odd and uniformly bi-Lipschitz, with the same fixed constants.

## MPF7. What this rules out and the next actual obligation

The compensated first variation can retain a large positive contribution
over many scales for general bounded colored priors. The favorable UCE
mixture defect already has been subtracted: it is not missing from this
calculation. BFR's deterministic binary-label theorem is unaffected,
because each observed split here carries a separate unresolved color H.
A fixed-fraction omission of the defect is not involved either.

Consequently a proof of the target cannot extend BFR by asserting a
prior-uniform absolute or positive-part frozen-current budget for the full
allowed q-dependent class. A viable argument may still use signed
cancellation across the full q/h rectangle, actual physical-time evolution,
original solution energy, or additional coupling between color and current
coefficients supplied by the PDE. This note supplies none of those. In
particular the finite priors and values here have not been realized as an
admissible bounded-source classical solution over a uniform positive time.
