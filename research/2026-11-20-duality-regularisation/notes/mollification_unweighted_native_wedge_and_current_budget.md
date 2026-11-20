# An unweighted native wedge with a fixed split and a finite absolute current budget

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **UNW34**.
Status: exact native allocation and current bound on the actual law.
The original finite tail still has an unresolved signed adjoint action.
No favorable tail sign or bound for the global dual multiplier is claimed.

Complete sources read: HLC34
**645992ae10a2919df54b5c4b88b09a5caf52d58b** and its audit;
IFA34 **65d6f64c07547bf53bec5ead4e36310366e1f708**;
TDP34 **301a78ee51cf9631920dd14fe1927989dab99e2d**;
TQB34 **c3d2ed820c3360dcb24e187763db23c14d3377d8**;
SWQ34 **3cdaf5671739f34a4c31858ff7b01737618599a9**;
QFF34 **949ea65754b77b3dd9e5481fa1a77b6ed45585e1**;
GOT34 **083ad87e3b54e5e919023d5fbe7c5ce364a01a7a**;
GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**, with
the independent audit **fe905a25c972fe4c8605949c536f0f1beed8f2ed**;
and RPR34 **8b5104804d244ab94f9702aa14a9b06238b33dad**.

## 1. One actual native experiment and structural choices

Use any of the verified ODP/PTS/GOT/GST state-only finite-stage
laws for which the native LIVE own-height occupation satisfies

    limsup_j int_0^T sum_i int H_i(t,z) M_i(t,dz)dt <= C_H.  (U1)

For GST at zero source allowance this is its proved occupation bound.
No pointwise height source, original W square work or inverse-power
birth capacity is required below. Literal exits are retained.

Let ell=lambda/2 be a lower bound for the selected row. Reserve an
original constant branch `lambda_b=ell/2` FIRST, and use triangular
observer amplitude `b=lambda_b/2`. Then the residual row is still
bounded above and below by positive structural constants. This is
TQB/IFA applied with the actual selected row bounds; it does not
reserve the old lambda/2 branch a second time from a row whose lower
bound has already become lambda/2.

Fix 0<zeta<1 and a structural H with H/zeta<=T. One may impose
H/zeta<=T/2 when also using GST's raw-posterior energy from RPR.
The declared wedge and split are

    Omega_e={0<t<(H-e)/zeta, e<h<H-zeta t},
    R(h)=kappa h^(1/sigma),       w(h)=1.          (U2)

In particular the age exponent delta is ZERO. The positive kappa
will be fixed structurally once below and will not shrink with alpha.
The source objective in a new GOT/GST construction is declared with
exactly this unweighted wedge before constructing its law.

Write `M(t,h)` for the common-observer quadratic overlap of the live
pair, and put

    B_e=int_(Omega_e) M(t,h) dhdt/h,
    S_e=int_0^((H-e)/zeta) M(t,H-zeta t)dt,
    I_e=int_e^H M(0,h)dh,
    F_e=int_0^((H-e)/zeta) M(t,e)dt.               (U3)

All observation kernels retain their full receiving tails.

## 2. The actual native height bounds the unweighted critical bulk

Fix m0>=max(1,c0), with c0 the native barrier constant, and choose
B>8sigma+2. At age h use the deterministic
core threshold

    m(h)=m0+B^(-1)log(H/h).

HLC's classifier/layer-cake proof gives, at every actual time,

    int_e^H M(t,h)dh/h
       <=B sum_i int (H_i(t,z)-m0)_+ M_i(t,dz)
           +C H exp(8sigma m0)/(1-8sigma/B)
           +C H^(1+sigma) exp[8sigma(1+sigma)m0]
                         /[(1+sigma)(1-8sigma/B)].          (U4)

The exact first term before this inequality is truncated at
`B^(-1)log(H/e)`; replacing it by the displayed full positive part
is an upper bound. This is the UNWEIGHTED layer cake. It does not
require an exponential height moment.

Take `e_alpha=exp(-B m_alpha)` with m_alpha increasing to infinity
and alpha*m_alpha tending to zero. Then every core threshold used
in U4 obeys the original native restriction alpha*m(h)<=1/16 for
small alpha (with a harmless fixed adjustment of the threshold).
No estimate below e_alpha or at an uncontrolled zero-age limit is
being used. Integrate U4 in physical time and restrict to the wedge.
The actual occupation estimate U1 yields a structural finite number
B_* such that

    limsup_(alpha->0) limsup_j B_(e_alpha) <= B_*.             (U5)

The same statement on a conservative continuation follows by adding
`log(H/e) int_0^T P(tau_j<=t)dt` and taking j FIRST at each fixed
positive e. The live version needs no such replacement.

If GST's source allowance d_alpha is retained, U5 instead has the
real extra term `C d_alpha/alpha`. Increasing that allowance therefore
does not provide a free uniform bulk or multiplier estimate.

## 3. The entire inner error uses a fixed small split

At fixed t, IFA gives

    |E_in(t,h)| <= C kappa^(2-sigma) h^(-1)
                 sqrt[M(t,h)(M(t,h)-M(t,h/2))].               (U6)

The prior is fixed during this age comparison. The exact unweighted
dyadic telescope gives

    int_e^(H-zeta t) [M(t,h)-M(t,h/2)]dh/h
                         <=log(2)M(t,H-zeta t).              (U7)

This remains true in the short closing strip where the oriented
fine/coarse dyadic intervals overlap. Cauchy--Schwarz first in age
and then in time gives the useful global form

    int_(Omega_e)|E_in|dhdt
        <=C kappa^(2-sigma) sqrt(B_e S_e)
        <=(1-zeta)S_e/2
                   +C_zeta kappa^(4-2sigma) B_e.             (U8)

There is no common-jump action on the right. In particular the
complete original reserve `(lambda_b-b) A_0` survives, along with
the positive own-observer and matrix-gradient terms of TQB.

At the two native anchors, SWQ gives a structural c_init>0 with
I_e>=c_init whenever e<H/2. Choose kappa>0, below IFA's structural
kernel-comparison threshold, so that

    C_zeta kappa^(4-2sigma)(B_*+1) <= c_init/4.                (U9)

This is possible for each fixed sigma<2. Kappa is now fixed for
the entire native alpha sequence. There is no assertion of constants
uniform as sigma tends to two.

## 4. The same exact wedge leaves only its signed finite tail

TQB/SWQ with delta=0 gives

    I_e+(1-zeta)S_e+int_(Omega_e) P
       =F_e+int_(Omega_e)E_in-int_(Omega_e)Tail
                                      -int_(Omega_e)Source. (U10)

Here P contains all three genuine nonnegative actions. For the live
law its true exit source has total tested debit at most
`H P(tau_j<=T)`; for the conservative continuation Source=0 and
the true exit enters only the native fine and bulk comparisons.
The positive-age flight-frame L1 legality is exactly TNF/TDP; no
velocity first moment is used when sigma<=1.

The unweighted fine F_e tends to zero by QFF and U1, for ANY declared
m_alpha tending to infinity with alpha*m_alpha tending to zero.
Apply U8--9 and take the stated j-first/native limit. On this SAME
actual law,

    liminf_(alpha->0) liminf_j
                  [-int_(Omega_(e_alpha)) Tail dhdt]
                                              >= c_init/2. (U11)

The constant is decreased from the formal three-quarter value to
retain the vanishing fine/exit debts. This is the native remaining
tail gate with ZERO age weight and a FIXED split. No R-profile
derivative appears: only `M(K_h M_i)` is differentiated, while the
R(h) flux decomposition is inserted algebraically at each age.

## 5. An absolute physical-current budget, uniform in the fine age

The native bulk also controls the total action available to a
finite-stage selector AFTER its actual source budget is proved.
For clarity let the true residual tail be

    L_tail f(z)=int (q(t,z,w)-lambda_b) j_R(w)
                            [f(z+(0,w))-f(z)]dw,
    j_R=theta_R nu,  0<=theta_R<=1,
    r_R=int j_R <= C R^(-sigma).                 (U12)

Put `phi_i=K_h^* T_i`, with T_0=pi^2 and T_1=(1-pi)^2.
These tests are nonnegative and

    sum_i int phi_i dM_i=M(t,h).

Discarding only the nonnegative receiving part of the finite
generator therefore gives the immediate exact lower bound

    Tail(t,h) >= -C R(h)^(-sigma) M(t,h),
    -int_(Omega_e)Tail <= C kappa^(-sigma) B_e.   (U13)

This bound is too large to contradict U11; its purpose here is an
honest FINITE budget. Combining it with U8/U10 and dropping the
positive initial/sloping faces shows

    (lambda_b-b) int_(Omega_e) A_0
       <=F_e+C[kappa^(-sigma)+kappa^(4-2sigma)]B_e
                                             +exit_debit.   (U14)

Thus the integrated common vertical action is uniformly finite in
the native fine-age limit. It has not been charged a second time.

For the exact unweighted source coefficient of PTS/GOT/GST, write

    c(t,z,w)=sum_i r_i(t,z)
       int_e^(H-zeta t) theta_(R(h))(w) delta_w^2 phi_i(t,h,z)dh,
    r_i=dM_i/d(M_0+M_1).                          (U15)

Since phi_i>=0,

    |delta_w^2 phi_i|
          <=phi_i(z+w)+phi_i(z-w)+2phi_i(z).

The common, state-independent tail action A_(j_R) is nonnegative
and at most the common full action A_0. Integrating the preceding
inequality gives the exact carrier estimate

    (1/2)int_0^T int M_t(dz)int |c(t,z,w)|nu(dw)dt
       <=int_(Omega_e)[A_(j_R)(t,h)+2 r_R M(t,h)]dhdt
       <=int_(Omega_e)A_0+C kappa^(-sigma)B_e.     (U16)

Together U5/U14/U16 bound the absolute objective coefficient by a
structural constant depending on the FIXED kappa, uniformly in the
true fine age. Consequently every bounded trial control on any
annulus has a uniformly bounded linear objective on this ACTUAL law.

The comparison is stated for the genuine posterior tests. A finite
construction uses output cutoff and positive padding, then removes
them at fixed positive ages by PTS/GOT/GST's uniform tightness and
compact-output argument. A chosen approximation error can be retained
in U16. This is not a uniform budget on arbitrary candidate flows in
the Schauder domain; construction still uses its finite preliminary
bound before the native occupation estimate is established.

## 6. What the fixed-split organization improves and what remains

All alpha-dependent age weights and split factors are absent from
this passive tail problem. RPR's exact posterior regression comparison
now has error simply `O(sqrt(alpha)+alpha)` at zero GST allowance,
because kappa is fixed. The fine age can be chosen for other genuine
requirements without paying an artificial inverse-delta inner loss.

The remaining target obligation is still a lower bound stronger than
U11 for the SAME signed tail. The elementary lower bound U13 is not
small enough. The absolute current budget U16 does not bound the
global Lagrange multiplier when its source curvature becomes small,
and a positive source allowance increases the native bulk as stated
after U5. No sign, law transfer or multiplier truncation follows for
free from these improvements.
