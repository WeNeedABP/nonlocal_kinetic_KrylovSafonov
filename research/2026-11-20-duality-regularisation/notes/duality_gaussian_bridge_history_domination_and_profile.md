# Residual PMG history has a same-base Gaussian dominator with a tunably paid terminal profile

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **GHP34**, version 2.
The exact first version is retained at
`versions/duality_gaussian_bridge_history_domination_and_profile_17def03.md`,
blob **17def0388b974358a4d939dae00ae2df4459567b**. This version imports
RGT34's sharper rank-direction shift comparison: ONLY the remaining
mirror is enlarged, so the physical BASE observer is now unchanged.
Status: positive same-law kernel comparison and exact Gaussian-profile
identities. The entrance profile and complementary clock-shape region
remain explicit obligations.

Exact inputs: PMG34 **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**;
RGT34 **5ef555784a4c9e931ff6b33cbfbfe58f4a7588c7**, read in full;
AGR34 mathematical version **ab02305b2aeab71aa59700ce6caee519ec0631a6**;
FCH34 **1ca0462642aaafe0772c3341afc44a5672f9162f**;
V18 **b4f1effbab70812ee7018ccef8cd7cf6eda44092**. All statements start
at a finite classical cap and a positive base covariance. The original
pre-parent and complete future residual clock are retained. The
pointwise comparison below agrees with RGT; the new step is to retain
its Gaussian interior profile and compute its exact weighted cost.

## 1. Put the residual PMG back in its Brownian coordinate

Fix a residual original mark Q and fraction s. Write

    eta=Qs, q=Q-eta, c_-Q<=theta<=c_+Q.

The residual endpoint tilt has fixed positive lower and upper bounds.
In the underlying endpoint-tilted Brownian coordinate let
`w=sqrt(theta)B_s`. PMG gives, uniformly in the original incoming row,

    density(w)<=C gamma_(c_+ eta)(w),
    |W_s-w|<=L sqrt(q),
    U_i(s,w)=E[u_i(original receiver)|actual bridge past]
                 >=c_H (G_(c_-q)u_i)(z+D w),         (GHP1)

where u_i=1+tau rho_M(H_i)>=1, and G_v denotes centered Gaussian
velocity convolution of actual variance v. The last estimate follows
from the exact conditional endpoint tilt and centered Gaussian
comparison. It averages the ORIGINAL height field, not a frozen feature.

Keep the original base heat matrix C>0. The residual current observation
has actual covariance `2(C+bq DD^T)`. Choose b'>b; RGT4's exact Gaussian
comparison, valid for |delta|<=L sqrtq, is

    gamma_(2(C+bq DD^T))(Y-D delta)
       <=C_shift gamma_(2(C+b'q DD^T))(Y),
    C_shift=(b'/b)^(d/2) exp[L^2/(4(b'-b))].          (GHP2)

Only the rank-d remaining mirror changes. The base C does NOT change.
The inequality follows by completing the square in the added covariance
`2(b'-b)q DD^T`; its determinant factor is at most (b'/b)^(d/2).
At q=0 the two currents coincide and the endpoint comparison is exact.

Multiplying GHP1--2 before integration gives the pointwise density bound

    n_i^R(y;Q,s,b)
       <=C_(p,b,b') int mu(dz)int gamma_(c_+eta)(w)dw
              gamma_(2(C+b'q DD^T))(y-z-Dw)
                           [(G_(c_-q)u_i)(z+Dw)]^(-p). (GHP3)

The constant includes c_H^(-p) and C_shift. It is finite at fixed
b,b'>0 but need not stay bounded as b'-b decreases to zero. The same
comparison for the frozen incoming feature replaces the final inverse
mean by u_i(z)^(-p), and has no c_H^(-p) loss.

## 2. The reference is an actual common-Gaussian branch bridge

Put

    k=c_+/c_-, eta_G=k eta, q_G=q,
    Q_G=eta_G+q_G, s_G=eta_G/Q_G.                    (GHP4)

The right side of GHP3 is exactly the arithmetic-height population of
the common Gaussian physical branch of actual variance c_-Q_G, filled
by its ordinary Brownian bridge. Its current variance is c_+eta, its
remaining endpoint variance is c_-q_G, and its observation heat matrix
is `C+b'q_G DD^T`. Its original incoming parent is the SAME mu.
Coordinatewise monotonicity of Hellinger therefore gives

    E_R(Q,s;b)<=C_(p,b,b') E_G(Q_G,s_G;b').           (GHP5)

The notation b' on E_G describes its artificial MIRROR, not its base
observer; that base is still the original C on both physical faces.
No actual residual endpoint has been replaced.

The original Palm measure is

    nu_a(dQ) Q ds=c_a(eta+q)^(-1-a)deta dq,
                          a=sigma/2.

Under GHP4 it becomes

    (c_a/k)(eta_G/k+q_G)^(-1-a)deta_G dq_G
       <=c_a k^a(eta_G+q_G)^(-1-a)deta_G dq_G.        (GHP6)

In the kinetic Gramian C=b Gamma, with
`c0=S0-S1^2/S2>0`, the trace leverages are

    kappa_b(q)=d/[2b(q+c0)],
    kappa_ref(q)=d/[2(b' q+b c0)].

Their ratio lies between one and b'/b. Thus the complete residual
linear history is bounded by a structural multiple of this Gaussian
filled history on the SAME base observer. Including the actual branch
rates costs only the fixed ratio (1-c)/c. The frozen-pre risk-log
history has the analogous domination, with its raw reference mass
enlarged by a fixed factor if needed.

All Q and fractions are kept. The remaining-variance cutoff
q<=epsilon c0 is unchanged. The pre-law does not acquire a Q_G
dependence: current branch marks have deterministic exogenous
compensators and lie after the original pre-history. The same future
residual clock is retained. These are exactly the Palm matching points
in RGT/FCH, not a substitution of one history-dependent row for another.

## 3. A Gaussian mirror has a favorable entrance

Fix Q=Q_G for this section. Let

    m_i=G_(c_-Q)u_i,
    E_pre=J_C(u),
    E_G(0)=J_(C+b'Q DD^T)(m),
    E_G(1)=E_post.

This Gaussian mark is NOT part of the future residual clock used by
the observer. The physical base is therefore C on both sides. Adding
its artificial mirror at entrance gives the exact FAVORABLE identity

    E_G(0)-E_pre-DJ_C(u)[m-u]
       =B_C(m,u)+[J_(C+b'Q DD^T)(m)-J_C(m)]>=0.     (GHP7)

The second term is a genuine heat increment of the mean-height
population. It is not the negative incoming-copy debit of a revealed
residual-clock mark.

Choose `b'<=c_-/[4(2p+1)]`. The Gaussian bracket is constant, so V18
has no coefficient-contrast error. With
`I_s=(1/4)int e_s|D^T grad log(n_1/n_0)|^2`,

    dE_G(s)>=c_-Q/[4(2p+1)] I_s ds
                         +[2(p+1)]^(-1)dS_s>=0.    (GHP8)

The finite Gaussian action therefore obeys

    A_G^fin=E_post-E_pre-DJ_C(u)[m-u]
       >=B_C(m,u)+Delta_heat(m)
                    +c_F Q int I_s ds+eta_p S_G.   (GHP9)

In particular the nonnegative profile measure `dV_s=dE_G(s)` has

    V_total=E_G(1)-E_G(0)<=A_G^fin.                 (GHP10)

In FCH's two-clock experiment A_G^fin=B_G+C_G is the retained physical
Gaussian action. In AGR's averaged-clock experiment the linear action
is even larger by concavity:

    A_G^lin-A_G^fin
       =sum_i int T_i(pre)n_i,post-E_post>=0.       (GHP11)

At this SAME incoming population and base observer it equals N_Q+R_Q.
Thus either experiment pays the profile using its own declared action.
One must choose the appropriate experiment and cannot add both
allocations as independent sources.

## 4. Exact terminal-profile Hardy identity

Use the kinetic scalar c0 above. For any cutoff q_*>=0, Tonelli and
q=Q(1-s) give the EXACT identity

    int_0^1 Q kappa_ref(q) 1_(q<=q_*)
                                  [E_G(s)-E_G(0)]ds
      =d/(2b') int_[0,1]
          log[1+(b'/b)min(q_*,Q(1-v))/c0] dV_v.     (GHP12)

Each positive profile increment is counted only against its remaining
mirror weight. In particular, with A_G denoting the corresponding
finite or linear action of GHP10--11,

    q_*=S0:
    profile history <=d/(2b')log[1+(b'/b)S0/c0] A_G. (GHP13)

Only a clock-SHAPE logarithm occurs; no full-Q logarithm from
arbitrarily large physical marks remains on this region. The shape
factor is still correlated with the action and cannot be replaced by
its expectation without another argument.

On the stricter terminal region,

    q_*=epsilon c0:
    profile history <=d/(2b')log[1+(b'/b)epsilon] A_G
                    <=d epsilon/(2b) A_G.           (GHP14)

This is a TUNABLE source-relative payment on the exact physical base
observer and carrier. Combining GHP5--6 pays the profile PART OF THE
GAUSSIAN DOMINATOR for the residual history, retaining its finite
comparison constant. It does not claim a difference comparison
between E_R(s)-E_R(0) and E_G(s_G)-E_G(0). Choose epsilon small enough
to spend any prescribed fraction of the same Gaussian action after
all structural and branch-rate constants have been included.

## 5. The entrance part and the exact remaining obligation

The full Gaussian history additionally contains

    E_G(0) d/(2b')log[1+(b'/b)min(q_*,Q)/c0].        (GHP15)

Its height is the FULL-Q conditional mean G_(c_-Q)u. Native receiving
barriers may control this entrance piece; it has not been replaced by
the weaker pre-risk E_pre. Constant height features already show why
a generic full-history bound by A_G alone would be false.

The same-base improvement removes the covariance-amplitude ledger
mismatch of version 1. What remains is genuine: control GHP15 by the
native full-Q receiving geometry, and handle q>epsilon c0 (especially
nearly rank-one future clocks with S0>>c0). GHP13 retains the exact
correlated shape logarithm there. The complete frozen-pre incoming
heat debit remains its own source experiment and is not paid merely
by the actual arithmetic-height comparison.

The contribution is therefore a concrete reduction: the difficult
terminal PROFILE is now paid at an arbitrarily small fraction of the
actual same-base Gaussian action. Entrance geometry, the complementary
clock-shape region and the frozen-pre heat remain to be closed.
