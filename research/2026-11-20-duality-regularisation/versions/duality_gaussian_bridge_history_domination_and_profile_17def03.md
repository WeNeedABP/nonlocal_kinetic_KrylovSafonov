# Residual PMG history is dominated by a common-Gaussian filled history; its terminal profile has a tunable source cost

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **GHP34**.
Status: positive same-law kernel comparison and exact Gaussian-profile
identities. The entrance profile and the complementary clock-shape
region remain explicit obligations.

Inputs: PMG34 **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**; AGR34's
mathematical version **ab02305b2aeab71aa59700ce6caee519ec0631a6**;
V18 **b4f1effbab70812ee7018ccef8cd7cf6eda44092**. All statements start
at a finite classical cap and a positive observer covariance. The
original pre-parent and complete future residual clock are retained.

## 1. Put the residual PMG back in its Brownian coordinate

Fix a residual original mark Q and fraction s. Write

    eta=Qs, q=Q-eta, c_-Q<=theta<=c_+Q.

The residual endpoint tilt has fixed positive lower and upper bounds.
In the underlying endpoint-tilted Brownian coordinate let
`w=sqrt(theta)B_s`. PMG gives, uniformly in the original incoming row,

    density(w)<=C gamma_(c_+ eta)(w),
    |W_s-w|<=C sqrt(q),
    U_i(s,w)=E[u_i(original receiver)|actual bridge past]
                 >=c_H (G_(c_-q)u_i)(z+D w),         (GHP1)

where u_i=1+tau rho_M(H_i)>=1, and G_v denotes the centered Gaussian
velocity convolution of variance v. The last estimate follows directly
from the exact conditional endpoint tilt, followed by centered Gaussian
comparison. It averages the ORIGINAL height field, not a frozen-feature
surrogate. The constant c_H>0 is structural and may be smaller than one.

Let the future residual-clock heat matrix be Gamma>0, and observe the
current phase with heat matrix `C_s=b[Gamma+q DD^T]`. The actual Gaussian
covariance is 2C_s. Since

    D^T C_s^(-1)D <=(bq)^(-1)I,

and |W_s-w|<=C sqrtq, completing the square gives the pointwise bound

    gamma_(2C_s)(y-z-DW_s)
       <=2^d exp(C/b) gamma_(4C_s)(y-z-Dw),           (GHP2)

in phase dimension 2d. Consequently each residual current population
satisfies

    n_i^R(y;Q,s,b)
       <=C_(p,b) int mu(dz)int gamma_(c_+eta)(w)dw
              gamma_(4b[Gamma+q DD^T])(y-z-Dw)
                           [(G_(c_-q)u_i)(z+Dw)]^(-p). (GHP3)

Here C_(p,b) includes c_H^(-p) and exp(C/b). It is finite at every
fixed b>0; it is NOT claimed uniform as b tends to zero.

The same comparison for the frozen incoming feature has no c_H^(-p)
factor: replace the final inverse mean by u_i(z)^(-p). Thus actual and
frozen-pre populations are both compared with their own correct
Gaussian reference experiment.

## 2. The reference is an actual common-Gaussian branch bridge

Put

    k=c_+/c_-, eta_G=k eta, q_G=q,
    Q_G=eta_G+q_G, s_G=eta_G/Q_G, B=2b.              (GHP4)

The right side of GHP3 is exactly the arithmetic-height population
of the common Gaussian physical branch of variance c_-Q_G, filled by
its ordinary Brownian bridge, at fraction s_G. Its current variance is
c_-eta_G=c_+eta, its remaining endpoint variance is c_-q_G, and its
observer heat matrix is B[Gamma+q_G DD^T]. Its raw incoming parent is
the SAME mu. Hence coordinatewise monotonicity of Hellinger gives

    E_R(Q,s;b)<=C_(p,b) E_G(Q_G,s_G;B).              (GHP5)

No actual residual endpoint has been replaced. This is a domination
by a separate positive experiment on the actual common Gaussian branch,
whose physical endpoint law is already present in AGR.

The original Palm measure is

    nu_a(dQ) Q ds=c_a(eta+q)^(-1-a)deta dq,
                          a=sigma/2.

Under GHP4 it becomes

    (c_a/k)(eta_G/k+q_G)^(-1-a)deta_G dq_G
       <=c_a k^a(eta_G+q_G)^(-1-a)deta_G dq_G.        (GHP6)

The trace leverages satisfy kappa_b(q)=2 kappa_B(q). Therefore the
complete residual linear history is bounded by a structural multiple
C_(p,b) of the Gaussian filled history at amplitude B. Including the
actual branch rates costs only the fixed ratio (1-c)/c. The frozen-pre
risk-log history has the analogous domination, with its raw reference
mass enlarged by a fixed factor if necessary.

This comparison preserves all Q and fractions. In particular the
remaining-variance cutoff q<=epsilon c0 is unchanged by the map. The
incoming pre-law does not acquire a Q_G dependence: current branch
marks have deterministic exogenous compensators, and the inserted
atom lies after the original pre-history. The same future residual
clock is used in the two experiments.

## 3. A Gaussian mirror has a favorable entrance

Fix Q=Q_G for this section and put C=B Gamma. Let

    m_i=G_(c_-Q)u_i,
    E_pre=J_C(u),
    E_G(0)=J_(C+BQ DD^T)(m),
    E_G(1)=E_post.

Unlike a residual clock mark, this Gaussian branch mark is NOT included
in the observer's future residual clock before its physical occurrence.
The physical base observer is therefore C on both sides. Adding an
auxiliary mirror at the entrance increases entropy. Exactly,

    E_G(0)-E_pre-DJ_C(u)[m-u]
       =B_C(m,u)+[J_(C+BQ DD^T)(m)-J_C(m)]>=0.       (GHP7)

The second term is a favorable genuine Gaussian heat increment of the
mean-height population. It is not the negative incoming-copy debit of
a revealed residual-clock mark.

Choose B<=c_-/[4(2p+1)]. The constant bracket has no coefficient-contrast
error. With the trace/Fisher convention of V18,

    dE_G(s)>=c_-Q/[4(2p+1)] I_s ds
                         +[2(p+1)]^(-1)dS_s>=0.     (GHP8)

Thus E_G is nondecreasing along the artificial mirror bridge. The
finite physical source-subtracted entropy increment A_G^fin satisfies

    A_G^fin=E_post-E_pre-DJ_C(u)[m-u]
       >=B_C(m,u)+Delta_heat(m)
                    +c_F Q int I_s ds+eta_p S_G.    (GHP9)

More directly, define the nonnegative profile increment measure
`dV_s=dE_G(s)` and V_total=E_G(1)-E_G(0). GHP7 implies

    0<=V_total<=A_G^fin.                             (GHP10)

The UNREVEALED linear physical action in AGR is even larger, because
concavity of Hellinger gives

    A_G^lin-A_G^fin
       =sum_i int T_i(pre)n_i,post-E_post>=0.        (GHP11)

At that SAME amplitude B, A_G^lin is precisely N_Q+R_Q. Hence the
profile and the reserves in GHP9 can be paid by a part of the complete
physical Gaussian action. They must not then be counted again as a
second independent action. No revealing of all Gaussian physical
clocks is necessary for this single-mark comparison.

## 4. Exact terminal-profile Hardy identity

Use the isotropic kinetic Gramian and its conditional velocity scalar

    c0=S0-S1^2/S2>0,
    kappa_B(q)=d/[2B(q+c0)].

Fix any cutoff q_*>=0 and retain the complete original Q. Tonelli and
q=Q(1-s) give the EXACT identity

    int_0^1 Q kappa_B(q) 1_(q<=q_*)
                                [E_G(s)-E_G(0)]ds
      =d/(2B) int_[0,1]
                 log[1+min(q_*,Q(1-v))/c0] dV_v.    (GHP12)

This follows by integrating the remaining weight after each positive
profile increment. It uses monotonicity GHP8; no absolute value or
unweighted capacity is substituted.

Two consequences are useful and distinct. For the future-dominant
cutoff q_*=S0,

    profile history <=d/(2B)log(1+S0/c0) A_G^lin.     (GHP13)

Thus only a clock-SHAPE logarithm occurs; there is no spurious full-Q
logarithm from arbitrarily large physical marks. The logarithm remains
correlated with the source and cannot be replaced by its mean without
another argument.

For the stricter terminal region q_*=epsilon c0,

    profile history <=d/(2B)log(1+epsilon) A_G^lin
                    <=d epsilon/(2B) A_G^lin.       (GHP14)

This is a TUNABLE source-relative payment on the exact carrier.
After GHP5--6 it pays the profile PART OF THE GAUSSIAN DOMINATOR
for the residual history, with the finite structural C_(p,b) retained.
It is not a comparison of the literal differences E_R(s)-E_R(0) and
E_G(s_G)-E_G(0), which would not follow from density domination.
Epsilon can be chosen
small enough to spend any prescribed fraction of the Gaussian action
at amplitude B.

## 5. The entrance part and the precise unresolved comparison

GHP12 concerns E_G(s)-E_G(0). The full Gaussian history also contains

    E_G(0) d/(2B)log[1+min(q_*,Q)/c0].               (GHP15)

Its height is the FULL-Q conditional mean G_(c_-Q)u. Native receiving
barriers may control this entrance piece, but it is not zero. Constant
height features already show why a generic full-history bound by
A_G^lin alone would be false.

Furthermore the action in GHP14 is evaluated at amplitude B=2b,
whereas the starting residual rectangle uses amplitude b. This is an
honest covariance change, not an equality of source ledgers. A
multi-amplitude identity or another proved comparison is required to
insert the bound into one closed rectangle. The complementary region
q>epsilon c0, particularly a nearly rank-one future clock with S0>>c0,
also remains. GHP13 retains its exact correlated shape factor.

The contribution of this note is therefore concrete but partial:
a genuine Gaussian reference on the common physical branch, the
favorable mirror entrance, and a tunably paid terminal profile. The
remaining entrance, covariance-amplitude and clock-shape obligations
are not suppressed by the comparison.
