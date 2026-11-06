# Audit of approximate velocity sufficiency

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `approximate_velocity_sufficiency_obstruction_20261026b.md`,
`28aa38952008451991f4c8b10de74d72dc83b406`.
Verdict: **NO_GAP_FOUND in AVS1--3's scale-uniform approximate-NHL exclusion**.

The reviewer read the entire note and its XVW/NHL inputs. With
`T_N=a_N^(2sigma/(1+sigma))` and `tau_N=T_N^2`, the full spatial-core
error over the combined horizon is bounded by
`C T_N^(1+sigma)a_N^(-sigma)=C a_N^sigma`. Every read age is at least
tau_N, so the chosen microscopic period makes its uniform phase mixing
error at most `2/N^2`. The same actual kernel is used throughout; there
is no conditioning on a rare clock or substitution of distinct branch
kernels after the core-exit comparison. Thus the common velocity decoder
has uniformly vanishing error at every separate deterministic read age,
despite `tau_N/T_N->0`.

For a balanced binary label, velocity decoding error at most e_N gives
`H(I|V)<=h_binary(e_N)`. Conditional mutual information cannot exceed
this entropy. On a fixed velocity fiber, expansion of the two blocks
of the joint law gives exactly
`2pi(1-pi) TV(alpha_0,alpha_1)` for the stated conditional-TV defect.
It is at most twice the fiber Bayes error. Both integrated defects
therefore tend to zero, while the velocity TV distance tends to one.
This contradicts precisely the proposed ratio-plus-vanishing-defect
bounds in AVS3.1 when exact conditional independence is replaced by
either approximate premise.

The kernel/process class is the one used by NHL; the example does NOT
satisfy NHL's exact conditional-independence premise, and does not
contradict its proved conclusion. Small average hidden information can
coexist with redundant position storage that repairs velocity errors.
Likewise small classification error at each fixed time does not imply
a small probability of ever leaving a velocity code; the residence
theorem and this example are consistent.

The genuine smooth terminal predictor and its energy identity follow
from the individually finite XVW construction. Its whole horizon tends
to zero. The kinetic spatial scale is of order a_N^2, so the starting
separation divided by that scale diverges. This explicitly prevents a
fixed-compact, fixed-positive-age target counterexample from being
inferred by rescaling.

Provenance: the child author supplied this counterexample after reading
NHL; the reviewer independently checked the parameter exponents,
conditional-information identities, and stated exclusion after reading
the completed file.
