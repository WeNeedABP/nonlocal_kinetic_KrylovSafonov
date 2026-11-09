# Independent audit: genuine-copy binary power fine rates

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/stable_tail_binary_power_fine_face_rate.md`,
blob `e1b830e39a36f871cc55e83650017ad382c39231` (PFR).
Result: **NO_GAP_FOUND in the stated genuine-copy calibration scope**.

I read and reconstructed PFR1--12, including the full stable tail and both
limit orders. I previously audited BPC. I authored the supporting NDC note,
so this audit does not claim independent authorship of that source. Neither
NDC's physical current nor a native rough-law result is needed to verify
the direct convolution calculations here.

For the compact smooth Euclidean colored priors, Fourier inversion gives
`(mu_i*g_tau-mu_i)/tau -> A_0 L_nu mu_i` uniformly. Indeed the quotient
multiplier tends to `-A_0 c |eta|^sigma` and is dominated, for `tau<=1`,
by a fixed polynomial in `(xi,eta)`; the smooth compact prior has a
rapidly decreasing transform. The first-order operator is purely in
velocity, with the reflected kinetic spatial effect absent to this order.
On a fixed compact inside the first velocity support, the full opposite
color stable tail has a strictly positive finite generator integral.
This yields a uniform order-tau minority density and a majority density
bounded above and below.

The sign-of-observed-velocity estimator proves the upper Brier bound:
a fixed-size stable velocity displacement is necessary for error. A
fixed jump cutoff plus the small-jump quadratic estimate gives probability
`O(tau)` for all `0<sigma<2`. The lower Brier bound and the lower power
entropy follow on the same fixed compact. Jensen under the total mass-one
law gives the power-entropy upper bound. Thus the rate `tau^p` is correct
for each fixed positive `p`; it cannot be replaced by a positive exponent
independent of `p`. The note does not interchange the two small limits.

For the separate spatial product-birth calibration, the exact determinant
of `(V,R) -> (-tau R,V+R)` is `tau^d`. This verifies PFR10. On the compact
separated output/source spatial sets, both Student arguments have size
comparable to `1/tau`, so the lower density is precisely
`c tau^(k_b+k_H-d)`. This lower bound is uniform on a fixed neighborhood;
adding the genuine kinetic approximate identity retains it because the
probability of that fixed neighborhood tends to one. The majority density
converges uniformly to the stated positive vertical convolution. Uniform
phase derivative bounds follow directly by differentiating the fixed
smooth spatial density and Student receiver under the probability law of
the observation Student; no observation first moment is needed. The
posterior lower bound and PFR12 follow.

The final Gronwall comparison is correctly scoped: it compares two
exponents proportional to `p`. It does not assert sharpness of the BPC
constant, a positive-age actual-product law, or the native small-budget
hypotheses. The genuine stable-copy first example and the frozen
product-Student second example are explicitly distinct. The authoritative
target and the complete native signed-current estimate remain open.
