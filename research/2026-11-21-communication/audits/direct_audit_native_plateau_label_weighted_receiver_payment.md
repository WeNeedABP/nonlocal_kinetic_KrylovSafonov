# Independent audit of PLP36

21 November 2026 UTC. Reviewer: `/root/direct_proof`.

**Verdict: NO_GAP_FOUND in the stated auxiliary full-receiver scope.**
This is a written mathematical review, not formal verification and not an
audit of the still-unwritten complete mixed-label action envelope.

Exact frozen candidate:

* `../notes/particle_native_plateau_label_weighted_receiver_payment.md`
* Git blob `a0e24bf207cfae93bd19134e40255927b2f4c8f2`.

I read the whole candidate and reconstructed P1--P14. The original harmonic
identity and global receiving lower bound were checked against HNU35,
`research/2026-11-20-duality-contact/notes/envelope_harmonic_native_union_and_uniform_label_contacts.md`,
blob `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`, especially H1--H9 and
the actual plateau construction H15--H16. WTA36's tail definition is
`T_p(u)=integral_u^infinity exp(-s^p)ds`, as in blob
`b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`.

## 1. The receiver comparison is global and uses the correct birth

At a source with F<=M, the inequalities

    min(r,1-r)<=2F/S<=2 alpha M/s_*<=1/8

put r strictly inside its correct plateau. For label zero, a nonzero
receiving label requires r'>1/4; for label one, a receiving label below
one requires r'<3/4. Thus every label-changing receiver has
|r'-r|>=1/8. Since the ORIGINAL receiving S' is at least s_*/alpha,

    (64 alpha/s_*) S' |r'-r|^2>=1>=|ell'-i|.

This proves P3 without restricting the receiving mark or inserting
source-receiver symmetry. In particular it is not merely the statement
that the local derivative of ell vanishes. Integrating on the same full
source row gives exactly P4 with HNU's birth
`B_F=int S'(r'-r)^2 k nu`. The factor is 64 and there is no missing
one-half: this is the first-difference birth convention of HNU H7--H8.

The strict plateau margin and finite-stage source continuity do also
give a neighborhood on which ell=i. Hence the label correction vanishes
for all sufficiently small physical marks at that fixed source. Its
remaining integral is absolutely controlled by P4, including its true
far receivers.

## 2. Weight differentiation and all-height uniformity

With U=(1+epsilon f) exp(C+b+eta l), C>=0 and
b>=max(0,-eta) ensure U>=1 throughout the interpolation in l. Direct
differentiation gives

    G_l=-eta U exp(-U^p)/T_p(1).

The bounded constant C_p=sup_(U>=1) U exp(-U^p)/T_p(1) therefore pays
the label correction at ALL original receiving heights and costs.
It has no dependence on F', S', C at the receiver, b, or epsilon.
The mean value theorem gives P8 exactly, for either sign of eta.

At the source, freezing l=i preserves the value and every local
material/velocity derivative contributed by l. The derivative in f is
negative and its absolute value is the stated positive a_s. No assertion
that the unweighted exponential label height has a bounded source was
used. Section 5 correctly records why that different assertion would
retain a potentially large factor F' at gray receivers.

## 3. Full source and compensator signs

I recomputed P9 by separating the material chain rule from the jump
operator. Subtracting Psi_f times the full original F increment leaves
precisely the displayed remainder R_Psi. Its possible explicit-cost
linear velocity term is odd under the increment-even row and vanishes
in the paired/principal-value convention. The finite-stage local C2
regularity pays the paired small-mark remainder. At large marks the
weight is bounded and the remaining linear F increment is integrable
by the original full-tail hypotheses. No sign is asserted for R_Psi,
and none is required by this comparison.

Since Psi_f=-a_s<0, the actual inequality PF<=A-B_F becomes

    Psi_f PF>=-a_s A+a_s B_F.

Combining it with the explicit material derivative, the complete
frozen-label receiver remainder, and the lower label correction P8
gives exactly P10. P11 then leaves at least a_s/2 of the SAME birth.
The calculation does not spend the birth twice and does not assume
that a label-thinned residual physical row is even.

The row in R_Psi remains the whole original row. A future conjugate or
positive-packet estimate must respect that fact; PLP has not supplied
a new signed-row symmetry after discarding selected labels.

## 4. Uniform contacts and limit order

If U_s<=K, then exp(C+b+eta i)>=1 gives

    a_s>=epsilon exp(-K^p)/T_p(1).

Also exp(C+b+eta i)=U_s/(1+epsilon F)<=U_s, so
`a_s<=C_p epsilon`. Thus P13 is correct, and P14 supplies one uniform
choice of alpha on any already declared finite contact and multiplier
set. In particular the exponentially small lower coefficient in K is
retained. The text does not assert uniformity as K or |eta| increases
at a fixed alpha.

The legal sequence is to establish finite contact/multiplier bounds
first, then choose alpha for P14, and choose the original classical
stage/source box after all required contacts and receiving comparisons.
The original full S' lower bound, rather than only its version on a
bounded receiver region, is necessary here and is explicitly assumed.

Finally, the multiplier and offset are frozen constants in this theorem.
A time-dependent eta or b would contribute its own derivative, unless a
separate envelope theorem cancels it. The candidate explicitly keeps that
obligation. Neither local plateau constancy nor P6 pays such a derivative.

## Scope retained after review

PLP36 proves a bounded-weight source comparison that absorbs every actual
label-changing receiver into a small alpha multiple of the full harmonic
birth at bounded-height plateau contacts. It does not prove the mixed
action envelope's contact bounds, moving-costate calculus, full current,
native coarse/fine comparison, or the unrestricted target.
