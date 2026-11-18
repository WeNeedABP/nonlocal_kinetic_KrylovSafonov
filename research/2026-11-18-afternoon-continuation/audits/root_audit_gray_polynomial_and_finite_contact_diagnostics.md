# Root review: the gray-zero polynomial loss and the finite near-contact diagnostics

**18 November 2026. Reviewer: /root.** Sources reviewed in full: TPG30 v2 \`4de55ba963b0333d122f9bd733ddb7a8ed5baca5\`; ODP30 \`492b024c441655f0726463aa7a54f4a01cd3dc2e\`; FDI30 \`977b5938228944b1e44f5541c70f5695bb578180\`. The EXF and CRF proofs and independent reviews were also read at their use points.

**Verdict: NO_GAP_FOUND in the three sources' stated auxiliary scopes.** None proves a complete changing-height current, constructs an ancient target counterexample, or licenses a pointwise native gradient estimate.

## 1. TPG's exact algebra and frozen use

For \(h<0\), the loss
\[
(1-h)^\ell[(b-h)^m-(-h)^m]
\]
is a product of nonnegative convex decreasing functions. Its coefficients in \(b\) are nonnegative, have degrees \(1,\ldots,m\), and are convex decreasing in \(h\). For \(0<h<1\), the loss is \(b^m(1-h)^\ell\). The derivative at zero jumps upward by \(m b^{m-1}\), and the function joins zero with nondecreasing derivative at one. Thus the global convexity and exact gray zero are valid.

The pure-color endpoint is exactly zero: send the present roots to zero and enforce the product constraint with the absent root. Finite coefficient moments give the required limiting competitor values. No negative baseline survives.

EXF's finite profile argument uses positive polynomial degrees, the affine constraint on logarithmic roots, a common bounded original row, and Gaussian-convolved positive coefficients. TPG supplies precisely these hypotheses for every frozen height. The multiplier and heat geometry, finite receiving regret, all large marks, and the \(pm^2\) clock therefore transfer at this frozen level. This does not transfer the native changing-height current.

The coarse lower bound follows from \(L_b(h)\ge(1-h)_+^\ell b^m\), with Bernoulli's inequality and the actual initial conditional first moment. The source correctly retains the \(m\)-dependent covariance and does not infer uniform coarse constants for growing \(m\).

CRF's whole-loss root is compatible with the expanded linear negative-height coefficient: componentwise high-root convexity is neither true nor required. TPG correctly distinguishes these two claims.

## 2. ODP's sine construction and exact clocks

The function \(x\cot x\) decreases from one to zero on \(0<x<\pi/2\); this gives the unique contact frequency. The maximal sine difference at a fixed separation is \(2|\sin(r/2)|\). Its normalized ratio has the displayed unique maximum on the first half-period, and the elementary tail bound excludes larger separations. This verifies the exact global Hölder seminorm of the base and its two equal contact derivatives.

For the perturbed function, the upper seminorm follows by the triangle inequality and the lower bound by the values at the two specified senders. Exact normalization therefore preserves the vanishing contact deficit. At both senders, the oscillatory centered second difference is identically zero for every mark, including the full stable tail. The derivative mismatch nevertheless grows as \(k_n^{(1-\alpha)/2}\).

The fold-clock bound is also uniform. Uniform convergence to a fixed smooth base preserves the correct branch on a fixed neighborhood of each sender; outside that neighborhood the bounded functions and finite stable tail control every fold remainder. No argument uses only a truncated clock.

For the kinetic variant, the product seminorm bound follows by splitting its spatial and velocity increments. At \(v=0\), every centered velocity difference is zero; the small bounded oscillation keeps every true velocity receiver in the same fold branch. Transport vanishes at the two senders because their velocity is zero. The equation is therefore verified at those two points for every even row. The source expressly does not impose it elsewhere or claim the full ancient spacetime modulus.

## 3. FDI's all-receiver finite interpolation

The synchronously translated raw deficit is nonnegative in both directions. Adding and subtracting those two inequalities gives the stated bound on the odd raw increment. Replacing each raw receiver by its folded receiver creates exactly the one-mark fold remainder; the sum of the two orientations bounds the change in the odd increment. This verifies the full folded inequality, including opposite-color receivers.

For the scalar interpolation, split \(|s|\) into \(\min(|s|,D)\) and a remainder at most \(A\). The first piece is bounded both by the optimized Young remainder \(B^2/(4\eta)\) and by \(kDB\); using its square at most \(s^2\) gives the claimed minimum. This is a finite amplitude statement.

Polar integration with \(r=L|w|\) gives the exact factor \(L^\sigma\). Splitting the radial integral at \(4\eta q\) verifies the displayed formulas at \(\sigma\ne1\), the logarithmic formula at \(\sigma=1\), and the three small-\(q\) regimes. Every regime tends to zero for \(0<\sigma<2\). The function is bounded, increasing and concave because it is an integral of minima of a constant and a linear function.

Jensen is applied only under the actual positive pair measure. The raw risk derivative is indeed at least \(pR/P_i\), yielding the exact marginal comparison. The source correctly does not claim this is the shifted polynomial KKT comparison; KPM30 supplies a separate formula for that geometry.

The unresolved use points are real: a genuine finite quadratic reserve, the actual Gaussian odd factor with its latent scores, the correct pair weights, and all complementary marks. In particular the pointwise hypothesis \(B(w)\le L|w|\) cannot be inferred merely from the presence of a Gaussian.

## 4. Consequence for the research route

The positive decision polynomial and literal zero receiver are valid constructions. The odd-gradient shortcut is refuted at its precise pointwise scope. Finite amplitudes admit a useful all-order interpolation, but its native-current application remains open. These conclusions are consistent with the independently audited conditional FPC30 reduction; they do not prove its NC assumption.
