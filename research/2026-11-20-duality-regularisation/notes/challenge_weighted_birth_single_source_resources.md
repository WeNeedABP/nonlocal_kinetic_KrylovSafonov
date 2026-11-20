# One weighted full-birth constraint gives height occupation and birth

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **WBC34**.
Status: exact single-global-number source mechanism. It supplies both
the occupation-height and early full-birth resources, together with
fixed-height killing. Conditional source estimates and a final
current sign are not asserted.

Complete inputs read: GBC34 **b349493d309a996f9d8be89564b88637489ceec6**;
BHK34 **12a99e9e49592da80ef95efef7a9c12ddb7b2327**, its full audit
**f3858efb8b60a2dbd130cb355ecff94b52fe1f8d**, and temperature
addendum audit **48bdaa7fcf01db37a43b00277d7a143d817575f1**;
CAS34 **7fc8fd2c0988f014e338f2f917caa5243e9ae024** and audit
**51b1f6fac9e9479fb041890a1f892f8040aa9ac6**; GST/TGS/FHK and
the literal ZBU32 height construction.

## W1. Original-source heights and the declared weighted constraint

Let H_i be the literal nonnegative native heights, or H_i plus one
fixed nonnegative smooth coercive field P, zero at the anchors,
whose original-row source is bounded. Use the notation H_i for the
chosen fields. Require exactly

    H_0+H_1>=c_*/alpha,
    (T+L_k)H_i<=A+epsilon_j,
    H_I(initial)->0, H_(1-I)(initial)>=0,           (W1)

with all original receivers retained and k in the original fixed
ellipticity interval. The chosen source A is independent of the
auxiliary selected upper row. If P is used, it contributes its
actual original-k source to A, and H_i>=H_i^native preserves the
native low-height pair separation.

Fix M0>=max(1,c0), put theta=1/M0, and set

    G(H)=(1+rho_M(H)/M0)^(-p),
    rho_M(H)=MH/(M+H), M=alpha^(-K), K>1,
    0<p<=1, g_i=G(H_i), chi(t)=T_*-t.             (W2)

Stop each component at tau_I=tau_box wedge inf{H_I>=M0}, retaining
the actual exit receiver. Write M_t for the common live parent.

The ONE global inequality is now the full, time-weighted source

    A_full=-int_0^T_* chi(t)int M_t(dz)
                  sum_i G'(H_i)(L_q-L_k)H_i dt<=d,
    d>=0.                                         (W3)

For finite annular control this means the literal coefficient

    b_full(t,z,w)=-chi(t)sum_i G'(H_i(t,z))
                                      delta_w^2H_i(t,z),
    A_full=(1/2)int M u b_full nu dt, u=q-k.        (W4)

Outside the declared annulus the common reference row and original
full-height exterior debt are retained. That debt tends to zero in
the finite-classical ordered passage. Unlike the raw-W constraint,
W3 includes the actual receiving barrier and P increments.

The zero control is feasible. The coefficient is a fixed
deterministic function of the classical fields, independent of
the current posterior. The scalar GST/GBC penalty with FHK's
componentwise killed baseline therefore constructs the actual law
for any declared finite-age objective and finite row interval.
This does not introduce a second mean-height constraint.

## W2. The weighted deficit and weighted birth are one budget

Let S(t)=g_0+g_1 evaluated at (t wedge tau_I,Z_(t wedge tau_I)),
and freeze those two height values after the actual stop. Define

    B_chi=E sum_(0<s<=T_* wedge tau_I)
                      chi(s)sum_i D_G(H_i(s),H_i(s-)).       (W5)

The exact actual-row chain rule, the original source W1, and W3 give

    int_0^T_* chi(t)d E S(t)
            >=-2p(A+epsilon_j)/M0 int_0^T_* chi(t)dt
                                      +B_chi-d.             (W6)

The left side equals int_0^T_* E S(t)dt-T_*E S(0).
The global height sum and cap give S(t)<=1+C(alpha M0)^p,
including stopped receivers; the initial own feature tends to one.
It follows that

    D_occ+B_chi<=C p A T_*^2/M0+d
                         +C T_*(alpha M0)^p+o_j(1),
    D_occ=int_0^T_* E[(1-S(t))_+]dt.              (W7)

This is the same joint reserve as BHK, integrated in time. The
positive source has not been split into two independently spendable
budgets. The original source error carries its displayed p/M0
factor and is removed at fixed parameters before the outer limit.

## W3. It controls the actual live mean-height occupation

On 0<=H<=M0, once M>=M0, rho_M(H)>=H/2. With
x=rho_M(H)/M0 in [0,1] and 0<p<=1,

    1-G(H)=1-(1+x)^(-p)
       >=p log(1+x)(1+x)^(-p)>=p H/(8M0).         (W8)

At a live own source, the opposite height is at least
c_*/alpha-M0. Thus g_(1-I)<=C(alpha M0)^p, and

    H_I<=C M0/p [(1-g_0-g_1)_+ +C(alpha M0)^p].    (W9)

The live contribution of the positive deficit is no larger than
the stopped contribution used in D_occ. Therefore W7 implies

    int_0^T_* E[1_(t<tau_I)H_I(t)]dt
       <=C[A T_*^2+(M0/p)d]
            +C (M0 T_*/p)(alpha M0)^p+o_j(1).     (W10)

Take alpha->0 and p->0 with alpha^p=o(p), with M0 fixed first and
j sent to infinity first at each parameter tuple. Then

    limsup int E[1_live H_I]dt
                           <=C[A T_*^2+(M0/p)d]. (W11)

In particular with d=D p/M0 the occupation bound is
C(A T_*^2+D). Its limiting constant is independent of M0.
This statement does not mean that alpha may be held fixed while
M0 tends to infinity: the displayed error in W10 records the
necessary order.

No pointwise or conditional height subsolution under q has been
asserted. The estimate follows from the ONE weighted full-feature
source constraint.

## W4. Early birth and the true height-killing sink

Fix a strict earlier horizon T_w<T_* and put Delta=T_*-T_w.
On that interval chi>=Delta. Hence

    B_early<=B_chi/Delta
       <=[C p A T_*^2/M0+d+C T_*(alpha M0)^p+o_j(1)]/Delta. (W12)

The BHK crossing alternative applies with
d0=1-G(M0), d0/p->log2. If an own-height exit before T_w has a
positive terminal sum deficit, that deficit remains frozen for
at least Delta units of physical time. If instead it is the
large receiving-height case, its actual crossing D_G is at least
d0/2 and is weighted by chi>=Delta. Thus pathwise

    (Delta d0/2)1_(tau_height<=T_w wedge tau_box)
       <=int_0^T_* (1-S(t))_+dt
              +the weighted crossing birth.      (W13)

The receiving split, cap derivative and overshoot estimate are
exactly BHK B8--12; its conditions alpha^p=o(p) and
p/(alpha M0)->infinity hold on the declared diagonal.

Combining W7 and W13 yields

    limsup P(tau_height<=T_w)
       <=C[A T_*^2/(M0 Delta)+d/(p Delta)].        (W14)

For d=D p/M0 this is C(A T_*^2+D)/(M0 Delta).
The actual box exit remains separately paid, or is contained in
the height exit when a sufficiently coercive P confines the live
core inside the source-valid box.

One therefore chooses M0 large enough to pay the initial SWQ
face, then theta=1/M0 and the corresponding live law. This single
constraint supplies the same occupation-size and sink scales as
the former mean-height constraint AND a vanishing early full
cap-birth budget.

## W5. Fixed-core fidelity and complete-action transfer

On live sources,

    1-g_I<=p H_I/M0,   g_(1-I)<=C(alpha M0)^p.

Consequently W10 gives, on the earlier horizon,

    int sum_i int|g_i-1_(I=i)|dM_t dt
       <=C p[A T_*^2+D]/M0+o_alpha(1)             (W15)

when d=D p/M0, in the stated ordered limit. The elementary
uniform-in-time bound p+C(alpha M0)^p is also available from the
deterministic live core.

CAS's complete all-mark action freezing uses W12 as its once-born
early source. At fixed positive ages its feature-to-passive
comparison uses W15 or the uniform live bound. The source convention
in CAS C13 must still be respected: W3 has one full untested source,
not a favourable sign after arbitrary posterior testing.

The actual law can therefore support the full-age HLC occupation
bound, the fixed-core fine face, the paid sink, and a vanishing
complete native birth with ONE global multiplier. No conditional
remaining-capacity statement, velocity-square-work estimate, or
final signed-current lower bound has been inferred.

