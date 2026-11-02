# An isotropic stable response score gives a square-root amplitude debit

Date: 2026-11-02. Author: /root/entropy_gate.
Status: complete auxiliary derivation, author checked; independent audit
requested. This strengthens the frozen outgoing-current estimate in OCP5.
It does not supply the missing changing-shear amplitude telescope.

The independent additive noise below is an ordinary d-dimensional
isotropic stable convolution. No density theorem for the original
kinetic law, or for its projected hidden prior, is used.

## ISR1. A bounded response score for the entire even testing row

Let nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2, and let p_a be the isotropic
stable density with semigroup generator

 L f(x)=(1/2)int delta_w^2 f(x)nu(dw),       a>0.

At unit scale it has the standard stable profile and relative second
derivative bounds

 c(1+|x|)^(-d-sigma)<=p_1(x)<=C(1+|x|)^(-d-sigma),
                         |D^2 p_1(x)|<=C p_1(x).       (ISR1)

These are properties only of the fixed isotropic additive noise. They
also follow from the spatial marginal estimates of the additive kinetic
copy used in SFT5/RFX, at a fixed positive time and amplitude. The
following argument only needs ISR1, not stronger derivative tail powers.

For any measurable EVEN signed row j with

                  |j(w)|<=Lambda_0 |w|^(-d-sigma),

define L_j f=(1/2)int delta_w^2 f j(w)dw. Then

 int |delta_w^2 p_a(x)| |w|^(-d-sigma)dw
                              <=C a^(-1)p_a(x),
                  |L_j p_a(x)|<=C Lambda_0 a^(-1)p_a(x). (ISR2)

Proof at a=1. For |w|<=1, ISR1 and bounded-shift comparability give
|delta_w^2 p_1(x)|<=C |w|^2 p_1(x), whose stable integral is finite
because sigma<2. For |w|>1, the two translated terms are bounded by
the convolution of g(x)=(1+|x|)^(-d-sigma) with itself. The elementary
inequality g*g<=C g follows by splitting the integration domain into
|y|>=|x|/2 and |x-y|>=|x|/2, and integrating the other g factor.
The unshifted term costs only p_1(x)int_(|w|>1)nu(dw). This proves ISR2
at unit scale. The change x=a^(1/sigma)y, w=a^(1/sigma)z proves the
stated scaling. For a signed row its absolute upper bound is enough.

In particular the response score

                  s_j(x)=(L_j p_a)(x)/p_a(x)

is bounded in absolute value by C Lambda_0/a and has mean zero under
p_a. The latter follows by absolute Fubini: ISR2 is globally integrable
in x and each centered spatial translate integrates to zero.

The analogous uniform relative bound is NOT asserted here for a vertical
operator acting on the full anisotropic kinetic-copy density. The
isotropic tail convolution in this proof is an essential interface.

## ISR2. An exact half-noise representation of an arbitrary hidden response

Fix ANY probability law of a hidden variable H, an attached square-
integrable real color I, a hidden projected position S=S(H) in R^d,
and an even testing row j_H satisfying the preceding bound uniformly.
The hidden variable may include I itself and all original phase/control
coordinates. The row need not be measurable from S alone.

Take independent N_1,N_2 with density p_(a/2), independent of H, and put

 Y=S+N_1,       O=Y+N_2,
 A(Y)=E[I|Y],  b(O)=E[I|O].

Let

 R=E[(I-b(O))^2],
 e=E[(A(Y)-b(O))^2]=E[A(Y)^2]-E[b(O)^2].           (ISR3)

The equality uses the genuine independent convolution chain, so
E[A(Y)|O]=b(O) and 0<=e<=R. Define the frozen physical response current

 T_j=E int j_H(w){2I[b(O+w)-b(O)]
                         -[b(O+w)^2-b(O)^2]}dw,     (ISR4)

in the centered even-row sense. Equivalently it is the perspective
derivative for the uncolored and I-colored convolved hidden measures.
For bounded I all integrations below are directly justified by ISR2;
the square-integrable formulation follows by truncation and the displayed
L2 estimates whenever the current is defined by this response pairing.

For fixed H the row acts on either independent half-noise factor:

 L_(j_H)p_a=p_(a/2)*L_(j_H)p_(a/2).

Consequently, if

 s_H(n)=[L_(j_H)p_(a/2)](n)/p_(a/2)(n),

then |s_H|<=C Lambda_0/a, E[s_H(N_2)|H,N_1]=0, and

 T_j=E[(2I b(O)-b(O)^2)s_H(N_2)].                   (ISR5)

This representation keeps the actual hidden-state-dependent row. It
does not replace that row by an independent average or refit the original
coarse readout after the infinitesimal response.

## ISR3. The entire absolute current has exponent one half

Subtract from ISR5 the mean-zero expression
(2I A(Y)-A(Y)^2)s_H(N_2). It has expectation zero CONDITIONAL ON (H,N_1),
even though j_H may depend on I. Thus the exact identity is

 T_j=E[s_H(N_2)(b(O)-A(Y))(2I-b(O)-A(Y))].           (ISR6)

The two errors I-A(Y) and A(Y)-b(O) are orthogonal in L2: condition
first on Y,N_2 and use independence of N_2 from the hidden experiment.
Hence

 E[(2I-b-A)^2]=4E[(I-A)^2]+e=4R-3e<=4R.

Cauchy--Schwarz in ISR6 proves

                       |T_j|<=C Lambda_0 a^(-1)sqrt(R e). (ISR7)

This controls the ABSOLUTE full response, not merely its positive part.
No large-mark cutoff, posterior translation ratio, compact prior,
minimum atom mass, or regularity of I as a function of S is needed.
When e=0, ISR6 gives T_j=0 exactly. When R=0 the same is immediate.

The mechanism is a bounded response score on the independent half-noise,
followed by exact subtraction of the fine-readout entropy. It differs
from estimating translated coarse posterior energies by a polynomial
likelihood ratio, which loses the smaller exponent in OCP5.

## ISR4. Application to the actual outgoing kinetic observation

Use OCP's actual hidden shear S_h=X_t+hV_t and its unchanged immutable
binary I, at ONE fixed (t,h). The outgoing additive noise has stable
amplitude

                        a_h=A h^(1+sigma)/(1+sigma).

The genuine projected residual row is

 j_(t,h)(u)=h^(-d) K_res,t(u/h),
                     |j_(t,h)(u)|<=C Lambda h^sigma |u|^(-d-sigma).

Keeping S_h fixed in both half-noise and full-noise experiments, ISR7
therefore gives the stronger outgoing frozen bound

              |T_out(t,h)|<=C h^(-1)
                         sqrt(R_out(t,h)e_amp(t,h)). (ISR8)

Here R_out and e_amp are EXACTLY OCP5's quantities. In particular the
half-amplitude debit changes only the noise, not the hidden shear. All
original small and large physical marks are included in the response.
The estimate works for arbitrary d>=1 and 0<sigma<2; structural constants
include the fixed noise amplitude A and the original upper row bound.

## ISR5. What the new exponent pays, and what it still does not

The improved exponent is gamma=1/2. If a SAME-PRIOR scale telescope made
e_amp a fixed-log-band debit of a decreasing risk r(s), the STS summability
threshold would be beta+1/2>1 for r(s)<=C s^(-beta). The current global
PST rate beta=1/2 is still exactly critical; it does not imply a summable
tail without an additional logarithmic gain. No such gain is inserted.

More fundamentally, OCP's hidden variable X+hV changes with h. Its
e_amp is not the ordinary outgoing horizon difference, and the old
projected amplitude rectangle obstruction remains applicable in its
stated frozen-prior scope. ISR8 does not establish that missing same-law
amplitude bound. The exact directed OCP balance, the true four faces,
and the actual physical velocity dynamics must still be used to pay it.

The proof supplies a sharper concrete input for that task: the complete
outgoing current now has a square-root amplitude-debit bound, so the
polynomial translation-loss exponent is no longer part of this particular
obstruction. No assertion is made about the unrestricted Holder theorem.

## ISR6. Spatial localization with an amplitude-uniform cutoff remainder

This addendum was derived after the independent audit of ISR1--5. Let
I be binary, let chi_Q be a smooth cutoff between zero and one, equal to
one on B_Q, supported in B_(2Q), and with derivatives of order k<=2
bounded by C Q^(-k), Q>=1. Define the localized response as the derivative
of the localized information perspective:

 T_(j,chi)=E[chi_Q(O)(2I b(O)-b(O)^2)s_H(N_2)],
 R_chi=E[chi_Q(O)(I-b(O))^2],
 e_chi=E[chi_Q(O)(A(Y)-b(O))^2].                    (ISR9)

The legitimate mean-zero subtraction has cutoff chi_Q(Y), which is
measurable before N_2, rather than chi_Q(O). This gives exactly

 T_(j,chi)
 =E[chi_Q(O)s_H(N_2)(b-A)(2I-b-A)]
   +E[(chi_Q(O)-chi_Q(Y))(2I A-A^2)s_H(N_2)].        (ISR10)

Weighted orthogonality is still exact. Conditional on (Y,N_2), the color
I has mean A(Y), while chi_Q(O) is already known. Consequently

 E[chi_Q(O)(2I-b-A)^2]=4R_chi-3e_chi<=4R_chi,
                         0<=e_chi<=R_chi.           (ISR11)

The first term of ISR10 is thus bounded by
C Lambda_0 a^(-1)sqrt(R_chi e_chi). For the second term, FIRST integrate
N_2 with its SIGNED score. Since the fine entropy is known given (H,N_1),
that term equals

          E[(2I A(Y)-A(Y)^2)L_(j_H)P_(a/2)chi_Q(Y)]. (ISR12)

Here P_b denotes the isotropic stable convolution. The even-row split
at Q gives ||L_(j_H)chi_Q||_infinity<=C Lambda_0 Q^(-sigma).
The row is fixed at H when commuting it with the independent convolution,
so the same bound holds for L_(j_H)P_(a/2)chi_Q. Since |2I A-A^2|<=1,

 |T_(j,chi)|<=C Lambda_0 a^(-1)sqrt(R_chi e_chi)
                                      +C Lambda_0 Q^(-sigma). (ISR13)

The cutoff error is independent of a. Taking the absolute value inside
the second-noise score integral would lose this useful cancellation.

For the actual outgoing row, Lambda_0=C Lambda h^sigma, so

 |T_(out,chi)(t,h)|
       <=C h^(-1)sqrt(R_chi e_chi)+C h^sigma Q^(-sigma) (ISR14)

at natural amplitude, and C h^sigma a^(-1) replaces C/h at an independent
amplitude a. HCT5's localized outgoing risk is applicable to R_chi, with
the enlarged observation ball B_(2Q). This comparison does not substitute
that local risk into an unlocalized current estimate.

There is also an exact amplitude-debit comparison at a FIXED hidden
prior and fixed shear. Write r_chi(a)=E[chi_Q(S+N_a)(I-b_a)^2]. Then

 e_chi(a)=r_chi(a)-r_chi(a/2)
   +E[(chi_Q(Y)-P_(a/2)chi_Q(Y))(I-A(Y))^2],         (ISR15)
 |e_chi(a)-r_chi(a)+r_chi(a/2)|<=C a Q^(-sigma).     (ISR16)

The semigroup identity and ||L chi_Q||_infinity<=C Q^(-sigma) pay the
last bound. Since r_chi>=0, integration over positive amplitudes gives

 int_0^(a0) e_chi(a) da/a
   <=int_(a0/2)^(a0) r_chi(a)da/a+C a0 Q^(-sigma).  (ISR17)

To justify the lower endpoint, integrate first over [epsilon,a0]. The
uncancelled lower-band risk has a favorable negative sign and is dropped;
monotone convergence applies to the nonnegative e_chi integral. No
localized monotonicity of r_chi was assumed. Formula ISR17 holds separately
for every fixed hidden shear; it is not the diagonal h telescope still
missing from OCP.

## ISR7. A response difference is paid by the SAME amplitude band

This addendum answers the narrow-wedge interface proposed by the copy
agent. Fix the hidden prior, hidden shear S, row j_H and a>0 throughout.
For 0<c<=1 let E_c be the observed quadratic information at noise
amplitude c a, let R_c=E I^2-E_c, and let T_c be the response of that
same information to the hidden row j_H. Fix c0 in (0,1), and put

                     e_c=E_c-E_1=R_1-R_c>=0,
                     e0=E_(c0)-E_1.

There are structural constants depending also on c0 such that

       e_c<=C_(c0)(1-c)e0,                  c0<=c<=1, (ISR18)
 |T_c-T_1|<=C_(c0)(Lambda_0/a)
                               sqrt((1-c)R_1 e0).   (ISR19)

In particular

 int_(c0)^1 |T_c-T_1| dc/(1-c)
                         <=C_(c0)(Lambda_0/a)sqrt(R_1 e0). (ISR20)

There is no smaller-amplitude debit on the right.

First couple Y=S+N_(ca), O=Y+N_((1-c)a) and write A_c(Y)=E[I|Y],
b_1(O)=E[I|O]. Move the hidden response onto the FINE noise N_(ca),
whose response score is bounded by C Lambda_0/(ca). Differentiating the
two information perspectives, or simply using ISR5 for the joint channel,
gives exactly

 T_c-T_1=E[s_(H,c)(N_(ca))(A_c-b_1)(2I-A_c-b_1)].    (ISR21)

The same orthogonality calculation gives squared norm 4R_1-3e_c for
the second factor. Hence

              |T_c-T_1|<=C_(c0)(Lambda_0/a)sqrt(R_1 e_c). (ISR22)

To prove ISR18, restart the observation chain at amplitude c0 a.
Let Y0=S+N_(c0 a) and attach the NEW bounded color A0=E[I|Y0]. Adding
independent noise of amplitude (theta-c0)a gives exactly the old posterior
b_theta, and its residual variance for A0 is

                      E[A0^2]-E_theta=E_(c0)-E_theta<=e0.

The derivative in theta is a times the CONSTANT stable-generator response
for this restarted experiment. ISR7, with its half-noise debit bounded by
that residual variance, gives

             0<=-partial_theta E_theta
                         <=C e0/(theta-c0),         theta>c0. (ISR23)

On theta>=(1+c0)/2 the denominator is bounded below by (1-c0)/2.
Integrating from c to 1 proves ISR18 there. For c below that midpoint,
use e_c<=e0 and 1-c>=(1-c0)/2. This proves ISR18 everywhere. Equations
ISR19--20 now follow from ISR22 and the integrability of (1-c)^(-1/2).

All differentiations take place at positive added-noise amplitude; the
relative response score justifies them for bounded colors and arbitrary
hidden priors. No assertion about the original physical time evolution
was used in this frozen amplitude-band argument.

For completeness, a cutoff version of ISR21 pays its own boundary error.
Let T_(c,chi) be the localized response at amplitude ca. Then

 |T_(c,chi)-T_(1,chi)|
 <=C_(c0)(Lambda_0/a)sqrt(R_(1,chi)e_c)
                         +C_(c0)Lambda_0(1-c)Q^(-sigma). (ISR24)

The main term uses chi_Q(O) and the weighted orthogonality from ISR11.
The remaining difference chi_Q(Y)-chi_Q(O) is first averaged in the
INDEPENDENT added noise, becoming chi_Q-P_((1-c)a)chi_Q at Y. Its uniform
size is C(1-c)a Q^(-sigma), while the fine response score is C Lambda_0/a.
Using ISR18 in ISR24 gives an integrable same-band cutoff estimate. The
debit e0 in this last variant is GLOBAL; no local version has been silently
substituted for it.

For the outgoing kinetic response Lambda_0/a is comparable to 1/h at
natural amplitude. The exact narrow-wedge identity can now be integrated
up to c=1 without an artificial singularity or an untracked finer band.
Its elementary Young bound still leaves an integral of R_1 dh/h; the
present logarithmic risk rates do not make that integral finite. Thus
ISR20 pays this particular band interface, not the full dynamic telescope.
