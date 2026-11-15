# Native quadratic sector cancellation and an uncolored adjoint gate

Date: 2026-11-15 UTC. Author: `/root/spatial_trace`.
Abbreviation: **QSD**, version 1.
Status: exact native cancellation and conditional reduction; independent
audit requested. The remaining uncolored adjoint current is not bounded.

GBC isolates a signed linear row defect and a positive actual-row
Bregman cost. Here the SAME harmonic U and native Bellman F permit a
further cancellation. The near-bit error is removed by an actual
semimartingale identity, and the row-difference square cost is absorbed
using the original ellipticity. The remaining current acts on the
NONNEGATIVE TAG-INDEPENDENT square `(U at the shear - F at the sender)^2`
against the UNCOLORED actual source-descendant occupation.

This is more specific than a pointwise estimate for arbitrary fields.
It uses the actual harmonic U, the native Doob--Meyer loss of F, the
same literal source potentials and the complete original row. It does
not assert that the remaining occupation is shear-invariant.

## 1. Exact setup and the native compensator of F

Retain GSL v1 and GBC v1, including their full laws and genuine later
product reset sources. All times precede the one common reward. Write

    Q=q(r,x,v,w)g(v+w)/g(v),
    h_i=i+(1-2i)U,       f_i=i+(1-2i)F,
    H_0=F,              H_1=1-F^-,
    d_src=sum_i int H_i dB_i<=C d_j,
    M_src=sum_i B_i(whole space)<infinity.             (QSD1)

Here B_i is the literal marked reset source of GSL6. Its total mass is
structural. The same full physical natural continuation is used after
every source, and the source-causing jump has its true receiving value.

From any actual state (s,z), F(r,Z_r) is a bounded continuous-field
supermartingale before T1. On the Poisson construction of NLA it has
the Doob--Meyer decomposition

    F(r,Z_r)=F(s,z)+M_r-M_s-(K_r-K_s),
    K continuous, predictable, increasing.                       (QSD2)

The loss K need not have a density in physical time. Its full measure
is retained below. For s<=T<=T1,

    E_(s,z)(K_T-K_s)=F(s,z)-E_(s,z)F(T,Z_T)
                   <=F(s,z)-U(s,z)<=H_i(s,z).         (QSD3)

The second inequality uses F>=U and the EXACT same-law martingale
identity for U. It is a vanishing native potential for both colors.

For precision about QSD2, NLA constructs the natural process from
compensated Poisson small drivers and bounded-rate interlaced Poisson
proposals, with no Brownian part. Use their usual enlarged filtration
and the given initial variables. Its square-integrable martingales
have compensated-Poisson representations: simple finite count-cylinder
terminal variables give the representation directly, their linear span
is dense, and the predictable integral isometry closes the represented
subspace. In particular these martingales are purely discontinuous and
quasi-left-continuous. The actual state Z is quasi-left-continuous, and
F is a continuous deterministic field, so F(r,Z_r) has that property
too. The predictable Doob--Meyer loss can consequently have no jumps.
At every physical jump, Delta M=Delta F, and its full predictable
bracket density is Gamma_Q F. GBC1 proves, conditionally from every
source state,

    E_(s,z) int_s^T1 Gamma_Q F dr<=2H_i(s,z).          (QSD4)

Thus neither an unproved classical equation for F nor an instantaneous
receiving-curvature trace is used in this argument.

## 2. One tag-independent field difference

Fix the anchor T in J and the full stable shear e. At r<=T put

    z_e=(x-(T-r)e,v+e),       q_e(r,z,w)=q(r,z_e,w),
    b_e=q-q_e,               g_e(v)=g(v+e),
    rho_e=g_e/g,             H_e(r,z)=U(r,z_e),
    delta_e(r,z)=H_e(r,z)-F(r,z),
    R_e^q=L_qg_e/g_e-L_qg/g.                         (QSD5)

The difference delta_e lies in [-1,1] and has NO color argument.
For either color,

    h_i(r,z_e)-f_i(r,z)=(1-2i)delta_e(r,z).            (QSD6)

The squared difference is therefore identical for the two colors.
The complete original-even q_e is between lambda and Lambda. As in
GBC4, D_(q_e)^(g_e)H_e=0, and the frozen-row ground estimate gives
|R_e^q|<=C min(|e|,1)<=C_0. Use c_s(r)=exp[C_0(r-s)].

For any signed bounded original-even c, use the complete mark forms

    Gamma_c^g(a,b)=int c(w)g(v+w)/g(v)
                                  Delta_w a Delta_w b nu(dw),
    Gamma_c^g(a)=Gamma_c^g(a,a).

When c is positive, the last expression is nonnegative. No evenness
of the transformed receiving row is assumed.

## 3. Exact cancellation on the actual path

The unweighted sheared harmonic field, evaluated on the ACTUAL q law,
has drift

    D_q^g H_e
       =L_(b_e)^(g_e)H_e-rho_e^(-1)Gamma_q^g(rho_e,H_e).      (QSD7)

Indeed D_q^(g_e)H_e=L_b^(g_e)H_e and
L_q^(g_e)H-L_q^gH=rho^(-1)Gamma_q^g(rho,H).
Also D_q^g rho_e=rho_e R_e^q. These are identities with the canonical
natural drift included.

Apply the full product and square formula to

    Y_e(r)=rho_e(V_r) delta_e(r,Z_r)^2.

Using QSD2 and QSD7, the finite-variation part of Y_e is EXACTLY

    { rho_e L_(b_e)^(g_e)(delta_e^2)
       +rho_e Gamma_(q_e)^(g_e)(delta_e)
       +R_e^q rho_e delta_e^2
       +2rho_e delta_e L_(b_e)^g F
       -2delta_e Gamma_(q_e)^g(rho_e,F) }dr
                          +2rho_e delta_e dK_r.                 (QSD8)

The evaluation of the K term may use left limits; K is continuous.
Here is the useful cancellation in detail. First the square/product
formula gives

    2rho delta L_b^(g_e)H
       +rho Gamma_q^(g_e)(delta)+R_q rho delta^2
       -2delta Gamma_q^g(rho,F)
                          plus 2rho delta dK.

In this calculation the change of the bracket weight from g to g_e
comes from the FULL jump product term. In particular

    rho Gamma_q^g(delta)
       +int q g(v+w)/g(v) Delta_w rho (Delta_w delta)^2 nu(dw)
                    =rho Gamma_q^(g_e)(delta).

Now write H=delta+F. The exact scalar identity
2delta L_b^(g_e)delta=L_b^(g_e)(delta^2)-Gamma_b^(g_e)(delta)
leaves the POSITIVE square Gamma_(q-b)^(g_e)=Gamma_(q_e)^(g_e).
Finally

    rho L_b^(g_e)F=rho L_b^gF+Gamma_b^g(rho,F)

combines its cross term with -Gamma_q^g(rho,F), leaving
-Gamma_(q_e)^g(rho,F). This proves QSD8. The full row-difference
square has been absorbed algebraically, not estimated by its absolute
size. Original ellipticity keeps a positive remainder.

## 4. Every extra term has a vanishing native budget

Let R_a be the signed aggregate of the last two dr terms and the dK
term in QSD8, with the clock c_s, full p_a(e), anchor average dT/L,
and all actual source measures B_i.

Since |delta_e|<=1 and int p_a rho_e=g_a/g<=C_A,

    int p_a |rho_e delta_e L_b^gF|de<=C_A A_gF.

GBC6 and the SAME full-mark Cauchy--Schwarz estimate used in GBC7 give

    int p_a |delta_e Gamma_(q_e)^g(rho_e,F)|de
                                      <=C_A sqrt(Gamma_Q F).  (QSD9)

It is legitimate even though q_e depends on e: its upper bound is
structural and the actual q has the same positive lower bound.
All large marks are included in the bounded natural large-rate factor.

For the possibly singular loss measure, the positive ground average
gives pathwise

    int p_a |rho_e delta_e|de<=C_A.

Hence QSD3 pays its full dK integral. Conditional native curvature,
QSD4 and Cauchy--Schwarz on the finite source/time measure yield

    |R_a|<=C_A[d_src+sqrt(M_src d_src)].              (QSD10)

The constant also contains the fixed horizon and bounded clock. No
physical-time density of K is used, and no receiver or sheared-state
work potential is substituted for the actual source potential.

For completeness the first current in QSD8 is well defined as an
ordinary full paired integral at actual senders. H_e is smooth at the
fixed classical stage; F has finite A_gF and Gamma_QF in the actual
source-descendant measure. GBC5--7 give the e-averaged changed-ground
curvature of F, and the square identity then gives that of delta_e^2.
All resulting integrals are absolutely finite at the fixed stage.
Fixed-e bounded endpoints and integrable drifts remove localization;
the positive full-e bounds justify the subsequent integrations.

## 5. Full endpoints and the resulting uncolored current

Define the source and terminal squared differences

    B_a^delta=sum_i int B_i (1/L)int_J dT int p_a(e)de
                                      rho_e delta_e(s,x,v)^2,
    E_a^delta=sum_i int B_i (1/L)int_J dT int p_a(e)de
                     E_(s,x,v) c_s(T)rho_e delta_e(T,Z_T)^2.

For every color, QSD6 and 0<=h_i,f_i<=1 imply

    delta_e^2>=[h_i(r,z_e)]^2-2 f_i(r,z),
    delta_e^2<=2 h_i(r,z_e)+2 f_i(r,z).               (QSD11)

GSL's exact source kernel and the common identity
h_0^2+h_1^2>=1/2 therefore give

    B_a^delta>=c_a/2-C_A d_src.                      (QSD12)

At r=T the spatial shear is zero. The second bound in QSD11, GSL's
actual time-averaged stable smoothing estimate, and the conditional
native value bound give

    E_a^delta<=C_A(1+a/L)d_src.                      (QSD13)

Every positive age, interval and compact set entering c_a is fixed
before the native small-error limit. The finite K and curvature
terms already use precisely these same literal sources.

Define

    Z_a=sum_i int B_i (1/L)int_J dT int p_a(e)de
       E_(s,x,v) int_s^T c_s(r)rho_e
                         L_(b_e)^(g_e)(delta_e^2)(r,Z_r)dr,

    S_a=sum_i int B_i (1/L)int_J dT int p_a(e)de
       E_(s,x,v) int_s^T c_s(r)rho_e
                            Gamma_(q_e)^(g_e)(delta_e)(r,Z_r)dr>=0,

    P_a=sum_i int B_i (1/L)int_J dT int p_a(e)de
       E_(s,x,v) int_s^T c_s(r)(R_e^q+C_0)
                                            rho_e delta_e^2 dr>=0.
                                                               (QSD14)

QSD8 and the bounded positive clock give the EXACT complete ledger

    E_a^delta-B_a^delta=Z_a+S_a+P_a+R_a.             (QSD15)

Consequently

    c_a/2+S_a
       <=C_(A,L)[d_src+sqrt(M_src d_src)]-Z_a.       (QSD16)

The previously separate row-difference energy term is no longer an
unpaid negative contribution. Since q_e>=(lambda/Lambda)q and
|Delta(H_e-F)|^2>=(1/2)|Delta H_e|^2-|Delta F|^2,

    S_a>=(lambda/(2Lambda))V_(a,quadratic)-C_A d_src,            (QSD17)

where V_(a,quadratic) is the actual-q positive cost in GBC with
Phi(y)=y^2 and the same clock. For the last debit, average the receiver
ground first:

    int p_a rho_e Gamma_(q_e)^(g_e)F de
          <=C_A Gamma_QF.

Thus a fixed positive ellipticity fraction of the earlier Bregman
cost survives. There is no small-contrast assumption.

## 6. What changed about the remaining obligation

At fixed r,T define the ACTUAL uncolored source-descendant measure

    Omega^(r,T)(dz)
       =sum_i int_(s<=r) B_i(ds,dx,dv)c_s(r)
                                  P^Q_(s,r)((x,v),dz),

with r<=T and s restricted to I_src. It is independent of e. Then

    Z_a=(1/L)int_(T in J) int_(r<=T) int p_a(e)
            int rho_e L_(q-q_e)^(g_e)(delta_e^2)(r,z)
                                      Omega^(r,T)(dz)de dr dT. (QSD18)

Both colors have disappeared from the integrand and from any signed
occupation difference. The test delta_e^2 is nonnegative and common.
Omega is the sum of the original source-descendant measures, with the
literal positive clock. It is not a projected Markov law.

The remaining operator action is an ADJOINT/OCCUPATION defect. At a
fixed r,T,e, its exact distributional form on a suitable smooth test is

    int rho_e L_b^(g_e)(delta_e^2)dOmega
       =<L_b^*(Omega/g), g_e delta_e^2>
            -int delta_e^2 [L_b g_e/g]dOmega.        (QSD19)

This uses the complete original paired operator and freezes its row at
each original sender. Formula QSD18 is the canonical absolutely
integrable definition when only the native regularity of F is available.
For the actual native square, the right side of QSD19 denotes the
extension defined by this integrable paired action, not an asserted
limit of arbitrary smooth mollifications. No ordinary density for
Omega is asserted or needed to state the distribution on smooth tests.

A sufficient remaining same-law estimate is

    Z_a>=-epsilon S_a-omega(d_src),
    epsilon<1,       omega(d)->0.                  (QSD20)

It would close QSD16. This estimate is NOT proved here. The gain over
GBC13 is that the complete sector square has been absorbed and all
native harmonic/Bellman error terms have been paid. The only test in
QSD20 is a nonnegative, tag-independent square against an uncolored
actual measure.

Under e reversal and the inverse shear, the pure harmonic difference
U(z_e)-U(z) changes sign, so its square is even while q-q_e is odd.
For delta_e=U(z_e)-F(z), the two native gaps F-U still appear, as in
GBC17. More fundamentally, the change of variables pushes Omega to
the weighted sheared measure of GBC15. The uncolored nature of Omega
does not identify those two measures. Such an identification, or an
appropriate quantitative adjoint inequality replacing it, is the exact
new test to perform. No cancellation from e symmetry alone is claimed.

## Exact sources and review scope

- GSL v1, `spatial_ground_conjugated_galilean_shear_and_native_row_defect.md`,
  `03a0b2b480ae49193e12665f8cb1baeb61fc7044`, with root audit
  `d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c`: all source faces,
  native source potentials, compact source mass and positive kernel.
- GBC v1, `spatial_galilean_bregman_current_and_the_explicit_sheared_occupation.md`,
  `b863b1154fb866de1d89160579d2e3de07b37fd8`, with independent audit
  `../audits/alternate_audit_galilean_bregman_and_sheared_occupation.md`,
  `0d5d06c170719544fd1bfa01d37979446ddd4848`: conditional full bracket,
  exact changed-ground identity and complete cross-ground payment.
- NGB v2, `../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
  `2c07b3240b5265ba83bfe59e03f373e114d57ef8`, and PSM,
  `a587239eee669bbd9123bab553df0b750a4c59f7`: continuous limiting F,
  baseline supermartingale and its literal future-work potential.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: same classical
  harmonic U and full Poisson construction of the natural law.

The QSD2--8 semimartingale/product step is new and should be audited
with its full loss measure K, natural canonical drift and all physical
jump products retained. No ordinary derivative of F is claimed.

Fixed window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC. The authoritative target remains unresolved.
