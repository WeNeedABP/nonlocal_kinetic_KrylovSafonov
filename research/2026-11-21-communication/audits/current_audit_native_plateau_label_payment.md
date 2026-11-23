# Independent audit of PLP36: native plateau receiving payment

Date: 2026-11-21 UTC. Reviewer: `/root/contact_current`.

**Review result: NO_GAP_FOUND in the stated finite-contact, full-original-receiver scope.**
This is a mathematical review of the written argument, not formal verification or
a proof of the target. The root and `/root/height_particles` developed the
source. The reviewer did not participate in its derivation.

## Exact reviewed version and antecedents

* `notes/particle_native_plateau_label_weighted_receiver_payment.md`,
  blob `a0e24bf207cfae93bd19134e40255927b2f4c8f2` (PLP36).
* HNU35 `research/2026-11-20-duality-contact/notes/envelope_harmonic_native_union_and_uniform_label_contacts.md`,
  blob `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`: the original harmonic
  birth, the global receiving lower bound for S, and the literal plateau label.
* WTA36 `notes/particle_weibull_tail_height_affine_coercivity.md`,
  blob `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`: the exact tail-integral
  weight. The defining formula and derivative bounds were reread for this audit.

The reviewer had previously read HNU35 and its matching audit in full, and
reconstructed its original fields and native source/receiver identities in
NCE36. No new contact or source-law theorem is imported in this review.

## 1. Plateau geometry and the full original birth

From `F=S r(1-r)` and `S>=s_*/alpha`,

    min(r,1-r)<=2 alpha F/s_*.

The displayed smallness condition therefore puts a source with `F<=M`
inside `r<=1/8` or `r>=7/8`. The label is constant on a source
neighborhood because its two constant plateaus extend to 1/4 and 3/4.
Thus all local derivatives of the label vanish there.

If a receiving label differs from the sending plateau i, the receiving r
has crossed the corresponding plateau edge. Its distance from sending r
is at least 1/8. Since the receiving S obeys the SAME global lower bound,

    |ell'-i|<=1<=64 alpha S' |r'-r|^2/s_*.

When the receiving label does not change the inequality is trivial.
This proves P3 at every actual original receiver, with no spatial or
velocity cutoff and no requirement that the receiver remain on a plateau.
Integrating the nonnegative inequality uses precisely the full harmonic
birth in HNU35 and proves P4. Increment evenness is not misused as
source--receiver symmetry.

## 2. Bounded weighted receiver comparison

For `U=(1+epsilon f) exp(C+b+eta l)>=1`, differentiation of
`G=T_p(U)/T_p(1)` gives

    G_l=-eta U exp(-U^p)/T_p(1).

The supremum of `U exp(-U^p)` over U>=1 is finite. Hence P6 is uniform
over receiving f, cost C, and label l, even when the actual receiving
height or action is large. The mean-value theorem gives P8 with the
literal original receiving F', ell', and phase z'.

The unfrozen and label-frozen compositions agree on a source neighborhood.
Their material derivatives and their small-mark linear compensators
therefore agree. Their full generator difference is the integral of
their true receiving difference. P4 and P8 give its lower bound
`-(64 C_p/s_*) alpha |eta| B_F`. There is no subtraction of a hypothetical
even residual row.

## 3. Complete chain and signs

For the frozen-label function Psi, its exact original chain is

    P Psi(F,z)=Psi_f P F+D_z Psi
      +integral[Psi(F',z')-Psi(F,z)-Psi_f(F'-F)] k nu.

The explicit phase linear compensation in the last expression is understood
in the stated paired convention; the full even row kills its odd term.
At a fixed smooth finite stage the resulting paired integral has the usual
second-order cancellation. This identity does not say that the remainder
is nonnegative.

Since `Psi_f=-a_s<0` and `P F<=A-B_F`, multiplication reverses the
source inequality and supplies `-a_s A+a_s B_F`. Adding the actual label
receiver comparison gives P10 with exactly its displayed sign and
coefficient. P11 retains half that positive birth and proves P12.
Every full original receiver remains inside the frozen-label remainder.

## 4. Uniformity, order, and remaining obligations

At a contact with U_s<=K, the nonnegative exponent `C+b+eta i` gives

    a_s>=epsilon exp(-K^p)/T_p(1),
    a_s<=C_p epsilon.

Thus the two finite-contact conditions in P14 do imply P12 uniformly on
the declared bounded contact and multiplier class. The native alpha is
chosen AFTER those bounds and epsilon. No bound uniform in unbounded
costates or contact heights at a fixed alpha has been proved or used.

The absolute source cost is at most `C_p epsilon A`; its relative value
still contains `a_s/G`. A time-dependent multiplier, shift, or optimized
action parameter has additional derivatives unless a separate envelope
argument justifies freezing it. PLP36 explicitly retains that obligation.
The frozen-label action conjugate is also not established by this lemma.

The warning in Section 5 is warranted: exponentiating the label before
the bounded weight introduces a receiving F' factor. P3 alone does not
make such an unweighted effective-height source error small. The valid
argument bounds the derivative AFTER applying the bounded weight.

## Conclusion

PLP36 pays the complete actual label-changing receiving correction with
a portion of the original harmonic birth at bounded plateau contacts.
It does not prove a moving-multiplier theorem, a mixed-label action
envelope, a new height process, or spatial communication. No correction
to the reviewed bytes is needed in that stated scope.
