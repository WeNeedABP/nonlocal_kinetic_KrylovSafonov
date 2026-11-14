# Independent audit of the near-ground mismatch and far tail

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the stated paired-inner and pointwise-outer scopes.**

Audited source: `../notes/near_mark_ground_mismatch_and_its_far_output_tail.md`,
NGM version 3, exact blob
`696d0415be43bca3db472f8421ca84438e2e0abd`.

In the paired inner calculation, the ground bracket vanishes at
w=0. Its first-order size means the second derivative of K is
multiplied by O(|w|), leaving O(1/s), rather than O(1/s^2), in
the second derivative of the product A. Since A(0)=0, paired
Taylor gives the displayed |w|^2/s factor. Integration against
the complete original even row on the specified inner region
gives s^(1-sigma). The lower-face comparison and a split at a
small eta-dependent s prove NGM3 for every 0<sigma<2, including
the bounded case s=r_0. The conversion at a=A tau retains the
correct factor eta/[A(sigma+1)]. No outer mark is dropped.

For the pointwise far test, incoming outputs near the terminal
weight core have K_a tail R^(-d) and stable jump density
R^(-d-sigma), giving the R^(-2d-sigma) lower term. The paired
near action and complete outgoing large rate cost only C_a k(R).
For the physical channel, the convolution of the native Student
g with the faster integrable tail K_a(w)nu(w) is bounded by C_a g.
Thus its relative gK action, and the actual RHP potential at Y=0,
stay bounded as R grows. Division by the actual likelihood gives
the divergence in NGM7 for the stated terminal weights. The
native sender exponent d+sigma is essential and is used correctly.

The added scalar calibration is also exact. Expanding the physical
gK product gives the common gk L_0K part plus E_g; expanding the
output kK product gives the same common part plus mathsfE_a.
Their difference is E_g-mathsfE_a. The identity
L_0K_a=-p_a/a+H_a therefore yields the complete physical current
B_Q-P_H,Q-P_g,Q when one latent scalar Q multiplies all marks.
This cancels the output terminal commutator in that whole matched
calculation, while retaining the true characteristic terminal
dilation and the physical ground action. It does not contradict
the pointwise absolute mismatch test or treat a marked q_w as
one scalar.

No correction is required. The outer result excludes a particular
pointwise kernel domination, not an integrated native estimate,
and the positive inner payment does not spend a previously used
RKR square a second time.
