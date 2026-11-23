# Power curvature signs, the exact material price, and actual raw headroom

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **PHR37**.
Status: proved all-mark colored sign bounds, passive-base negative-part
bound, and finite-annulus actual-optimizer identities. The remaining
signed price and high-feature physical/copy comparison are not paid.

## 1. One declared unweighted-base law and its exact sources

Read KHG37, exact `81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`,
HNG37, exact `1ecc631b6214221593662176d80e586584e7aebe`, and
corrected HCR37, exact `fa4e41515613142b933247f2030582b4a0950e0e`,
with the independent audit
`49862a489bc5e4fa561a80753da877da69617e29`. Read the full IPJ37
`dbab1a19e0c740898338632ca84c38be0a37c33e`, IFL37
`e627cd588e8adbd65ec8c1671442d770280ae0ad`, LFC37
`7254636af6f7e1bd2ce2bec8d16a02e6d3ea8b66`, and UPF37
`5bd98ebc68f0fb89132bb2345ee0df2d3282945c`, including their
original source and matching audit dependencies.

Use the unweighted base P=K mu and k=c/p, c>=2, 0<p<=1/2.
The declared objective is N, or its intrinsic-floor version N_e,
with

    a_i=K(u_i^k mu), x_i=a_i/P,
    u_i=1-f_i/H, u_0u_1=0,
    T_i=p(x_i+e)^(p-1),
    T_*=sum_i[(x_i+e)^p-e^p-p x_i(x_i+e)^(p-1)].           (R1)

Here e=0 is allowed under IPJ's finite covariance-floor interface;
e>0 uses the bounded actual tests of IFL. Fix these parameters
before constructing this objective's actual SLO law. This is not
an assertion that the N_e and Z_e=N_e-U_e optimizers coincide.
All statements are on a finite physical control annulus E and
positive observation-age stage. The original constant stable
background and every exterior physical mark remain present.

Set phi_j=K^*T_j and

    Psi=phi_*+sum_i u_i^k phi_i,
    pi(z)=E_N [k u_i(z)^(k-1)phi_i(z)/H]                  (R2)

at the unique active cap. Its value is zero at a common plateau.
The raw coefficient used by the actual optimizer is

    Abar(z,w)=E_N delta_w^2 Psi_N(z),                     (R3)

with the covariance average taken BEFORE optimization. In particular
the passive base increment delta^2 phi_* is part of Abar.

## 2. Colored completion has the same exact sign split as the hinge

Fix a covariance, source, output and mark. Let
h=Gamma^(-1/2)Lw, xi=Gamma^(-1/2)(y-z), and let u be the
active own cap feature. Its two receivers are u_+,u_- in [0,1].
Write d=delta_w^2 f_i=-H(u_++u_--2u), and define

    R_col= sum_j T_j(y){K(y-z-Lw)u_j(z+Lw)^k
                 +K(y-z+Lw)u_j(z-Lw)^k-2K(y-z)u_j(z)^k},
    b_price=(k/H)K(y-z)u^(k-1)T_i(y),
    C_col=R_col+b_price d.                               (R4)

Every inactive-color receiving birth in R_col is nonnegative.
For the active term, the exact minimum with prescribed mean
s=(u_++u_-)/(2u) is bounded below, after dropping only the
individual upper caps, by

    2K T_i u^k R_G s^k,
    R_G=exp(-|h|^2/2)
             cosh((xi.h)/(k-1))^(-(k-1)) in (0,1].        (R5)

If d>=0 then 0<=s<=1. The completed scalar is bounded below
by 2K T_i u^k[R_G s^k-1-k(s-1)]. This expression decreases
on [0,1], so its minimum is the value at one. If d<0 then
s>1, and the RAW receiving term is bounded below by its value
at s=1. Thus, with the full inactive births kept,

    (C_col)_-<=2K T_i u^k(1-R_G),  d>=0,
    (R_col)_-<=2K T_i u^k(1-R_G),  d<0.                   (R6)

Since log cosh t<=t^2/2 and k>=2,

    1-R_G<=C min{|h|^2+(xi.h)^2/k,1}.                    (R7)

At u=0 the sending and tangent terms vanish and every colored
receiving birth is nonnegative. This includes the common plateau.
No requirement that receiving colors remain unchanged is needed.

Full stable integration of R7 and the LFC same-prior moment,
now using its u^k version, give

    E_N int mu int nu/2 int dy
       [1_(d>=0)(C_col)_-+1_(d<0)(R_col)_-]
                                <=C p M E_N kappa^sigma. (R8)

Restricted to an observer-independent source set with u<=theta<1,
the right side improves to C p theta^(kp)M E kappa^sigma.
These are negative parts BEFORE output and covariance averaging.
They include all small and large physical marks. The signed price
has not disappeared: on d<0, exactly

    C_col=R_col-b_price |d|.                             (R9)

## 3. The passive base is a distinct part of the full raw coefficient

Let B_N(z,w)=delta_w^2 phi_*(z), already integrated over output.
For e=0 the base scalar is (1-p)sum_i x_i^p. For e>=0 put
g_e(x)=(x+e)^p-e^p-px(x+e)^(p-1). Its logarithmic derivative
satisfies

    d/d(log x) g_e(x)=p(1-p)x^2(x+e)^(p-2)<=p,
    d^2/d(log x)^2 g_e(x)>=0.                            (R10)

The latter follows by differentiating the first expression: its
logarithmic derivative is (p x+2e)/(x+e)>0. At e=0 these
are the corresponding p-power statements.

Writing H_w=Lw for the physical output shift and
h=Gamma^(-1/2)H_w, Gaussian semiconvexity gives
delta_(H_w)^2 log a_i>=-|h|^2 and
D_P=|h|^2+delta_(H_w)^2 log P>=0. Convexity in R10 implies

    (delta_(H_w)^2 T_*)_-<=2p D_P.

Moreover int P delta_(H_w)^2 log P is the negative sum of two
Gaussian-shift relative entropies. Consequently

    int mu (B_N)_-<=int P(delta_(H_w)^2 T_*)_-
                                  <=2p |h|^2 M.           (R11)

The shift relative entropies are finite: Gaussian data processing
bounds each by |h|^2 M/2. This also justifies the logarithmic
integration. Independently, 0<=phi_*<=2 gives on any source set S
of actual mass m_S

    int_S mu (B_N)_-<=4m_S.

Combining these two estimates and integrating every stable mark,

    E int_S mu int nu/2 (B_N)_-
       <=C p^beta M^beta m_S^(1-beta) E kappa^sigma,
    beta=sigma/2.                                       (R12)

The set S is independent of the separate observer. It may contain
the mark-dependent negative-curvature subset, since the bound uses
the full source set before that restriction. For all sources the
bound is C p^beta M E kappa^sigma, not Cp. Hence R8 alone is
NOT a Cp bound for the negative part of the FULL raw coefficient.

For the native low-feature set S_theta={0<max_i u_i<=theta},
the own-height ledger gives

    m_(S_theta)<=M_D/[H(1-theta)].                         (R13)

Under the scaled-cap observer E kappa^sigma<=C/(p^beta tau),
R12 costs C M^beta m_S^(1-beta)/tau. This is an honest
low-mass improvement but its integral over the final age range
must still be checked; pointwise decay in H is not itself closure.

## 4. Exact full current and signed raw dual

Let q=a+r1_E be the actual row. With dm=nu/2 define the
nonnegative colored positive parts P_up(r), P_down(r) by integrating
r(C_col)_+ on d>=0 and r(R_col)_+ on d<0, respectively, over
the SAME actual mu, outputs and covariances. Define

    D_down(r)=int mu(dz) pi(z)int_(E,d<0) r|d|dm,
    B_base(r)=E int mu(dz)int_E r B_N dm,
    Err_col(r)=E int mu int_E r dm int dy
                 [1_(d>=0)(C_col)_-+1_(d<0)(R_col)_-].     (R14)

Then the completed excess receiving current is EXACTLY

    B_base(r)+P_up(r)+P_down(r)-D_down(r)-Err_col(r).        (R15)

The base term in R15 is retained with its sign. No copy or material
term is part of Err_col. At a common plateau set d=0 only for this
partition; actual feasibility and full J are unchanged.

The exact constant-floor cancellation gives

    Nbar_e'=S_q+a B_joint-Copy_e
            +B_base(r)+P_up(r)+P_down(r)-D_down(r)
            -Err_col(r),                                 (R16)
    S_q=-int mu pi A_q f_i.

Here B_joint>=0 is the full joint loss Bregman floor. One can
verify its sign directly using the decision t_i=(x_i+e)^p and loss

    sum_i[(1-p)t_i+p(u_i^k+e)t_i^(-(1-p)/p)-e^p].

The monomial u^k t^(-(1-p)/p) is jointly convex exactly when
kp>=1, and the additional e term is convex. The output decision
tangent cancels under the constant row by the actual Euler equation.
All identities may first be kept on common finite annuli; no
separately infinite frozen reserve is spent by subtraction.

Copy_e in R16 is the literal optimized covariance change, including
its receiving-decision adaptation once. To analyze Z_e subtract the
ACTUAL derivative U_e' from R16 and use its paid ledger. There is
no fictitious comparator history for that baseline.

At an active source the actual raw constraint and value are

    c_z=C+eta-Yf_i-aL_1 f_i-delta J_i,
    V(c_z)=max_(0<=r<=Q, int r d<=c_z) int r Abar dm.

With the attained raw dual lambda>=0, the exact selected source
residual retains the signed material price:

    pi c_z+V(c_z)=pi c_z+lambda c_z
                           +Q int(Abar-lambda d)_+dm.     (R17)

Equivalently the shifted multiplier is rho=pi+lambda>=pi and
the residual is inf_(rho>=pi){rho c_z+
Q int(Abar+pi d-rho d)_+dm}. No inequality in R6--R12 pays
the possibly negative pi c_z term by itself.

## 5. What actual headroom exposes without an average swap

Choose the enlarged row box and relaxed curvature allowance BEFORE
the actual law exactly as in KHG. Let r_0=r_ref+kappa_h,
Q_ref=Q_0+kappa_h, and B_extra=Q-Q_0-2kappa_h>=0.
At the actual optimized prior define

    G_0=kappa_h int|Abar-lambda d|dm
                          +lambda(eta+kappa_h J_i).

The exact same-prior gain G over r_0 obeys, for any declared
observer-independent source subset S,

    G>=G_0+B_extra 1_S int_(E,d<0)(Abar)_+dm.              (R18)

The extra box margin is disjoint from the portions paying G_0.
Since Abar=E[B_N+int R_col dy], the elementary signed identity gives

    int G dmu>=int G_0 dmu+B_extra P_down(1_S)
                   -B_extra[Err_col(1_S)+Err_base(S)],    (R19)

where Err_base(S)=E int_S mu int_(E,d<0)(B_N)_-dm and
Err_col(1_S) may be restricted to d<0. The bounds R8 and R12
apply exactly. This is not the false inequality |E A|>=E|A|.

Combining R16 with the actual optimizer comparison yields

    Nbar_e'>=S_(q_0)+a B_joint-Copy_e+B_base(r_0)
       +P_up(r_0)+P_down(r_0)+B_extra P_down(1_S)
       -D_down(r_0)+int G_0 dmu
       -Err_col(r_0)-B_extra[Err_col(1_S)+Err_base(S)].     (R20)

The comparator source term satisfies
S_(q_0)>=int pi[(delta+kappa_h)J_i-C]dmu, and its scalar
forcing is at most 2c C M/H. Its negative-curvature price
D_down(r_0) can still have coefficient Q_ref, larger than the
displayed source reserve. The base current, joint floor, true copy,
positive receivers, and exact raw gain all remain available in R20.

Thus the power analogue isolates the same signed-price issue as HCR,
but with an additional explicitly retained passive-base discrepancy
when converting full raw gain into colored positive credit. The
colored Cp clock, the passive-base p^beta clock, and the full raw
coefficient are different objects. High-feature headroom or native
receiving geometry must compare those actual terms before closure
can be claimed.
