# An additive coefficient-risk potential and the mark-diagonal test

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: CRP.
Status: **proved conditional closing criterion and exact auxiliary channel
identity.** A potential satisfying the native criterion is NOT constructed.

OSW permits a single fixed-law two-parameter observation family.
This note identifies a concrete sufficient temporal estimate for its
remaining full receiving current. The natural weighted-risk candidate
has the right sign and size, but its auxiliary channel derivative
does not yet match the physical mark diagonal.

## CRP1. A nonnegative potential closes by addition, without normalization

Use the original-law OSW/VSW notation on a diagonal L in [2,3].
Let 0<tau<=tau_c=1/2, and write

    R=r_1+a r_0,
    T_hat=T_1-(f_G/4)D_G^1,
    C_p=(a f_p/4)D_p^0>=0.

The already established finite-debit native inequality is

    d_tau R <= T_hat d tau-C_p d tau
                     +h(tau)R d tau+dN_L(tau),         (CRP1)

where int_0^(tau_c)h<infinity and N_L is a nonnegative native
error measure satisfying

    int_2^3 N_L([0,tau_c])dL<=C D_alpha(3)=O(alpha).     (CRP2)

The integrable clock times a_F from VSW has been included in N_L.
All laws in these formulas are the ONE fixed TSC law of OSW.

Here is a precise sufficient potential estimate. Suppose there are
functions Q_L(tau) of locally bounded variation and nonnegative
error measures E_L such that, on every positive floor,

    0<=Q_L(tau)<=C_Q R_L(tau),                          (CRP3)

and in signed-measure sense

    T_hat d tau <= -d_tau Q_L
                    +b(tau)R_L(tau)d tau+dE_L(tau),    (CRP4)

where b>=0 is integrable on (0,tau_c) and

    int_2^3 E_L([0,tau_c])dL<=C D_alpha(3).             (CRP5)

The constants C_Q, int h, and int b are independent of alpha and
the positive fine floor. It is enough to have these inequalities
for almost every L with a measurable choice of Q and error
measures. The endpoint version of CRP3 must hold at the actual
fine and coarse faces.

Then no sharp native family with the OSW endpoints can exist.
Indeed put

    S_L=R_L+Q_L.

It satisfies R<=S<=(1+C_Q)R, and CRP1--4 give

    d_tau S_L <= [h(tau)+b(tau)]S_L d tau
                                   +dN_L+dE_L.         (CRP6)

The retained C_p was dropped only with its favorable sign.
The positive-measure version of Gronwall gives

    S_L(tau_c)
       <=exp(int_0^(tau_c)(h+b))
          [S_L(tau_0)+N_L([tau_0,tau_c])
                           +E_L([tau_0,tau_c])].        (CRP7)

Average in L. At each fixed alpha, the actual fine-face limit of
R is zero, and CRP3 gives the same for S. Passing tau_0 down to
zero in CRP7 therefore yields

    int_2^3 R_L(tau_c)dL<=C D_alpha(3)=O(alpha).        (CRP8)

This contradicts the structural positive coarse risk floor for
alpha small. The proof uses neither a derivative of Q/R nor a
small constant in CRP3. Nonnegativity makes ADDING the potential
the correct operation.

This is conditional: boundedness of a proposed potential alone
does not prove the current estimate CRP4. A signed refit term,
mark-selection term, or physical-time derivative cannot be
discarded to obtain that estimate.

## CRP2. The exact fixed-label weighted-risk identity

Here is an auxiliary identity giving a natural candidate shape.
At one frozen physical input, retain a bounded label F in [0,1]
and a bounded nonnegative latent coefficient K in [0,M].
Let an independent common finite-rate probability channel Gamma
act on the observation by the semigroup with generator

    B phi(z)=int Gamma(w)[phi(z+w)-phi(z)]dw.

The labels F,K are held fixed during this AUXILIARY observation
evolution. They may be arbitrarily dependent on the input state
and on one another. Let P_s be the observed phase density and put

    u_s=E[F|O_s],
    r_s=E(F-u_s(O_s))^2,
    Q_K(s)=E[K(F-u_s(O_s))^2].

Then

    0<=Q_K(s)<=M r_s.                                  (CRP9)

Write G_s=P_s*Gamma and G_F,s=(P_s u_s)*Gamma. The posterior
derivative is

    partial_s u_s=(G_F,s-u_s G_s)/P_s.                 (CRP10)

Define the exact K-weighted frozen-label information current

    T_K(s)=E int Gamma(w)K
          [2(F-u_s(O_s))Delta_wu_s(O_s)
                              -(Delta_wu_s(O_s))^2]dw. (CRP11)

Direct differentiation gives

    d_s Q_K=-T_K
       -2int Cov(F,K|O_s=o)
                         [G_F,s(o)-u_s(o)G_s(o)]do.    (CRP12)

To verify the sign, first hold the predictor u_s fixed. The
channel's effect on its K-weighted squared error is -T_K.
Differentiating the predictor adds

    -2 E[K(F-u_s) partial_s u_s]
       =-2int P_s Cov(F,K|O_s)partial_su_s,

which is the second term in CRP12 by CRP10. Thus the derivative
has exactly the favorable -T_K sign that would motivate CRP4.
The additional term is a genuine receiving-refit term and has
no fixed sign.

Everything here is an ordinary finite-channel calculation. Bounded
labels, a positive smooth initial observation, and finite channel
mass justify differentiation and localization. No original
physical generator or time-dependent coefficient has yet been
differentiated.

For a binary frozen label, its refit term is bounded in magnitude
by

    C M sqrt[D_Gamma(u_s)(r_s+D_Gamma(u_s))].            (CRP13)

For a bounded non-binary F, the same argument includes
a_F=E F(1-F) inside the last parentheses. Indeed
|Cov(F,K|O)|<=2M u_s(1-u_s), the receiving prediction-error bound
controls int G_s u_s^2(1-u_s)^2, and Cauchy--Schwarz uses
int G_s(beta_G-u_s)^2<=D_Gamma(u_s).

Young's inequality can therefore trade the refit against a source
square, but it generally leaves a coefficient times risk. If the
coefficient is a nonintegrable physical source clock, CRP13 alone
does not prove CRP4.

## CRP3. The mark-diagonal mismatch is an actual mathematical obligation

The finite receiving current in VSW30 is not generally obtained
from one coefficient K independent of its jump mark. It contains

    eta_y(z,w),

where y is the frozen live-field label, z the receiving incoming
phase, and w the SAME mark used in Delta_w u. The row is even
in w and has uniform bounds, but may otherwise depend on all
three variables.

Fixing K=eta_y(z,w_0) and applying CRP12 with a common Gamma
observation generates a NEW independent mark w. It differentiates
an average involving eta_y(z,w_0)Delta_w u, not the desired
diagonal eta_y(z,w)Delta_w u. Integrating over w_0 does not
repair that mismatch.

One can instead, for each fixed w, use the two-point channel

    J_w=(delta_w+delta_(-w))/2

and freeze K_w=eta_y(z,w). At auxiliary parameter s=0 the current
in CRP11 then matches the corresponding even physical mark term.
But its weighted-risk derivative belongs to the w-dependent
population P_s^w. Different marks now have different observation
families. The integral of their derivatives at s=0 is not
automatically the tau derivative of one potential Q_L for the
shared native P_1(t,tau).

This is the first unresolved step of that candidate construction.
A full-row frozen Levy observation aligns the marks only after
introducing a latent row-dependent observation, whose physical-
time dependence and possible label revelation must then be paid.
None of these changes is justified merely by CRP9.

## CRP4. Fixed-q rectangle faces and coefficient derivatives

For OSW, P_0(t,tau)=mu_t*joint_copy_tau and
P_1=P_0*p_(H(tau))^+ use the same physical mu_t at all copy
horizons. Thus a candidate Q(t,tau) may be differentiated in the
ordinary two-parameter distributional sense.

Along a fixed L=t+tau,

    d_tau Q_L=-D Q,        D=partial_t-partial_tau.

Accordingly CRP4 would be a bound of the remaining current by
+D Q plus the displayed finite clock and native error.
The diagonal coarse and fine traces in CRP3 are essential.

On an actual rectangle [t_a,t_b] times [tau_0,tau_c], the exact
potential flux is

    int int D Q
      =int_(tau_0)^(tau_c)[Q(t_b,tau)-Q(t_a,tau)]d tau
         -int_(t_a)^(t_b)[Q(t,tau_c)-Q(t,tau_0)]dt.     (CRP14)

All four faces are present. On the characteristic parallelogram
L in [2,3], the vector D is tangent to the L sides, leaving the
actual moving copy faces used in CRP7. This is a geometric fact
about that domain, not deletion of physical-time faces on a
rectangle.

OSW's deterministic source subtraction preserves the linear
coefficient covariance. It does not make a later receiving
coefficient or normalized mark potential independent of tau.
Differentiating a candidate containing eta_y, Gamma_H, H, or the
residual k_(t,tau) requires its actual parameter derivatives.
Differentiating a frozen-row label in physical time requires its
true physical-time work as well. CRP12 by itself supplies none
of these terms.

## Scope and next executable test

CRP1 is an exact sufficient theorem with an elementary additive
Gronwall proof. CRP12 gives a bounded nonnegative candidate type
and its complete common-channel derivative. The mark-diagonal,
receiving-refit, observation-scale, and physical-time work terms
remain to be aligned or paid before that candidate meets CRP4.

A productive next test is to build Q from the FIXED full q
forward action and verify its signed differential bound, keeping
OSW's deterministic source subtraction explicit. An audit should
check CRP3's fine trace as well as the current inequality; a
bounded unrelated coefficient functional is insufficient.

Frozen inputs:
OSW, original_law_two_source_student_ledger.md,
ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171;
VSW, vanishing_weight_student_native_ledger.md,
83abcf0a852fb2d5de3db0c0ee7b8052f577771f;
PSR version 2, positive_student_pearson_source_and_receiving_row.md,
b977412115d5499523cc2c73fcad1b98b5ebd48a.

The weighted-risk identity and the mark-diagonal limitation were
discussed independently with /root/paired_trace before this note
was frozen. No target resolution is claimed.

