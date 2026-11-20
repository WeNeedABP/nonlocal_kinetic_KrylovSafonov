# A full-height constraint gives a uniform one-sided contact budget

Date: 20 November 2026. Author: /root/duality_bridge.
Identifier: FHC34.
Status: an exact new auxiliary-law reduction. It gives a compact
live source region and a positive dual residual of order U^-1,
uniformly in the fine observation age. It does not turn this
weighted one-sided statement into full-fibre contact or communication.

The full-height constraint and the full-epsilon wedge budget were
independently identified by /root/native_challenge. The common
coercive flight-frame addition was proposed by that agent.

Complete inputs read: GST34 fc831c5ac8fd45a437d35f9509c3c75beb07c7dd,
FHK34 7b81965cc5ec5ba73192298b41fda9f6c459033a, FUC34
c50776d3fe1dff006b6444cd5a4b4e6f7cd96149, TDP34
301a78ee51cf9631920dd14fe1927989dab99e2d, and the literal ZBU32
13364903477669cc33c67f721b252a011b191c57 fields. The applicable
own-height core threshold is M0>=max(1,c0).
Prior comparison: CFE 9a9e9563a5fdbd0bd2442dad76a7b28dd33ce0ee
and OEG 071c35ad2341df54ff0f8a12f5eabbf892149953 were read
completely. Their selected envelope/contact constructions do not
already give the global constraint and uniform support estimate below.

## 1. A common coercive addition with source independent of U

Let H_i be the literal globally nonnegative native heights. At
their own initial anchors they vanish, up to the already recorded
classical approximation error, and

    (T+L_k)H_i <= A+epsilon_j/alpha,  lambda<=k<=Lambda.

Fix 0<beta<min(1,sigma) and the finite source horizon T_*.
In flight coordinates xi=(x-tv,v), choose

    P(t,x,v)=psi((1+|xi|^2)^(beta/2)-C_initial),       (H1)

where psi is smooth, nonnegative, zero on (-infinity,0], has
bounded first two derivatives, and is affine with slope one
for arguments >=1. Choose C_initial so P=0 on both initial
cohort supports. The function P is coercive in xi, has bounded
second derivatives, and is globally beta-Holder. In particular,

    T P=0,
    |delta_w^2 P(t,z)|<=C min(|w|^2,|w|^beta),
    sup_(t,z)|(T+L_k)P|<=C_P.                       (H2)

For the large-mark bound use the global beta-Holder estimate.
For small marks use the bounded Hessian and the linear map
w -> (-tw,w). The stable integral in H2 is finite. Its constant
depends on the ORIGINAL upper bound Lambda and T_*, not on any
enlarged auxiliary upper bound.

Put F_i=H_i+P and A_hat=A+C_P. Then F_i>=H_i>=0 and

    (T+L_k)F_i<=A_hat+epsilon_j/alpha.              (H3)

The live sets D_i(t)={F_i(t,z)<M0} lie in one fixed phase compact,
independently of U, alpha and j. Since the native sum barrier
H_0+H_1>=c/alpha holds, D_0 and D_1 are disjoint for small
alpha. Their opposite-colour phase separation is the SAME
fixed separation obtained from H_i<M0 in FHK. Adding P does
not weaken that separation.

A native box containing this compact cannot be left by a live
source before its height stop. The true crossing receiver is
still evaluated in the globally defined field F_i, even if that
jump leaves the classical box. No receiver is clipped to M0.

## 2. Declare the complete literal source constraint

Choose ell=lambda/2 and ANY finite U>=Lambda+ell. The actual
row is q in [ell,U]. Controls are first on a finite even mark
annulus A; outside A use the constant ell baseline, as in GST.
Write k_bar=k on A and k_bar=ell outside A.

Each cohort is killed at its literal first F_i-height exit M0
(and the harmless enclosing native box). The row is a common
state-only row: its pathwise rule never reads the immutable label.
The componentwise killed baselines are those of FHK.

The NEW constraint is the full normalized-height source

    C_F(q)=int_0^T_* chi(t) sum_i int mu_i(t,dz)
                    L_(q-k)F_i(t,z)dt <= d,        (H4)
    chi(t)=T_*-t,                 d>0 fixed.

This includes the receiving curvature of P and of the native
barrier/cutoff pieces. It is not the W-only source constraint
of GST or FHK. Therefore its budget below has no factor U.

At a finite stage define the fixed exterior contribution C_ref
by replacing q with k_bar in H4. Its absolute value is at most

    (T_*^2/2) sup_(t,z in live compact,i)
                         |L_(k_bar-k)F_i(t,z)|.    (H5)

After fixing the native classical stage, the inner and outer
mark cutoffs can make H5 smaller than d/2. This uses its
classical C^2 regularity on the compact and its literal
polynomial receiving tails. The original exterior debt is not
omitted. Each later displayed estimate can also keep the
finite value C_ref explicitly.

On the live sets r_i=dmu_i/dmu is the deterministic indicator
of D_i. Define the actual full source coefficient

    b_F(t,z,w)=chi(t) sum_i r_i(t,z)delta_w^2 F_i(t,z). (H6)

The controls then satisfy
C_F(q)=C_ref+(1/2)int mu (q-k_bar)b_F nu dt.
The scalar finite-penalty construction of GST applies to this
bounded annular coefficient, with the FHK componentwise killed
positive baseline. One can either use the general posterior
L1 estimate or the disjoint-support indicator here. Fixing the
resulting deterministic flow gives one actual common Borel
Markov row by the same finite-rate interlacing argument.
Constants of this finite construction may depend on U and
the positive fine age. No uniform density theorem is asserted.

The source violation can be made arbitrarily small. Denote
its remaining height-budget error by o_stage(1), and the
optimization error by eta_stage. These are chosen after
every fixed finite tuple. At fixed U this is exactly the
ordered finite-stage construction already used in GST/FHK.

## 3. The true sink and fine face have U-independent prices

Stopped Dynkin, H3 and H4 give

    int_0^T_* E F_I(t wedge tau_I,Z_(t wedge tau_I))dt
       <=T_* E F_I(0,Z_0)+A_hat T_*^2/2+d+o_stage(1). (H7)

The true crossing field is retained and is nonnegative.
For a wedge time horizon T_w<=T_*/2, a height exit before
T_w contributes at least M0(T_*-T_w) to the left side.
Consequently

    P(tau_height<=T_w)
       <=[T_* E F_initial+A_hat T_*^2/2+d+o_stage(1)]
                                      /[M0(T_*-T_w)].       (H8)

Every constant here is independent of U. Choose M0 once so
that H times this sink probability is a small fraction of
the initial observer-strip mass c_init. The initial face
depends only on the two unchanged entrance cohorts and the
fixed observer, and is chosen before M0.

Every surviving own H_i is below M0. FHK's fixed-core
classifier therefore gives, at all t in the wedge,

    M(t,h)<=C_M0 [h+h^(1+sigma)],                 (H9)
    Bulk_e:=int_(Omega_e) M(t,h) dhdt/h <=B_M0.   (H10)

These constants are independent of U, alpha and the fine
age e; the native parameters are taken in their stated
small-alpha/large-j regime. In particular Fine_e tends to
zero as e tends to zero, uniformly in this family of flows.

The observer has fixed reserves lambda_b=ell/2 and b=lambda_b/2.
Require 0<zeta<1 and choose T_w=H/zeta<=T_*/2. Let
Omega_e={0<t<T_w, e<h<H-zeta t}; its actual nonempty
time horizon is (H-e)/zeta. There is no positive-width
physical terminal face. FUC's exact balance is

    Initial+(1-zeta)Sloping+(lambda_b-b)A_e+Shape_e
       =Fine_e-J_q,e+Sink_e,                     (H11)

where A_e=int_(Omega_e)A_0>=0, Shape_e>=0, and
J_q,e=int_(Omega_e)C_(q-lambda_b).
The finite sink obeys Sink_e<=H P(tau_I<=T_w).
No height-source term is inserted into this passive balance.

For each e, declare THIS COMPLETE age objective before
constructing the law. It need not be restricted to a
U-dependent positive lower band. Different e may give
different actual laws; all estimates below concern the
law declared at that e. No limiting process is needed.

## 4. The original reference controls the full dual uniformly

Let

    c(t,z,w)=int_e^(H-zeta t)
                 sum_i r_i(t,z)delta_w^2 phi_i,h(t,z)dh,      (H12)

and set it to zero outside the wedge. All integrals below
use the actual live flow selected for this objective.

Let J_ref,e be J_q,e with q replaced by k_bar, while the
actual flow and all its observer tests remain frozen.
FUC's overlap-relative lower bound applied to k_bar-ell,
which lies between zero and Lambda, proves

    J_ref,e >=(ell-lambda_b)A_e-C Lambda Bulk_e.    (H13)

This reference estimate has no auxiliary U. It does not
compare the actual flow with a flow driven by k_bar.

At that same frozen flow the exact constrained optimum is

    D_e=J_ref,e+inf_(tau>=0){
          tau(d-C_ref)
          +(1/2)int_0^T_* int mu int_A
             [(U-k)R_tau,+ +(k-ell)R_tau,-]nu dt},             (H14)
    R_tau=c-tau b_F.

Here x_+=max(x,0), x_-=max(-x,0). The positive margin
d-C_ref>=d/2 makes the dual coercive even if b_F vanishes.
Let tau_e attain the infimum, and denote the nonnegative
support integral by S_e. Exact scalar duality is GST's
one-constraint argument with a nonzero allowance.

The actual finite-penalty selector satisfies

    J_q,e >=D_e-eta_stage.                        (H15)

It is unnecessary to identify tau_e with the multiplier in
the approximate penalty law. The former is a legitimate
minimizer at the ACTUAL frozen flow and suffices below.

Combine H11, H13--15:

    (ell-b)A_e + (d/2)tau_e + S_e
        +Initial+(1-zeta)Sloping+Shape_e
       <=Fine_e+Sink_e+C Lambda Bulk_e+eta_stage.  (H16)

Thus, after the declared finite-stage errors are removed,

    A_e+tau_e+S_e <=C_(M0,d,original structure),     (H17)

uniformly in U and e. One may retain the nonnegative
faces in H16 instead of dropping them. The coarse/fine/sink
choice also gives D_e<=-c_init/2 for sufficiently small e.
The exact negative constant is immaterial here.

Finally FUC's complete coefficient estimate, at this SAME
flow, gives

    (1/2)int_0^T_* int mu int |c|nu dt
                     <=A_e+C Bulk_e <=C.          (H18)

This is the missing reason that no derivative envelope
C_h0 growing with U is needed. The finite construction may
use a bound depending on e; the proved actual-flow bound
H18 is uniform.

## 5. A genuine one-sided residual estimate, with its precise limit

Since U-k>=U-Lambda and k-ell>=lambda-ell=lambda/2,
H17 implies

    int mu int_A (c-tau_e b_F)_+ nu dt <=2C/(U-Lambda),
    int mu int_A (c-tau_e b_F)_- nu dt <=4C/lambda,
    0<=tau_e<=C/d.                                 (H19)

All factors refer to the paired 1/2 generator convention.
The small positive source allowance has a real sink price
in H8; it has not been sent to zero for free.

The original exterior source debt is now uniformly
multiplier-paid because tau_e is uniformly bounded.
The annuli can exhaust all marks in the ordered scalar
estimates. At fixed positive e, the full coefficient has
the integrable envelope used in FUC; at later e-limits,
H18 supplies the actual uniform budget. No arbitrary
exchange of an annulus, a native stage and e is required.

The surviving assertion as U grows is weighted and
one-sided:

    int actual_mu actual_nu (c-tau b_F)_+ ->0.      (H20)

Its carrier, c, and tau can all change with U and e.
Even though all LIVE source states lie in a fixed phase
compact, H20 is NOT a pointwise all-centre inequality.
There is no uniform phase density, no proved tightness of
the high-activity velocity paths, and no automatic
continuity or compactness of the native height jets.
The negative residual is only bounded, not small.

On a live pure-colour source, H12/H6 may be read formally
as the second-difference coefficient of

    Phi_I(t,z)-tau chi(t)F_I(t,z),
    Phi_I(t,z)=int_e^(H-zeta t)phi_I,h(t,z)dh.

Therefore H20 is an actual weighted approximate upper
contact condition in velocity. Promoting it to a useful
kinetic contact/transport statement is the new concrete
remaining obligation. An unweighted full-fibre Jensen
inequality, a contact-set density bound, or a common
receiving trace must still be proved; none is assumed.

