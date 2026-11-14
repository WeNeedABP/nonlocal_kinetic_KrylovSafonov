# Conservative reaction-weighted replacement and exact decoder work

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **CRR**, version 1.
Status: positive physical population/current construction and exact
error identities. A global native fine budget is NOT established.
Independent audit requested.

This specializes BUD's conservative construction to RWB's exact
reaction selector. The actual replacement event clock is now critical
in z, while the complete Brier current still has a c/z lower barrier.
The native decoder identity below retains the fact that births leave
X and I unchanged. It also retains the covariance with the selected
birth rate, which the mean event clock does not control.

## 1. The actual population and its critical event clock

Use exactly the centered-reference experiment of CBR and RWB:

    C_tau(y)=K_(A tau)(y)k(y)/z,  m_tau=int C_tau in [m_-,m_+],
    F=X+tau(V+Y),  dN_i=dM_i g(V)C_tau(Y)dY,
    r_0=u, r_1=1-u,  a_post=p_0p_1/(p_0+p_1).

RWB defines a bounded nonnegative common output selector lambda,
including its zero-color conventions, such that

    T=int a_post lambda=E_N[chi(Y)r_I(F)^2],
    0<=T<=min(m_k R,sigma P/z),                         (CRR1)

where chi=-y.grad log k and P=int g d(M_0+M_1).
Initialize exactly as in BUD: at one common physical time t_0 after
the original birth strip, normalize the two original colors so that

    P_0=P_1=P/2>0.                                    (CRR2)

For each fixed horizon T_hor, let tau=T_hor-t and set

    beta(t)=4/(m_tau tau),
    B_i(dx,dW)=beta int M_i(dx,dv)[g(v)/g(W)]C_tau(W-v)
                       r_i(x+tau W)lambda(x+tau W)dW,
    delta(t)=2 beta T/P,
    c_i(t)=P_i^(-1) int L_q g dM_i.                    (CRR3)

Here T without a subscript is the scalar reaction risk in CRR1,
not the horizon T_hor. Evolve the genuine physical population by

    partial_t M_i=A_q^*M_i+B_i-delta M_i-c_i M_i.       (CRR4)

All tails of q and of C_tau are kept. The q continuation between
births and deaths is the original one. The main death rate is the
same for both colors and is independent of the dying particle's
auxiliary reference observation. A negative c_i is a retained
uniform positive birth, and a positive c_i a retained uniform
death. The ground estimate gives |c_i|<=C_g.

RWB7 gives int g dB_i=beta T, and therefore

    P_i'=int L_qg dM_i+beta T-delta P_i-c_i P_i=0.      (CRR5)

Consequently CRR2 is preserved. Fixed-positive-prefix existence,
positivity, and finite unweighted mass follow by the BUD/CBR mild
construction with this bounded selector. The nonlinear source maps
are Lipschitz in the same weighted variation norm: for example

    p_0 r_0 lambda
      =u^2 q_0+(1-u)^2 q_1=a_post lambda,

is homogeneous and Lipschitz on 0<=q_i<=m_k p_i; the analogous
conditional source disintegration has the same bound. At positive
tau all rates are finite. This assertion is not a uniform
unweighted-mass estimate as the floor tends to zero.

The two main weighted event intensities are exactly equal:

    int g d(B_0+B_1)=2 beta T=delta P.

Thus, for an absolute structural constant C,

    delta<=C/(tau z),
    int_(t_0)^(T_hor-tau_f) delta(t)dt
                                      <=C log(z_f/z_0). (CRR6)

The combined birth-plus-death receiving-g event intensity is
2 delta P. The bounded c_i events add only a structural ordinary
time cost. CRR6 concerns the aggregate population event intensity;
it does not bound each parent's conditional birth intensity by
C/(tau z).

## 2. Complete current and the actual risk lower barrier

Put R_i=int p_i r_i^2, so R_0+R_1=R. The exact birth source has

    S_birth>=beta m_tau T/2,

while the exact uniform death loss is

    S_death=delta R=2 beta T R/P.

Hence

    S_birth-S_death
       >=(beta m_tau T/2)[1-4R/(m_tau P)].             (CRR7)

Since R<=m_tau P/4, this net gain is nonnegative everywhere. If
R<=m_- P/8, CRR3 and CRR7 give

    S_birth-S_death>=T/tau.                           (CRR8)

The positive reference-dilation reaction is exactly T/tau, rather
than an upper bound involving m_k R. Keeping the bounded ground
normalization and every original physical negative form, the full
reverse current is therefore, in this low-risk region,

    R'_tau<=C R+R/(tau z)-c_L L_a/(tau z)
                                -c_sm D_sm-c_lg R_lg. (CRR9)

Outside that region the exact current retains
T/tau-(S_birth-S_death), with no cancellation asserted there.
The normalized original population at t_0 has a structural positive
coarse risk uniformly over a compact horizon interval. The BUD
first-crossing argument applied to CRR9 therefore proves

    R(T_hor,z)>=c exp(C tau(z))/z                       (CRR10)

on every fixed positive prefix, with the same structural c>0.
The first crossing into the low-risk region occurs strictly above
the chosen barrier. No a priori global low-risk assumption is used.

This is a new auxiliary physical population. CRR10 is not a
contradiction with the original native fine budget, because that
budget has not been transferred to CRR4.

## 3. Exact work on a frozen spatial decoder

Let mu_i=g M_i and let e_i(x) be any bounded nonnegative Borel
function independent of velocity. For instance one may use

    e_i(x)=|theta(t,x)-i|,
    e_i(x)=|theta(t,x)-i|^2,
    e_i(x)=1_{|theta(t,x)-i|>b alpha z}.

In this section t, tau, and the decoder are frozen while computing
only the replacement source and death generator. No time or spatial
derivative of a sharp decoder is claimed.

Define the actual parent selection intensity without beta,

    A_i(x,v)=int C_tau(y)r_i(x+tau(v+y))
                                  lambda(x+tau(v+y))dy,
    0<=A_i<=m_k m_tau.                                (CRR11)

Its colored population means are identical:

    int A_i dmu_i=T,
    E_(mu_i/P_i) A_i=2T/P.                            (CRR12)

Because births preserve X and I exactly, their decoder work is

    W_birth(e)=beta sum_i int e_i(X)A_i(X,V)dmu_i,

and the exact death work is

    W_death(e)=delta sum_i int e_i(X)dmu_i.

Writing E_i=int e_i dmu_i yields the exact covariance formula

    W_birth(e)-W_death(e)
       =beta sum_i P_i Cov_(mu_i/P_i)(e_i(X),A_i(X,V)). (CRR13)

Thus a frozen zero-error colored spatial set remains zero-error
under the replacement operation itself. More generally the
replacement generator does NOT create error at an X where that
color had no parent mass. This positive support property is weaker
than contraction of a small nonzero error mass.

CRR6 supplies only the means in CRR12. It does not bound the
covariances in CRR13 by C E/(tau z), or make them nonpositive.
The direct bound available from CRR11 is

    W_birth(e)-W_death(e)<=C beta sum_i E_i,            (CRR14)

whose z-clock is order one, not order 1/z. The main uniform death
term has been kept in CRR13; deleting it is not the reason for
this remaining distinction.

For a time-varying sharp theta, full native error transport would
also require its actual physical transport/decoder interface.
CRR13 is an exact source identity, not a differentiation theorem
for theta_alpha(t,x).

## 4. Exact native field and square-error identities

For a bounded native field B(t,x,v) put e_i(t,x,v)=B-i or any
chosen smooth bit-specific error field. The exact replacement
action on its squared error is

    W_rep(e^2)
      =beta sum_i int dmu_i int C_tau(y)r_i(F)lambda(F)
             [e_i(V+y)^2-e_i(V)^2]dy
       +beta sum_i int [A_i-2T/P]e_i(V)^2 dmu_i.       (CRR15)

The first line is the full selected increment

    2 e_i(V)[e_i(V+y)-e_i(V)]
                         +[e_i(V+y)-e_i(V)]^2.

Its coefficient r_i(F)lambda(F) need not be even in y; no centered
absolute-curvature payment follows by simply pulling that selector
out. The second line is the same selection covariance as CRR13.

Equivalently, for nonnegative native H_i, RWB's conditional receiver
values H_i^rec give exactly

    W_rep(H)=beta {int a_post lambda(H_0^rec+H_1^rec)
                         -T[E_0(H)/P_0+E_1(H)/P_1]}.  (CRR16)

The bounded c_i normalization contributes additionally
-sum_i c_i E_i(H) to forward source work. The baseline q action,
including its ground potential, is also retained in any full
semimartingale calculation. Neither of these terms changes the
unpaid covariance and selected-increment terms above.

## 5. The precise remaining fine-budget premise

The construction now has all of the following simultaneously:
constant receiving-g masses, original q between actual events,
critical total replacement intensity, exact reaction cancellation
in the low-risk region, all physical negative forms, and a
structural c/z risk lower barrier. The missing result is a native
fine estimate for this horizon-dependent physical family.

For a fine-level decoder a sufficient useful next estimate would
control the positive part of the horizon-integrated covariance in
CRR13, together with the true physical decoder term and displacement
moment budget, in the SAME fixed-prefix order. For Bellman fields,
one must instead control both terms of CRR15 or CRR16 under the
new population. An ordinary mean event count is not this estimate.

The original theta-versus-H distinction remains: prereward native
H_i values concern a fixed future reward and do not automatically
majorize |theta_alpha(t,X)-i| at the present time. A native H_i work
bound alone would therefore still need the actual sharp-decoder
fine conversion for the new T_hor-dependent family.

Exact dependencies read and retained:

- BUD v1, `a0e42f909d24d5f7b7c0df864ca3932d45220224`.
- Its independent audit, `6f6ae36f37a34bb1b32380d589a11b6a8e611f1f`.
- RWB v1, `f1dcea6c868fc8876b22889db10fe117d922fe9a`.
- CBR v1, `814078e9ba9d8ed1943d40ed4591b8f03121b960`.
- PBF v1, `c65ed5b181a2645abd1972f3d22c02e31f07d820`.

Provenance: /root requested the conservative RWB specialization and
the exact decoder/error calculation. RWB's reaction selector is
due to /root/covariance_gate; the population normalization and
source covariance formulas are derived here. No claim of a complete
resolution or of a native counterexample is made.
