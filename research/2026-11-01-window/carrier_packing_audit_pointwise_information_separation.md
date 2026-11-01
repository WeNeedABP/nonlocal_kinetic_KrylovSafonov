# Independent audit of the actual pointwise information separation

Date: 2026-11-01. Auditor: `/root/carrier_packing`.
Source: `lower_activity_common_field_pointwise_information_separation.md`,
Git blob `0c78d71ddbe659a3816aba7415184088446fd7b1`.
JFG input independently audited against its regularity-corrected blob
`6c8bbaf18a621a38187ca2b426df55a379f8bd91` in
`carrier_packing_audit_joint_focal_terminal_graph.md`.
Verdict: no gap found. The conclusion is pointwise in its fixed focal
terminal time and does not address an occupation-time average.

## ACI1. The selected marks and the full-clock conditioning

The globally available stable lower bound permits an untruncated
Gaussian subkernel: the ratio of
r^(-sigma) gamma_(r^2)(w) to |w|^(-1-sigma) is a bounded function of
w/r, uniformly in r. Choosing kappa small leaves a positive fixed
stable floor in the unselected remainder.

The selected marked process has deterministic intensity relative to
the augmented physical filtration. Hence its future is Poisson and
independent of the retained source history. The two time bands both
have length h/8, giving exactly the asserted selected-event probability
exp(-kappa a)(kappa a/8)^2. Conditional on that event and the selected
times, the two marks are independent full Gaussians. Their orthogonal
change of coordinates gives B independent of the entire visible label,
with no truncation error.

The full-clock preservation statement is the TGI2 orthogonal-clock
lemma, already independently reconstructed in the parent audit. Its
use here is exact: the remainder may respond to every selected mark
after that mark occurs, while revealing the full selected skeleton
still preserves the remainder's compensated identities. The stable
maximal estimate is then applied under each such conditional law.
There is no division by the probability of the rare clock event. The
selected Gaussian row is even and has zero total first moment, so
subtracting its actual finite jump sum creates no compensator drift.

## ACI2. The terminal decoder observes only the permitted variables

The JFG identity is a probability-one assertion under the fixed
unmarked law. Augmentation by thinning seeds and restriction to a
positive-probability clock event preserve it. No carrier hypothesis at
the incoming source time is needed.

The decoder uses the fixed Borel function b evaluated at X_T, the
retained incoming velocity v, and the visible Gaussian A. It never
tests an event depending on the unobserved terminal velocity. Its
unwrapping branch is correct whenever |V_T-v|<pi. The selected
velocity increment has size r times a fixed Gaussian combination, so
its probability of exceeding any fixed positive threshold tends to
zero. The remainder's corresponding probability is at most C h,
up to that fixed threshold's power. Thus the wrong-branch probability
vanishes, irrespective of the value of the known incoming v.

On the correct branch, the decoder error is exactly U/(r c_theta).
The conditional remainder estimate and c_theta>=c_*>0 imply convergence
in probability of that error to zero as a decreases. The arbitrarily
small clock-event probabilities do not affect this estimate.

## ACI3. Information conclusions require no differential entropy

For any fixed m, quantize B into m equal Gaussian-probability cells.
Independence from the label gives conditional entropy log m. Decoder
convergence and zero Gaussian mass at the finitely many cell boundaries
give vanishing discrete error probability. Conditional finite-alphabet
Fano and data processing therefore give the lower bound log m-o(1)
for the raw conditional mutual information. Letting fixed m be
arbitrarily large proves divergence in the extended sense claimed.

For the noisy endpoint, subtract its label-measurable center. Conditional
on the remainder R, the observation is a translated independent Cauchy
law, even though R can depend on B. Comparison with the unshifted
Cauchy law bounds mutual information by the average translation
relative entropy. Its logarithmic growth is integrable against the
conditional stable tail, and specifically

    E log(1+(R/(delta h r))^2)
      <= C a delta^(-sigma)
           integral_0^infinity u^(1-sigma)/(1+u^2) du.

The integral is finite precisely in the stated range 0<sigma<2.
Choosing delta=a^(1/(2sigma)) makes this upper bound tend to zero,
while the physical width delta h r also vanishes. This establishes
the asserted actual-law raw/noisy separation.

## ACI4. What has and has not been excluded

The example rules out a universal small-raw-information estimate at
every terminal time based only on a common state field, the stable
floor and ceiling, and the selected two-mark chronology. It is stronger
in that scope than the earlier static gate and upper-only diagnostics.

All the experiments here end at the same deterministic T. No source
law uniformly comparable to an ordinary time occupation measure is
claimed. In particular, the fact that the retained source times tend
to T does not supply positive-time graph occupation or a counterexample
to a source-time averaged observation-stability statement. That
remaining distinction in CIS5 is mathematically essential.

