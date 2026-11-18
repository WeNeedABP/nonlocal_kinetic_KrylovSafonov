# Review of the conditional zero-baseline entropy taper ledger

**SC-CET30-A2, 18 November 2026. Reviewer: /root/repository_identity.**

**Audited source:** CET30 v2,
`fd50d6349635bce511291cdfbd8df3bf7cf04712`,
`notes/communication_conditional_zero_baseline_entropy_taper_closure.md`.

**Outcome: NO_GAP_FOUND in the conditional native ledger.**
The conclusion is conditional on the source's retained-Fisher estimate (10), with its stated parameter independence and legal full-mark limits. This review does not validate that premise for any new entropy family. In particular, the abrupt linear-through-origin cap is ruled out by CPC30, `288e680f38220506d5d708f96c0d6e0f999a1368`.

I compared the complete v1/v2 source delta: v2 changes only the cap status to refuted, its CPC reference, and version provenance. The conditional mathematical proof is unchanged. The earlier audit is preserved as `4454485ebdebb908c44a540d59e3cfd72948c670`.

## 1. Exact hypothesis used

The entropy must be symmetric, concave, degree one after perspective, zero at pure colors, and have a uniform positive middle value. Its population first variations satisfy 0<=f_i<=D_A=o(A).

In addition, at the SAME actual Gaussian observation and for EVERY allowed original even row, it must satisfy

\[
 J_{\rm frozen}\ge
 c_0\kappa_G^{\sigma-2}V
       -a_*C_0\kappa_G^\sigma E,
\]

with enough uniformity in the structural parameters to choose a fixed covariance amplitude theta and then obtain the displayed exponent gamma<1. Merely renaming an arbitrary clock coefficient as a_* C_0, while allowing C_0 or c_0 to degenerate with a_*, would not supply this premise. CET explicitly requires the resulting structural choice to exist.

A bound that already spends all Fisher coercivity to pay the Gaussian derivative is insufficient: the live-height comparison retains the factor 1-eta on the physical current.

## 2. The two-endpoint Bregman inequality

Set a=sqrt(tau(H)), b=sqrt(tau(H')). Convexity of sqrt(tau), which holds for m>=2, implies

\[
 \tau'(H)(H'-H)\le2a(b-a),\qquad
 B_\tau(H,H')\ge(b-a)^2.
\]

Writing d=b-a, the exact difference after subtracting
tau(H)(G'-G) is

\[
 G'd^2+G[2ad-\tau'(H)(H'-H)]
                         +2(G'-G)ad.
\]

The first two terms are nonnegative. Young's inequality on the last term, with denominator G+G', gives exactly CET (11). This calculation includes H'>=g, where tau(H')=0, and all unbounded negative receivers.

The bounded actual first variation f_i is nonnegative, so it can multiply this inequality without changing its direction. Both G and G' integrate to one at each original mark. The resulting full native error is bounded by

\[
 2D_A\,E\int B_\tau q\nu\,dt
       \le C D_A\alpha/g.
\]

No first absolute native height-increment bound, fractional power of an exit measure, or receiving-to-sending optimizer replacement is used.

## 3. Original Gaussian mark pairing

For the same original even row, R_+R_-=e^{-b}. Direct expansion of
j(R)=(R-1)^2/(R+1) gives

\[
 j(R_+)+j(R_-)
 =R_++R_--2+
 {4(1-e^{-b})\over1+R_++R_-+e^{-b}}.
\]

The last term is bounded by 4 min(b,1), whose complete stable integral is C kappa_G^sigma. The first term is exactly the paired original physical kernel current.

After multiplication by tau f_i and integration, Euler degree one gives the defect C kappa_G^sigma E. The source correctly keeps

\[
 (1-\eta)J_{\rm frozen}
       -\eta C_{\rm con}\kappa_G^\sigma E
       -\eta^{-1}B_A.
\]

It does not discard a possibly negative portion of J_frozen or replace the original row by a source-receiver symmetric one.

## 4. Gaussian covariance absorption and parameter order

The actual covariance derivative is
-theta r^{a_0} V, and the exact leverage relation is

\[
 \kappa_G^{\sigma-2}
 =(a_0+2)^{(\sigma-2)/2}
       \theta^{(2-\sigma)/2}r^{a_0}.
\]

Taking eta=a_*<=1/4 and choosing theta by CET (16) leaves at least
theta r^{a_0} V after the covariance loss. The remaining inverse-age coefficient is exactly bounded by

\[
 \gamma=
 a_*(C_0+C_{\rm con})
       [(a_0+2)/\theta]^{\sigma/2}.
\]

The hypothesis must make gamma<1 possible before A tends to infinity. This is the correct order. In particular, choosing eta as an unrelated fixed constant would lose the required small clock.

The original folded drift contributes the nonnegative K current because -tau'>=0. The adverse source has total mass C D_A alpha^2/g after the fixed-alpha approximation limit.

## 5. Why horizon averaging pays the native measure

For r=T-s, d(r^{-gamma})/ds=gamma r^{-gamma-1}. This cancels the adverse -gamma E/r term exactly.

The remaining Bregman error has the original time/mark measure, not an extra inverse-age density. Once the first variations are bounded, integration in y of either endpoint kernel is one. The underlying H, stop, original mark compensator and source are independent of T. Therefore

\[
 \int_{\{T>s+r_f\}}(T-s)^{-\gamma}\,dT
       \le C/(1-\gamma)
\]

applies to every such native event and to the continuous source. This proves the O(D_A/A) bound in CET (22). Replacing this averaging by a maximal fine-age weight would unnecessarily destroy the estimate.

The same argument pays all true receiving deaths. Middle-gray receivers have tau(H')=0 exactly. Every other full receiving debit is bounded linearly by D_A tau(H'), with the inherited raw overshoot and rare opposite/phase-exit estimates. For an atom of removed population, monotonicity and the global first-variation bound pay the exact finite removal secant. No differentiability at the atom is assumed.

## 6. Fine and coarse faces

At the fine age, the good Gaussian-noise event places two putative opposite live inputs at a phase distance whose alpha-power is strictly below their original sharp-field value gap. Thus at most one good color contributes at any output. Exact endpoint zero makes its risk zero.

Adding the bad Gaussian inputs costs at most D_A times their tapered mass. The Gaussian tail is superexponentially small in A, so it dominates the finite factor
r_f^{-gamma}=exp(sigma K_* gamma A), all fixed raw taper moments, and D_A=o(A). The classical limit is taken first at each fixed alpha.

At the coarse face, concavity and symmetry imply the elementary lower bound

\[
 h_A(u)\ge2c_*\min(u,1-u).
\]

The two original anchor cores have a fixed positive Gaussian overlap, while tau(H_0) tends to one in the inherited sharp sequence. Hence the coarse risk has a positive lower bound independent of A.

These faces contradict the integrated conditional current after all native errors tend to zero.

## 7. Exact conclusion

CET correctly isolates a sufficient frozen entropy theorem. If a family satisfying its full hypothesis (6)--(10) is established, its native height, true receiver, source, covariance, and fine/coarse ledger closes the original sharp-sequence contradiction.

The currently proposed abrupt cap is not such a family. CPC gives finite genuine-prior countertests to its uniform small-p clock, and the obstruction persists under a uniformly controlled smoothing of that particular cap. This does not by itself rule out a different smooth zero-baseline entropy or a field-dependent frozen estimate with an additional error that the original law actually pays.
