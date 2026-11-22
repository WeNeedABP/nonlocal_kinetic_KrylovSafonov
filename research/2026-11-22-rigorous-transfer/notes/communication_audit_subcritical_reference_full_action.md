# Independent audit of subcritical reference smoothing and full native action

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Identifier: **AUD-SRA35**.
Verdict: **NO_GAP_FOUND in the stated sigma<1 auxiliary theorem**.

## Exact reviewed source and dependencies

Reviewed the complete SRA35 source
`challenge_subcritical_reference_smoothing_and_full_action.md`, exact
**7bb36801d9c3e9dd3dbc42bdb0b8752a20781524**. The actual-law input is the
audited IPB35 **8de427d5326bea10958946dce12d203798c73ef0**, with the
explicit first-increment replacement S1--S4 and the stated SBV35 input.
The BVO and KVO clock identities were previously reconstructed separately.

For the only cited kernel theorem, read the COMPLETE SKR28 v2 source
**d6d1362764f835a282ded962c6af64925e17fe31** and reopened Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*,
<https://arxiv.org/html/2410.18614v2>, Theorem 1.1, equations (1.13)--(1.14),
and Remarks 1.2--1.3. The density lower bound and every fixed mixed
derivative upper bound have the same autonomous kinetic profile. Only
the constant isotropic physical reference is used in S8. The source's
explicit distinction from an arbitrary inhomogeneous row is retained.

## 1. First-increment balanced law

For sigma<1 the complete first increments of each fixed classical height
are integrable. The original even row gives
YF+lambda P1-Lambda N1<=C. Adding the displayed constant physical row
and widened residual extremum yields S2 with both strict positive
reserves exactly as written. A finite unpaired library is legal here;
no principal-value drift is inserted into its literal uncompensated
non-even residual process. Its fixed-stage small-mark error vanishes
at order epsilon^(1-sigma) using a local gradient bound.

IPB's birth-count, independent exponential-mean pairing, one incomplete
cycle, and stage-first modulus arguments do not require evenness once
the stated conditional maximal bound is available. The subcritical
truncated-total-jump estimate supplies that bound with the same stable
scale. Thus the retained unscaled first-variation and material budgets
give S4 by the global Lipschitz bound alpha/2 for exp(-alpha F/2) on
F>=0. All true receiving marks remain in that estimate.

## 2. Full-reference variation from both actual carriers

For a_tau, the phase counting measure of the corresponding physical
births is a_tau/h. During any elapsed u<=2h, the independent physical
observation survives with probability at least exp(-2). The stopped
total variation of the original G is therefore paid by the original
physical variation integral and the one true physical exit. The
reference continuation outside the source box is used only through
the bounded extension's discrepancy on that exit event.

For n_tau, sample a start inside a physical interval. Conditional on
that start and its past, exponential memorylessness supplies the same
survival factor for the remaining physical piece. Interchanging the
start-time and future-event integrals counts each actual variation
event only for preceding physical starts within an interval of length
at most s. The same bound applies to starts preceding the sole actual
terminal physical exit. Thus the additional factor is s<=2h, not the
total number of physical pieces. This establishes S7 without a density
assumption or a future-completion conditioning. The fixed calendar
margin makes calendar completion impossible during the compared age.

## 3. Relative derivatives and the averaged generator identity

The primary kernel bounds give the global relative derivative estimates
S8 at each fixed derivative order. A starting velocity derivative is the
sum s D_x+D_v, with the same intrinsic velocity scale. Integrating the
first relative bound gives uniform local kernel comparison for a
starting-velocity shift of length at most r=h^(1/sigma).

The differentiated kernel has zero total mass, so at a fixed sender it
may be paired with H(receiver)-G(sender) using G(sender) as a numerical
constant. Combining this with S7 gives S9. The three displayed Hessian
weights in S10 exactly cancel h/(h r)^2, h/(h r*r), and h/r^2,
respectively. No derivative of that numerical constant is taken.

For the single age-averaged feature g_h, the full reference generator
commutes with its own semigroup on the declared regular test extension.
Integration by parts in the compactly supported smooth age weight has
no boundary term. The zero integral of theta' allows the same numerical
subtraction, proving S13 with no outside source equation and no inverse
mesh loss beyond the h already paid in S7.

## 4. Non-even held-row heat and resolvent kernels

The direct proof of S14 is valid in the literal sigma<1 convention.
After splitting off an isotropic stable floor, the remaining small jumps
have a uniformly bounded exponential moment for their total length at
the scale r_t=t^(1/sigma). The remaining large-jump intensity is uniformly
bounded at that scale, and its jump density is bounded by the standard
stable-tail profile. The polynomial translation inequality and
q_r*q_r<=C q_r control the Poisson convolution series uniformly. For the
lower bound, the remaining full process lies in a fixed multiple of r_t
with probability at least one half by the truncated-total-jump estimate.
Convolution with the isotropic floor then gives the matching lower tail.
No zero first moment or annular cancellation of the non-even remainder
is assumed.

Because d>=1>sigma, integrating that heat profile against the exponential
age gives the integrable near-zero resolvent singularity |y|^(sigma-d)
and the far profile |y|^(-d-sigma) in S15. The first S16 inequality follows
by scaling. For the second, the convolution is bounded on |y|<=2, where
the resolvent is bounded below; for |y|>2 the split at |w|=|y|/2 leaves
one far factor in each region and an integrable remaining factor.

Apply S16 separately before summing the held indices I. The exact full
virtual residual occupation is sum_I R_h^I*n_I=a+e_a. This proves S18
for n, and then for a by first dominating a with its virtual occupation.
The restriction by base calendar commutes with all these velocity kernels.
The error has its true base and mass at most h p_a. This is the essential
same-carrier receiving estimate, not a replacement of an observed row.

## 5. All marks and material action of the specified g_h

For small |w|, integrate a starting-velocity derivative along the segment.
All shifted kernels are uniformly comparable with the original kernel,
so the same numerical G(z) can be subtracted throughout. The resulting
S19 is valid without any shifted-source modulus of G. Integrating
|w|/r over |w|<=r is finite precisely because sigma<1, and equals a
constant times r^(-sigma)=1/h. S7 supplies the compensating h.

For |w|>r, retain the literal original increment and both sender/receiver
smoothing errors. The sender error uses S12; the receiver error is paid
by S18 and S12 on actual a, with at most one bounded virtual-error debit.
This verifies S20--S21 for the complete tail. Since
|L_c g_h|<=c J1_(g_h), the exact A_c bound then gives the full material
bound S22. All these statements concern the same specified g_h on the
same actual occupation.

Finally, the absolute NVO remainder is dominated by the actual residual
occupation plus its explicit virtual error, with factor C delta^(4-sigma)/h.
Its test difference g_h-G has the ACTUAL O(h E_*) L1 bound under a;
the bounded error measure costs h p_a. This proves S23 and explains
why its transfer does not apply to a generic O(alpha) label error.

## Conclusion and limits

The first-increment IPB construction, both-carrier O(h alpha) fidelity,
all fixed intrinsic L1 derivatives, full material/jump action, and signed
remainder transfer reconstruct with no repair requested. The finite-stage
kernel theorem is used within its precise constant-reference scope.
The result remains subcritical, retains true exits and all receivers,
and asserts neither an observed posterior identity nor a new adjoint
equation. Its actual h may still be arbitrarily small relative to the
native parameter. The unrestricted target is not resolved by this audit.
