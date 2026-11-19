# Independent audit of CBO32: the actual causal baseline and its bridge source

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate read completely: `notes/native_causal_baseline_observer_and_bridge_source.md`, final blob **4521078e76cea3c694e0b62808872d4efd39381a**. The ODP32 actual baseline construction and ETO32/ERK32 observer identities were previously read completely and independently audited in this window. This audit reconstructs the path and filtration calculation rather than treating an observer convolution as a new source law.

**Verdict: NO_GAP_FOUND in the stated actual-path representation and exact bridge-source identity. No terminal-predictor domination or target closure follows.**

## Checks

1. Deterministic thinning of the existing additive constant lower row into beta and its complement preserves the original finite-interlacing physical law. Future beta increments are independent of the original source filtration even though accepted residual proposal rates depend on the actual past state. For `h=T-t`, shearing the future terminal-coordinate increment by `R_h` gives exactly the m=0 ETO measure: the future increment born at time `t+u` has slope `-u` and cap `c(h-u)^(1/sigma)`. The stated substitution recovers the complete causal observer, with all small marks retained.

2. The physical forecast has zero continuous transport derivative and jump `(h w,w)`. The same beta jump is subtracted from the remaining future increment, so cancellation in the observation is a pathwise identity. It does not make the residual coefficient a function of that observation. The velocity reflection specified in the final candidate preserves the actual original position and receiving fibers.

3. Conditioning on the terminal beta increment gives the positive density ratio `J(f-D_h w)/J(f)` for its predictable jump compensator. Independent residual driving noises retain their original laws under this conditioning, with their same state-dependent predictable rules. The generator correction is the full first difference multiplied by `beta(r-1)`: the small-mark drift induced by changing the compensator is thereby retained. On a localized conditioning/state compact, this product is quadratic at zero and integrable for all sigma below two. Positive age and exponential tempering justify the full outer integrals.

4. Averaging that correction against the SAME output loss and changing `f` to `f+D_h w` gives `delta_w g` times `delta_w A`. There is no half factor: this is the complete product-rule remainder. With only bounded output loss, the absolute averaged small-mark integral is still controlled by `|delta_w g|` times the L1 translation modulus of the positive-age kernel, hence by `C|w|^2` locally at the sender. Thus global derivatives of the optimized output loss are not silently assumed. The final version correctly uses the kernel's L1 derivatives to control the bounded backprojection.

5. Omitting the output weight makes the averaged correction zero, but this does not make its same-output correlation vanish. Revealing the future baseline also changes the information: at the initial time, the observation together with the revealed terminal baseline recovers the deterministic birth anchor. Neither the current-state posterior nor its varying output loss has been identified with a conditional expectation of one fixed terminal loss on the original source filtration.

## Remaining obligation

An actual-history estimate must pay the exact `Gamma_beta(g,A)` term, or prove a terminal-predictor comparison which retains this bridge correction. The audit does not infer such an estimate from causal noise realization, zero unconditional mean, or baseline-jump cancellation.
