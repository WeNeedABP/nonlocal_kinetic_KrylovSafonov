# A linear gray gauge shifts the actual dual and pays the complete signed repair

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **LGI37**.
Status: proved fixed-stage actual-law construction and complete-current
inequality for a NEW linearly penalized hinge objective. Independent
audit requested. The joint-floor/copy comparison and propagation of the
signed gauge remain open; no unrestricted regularity theorem is claimed.

## 1. Exact dependencies and the new functional

Use HCC37 `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; HSL37
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`; KHG37
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`; HNG37
`1ecc631b6214221593662176d80e586584e7aebe`; corrected HCR37
`fa4e41515613142b933247f2030582b4a0950e0e`; and HDL37
`5eec2f8cf018e87ac78391c4cce0be388cbdb92f`.
The root's audit of KHG/HOC/HNG/HCR is
`49862a489bc5e4fa561a80753da877da69617e29`. All complete sources
were read. The full SLO/PGC/RTO antecedents and their matching
audits were read in the earlier derivations.

Fix a classical complementary-cap stage, terminal T, positive-age
band, controlled annulus E, and all row parameters before constructing
the law. Let

    0<=f_i<=H, max(f_0,f_1)=H,
    D=f_0+f_1-H=min(f_0,f_1),
    h_i=f_i+u, u'=-C(t)-2eta, C(t)>=0,
    A_q h_i+delta J_i<=-eta,
    J_i=(1/2)int_ALL |delta_w^2 f_i|nu(dw),
    H>4L, 0<=u<L.                                    (L1)

The buffer u is the genuine common future buffer. For the ordinary
positive hinge risk F_N, use the actual old minimizing decision and
the unchanged loss

    phi(h,theta)=sum_(i=0,1)(1-h_i/L-s_i theta)_+^2,
    s_0=1, s_1=-1.

For a fixed constant zeta>=0 define the NEW functional

    G_zeta(mu)=E_N F_N(mu)-zeta int(D+u)dmu.            (L2)

The linear penalty is independent of output, covariance and decision.
It therefore leaves each fixed-prior hinge minimizer unchanged. It
does change the raw objective used to construct the actual physical
law. No old unpenalized optimized law is declared optimal for L2.

## 2. Honest row headroom and actual-law construction

Use the original reference row q_ref=a+r_ref 1_E, 0<=r_ref<=Q_0,
with full constant stable floor a>0 and reference source allowance
delta_0. Choose, as in KHG,

    0<kappa_h<=delta_0/4,
    delta=delta_0-2kappa_h>=delta_0/2,
    Q>=Q_0+2kappa_h, b=a+Q.                           (L3)

At each potentially active source the comparison r_0=r_ref+kappa_h
is strictly interior and has full-curvature source slack. In particular,
with the source constraint c defined below,

    c>=-Q_0 N_-+s_0,
    N_-=int_(E,d_i<0)|d_i|dm,
    s_0=eta+2kappa_h J_i,
    dm=nu/2 on E.                                    (L4)

All physical exterior tails remain in J_i, the reference source and
the constant-a generator.

At a trial prior mu, first form HSL's positive-output-regularized
hinge backprojection Psi_N^epsilon and its actual observer average.
The new raw test and its coefficient are

    Psi_zeta^epsilon(z;mu)
          =E_N Psi_N^epsilon(z;mu)-zeta(D(z)+u),
    A_zeta^epsilon(z,w;mu)=delta_w^2 Psi_zeta^epsilon. (L5)

The added term is a bounded continuous source function at every fixed
cap stage. Its bound may grow like zeta H; no uniform-in-H bound for
this trial test is asserted or required in this fixed-stage SLO step.
Its annular second difference is bounded on the finite annulus and
jointly locally continuous in the same stage variables. It is linear
in the prior and independent of the revealed observer.

Consequently HSL's compact-local convergence, output-tail split,
current-time lagged-prior construction and raw-value-gap argument
apply with this additional source term. Source feasibility is the
same one as before. In particular the positive entrance masses of
(1-h_i/L)_+^2 remain positive under every feasible row, regardless
of its objective; the exact limiting old hinge decisions are unique
and interior as in HSL. The added linear term neither changes nor
singularizes that positive-feature-band argument.

The resulting NEW actual row q_zeta=a+r_zeta 1_E maximizes the
RAW averaged A_zeta on its own actual common marginal. It is one
row for both cohorts and is independent of realized N. All source
fields in the lagged objective are kept at the current time, and
the actual positive-band limit is taken in HSL's prescribed order.
No annular or singular-age limit is inferred here.

## 3. One active cap and all zero-hinge cases

At each source choose i with f_i=min(f_0,f_1), taking i=0 on the
common H plateau; let j be the other index. Then f_j=H at the source,
and classical complementarity gives

    Y f_j=0, d_j(w)=delta_w^2 f_j<=0,
    J_j=-int_ALL d_j dm_full,
    YD=Yf_i,
    delta_w^2 D=d_i+d_j.                              (L6)

The choice on the common plateau is harmless because both material
cap derivatives vanish there. It is not a replacement of the
receiving D by the sender's active cap: the full receiving increment
d_i+d_j is retained in every raw coefficient.

At this source only cap i can have a nonzero sender hinge. Put

    pi=(2/L)E_N int K_N(y-z)P_i(z,y)dy,
    P_i=(1-h_i/L-s_i theta_N)_+,
    0<=pi<=4/L.                                      (L7)

If h_i>=2L, pi=0 and the entire old hinge backprojection at z is
zero; all its raw incoming coefficients Abar(z,w) are nonnegative.
The linear penalty can still be active there and is not discarded.

The other cap's source constraint is automatic:
A_q f_j+delta J_j<=-(a-delta)J_j<=0<=C+eta. Thus only cap i
needs a multiplier. On the common H plateau, both constraints are
automatic and one can take the multiplier zero; the formulas below
remain valid with that choice.

## 4. Exact material derivative and actual shifted dual

Write Abar=E_N delta_w^2 Psi_N for the UNpenalized hinge coefficient,
evaluated on the NEW actual law's prior and decisions. By L6, the
actual optimized raw coefficient is exactly

    A_zeta=Abar-zeta(d_i+d_j).                        (L8)

Define the active source constraint

    c=C+eta-Yf_i-a L_1 f_i-delta J_i,
    V_zeta(c)=max_{0<=r<=Q, int_E r d_i dm<=c}
                                      int_E r A_zeta dm. (L9)

Strict reference feasibility from L3 gives an attained raw multiplier
lambda_zeta>=0 and the exact dual

    V_zeta=lambda_zeta c
                    +Q int_E(A_zeta-lambda_zeta d_i)_+dm.

Set

    rho=lambda_zeta+zeta>=zeta.

Then, WITHOUT changing the selected objective,

    (pi+zeta)c+V_zeta
       =(pi+rho)c
           +Q int_E[Abar-zeta d_j-rho d_i]_+dm.       (L10)

This forced lower bound rho>=zeta is the new resource. It comes from
the actual source-only penalty's raw second difference, not from an
unjustified shift of an unpenalized optimizer.

The exact material derivative of the functional is
-(pi+zeta)Yh_i. To check the buffer coefficient, the hinge contributes
-pi Yh_i; the penalty is -zeta(D+u), whose material derivative is
-zeta(Yf_i+u') because Yf_j=0. There is only ONE buffer in that
penalty, not two. The identity

    -Yh_i=a L_1 f_i+delta J_i+c+eta

and L8 therefore give the exact sourcewise physical current

    a int_ALL(Abar+pi d_i)dm_full
      -a zeta int_ALL d_j dm_full
      +(pi+zeta)(delta J_i+eta)
      +[(pi+zeta)c+V_zeta].                           (L11)

The full constant-floor term in L11 becomes a B_1 after integration
over the actual prior by HCC's old decision Euler cancellation.
The extra wrong-cap term is a zeta J_j>=0. No exterior physical
mark, inactive birth, material price or receiving cap was omitted.

## 5. The forced multiplier pays every signed repair source

On d_i<0, L6 gives -zeta d_j>=0, so

    [Abar-zeta d_j+rho|d_i|]_+
                           >=rho|d_i|-(Abar)_-.

Put e_-=int_(E,d_i<0)(Abar)_-dm. Insert this inequality in L10
and then use the original-reference capacity bound L4:

    (pi+zeta)c+V_zeta
       >=[rho(Q-Q_0)-pi Q_0]N_-
                            +(pi+rho)s_0-Q e_-.      (L12)

Choose the fixed penalty coefficient so that

    zeta>=[4Q_0]/[L(Q-Q_0)].                          (L13)

For Q_0=0, the right side is zero. Since rho>=zeta and pi<=4/L,
the first coefficient in L12 is nonnegative at every source.
Thus the COMPLETE signed repair is bounded below by

    (pi+zeta)c+V_zeta>=(pi+rho)s_0-Q e_-.             (L14)

This is precisely the low-dual branch that remained in HDL, now
eliminated by a declared change of objective and its new actual law.
It is not obtained by pretending that lambda_zeta itself is at least
pi, or by deleting c when c is negative.

HNG applies to e_- on this actual law because its proof uses the
unchanged positive hinge loss, true complementary heights and actual
RTO covariance, not the unpenalized law's optimality. If pi>0 and
d_i<0, both receivers have the same active cap because H>4L;
the full harmonic negative-part bound follows. If pi=0, Abar>=0
and e_-=0, including the common H plateau. Hence

    int e_-(z)mu(dz)<=(C/tau)omega(Fbar),
    omega(x)=x[log(C/x)]^(sigma/2), 0<sigma<2.          (L15)

Every controlled negative mark is included, and the uniform negative-
part majorant integrates over the full stable measure. Constants in
L15 are independent of H and the classical stage at fixed structural
row/observer parameters. In particular zeta H in the finite-stage
trial objective has not been inserted into this error estimate.

## 6. Complete actual current, including the whole copy

The linear penalty is independent of the revealed observation, so
its literal covariance-copy current is zero. The copy of G_zeta is
exactly the whole actual hinge copy, with its changed minimizing
decision and favorable adaptation counted once.

Combining L11, L14 and L15 gives on the new actual law

    G_zeta'(t)
      >=a E_N B_1-E_N Copy_t F
        +int [a zeta J_j+(pi+zeta)(delta J_i+eta)
                                  +(pi+rho)s_0]dmu
        -(C Q/tau)omega(Fbar), tau=T-t.              (L16)

In particular

    G_zeta'>=a E B_1-E Copy_t F
              +zeta delta int(J_i+J_j)dmu
              -(C Q/tau)omega(Fbar).                 (L17)

Here a>=delta, and all omitted terms from L16 are nonnegative.
The unweighted full-cap curvature term in L17 is a real new favorable
resource. It is not an unweighted action estimate asserted for a
posterior pair. It comes directly from the linear source penalty and
the actual source constraints.

The entire negative-curvature repair has been paid in L16--L17.
The joint floor still need not dominate the frozen-height decision
energy or the literal copy: HCC's rank-one cancellation and LCO's
scoped static examples are not invalidated by renaming the floor.
The additional unweighted curvature in L17 may be used in a new
comparison, but no such comparison is asserted here.

## 7. Coarse/fine endpoints and the signed-clock limitation

The actual own-height/source ledger gives a structural bound
int(D+u)dmu<=M on the declared time horizon. Therefore

    G_zeta(coarse)>=Fbar(coarse)-zeta M,
    G_zeta(fine)<=Fbar(fine).                         (L18)

For any fixed finite Q and its resulting coarse phase constants,
L can be chosen large enough that a zeta satisfying L13 makes the
coarse subtraction smaller than a prescribed fraction of the
positive hinge entrance. The native fine hinge bound still uses
that same fixed L, actual cap stage and independent observer. Its
proof is not transferred from a different physical prior.

Equation L17's risk clock is Fbar, not G_zeta:

    Fbar=G_zeta+zeta int(D+u)dmu.

At a first zero of the signed gauge the positive risk can therefore
be nonzero. One cannot invoke the subcritical Osgood uniqueness
argument for G_zeta by silently replacing its clock. The source
and copy terms in L16 remain available to address that propagation
issue, but the inequality alone does not resolve it.

Likewise changing Q changes the actual selected law and its coarse
constants. Formula L13 allows a smaller zeta at a larger FIXED Q,
while L16 has an explicit factor Q and the endpoint constants must
be recomputed. No free Q-to-infinity limit is taken.

## 8. A legitimate post-analysis source-only addition

On this already selected law, any fixed convex nonincreasing feature
g_i(h_i) has

    A_q g_i(h_i)=g_i'(h_i)A_q h_i
                      +int q B_(g_i)(h_i',h_i)nu(dw)>=0,

using the actual source inequality and its full convex remainder.
In particular one may add R int[sum_i(1-h_i/(2L))_+^2-1]dmu
to G_zeta AFTER selection and compute its nonnegative derivative
exactly. This does not assert optimality for that further objective.

Its full receiving Bregman and favorable source must be retained
before using any portion as a decision reserve; their mere sign
does not give a numerical reserve coefficient. The root is deriving
that separate allocation. It also introduces an additional signed
gray charge at the endpoints, which cannot be discarded because
its physical derivative is nonnegative.

The result of this note is the actual-law identity and complete
repair estimate L16, including every zero-hinge and complementary-cap
case. It is a constructive new interface for the remaining native
source/joint-floor/copy and signed-gauge propagation problem.
