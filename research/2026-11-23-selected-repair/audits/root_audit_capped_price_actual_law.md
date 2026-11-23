# Independent audit of CPL37: the actual capped-price source law

Date: 2026-11-23 UTC. Auditor: `/root`.

**Verdict: PASS for the new objective-specific fixed-stage existence, continuity, and bounded-Euler selector interface. The inherited SLO martingale construction is used in its declared scope. No complete current bound follows from this audit.**

Read the complete source `../notes/repair_capped_price_actual_source_law_and_bounded_euler.md`, exact Git blob `85772f26a5e0c1988dc2b70e5715fa7600918e92`. PCM's exact source is `417c2c8b4157595e6605f38bdbcd1c632be91165`, independently audited by the root at `7a9ae9465b7660d0b5077076bc0502be70ffcbfc`. VSL v2 was reread in full. The SLO/RFL theorem and their existing audits are explicit inherited inputs, not newly proved stochastic existence theorems in this audit.

## Fixed-prior optimization

For the relaxed measures on (z,s), the source marginal and 0<=s<=v constraint give tightness. The finite-mass power value has uniformly controlled output tails by Holder. Conditional Jensen decreases the colored s^m measure while preserving the linear penalty, so a minimizing relaxed measure collapses to a deterministic graph. Strict convexity of the conditional L^m norm squared, with every Gaussian posterior equivalent to the original prior, gives uniqueness modulo that prior. If the native feature has positive mean, a small positive scalar multiple has a linear penalty improvement and only a quadratic power cost; the optimizing slot cannot vanish.

The scalar first-order condition has the canonical extension stated in L5. A fixed positive colored mass on a compact gives a Gaussian lower bound for A; the negative-power backprojection then has a Gaussian quadratic tail with positive p-dependent coefficient. Thus B and its local derivatives are finite on a fixed positive p/age band. This is not a p-uniform derivative assertion.

## Continuity and the zero slot

The relaxed lower limit and continuous-feature recovery sequence prove value continuity. One useful quantitative check for the recovery argument is `N_p(t-s)^(1/2)<=M^((1-p)/2)||t-s||_(L^m(mu))`, from Holder in output followed by the conditional norm triangle inequality. Strict convexity/Jensen force any limiting optimal relaxed measure to be the unique deterministic old graph. Its colored measures therefore converge weakly, and Gaussian convolutions locally uniformly.

On a positive limiting slot the Gaussian lower mass bound supplies a common integrable negative-power envelope on source compacts. On a vanishing slot, R tends locally to zero, B tends locally to infinity, and its clipped threshold tends to zero. The matched scalar envelope consequently tends to kv while J tends to zero. This verifies the raw continuation independently of assigning a fictitious positive colored measure. The source's epsilon-mass test gives an improvement of order epsilon^(2-p), so its one-sided first variation is indeed kv. At actual inactive sending support v=0 the material derivative remains zero.

## Raw regularity and actual law

The two scalar formulas for H_p(B,v) match in value and first derivatives at the clipping threshold. Their second derivatives are locally bounded in positive B and bounded native v, at fixed p. Hence the combined raw test has the physical C^(1,1) regularity needed for order sigma<2. The separate pC_s term need not have a stable generator at the interface; the source does not make that split.

The whole raw test is globally bounded by 2+k. Its source-dependent scalar part vanishes off the fixed native supports, and the passive Gaussian term remains globally bounded. Local continuity plus tightness therefore suffices for occupation integrals. On a positive two-cohort band, the displayed mean bound follows exactly from `int s>=3Mw_*/4-M/k>=Mw_*/4`, then Jensen. It uses the new source-feasible law, the actual entrance defect, and fixed p; it does not infer a p-uniform colored mass.

The VSL inactive constraint remains automatic, so the finite-annulus construction still has one scalar native constraint and its actual reference Slater margin. The source uses the original capped raw test in that construction, not a precompleted coefficient or a tag-specific row. The legal lag/annulus passages consequently use the inherited SLO interface with the new bounded, continuous Euler family. All full receiving tails and native source ledgers remain in their original places.

## Boundary of the result

The source proves a new capped optimizer and the sender bound `int pi T<=k int T`. Combined with the exact price-output/base-posterior coupling, both marginal native actions are paid. It does not pay optimized s-curvature by the native-v ledger, imply a bounded raw Lagrange multiplier, or identify a passive-tag optimizer with this source-constrained one. Those distinctions are necessary, and the source retains them. The complete rough current and the unrestricted regularity target remain open.
