# Independent audit of the actual/free refreshment coupling

CANDIDATE_VERSION: `refreshment_audit_probe.md`, frozen Git blob
`238c2c297f97f0cbcaa2fd98a2c5eb6cc5332c8f`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written independent reconstruction
by `/root/proof_route`, 2026-10-24. The auditor proposed the broad
refreshment route but did not author RR1–RR3. This is a separate-worker
calculation check, not blinded expert review or formal verification.

VERDICT: **NO_GAP_FOUND in RR1–RR3's stated scope.**

The required construction uses independent proposal randomness and an
independent refreshment clock and marks. After conditioning on the full
clock and marks, the proposal compensator is unchanged, while its
acceptance still evaluates the actual state-dependent kernel. This
justifies treating the next-reset distance \(H_r\) as deterministic;
it does not assert its predictability in the unexpanded original
filtration.

On each reset interval both velocities receive the same initial mark,
so their difference is precisely the accumulated original noise.
Integration by parts yields RR2.4. Its large jumps are finite in number
on bounded time intervals; no large-jump first moment is needed.
For the transformed jumps, direct radial integration gives
\[
 \int_{|H_rw|>a}K\,dw\le C\Lambda a^{-\sigma}H_r^\sigma,
 \qquad
 \int_{|H_rw|\le a}|H_rw|^2K\,dw
 \le C\Lambda a^{2-\sigma}H_r^\sigma.
\]
Every change of finite symmetric truncation has zero drift by
increment-evenness. The resulting union bound and second-moment
estimate give the conditional tail inequality, including when
\(\sigma\le1\). Averaging the exponential forward recurrence time
gives exactly RR2.2. Integrating
\(\min(1,Ba^{-\sigma})\) yields the factor
\(\sigma/(\sigma-p)\) and establishes RR2.3 for all \(0<p<\sigma\).

The no-reset event preserves the original law with weight
\(e^{-qT}\), so the stated failure of fixed-rate terminal uniform
integrability follows from the previously checked N10 family. This
observation gives no obstruction to overlap of two labels.

SCOPE_LIMITS: The theorem assumes the explicit global interlaced
evolution and unrestricted resets. It is not automatically covered by
FR3's bounded-base likelihood comparison; local exits need separate
treatment. The estimate controls a coupling distance and suitable
continuous tests, not total variation, arbitrary measurable receiving
sets, posterior label mixing, or the target Hölder estimate.
