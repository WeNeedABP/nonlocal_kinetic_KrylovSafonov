# PLP36 — Native plateau labels are paid inside the bounded weight

21 November 2026 UTC. Author: `/root/height_particles`, following
`/root`'s per-contact plateau suggestion for the mixed-label action
envelope.
**Auxiliary full-receiver source comparison; independent audit requested.**

An additive label costate on the logarithmic height scale cannot simply
be exponentiated and assigned the old height source. This note pays its
true receiving correction after applying the bounded WTA weight.
The native harmonic birth supplies the payment at every bounded-height
plateau contact. The result neither differentiates a moving costate nor
completes the mixed-label envelope argument.

## 1. Exact native input and a pointwise receiving inequality

Use HNU35's original classical fields at one fixed native alpha:

    S=h_0+h_1>=s_*/alpha,
    r=h_0/S in [0,1],
    F=h_0 h_1/S=S r(1-r)>=0,
    ell=g_0(r),                                         (P1)

where g_0 is zero on [0,1/4], one on [3/4,1], and takes values in
[0,1]. The lower bound on S holds at EVERY original receiver.
At a legal source, the full original row satisfies

    PF<=A-B_F,
    B_F=integral S(t,x,v+w)|r(t,x,v+w)-r(t,x,v)|^2
                                                  k(w)nu(dw),
    P=partial_t+v.grad_x+L_k.                            (P2)

No local cutoff birth replaces B_F here. All finite-stage full-tail
integrals are the original ones.

Suppose F<=M at the source and alpha is small enough that
`2 alpha M/s_*<=1/8`. Since

    min(r,1-r)<=2r(1-r)=2F/S,

the source lies in one of the two strict plateau regions. Let i in
{0,1} be its plateau label. Then ell=i on a source neighborhood, so
every classical local derivative of ell vanishes there.

For EVERY original velocity receiver, including its full far tail,

    |ell'-i| <= (64 alpha/s_*) S' |r'-r|^2.             (P3)

Indeed, when i=0, a nonzero receiving label requires r'>1/4 while
r<=1/8. When i=1, a label below one requires r'<3/4 while r>=7/8.
In either case |r'-r|>=1/8. Use |ell'-i|<=1 and S'>=s_*/alpha.
There is no continuity requirement at a far receiver in this argument.

Integrating P3 at the SAME source row gives

    integral |ell'-i| k nu <=(64 alpha/s_*) B_F.        (P4)

This is stronger at a plateau source than an estimate based only on a
small smooth source of ell. Its right side is the full original
harmonic birth, with its actual receiving S'.

## 2. A bounded transformed action/label weight

Fix epsilon>0 and WTA36's structural p>1. Let C(t,z)>=0 be a smooth
action or test cost, fix a real label multiplier eta, and choose a
constant b>=max(0,-eta). Thus b+eta l>=0 for every l in [0,1].
Define, for f>=0 and l in [0,1],

    U(f,l,z)=(1+epsilon f) exp(C(t,z)+b+eta l),
    G(f,l,z)=T_p(U(f,l,z))/T_p(1).                     (P5)

Then U>=1 and 0<G<=1. The exact label derivative is

    partial_l G=-eta U exp(-U^p)/T_p(1).

Consequently

    sup_(f>=0,l in [0,1],z) |partial_l G|
          <=C_p |eta|,
    C_p=sup_(U>=1) U exp(-U^p)/T_p(1)<infinity.       (P6)

The bound is independent of the receiving height, the size of the
receiving action, b, and epsilon. This is the reason for doing the
comparison INSIDE the bounded weight.

At a plateau source with ell=i, freeze only the label in the receiver
test and put

    Psi(f,z)=G(f,i,z),
    a_s=-partial_f Psi(F,z)
       =epsilon exp(C+b+eta i) exp(-U_s^p)/T_p(1)>0.  (P7)

Both weights agree at the source. Their material derivatives and
small-mark linear compensators also agree there because the original
label is locally constant. At every true receiver, P6 gives

    G(F',ell',z')-G(F',i,z')>=-C_p|eta||ell'-i|.       (P8)

The original F', original ell', and original receiving z' all remain
in P8. No receiving height is minimized or replaced by a trace.

## 3. Exact product/source comparison

Let D_z denote the explicit material derivative of Psi(f,z) with f
held fixed. Its complete original chain identity is

    P[Psi(F,z)]
      =partial_f Psi(F,z) PF+D_z Psi(F,z)+R_Psi,
    R_Psi=integral [Psi(F',z')-Psi(F,z)
                           -partial_f Psi(F,z)(F'-F)] k nu. (P9)

The paired convention includes the usual odd linear compensation.
P9 retains the explicit cost derivative and the entire true receiver
remainder. It does not assert that R_Psi is nonnegative.

Combining P2, P4, and P8--P9 proves

    P[G(F,ell,z)]
      >=-a_s A+D_z Psi+R_Psi
                         +[a_s-(64C_p/s_*)alpha|eta|] B_F. (P10)

Thus if

    (64C_p/s_*)alpha|eta|<=a_s/2,                     (P11)

one retains at least half the positive original birth coefficient:

    P[G(F,ell,z)]
          >=-a_s A+D_z Psi+R_Psi+(a_s/2)B_F.          (P12)

The full effect of every label-changing receiver has been paid.
No evenness of a label-thinned residual row is claimed. Any subsequent
WTA conjugate estimate must still be applied to the complete original
row in R_Psi, or must extract only an actually nonnegative excess.

The remaining frozen-label weight is a function of the original
height and explicit cost. Its exact action/conjugate calculation is a
separate obligation; P12 does not replace it by a simpler separable
kernel without proof.

## 4. A uniform finite-contact version and the legal native order

If the total source value U_s in P5 is at most K<infinity, then

    a_s>=epsilon exp(-K^p)/T_p(1),
    a_s<=C_p epsilon.                                  (P13)

The lower bound uses exp(C+b+eta i)>=1. The upper bound uses
exp(C+b+eta i)=U_s/(1+epsilon F)<=U_s.

Hence on any declared set of contacts with total U_s<=K and
|eta|<=E<infinity, the two conditions

    2 alpha M/s_*<=1/8,
    (64C_p/s_*) alpha E
                    <=epsilon exp(-K^p)/(2T_p(1))      (P14)

make P12 uniform over those contacts. The original source cost is
then at most C_p epsilon A in ABSOLUTE weighted units. The relative
source cost still retains its true factor a_s/G.

The order is concrete: fix the action/observer parameters, the finite
contact-height and multiplier bounds, and epsilon; then take native
alpha small enough for P14 and choose the classical source box/stage
late enough for all contacts and full-tail comparisons. There is no
uniformity asserted over K or E tending to infinity at a fixed alpha.

For a mixed-label envelope one must still prove its costate bound and
its contact bound before using P14. If eta or b depends on physical
time or on an optimized parameter, its derivative is not contained in
P9; a separate envelope derivative argument must justify freezing it
at the contact or retain its actual derivative. Local plateau constancy
does not make all receiving labels equal.

## 5. Why exponentiating the label height first is different

The unweighted effective height

    H_eff=((1+epsilon F)exp(b+eta ell)-1)/epsilon

has a receiving correction containing
`(exp(eta(ell'-i))-1)F'`. A coefficient of this size is not made small
merely by alpha->0 on gray receivers, because F' and S' can both be
of order 1/alpha. It is therefore unjustified to assign H_eff the old
height source on the basis of a bounded multiplier alone.

P6 instead bounds the label derivative AFTER the full bounded weight.
The correction is proportional to |ell'-i|, and P3 supplies a genuine
alpha factor in front of the original birth. This is a different and
valid source comparison. It preserves every gray and far receiver.

## Exact antecedents and scope

* HNU35, `research/2026-11-20-duality-contact/notes/envelope_harmonic_native_union_and_uniform_label_contacts.md`,
  `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`: original harmonic birth,
  global S lower bound, and literal plateau label. H1--H16 and
  H17--H32 were reread for this use.
* WTA36, `particle_weibull_tail_height_affine_coercivity.md`,
  `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`: the exact tail weight.
* LKA36, `particle_log_height_kinetic_action_and_matched_contact_debit.md`,
  `3c68aa2f3b1c8b271671e6c2d0f4f05044bb4c5e`: the separate action
  and true-contact debit calculation motivating this label comparison.

Root identified that finite native contacts lie on exact label
plateaus. The bounded weighted receiving estimate P3--P14 is the
author's subsequent calculation. It pays one previously explicit
interface, not a complete action-envelope theorem or the target.
