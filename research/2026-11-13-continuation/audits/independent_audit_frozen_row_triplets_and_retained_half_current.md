# Independent addendum: frozen general triplets and the exact retained-half current

Date: 2026-11-13. Reviewer: /root/native_communication.
Scope: only the new FRR v2 general-triplet and native-identification sections.

## Exact reviewed versions and verdict

FRR v2 source blob:
`fab9cccc36d5bf514b721e4ced50653d2ffd1ac1`.

This addendum supplements, and does not replace, the WFC/FRR v1 audit
`951f845b61d87ea0c4d35494dd582b2afad68899`, which fixes FRR v1 at
`cc6fa27217a2db53c0e3dabc3fdfa1392bb5a9fe`.

Exact supporting sources read for this addendum:

- BRCI:
  `f2cdcb0798bb547a06b8761f67ddaaaa61b6386a`,
  bounded_reference_exact_current_and_native_closing_interface.md.
- LFB v2:
  `c70dd6a3dca90da8b3718f11048982872a779bbe`,
  integrated_logarithmic_fine_budget_and_critical_clock.md,
  especially its complete Section 4 and definitions of live Brier risk.
- TBC:
  `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`,
  tempered_ballistic_copy_scores_and_conditional_native_ledger.md.

**NO_GAP_FOUND in FRR2b and FRR3 of this exact v2.**
The general-triplet identity has the correct drift and compensation
terms. Its natural residual triplet has uniformly bounded compensated
small-jump moment, physical-mark drift and full large-jump rate.
Its auxiliary derivative at a=0 is exactly the native retained-half
Brier residual on the original observed prior.

This verdict does not promote the auxiliary derivative to a native
copy-scale derivative. The old v1 switch diagnostic is correctly
restricted in v2 to its original even-row class; it is not claimed to
realize the same jump for the constrained natural-row encoding.

## 1. General-triplet derivative, with the compensator retained

Write chi(w)=1_{|w|<=1} and h=Lw. The frozen conditional generator is

    B_R phi=b_R.L^T grad phi
            +integral [Delta_w phi-chi(w)h.grad phi]M_R(dw).

For the unrevealed optimized information I=integral q^2/p, its two
density scores are 2u and -u^2. The incoming generator calculation is

    I'=E[2F B_R u-B_R(u^2)].

The drift part equals 2(F-u)Lb_R.grad u. The jump part equals

    2(F-u)[Delta_w u-chi(w)h.grad u]-(Delta_w u)^2.

This is precisely FRR11. In particular, the compensator multiplies
F-u, and no non-even first-order term has been silently removed.

For the revealed-row information J, replace u by v(O,R).
Conditional on (O,R), the mean of F-v is zero. Consequently both the
drift term and the compensated linear jump term vanish after
conditioning; the remaining jump square is negative. Thus

    J'=-E integral |Delta_w v(O,R)|^2 M_R(dw)=-D_R.

Together with Q=J-I, this gives T=-Q'-D_R and its integrated
two-face form, with exactly the signs stated in the note.

## 2. Full-measure passage and the meaning of uniformity

The fixed positive smoothing density satisfies relative bounds on
its first and second derivatives. These pass to every conditional
and unconditional density and numerator, so u and v have bounded
first and second derivatives. For |w|<=1,

    |Delta_w u-Lw.grad u|<=C|Lw|^2,
    |Delta_w u|^2+|Delta_w v|^2<=C|Lw|^2.

For |w|>1, the values of u,v lie in [0,1], so all jump terms are
bounded. The drift term is bounded by C|Lb_R|. FRR9 therefore
provides an integrable total bound for the averaged generator.

For an arbitrary family satisfying FRR9, a cutoff tail need not
vanish at a uniform rate over every possible R. Such a uniform
rate is unnecessary here. For each R, the omitted compensated
small-jump second moment and the omitted large-jump intensity tend
to zero. Averaging in the fixed Law(R), dominated convergence
applies because their total moments are uniformly bounded by FRR9.
The common conditional-noise construction, followed by the fixed
smooth convolution, then gives the finite-cutoff limit used in
the information identity. This establishes the averaged identities
on finite auxiliary intervals without a stronger unasserted
uniform-rate premise.

The truncation convention is the physical mark cutoff |w|<=1.
After applying L, the same generator is represented using this
fixed mark cutoff. If one changed to a cutoff on |Lw|, the usual
finite-annulus drift adjustment would have to be made; the note
does not make that change.

## 3. Principal-value rows and their canonical physical-mark drift

Suppose a nonnegative multiplier rho(w) has an O(|w|) odd part
on the unit ball. Its literal symmetric principal-value generator is

    PV integral [phi(o+Lw)-phi(o)]rho(w)nu(dw).

Insert and subtract the fixed linear compensator. The drift is

    b=lim_delta integral_{delta<|w|<=1} w rho(w)nu(dw)
     =(1/2)integral_{|w|<=1}w[rho(w)-rho(-w)]nu(dw).

The second expression is absolutely convergent, bounded by a
constant times integral_{|w|<=1}|w|^2 nu(dw). This proves FRR13
with the positive sign of Lb.grad phi in the generator. Substitution
in FRR11 reconstructs the literal paired principal-value score
action. Setting this drift to zero would generally be incorrect.

## 4. The exact original native row and all of its tails

BRCI5 defines

    Q_nat(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    g(v)=c_g <v>^(-d-sigma),

and proves the global common floor Q_nat>=kappa0 ell(w), where
ell(w)=<w>^(-d-sigma). BRCI6 subtracts the genuine TBC copy
coefficient A0 ell, and BRCI7 reserves the further common
coefficient a_*ell, with

    0<A0<kappa0,   0<a_*<kappa0-A0.

The proposed residual

    rho_R=Q_nat-(A0+a_*/2)ell

is consequently positive. It is not being treated as even.

On |w|<=1, bounded relative Student translations give Q_nat<=C.
Original increment evenness gives

    Q_nat(w)-Q_nat(-w)
      =q(w)[g(v+w)-g(v-w)]/g(v),

whose absolute value is at most C|w| by the bounded relative
Student score. The second moment and the drift from Section 3
are therefore structurally bounded.

For the full large-mark rate, let m=d+sigma. If |v| is bounded,
g(v) has a fixed positive lower bound and

    integral_{|w|>1} g(v+w)|w|^(-m)dw/g(v)<=C.

For large |v| split into:

- 1<|w|<=|v|/2, where g(v+w)/g(v)<=C and the large-mark
  nu mass is finite;
- |w|>|v|/2, where |w|^(-m)<=C g(v), so the integral is
  bounded by C integral g(v+w)dw.

This proves the full-rate bound claimed in FRR3. Subtracting
the positive even tempered multiplier only decreases the
large-jump rate and leaves the principal-value drift unchanged.
Thus FRR9 holds for the actual residual triplets, with structural
constants, including all large receiving marks.

## 5. The native observation is unchanged at auxiliary time zero

The original observed variable is

    O=X_(L-tau)+tau V_(L-tau)+W_tau,

with the original birth coordinate still observed. FRR freezes this
physical prior only while introducing the extra variable a.

TBC defines the genuine independent W_tau by its tempered Levy
measure and proves, at each tau>0,

    |D k_tau|<=C a_tau^(-1) k_tau,
    |D^2 k_tau|<=C a_tau^(-2) k_tau,
    a_tau=tau^(1+1/sigma).

The fixed positive copy floor therefore supplies exactly the
relative smoothing bounds used in the frozen-row identity, with
S=k_tau. There is no new mollifier, changed receiver, or alternate
spatial observation in this identification. The constants may
depend on that fixed positive floor, as the proof permits.

For the auxiliary generator use U=X+tau V and Lw=tau w.
At a=0 the density is precisely the original native density;
only at a>0 is additional frozen-row noise added.

## 6. Independent reconstruction of the retained-half algebra

LFB Section 4 uses the homogeneous Brier perspective

    Psi_B(P0,P1)=P u(1-u).

Its raw derivatives are phi0=u^2 and phi1=(1-u)^2.
For a passive frozen live value F and u'=u+Delta u,

    (1-F)[phi0(u)-phi0(u')]
       +F[phi1(u)-phi1(u')]
       =2(F-u)Delta u-(Delta u)^2.

Hence the native reverse passive Brier current with incoming
multiplier Q_nat-A0 ell is the same algebraic current T_G
appearing in the frozen forward-information derivative. The
sign agreement follows from BRCI9's reverse density tangent;
it is not a claim that forward Brier risk has this derivative.

BRCI7 and LFB18 decompose it exactly as

    T_G=Z_B-D_(B,common).

For the constant common multiplier a_*ell, conditioning on O
gives E[F-u|O]=0. Its current is therefore

    T_common=-a_* integral P|Delta u|^2 ell(w)nu(dw)
            =-D_(B,common).

The current is linear in the full multiplier and its corresponding
canonical drift. Subtracting half of this constant common multiplier
therefore gives

    T_rho=T_G-(1/2)T_common
          =Z_B-(1/2)D_(B,common)=H_B.

This is FRR15 with the exact retained half square from LFB20.
It would be incorrect to identify H_B with T_G itself; v2 avoids
that error.

Applying the already checked triplet identity then gives

    H_B=-partial_a Q(0)-D_R(0)<=-partial_a Q(0).

The equality is instantaneous in the auxiliary variable, on the
unchanged native observation at a=0.

## 7. Risk domination, live fields, and finite cohorts

The conditional Pythagoras inequality gives

    Q(0)<=E[(F-u)^2]=E F^2-integral P u^2.

The actual live-field Brier perspective is

    B^F=E F-integral P u^2.

Their difference is E[F(1-F)]>=0 because 0<=F<=1. Thus FRR17
uses the actual stopped live field; it does not silently replace
that field by its immutable bit.

All these quantities are homogeneous under multiplication of a
finite nonnegative cohort by its mass. Disintegration in the
already observed birth coordinate and integration of the resulting
fiber identities preserve the same conclusion. There is no
reweighting or removal of mass in this operation.

The paid physical field drift, simultaneous field/output jump
cross, actual source values and true exit terms remain those of
the preceding native ledger. FRR identifies only its surviving
homogeneous H_B.

## 8. What remains unproved

At a>0, FRR uses

    X+tau V+W_tau+Y_a^R

with the physical prior, copy scale tau, live field and row label
all frozen. Moving the native tau changes those objects and the
copy law. No identity in the reviewed extension identifies these
derivatives.

Accordingly the exact representation of H_B and the bound
Q(0)<=B^F do not themselves imply a native differential
inequality for B^F+Q. The additional native transfer, causal
correction, or other same-law communication estimate remains
unresolved. This audit does not certify a target resolution.
