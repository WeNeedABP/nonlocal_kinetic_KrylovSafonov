# Independent audit of SGH30

**DRE-SGH30-A1, 18 November 2026. Reviewer: /root/communication.**

Source: SGH30 v1, `f0fb6074c458bc9d92cdd4846b38948139a99e5b`, `notes/forecast_shifted_three_slot_heat_and_finite_rate.md`. I read the full source and reconstructed its formulas. I also read BEC30 v2 (`1b092bac45a155fccf8831d92a3f007c4d990245`), and used the independently audited VHP30 envelope calculation.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** The optimized heat form, defective semiconvexity, common-height calibration, complete finite-mark rate bound, and endpoint asymptotics are supported. The source correctly leaves the integrable small-mark bridge and the actual native height/receiving current open.

## 1. Optimizer and exact heat form

The logarithmic objective is convex. Coercivity follows because an unbounded sequence on the weighted zero-sum hyperplane has an unbounded positive coordinate, whose positive-mass slot costs a fixed multiple of \(e^{mt}\). The condition \(h_+<1\) excludes simultaneous zero loss in all slots. At the optimizer the multiplier is positive; otherwise every active derivative would vanish and all roots would be at most \(h_+\), contradicting the product constraint. Thus all three slot derivatives are positive and strict convexity gives uniqueness.

With \(t_j=\log b_j\), the decision Hessian is diagonal before restriction:
\[
 D^2_{t_jt_j}Q=m\alpha_jK\eta_j.
\]
The mixed decision/output derivative is \(m\alpha_jK g_j\). Solving the constrained linear system gives exactly
\[
 \nabla t_j=\eta_j^{-1}(\bar g-g_j),\qquad
 \bar g=\frac{\sum_j\alpha_jg_j/\eta_j}
               {\sum_j\alpha_j/\eta_j}.
\]
Its Schur complement is precisely SGH (6), with factor \(mKZ\). No differentiation through a foreign optimizer is used.

For the Gaussian Hessian, the frozen-decision part is
\(F[-\Omega^{-1}+E_{\rm loss}(ss^{\mathsf T})]\).
Subtract the actual envelope correction and then the squared mean score to obtain SGH (7). The displayed Cauchy estimate uses
\(m(m-1)b_j^2(b_j-h)_+^{m-2}\) in its first factor and
\(\frac m{m-1}(b_j-h)_+^m(s-\bar s)^2\) in its second. The first factor is bounded by the actual decision Hessian. Hence
\[
 {\mathsf J}_F\preceq\frac m{m-1}F\operatorname{Cov}_{\rm loss},
\]
which gives
\(D^2\log F\succeq-\Omega^{-1}-{\mathsf J}_F/(mF)\).
The defect is real and is not suppressed in the source.

## 2. Common positive height

For a constant height \(\delta\),
\[
 K=P_jb_j^m(1-\delta/b_j)^{m-1},\quad
 F=K\sum_j\alpha_j(1-\delta/b_j).
\]
This verifies all coefficients in SGH (9), including
\(1\le mKZ/F\le m/(m-1)\).

The star profile dominates either colored profile at the same root, so \(b_*\le b_i\). If \(b_*\ge2\delta\), all three residual fractions are at least \(1/2\), giving \(O(p)\) minority Fisher weight. If \(b_*\le2\delta\), the exact KKT formula gives \(K\le2P\delta^m\), and the product constraint gives
\[
 F/R=Q\left(\prod_j t_j^{\alpha_j}\right)^{m-1}
       \le2^{-a(m-1)}.
\]
The three fixed-root scores lie on the segment between the two color scores. Their variance is bounded above by one quarter of the squared endpoint difference. The raw variance is bounded below by \(p/2\) times that difference. This proves the exponentially small raw-Fisher comparison in SGH (12).

## 3. Finite original marks and the exact additive baseline

I checked each step in the row-reoptimization estimate.

* If \(K^q<\lambda K\) or \(K^q>\Lambda K\), monotonicity would put all three new roots strictly below or above the old roots, violating the same product constraint. Thus the multiplier bounds are valid.
* On the segment between optimizers,
\(R_q^{-1}K\le D_j\le R_qK\).
The elementary elasticity lower bound is at least one.
* Splitting heights at \(h=-b\) gives
\[
 D'_j\ge(m/2)D_j-m2^{m-2}B_j.
\]
Indeed the good part has \(b/(b-h)\ge1/2\), while
\(b(b-h)^{m-1}\le2^{m-1}(-h)^m\) on the bad part.
* If \(K\ge R_q2^mB\), the whole optimizer segment has logarithmic elasticity at least \(m/4\). The exact constraint gives
\[
 \sum_j\alpha_j|\Delta\log b_j|
 \le2p\sum_{i=0,1}|\Delta\log b_i|,
\]
so the loss is \(O(pK)\), not \(O(mK)\).
* In the complementary case, \(mpK\) is bounded by a fixed multiple of \(4^mB\). The polynomial \(m\) is legitimately absorbed by this displayed exponential baseline.
* If \(b_*\ge2h_+\), the star loss is at least \(K/2\), so \(K\le6F\) for \(p\le1/3\). Otherwise
\(K\le4^m(h_+^mP+B)\).

At a full physical mark, the shifted output's actual optimizer is feasible for the sender's \(q\)-weighted profile. Replacing its cost by the \(q\)-minimum is therefore a lower bound with the correct sign. The exact observation change of variables retains the entire incoming gain. This verifies SGH (18) as a finite-mark RATE estimate. It has no small-displacement factor and cannot by itself be integrated over the infinite stable activity near zero.

## 4. Endpoints and scope

For common positive height \(\delta\), the feasible pure-color boundary roots
\[
 b_*=b_0=\delta,\qquad b_1=\delta^{-(1-p)/p}
\]
give zero occupied cost. The endpoint derivative is the finite value stated in SGH. Thus BEC30 v2 applies to that fixed-height entropy. Its conclusion only excludes a uniformly vanishing RELATIVE arbitrary-prior clock. SGH correctly allows its separate additive baseline and does not turn BEC into a target counterexample.

For common negative height \(-\delta\), the KKT expansions are
\[
 b_*,b_0\sim K\delta^{1-m},\qquad
 b_1\sim(K/u)^{1/m}.
\]
The product constraint gives the exponent
\(r=p/[m(1-p)+p]\), and expanding the occupied costs plus the rare cost gives
\(F-(1-p)\delta^m\sim[m(1-p)+p]K\).
The order \(p/m\) rare-input exponent is therefore correct; importing the raw \(p\)-Hölder bound at this baseline would be invalid.

The native schedule in Section 6 retains both the positive-height and negative-height \(m\)-dependent errors. No claim there pays a true stopping receiver, improves VHP's first-moment barrier, or supplies the missing finite-shift Fisher reserve.
