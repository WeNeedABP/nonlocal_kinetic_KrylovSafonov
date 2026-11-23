# A two-clock kinetic observer and original-feature phase energy

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **KVO35-contact**.
Status: **proved finite-law identities and native energy consequence;
independent audit requested**.

The physical half of the balanced Poisson experiment supplies the
missing companion to BVO's velocity resolvent. Its full virtual physical
occupation is an exact constant-reference kinetic resolvent of the
actual auxiliary occupation, plus the initial cohort. True physical
termination contributes one positive error of expected mass h. Combining
the two halves gives a genuine future spacetime observer of the physical
carrier with an explicit terminal remainder.

There is a second useful consequence. Starting from the actual auxiliary
carrier, a complete constant-reference physical segment of length
comparable to h changes the original bounded feature in mean square by
O(h alpha), provided the honest noncalendar exit probability is O(alpha).
The kinetic stable kernel's Fisher bound then pays the full phase
gradient of that reference-smoothed feature in its intrinsic metric.
No original field is replaced by an observed posterior, and no uniform
fixed-width observer or spatial communication theorem is claimed.

## 1. Inputs and conventions

Use IPB35,
`communication_independent_poisson_balanced_full_native_law.md`, exact
**8de427d5326bea10958946dce12d203798c73ef0**, audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Use BVO35,
`communication_balanced_base_clock_and_velocity_observer_domination.md`,
exact **72ae0e9d9b54803536b6d2fecfb458e43e7f9c50**, audited at
**79ec25bf9fa1bf67ceb784c51c516ab102fea65f**.

The physical generator is

    A_c=Y+L_c,       Y=partial_t+v.grad_x,
    L_c H=c int [H(v+w)-H(v)-the usual symmetric compensation]nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

The constant reference is isotropic. Its kinetic semigroup on full
spacetime is

    P_s H(t,x,v)
      =E H(t+s,x+s v+I_s,v+J_s),
    I_s=int_0^s (s-u)dJ_u,                             (K1)

where J has row c. Let

    R_h=(1/h)int_0^infinity exp(-s/h)P_s ds.            (K2)

These full kernels are used as comparison kernels outside the stopped
experiment. No original source equation is assigned to their virtual
post-exit states.

As in BVO, n is actual physical phase occupation, a is actual residual
phase occupation, and mu0 is the initial phase distribution. The law
starts in physical mode. Let kappa_p be its terminal phase distribution
on the event that it terminates in a physical piece, INCLUDING calendar
completion at T. Let kappa_a be its terminal distribution on a true
residual exit. These two events exhaust the finite experiment.

The exact half-cycle identity was also found independently in discussion
by `/root/original_communication` and `/root/proof_challenge`. They
requested this single written source rather than separate duplicates.

## 2. Exact virtual physical occupation

Residual exponential Campbell identifies the actual physical birth
count, excluding the first birth, with a/h. Therefore the complete
physical birth-count measure is

    B_phys=mu0+a/h.                                    (K3)

At any such birth, the full kinetic motion with its fresh exponential
observation has expected occupation h R_h^* of that birth distribution.
Extend ONLY the last physical piece virtually after a true exit or
calendar T, using its SAME constant reference, until its already drawn
exponential observation. Let e_p be the positive difference between
this full virtual physical occupation and n. Then

    n+e_p=h R_h^* mu0+R_h^* a,
    ||e_p||=h P(physical termination).                 (K4)

The last equality is exact. Conditional on physical termination before
the independent exponential observation, memorylessness gives remaining
mean h. It also applies at calendar T, conditional on the piece having
survived to T. A true receiving jump and its original terminal height
remain part of the stopped experiment; they have not been replaced by
a new source value.

The calendar-completion part of e_p is supported at calendar times
t>=T. Its restriction to any output compact in {t<T} is therefore
ZERO. Only true physical source/height/velocity/spatial exits contribute
to an interior output error.

In particular, positivity of the initial term gives

    R_h^* a<=n+e_p.                                    (K5)

This is an exact measure inequality on phase spacetime, including any
calendar atoms of a. The corresponding comparison kernel need not
respect the source domain, but its error is used only as a bounded
measure on specified legal source compacts.

## 3. Combining the two half-cycle observers

BVO supplies a centered velocity Gaussian J_h with covariance
tau0 h^(2/sigma)I and

    c0 J_h^* n<=a+e_a,
    ||e_a||=h P(residual exit).                         (K6)

Apply the positive R_h^* kernel and use K5:

    c0 R_h^* J_h^* n<=n+e_p+R_h^* e_a.                 (K7)

The total error on the right has mass exactly h, because the two
terminal modes exhaust the experiment and R_h preserves mass. On an
output compact strictly before T its mass is at most

    h P(noncalendar physical termination)
                          +h P(residual exit).         (K8)

The order in K7 means: first add the BVO Gaussian velocity increment,
then run the full kinetic reference for its exponential age. The
adjoint test operator is correspondingly `J_h R_h`. In particular the
COMPOSITE observer does not commute with A_c: velocity convolution
does not commute with Y. Only R_h or P_s alone commute with A_c on
their proper test domains. No contrary commutation is used below.

If Phi>=0 is supported in a legal source compact K and is bounded
there by B_K, K5 or K7 gives actual-source payment, for example

    int Phi d(R_h^*a)
       <=int Phi dn+B_K ||e_p|K||,                     (K9)

and the analogous K7 estimate with factor c0^(-1). For the native
complete original action and energy integrands, IPB pays the first
term at O(alpha). Their finite-stage compact supremum is finite, so
h may be chosen after that stage to make the bounded terminal error
o(alpha). The original observable is evaluated at the observed phase;
neither its equation nor a selected row is refitted after observation.

## 4. A full phase Gaussian sub-observer

There are structural constants c1,tau1>0 such that R_h^*J_h^* has the
following positive subkernel. Choose s uniformly in [h,2h], then send

    (t,x,v) -> (t+s, x+s v+xi, v+eta),                 (K10)

where (xi,eta) is an independent centered Gaussian with covariance

    tau1 diag(h^(2+2/sigma)I, h^(2/sigma)I).

Call this probability kernel Q_h. Then

    c1 Q_h^* n<=n+e_p+R_h^*e_a                         (K11)

after incorporating c0 into c1. Thus this genuinely spatial observer
is paid on the original physical source carrier, at its stated age
and intrinsic width. Its time shift is retained; it is not a same-time
spatial Gaussian convolution.

Here is a direct lower-bound proof. Write the constant stable reference
as B_(S_u), where B is a d-dimensional Brownian motion and S is an
independent positive sigma/2-stable subordinator with the normalization
corresponding to c. Conditional on S, (I_s,J_s) is centered Gaussian
with covariance, up to that fixed Brownian normalization,

    C_s(S)=int_0^s [(s-u)^2 I, (s-u)I;
                         (s-u)I, I] dS_u.             (K12)

There is a fixed positive-probability event on which both the first
quarter and last quarter increments of S are between a s^(2/sigma)
and b s^(2/sigma), and its total increment is at most B s^(2/sigma).
Independent increments and stable scaling prove this: choose finite
intervals of positive probability for the three disjoint increments.

On that event the two time ranges have normalized slopes separated by
at least 1/2. For every pair of vectors p,q, the integral of
`|(s-u)p+q|^2` is bounded above and below by fixed multiples of
`s^(2/sigma)(s^2|p|^2+|q|^2)`. Hence C_s lies between fixed positive
multiples of

    Sigma_s=diag(s^(2+2/sigma)I,s^(2/sigma)I).

The initial Gaussian velocity increment in J_h adds a positive matrix
whose upper size is also O(Sigma_h) when s in [h,2h]. Therefore the
conditional Gaussian density on the same event dominates a fixed
Gaussian with covariance tau1 Sigma_h. Integrate that event and the
resolvent ages s in [h,2h], whose density is at least e^(-2)/h.
This proves K10--K11 in every dimension without a density theorem for
a rough state-dependent row.

## 5. Original-feature variation on a complete reference segment

This section uses only the actual physical half-cycle. Let 0<=G<=1 be
the ORIGINAL complete native feature, classical on live sources and
defined at all true receiving velocities. Put

    D=int [Gamma_c(G)+2|A_cG|]dn,                      (K13)
    Gamma_c(G)=c int |G(v+w)-G(v)|^2nu(dw).

IPB's full original source and energy bounds give D=O(alpha). This
includes the original material derivative and both full paired
curvature signs, so replacing the original row by the constant c in
this bound is legitimate pointwise domination.

Fix an interior calendar margin tau>0. Let a0 be the restriction of a
to any Borel birth region with t<=T-tau, and suppose 2h<tau. Let H be
ANY bounded measurable full spacetime extension with 0<=H<=1 which
equals G throughout the actual live source region. No derivative or
source condition is imposed on H outside that region.

For s in [h,2h], start an independent full constant-reference physical
segment at z sampled under a0. Let tau_z be its first original true
noncalendar guard exit; if needed include the calendar horizon, which
cannot be reached before s from this birth region. Then

    int a0(dz) E_z |H(Z_s)-G(z)|^2
       <=C h [D+P(noncalendar physical termination)].   (K14)

To prove this without assigning source values to a virtual continuation,
stop the original G at tau_z, retaining G at its TRUE receiver. The
stopped square identity and 0<=G<=1 give

    E_z|G(Z_(s wedge tau_z))-G(z)|^2
       <=E_z int_0^(s wedge tau_z)
                             [Gamma_c(G)+2|A_cG|]du.    (K15)

By K3, a0/h is the intensity of those noninitial physical births.
For every u<=2h, the chance that the fresh exponential observation has
not rung is exp(-u/h)>=exp(-2). Therefore summing the stopped integral
over these births costs at most e^2 h D. In the same way,

    int a0(dz) P_z(tau_z<=s)
       <=e^2 h P(noncalendar physical termination).     (K16)

There is at most one actual terminal physical piece; no count factor
or conditioning on eventual completion enters K16. On tau_z>s the
extension equals the original feature. On the complementary event use
the bound by one and the squared triangle inequality. This proves K14.

In particular K14 is not obtained by multiplying a coarse maximal
feature-loss probability by 1/h. The physical-birth intensity and the
finite-age survival factor supply the correct h.

## 6. Full kinetic Fisher bounds and a positive phase energy

The reference kernel p_s of (I_s,J_s) has the intrinsic Fisher bound

    int p_s [s^(2+2/sigma)|D_x log p_s|^2
                         +s^(2/sigma)|D_v log p_s|^2]
                                                        <=C. (K17)

Here D_v denotes differentiation of its noise coordinate; the starting
velocity derivative of P_s uses `s D_x+D_v`, which obeys the same
intrinsic bound.

For completeness, the covariance in K12 is bounded below by
`c min(S_(s/4),S_s-S_(3s/4)) diag(s^2 I,I)` without any upper event.
The elementary separated-slope inequality used in Section 4 proves
this. Each of the two positive stable increments has negative moments
of every finite order: for p>0,

    E S_u^(-p)
      =[1/Gamma(p)] int_0^infinity q^(p-1)
                                exp(-c u q^(sigma/2))dq
      =C_p u^(-2p/sigma).

Since `1/min(A,B)<=1/A+1/B`, the expected intrinsic inverse covariance
is bounded. Fisher information is convex under mixtures: differentiating
the conditional Gaussian mixture and applying conditional Jensen gives
the bound by the average conditional Gaussian Fisher information.
This proves K17. Truncation of the subordinator and then monotone bounds
on the inverse moments justify differentiation if desired.

Set

    g_s(z)=P_s H(z),       h<=s<=2h.                   (K18)

For fixed t, it is smooth in x,v even if H was only bounded. Subtract
the constant G(z) when differentiating the kernel at that fixed source.
Cauchy--Schwarz and K17 yield pointwise

    s^(2+2/sigma)|D_x g_s|^2+s^(2/sigma)|D_v g_s|^2
                   <=C E_z|H(Z_s)-G(z)|^2.             (K19)

The derivative of the subtracted constant is not taken: the zero-mass
kernel derivative permits any numerical constant at the point where
the estimate is evaluated.

Combining K14 and K19, with r=h^(1/sigma), proves the positive full
phase-energy estimate

    int [r^(sigma+2)|D_x g_s|^2
                           +r^(2-sigma)|D_v g_s|^2] da0
       <=C[D+P(noncalendar physical termination)].     (K20)

It also gives

    int |g_s-G|^2 da0
       <=C h[D+P(noncalendar physical termination)],
    r^2 int |D_x g_s| |D_v g_s| da0
       <=C[D+P(noncalendar physical termination)].     (K21)

The last line is just Cauchy--Schwarz with the TWO displayed positive
weights in K20. No sign for a mixed Hessian against an arbitrary
posterior/carrier is inferred from this mixed-gradient bound.

## 7. A legal native exhaustion makes the energy O(alpha)

The desired exit scale in K20 can be reached without changing the
original target. At a fixed small native exponent alpha, ZBU32 supplies
two complete heights with structural source bound, initial own height
bounded, and

    F0+F1>=c_sep/alpha

on the finite source box once its classical stage is chosen. Take an
honest own-height guard

    H_alpha=c_sep/(4alpha).                            (K22)

It remains strictly below half the separation, so the CHK current-argmin
common policy retains its own original height throughout the live law.
IPB's actual terminal-height bound is structural and independent of this
guard, hence the height-exit probability is at most C alpha.

All actual operational rows have structural full stable bounds and
expected clock at most 2T+h. Choose a velocity guard with distance
R_alpha=C alpha^(-1/sigma) from the bounded initial velocities. The
stopped stable maximal bound gives velocity-exit probability at most
C alpha. Choose a spatial guard large enough that bounded live velocity
cannot reach it before calendar T unless a velocity guard was already
crossed. At fixed alpha these are finite boxes. Choose the original
native classical approximation only AFTER those boxes and H_alpha;
its expanding source domains and ZBU's radius-independent source
constant permit precisely that order. Then choose the finite row
library and h after the classical stage as IPB requires.

Consequently

    D=O(alpha),
    P(noncalendar physical termination)=O(alpha),

and K20--K21 become O(alpha) and O(h alpha), respectively. This is an
alternative native exhaustion for this observer argument; it does not
replace NHC's fixed-height order in its different half-space experiment.
No source is required beyond the selected original finite box, and all
true large receiving marks remain in the terminal-height ledger.

## 8. Exact remaining limits

K11 gives a full spacetime source observer, and K20 pays a genuine
positive phase-gradient form of a specified original-feature smoothing.
Their widths and ages are still intrinsic multiples of h. The mesh is
chosen after a fixed classical stage and need not have any uniform
relation to alpha. A weak limiting graph can therefore still have a
width much larger than h^(1/sigma).

The full resolvent R_h commutes with A_c on bounded smooth tests in the
generator domain, but the composite observer R_h^*J_h^* does not.
Moreover K20 is a gradient estimate under the actual auxiliary carrier;
it is not a Lebesgue Sobolev bound or the Fisher energy of an observed
binary posterior. Those identifications would require a separate
argument. No unrestricted Holder conclusion is asserted here.
