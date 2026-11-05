# Audit of the positive Stein posterior identities

**Frozen candidate:** `posterior_flux_probe.md`, Git blob `26cb7e2ec49db412fa3fbc9bc643ca8f4e638fbf`.

**Provenance:** `/root/theorem_interface` independently read and reconstructed PF1–PF4 on 2026-10-24. The reviewer is the author's parent worker, proposed the hidden-noise shear observation, and communicated the bound for the Stein coefficient before the file was written. The positive potential and variance-functional proposal originated with the author. This is a disclosed shared-context written check, not a blinded expert audit or formal verification.

**Verdict: NO_GAP_FOUND in PF1–PF4 within their auxiliary scope.** No entropy absorption, projected occupation estimate, or Holder theorem is included.

For PF1, the even function `M(y)=int_(|y|)^1 z j(z)dz` is continuous at zero and vanishes at the endpoints. Its distributional derivative is exactly `-y j(y)` with no boundary atoms. Monotonicity of j on (0,1) gives `M(y)<=j(y)(1-y^2)/2`. Tonelli gives `int M=int y^2j`, with no missing factor two. Hence H=M*mu is positive, F=-H_v, and H/g is the posterior expectation of the bounded label M(Y)/j(Y). The weighted-square bound follows from b^2<=b/2. These statements remain valid for a singular spatial marginal. Direct substitution in the explicit j formula at beta=0 gives the stated pointwise limit `|y|(1-|y|)/3` away from zero and the endpoints.

For PF2, p_h and Q_h are two measures evolved by the same positive auxiliary convolution flow. Their ratio is in [0,1/2], and Q_h has fixed mass m_2. Thus `int Q_h^2/p_h<=m_2/2`. The two-solution Pearson identity from SE12 applies without modification, including its denominator regularization and Fatou passage. It pays the displayed nonnegative jump-difference energy integrated in h with budget `beta/[12(2+beta)]`. For a killed subprobability prior the same bound holds with an additional mass factor at most one; no probability normalization is necessary for that extension.

For PF3, differentiating a compact test of `(X+rY,U+Y)` gives `E[Y phi_x]`, which is precisely the distribution `-partial_x F_r`. After a fixed smooth probability convolution with bounded density and integrable derivatives, the entropy chain rule yields the positive sign in `partial_r H(p_r)=int f_r partial_x log(1+p_r)`. Consequently the physical flux term is its negative. The candidate correctly does not replace Y by the observed velocity or infer any monotonicity in r.

For PF4, `F=-partial_v(bp)` gives the displayed mixed expression with the correct sign. Near zero for an atomic velocity prior, p=j is proportional to `|v|^(beta-1)` while bp=M tends to a positive finite constant. The two split derivatives have opposite leading coefficients proportional to 1/v; their sum equals the mild function `-v j(v)`. This verifies the warning against separately bounding those split terms. It does not prove that the full mixed term is uncontrollable by a more suitable identity.

The positive conclusion is limited but concrete: the exact Stein posterior is bounded, has O(beta) weighted variance, and has O(beta) total auxiliary variance dissipation. The signed integrated physical entropy term isolated in PP5 remains unbounded by any proved estimate.
