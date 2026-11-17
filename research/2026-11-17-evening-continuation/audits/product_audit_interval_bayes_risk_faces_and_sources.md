# Independent audit of the interval Bayes-risk faces and live source

Date: 2026-11-17 UTC. Auditor: `/root/product_current`.
Audit identifier: **BIR28-A-product**, version 2.
Verdict: **NO_GAP_FOUND in the stated static and differentiable-envelope source scope.** This is an independent reconstruction, not formal verification and not a Gaussian-current or target-Hölder proof.

## Frozen source

`research/2026-11-17-evening-continuation/notes/receiving_interval_bayes_risk_faces_and_live_source.md`, BIR28 v2, Git blob
`8b97810a7ae47aa189bde262b54da20a8afab857`.

The v2 source explicitly incorporates the regularization convention requested in this audit's v1; its mathematical formulas and stated scope are unchanged. The exact prior review is preserved at `../versions/product_audit_interval_bayes_risk_faces_and_sources_v1.md`, blob `1f14a9682bafcdbbe8970b956b37781921622569`.

## Reconstruction

1. For r=1-delta, the function `(a-f)_+ +(f-a-r)_+` is the distance to `[a,a+r]`. Its infimum after integration is nonnegative, monotone, concave, and homogeneous of degree one in the positive measure. The powered perspective is the increasing concave map `(P,B)->P^(1-p)(B/delta)^p` composed with the linear mass and concave risk. This proves the claimed measure concavity and monotonicity. For bits, minimizing `a P0+(delta-a)P1` gives exactly `delta min(P0,P1)`.

2. The quantile formula is valid including atoms and constrained endpoint minimizers. For a trial interval, the derivative with respect to its left endpoint is the lower-tail mass minus the upper-tail mass, with the usual subgradient interval at atoms. An optimal interval balances the two tails after allocating boundary atoms. For common tail mass q the loss is the integral from zero to q of `Q(1-t)-Q(t)-r`. This integrand is nonincreasing, so the optimum is its positive-part integral through 1/2. The support restriction to [0,1] ensures an optimal interval has left endpoint in [0,delta]. Joint convexity in the vector of labels and a also proves the separate convexity assertion after partial minimization.

3. Every unnormalized loss is 1-Lipschitz in f. Taking the same candidate a for both actual F and immutable I and then taking infima proves the pointwise difference bound. The power inequality and Holder with the SAME parent density give precisely `m^(1-p)(e_F/delta)^p`. No conditional color normalization or new prior is introduced.

4. At the fine face, all good labels lie in one interval shorter than 1-delta. Choosing an admissible containing interval annihilates their loss. Since the unnormalized loss is at most delta on [0,1], the risk is bounded by delta times the actual bad posterior mass. Integration uses only the ordinary Gaussian-noise marginal and the actual exceptional-box mass. Holder then gives BIR6. With `R=L^(-K_f)` and `M^2=B log L`, the extra `log M` is lower order than `log L`; therefore a fixed `delta=c_1 alpha log L`, with c_1 sufficiently small relative to the actual structural diameter constant and K_f, leaves the required strict gap. B can be chosen as an arbitrarily large fixed number before the alpha limit. The claimed comparison with a hypothetical small clock is explicitly conditional.

5. For a differentiable active interval, the envelope first variation is `(1-p)b^p+p b^(p-1)L_a(f)`. Integrating it against the posterior gives `P b^p`. The live source is the receiver tangent at the actual receiving label minus its value at the sender label, followed by subtraction of the SENDER derivative times the actual jump D. Adding and subtracting `D beta_t L'_at(f)` gives BIR8 with the stated positive receiving convex remainder and signed shifted-gradient term. The drift BIR9 has the same sender derivative. This agrees with the forward GMC28 orientation; no receiving posterior or label is replaced.

6. For normalized posterior S and T, expanding the supporting affine functional at T gives `B_power(b_s,b_t)+p b_t^(p-1)(E_S L_at-b_s)`. Both terms are nonnegative: the first by scalar concavity, the second because b_s is S's minimum over intervals. This is exactly the sender-weighted orientation needed for a possible current reserve.

## Regularization convention and limits

If the optional strictly convex penalty in a is used to obtain a unique optimizer, it must be included in the regularized loss used to define both b and the supporting functional. The f derivative is unchanged by a penalty depending only on a, and the displayed live algebra is unchanged. Computing b from a penalized minimum while retaining an unpenalized supporting functional would be inconsistent. This is an explicit convention for that optional approximation, not a gap in the source's alternative differentiable-envelope formulation.

The audit does not justify the nonsmooth evolving-envelope limit, discard its curvature/Tanaka terms, bound the signed active-gradient term, or establish a full even-row Gaussian clock. BIR28 correctly retains all of these as obligations. Actual true sinks and overshoots also remain separate from the bounded-label static argument. No extension of an endpoint functional-difference estimate to an integrated signed-source bound is made.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
