# Root audit: actual first-source output comparison

Date: 2026-11-13 UTC. Auditor: /root.
Exact source: BUI v1 bd07ccdd709b262bd5ed291d092da4fb573a9204,
notes/actual_first_source_output_uniform_absolute_continuity.md.

**Verdict: NO_GAP_FOUND in the fixed-floor conservative first-source scope.**
I read the full source and reconstructed its three-region comparison against HBA/JBP's actual conservative population and BTR-U v2's full-source moment argument. This is written verification, not formal verification.

## 1. The population hypotheses are actual and necessary

After each genuine retained first birth, the original HBA/JBP cohort continues under the full conservative row. Its mass therefore satisfies m'=B_t(1), with m initially zero and m nondecreasing. True exits are not silently removed from this observed population.

The uniform upper small phase moment holds throughout the whole time strip: the pre-source original path has its structural maximal beta moment; a first selected event has multiplicity at most one; the actual product receiver has the same allowed small moment; and conditional original continuation has the uniform stable maximal estimate. Only the positive LOWER mass in the earlier BTR-U compact-mass statement required a buffer after the entire source strip. The upper moment does not.

The actual finite product channel has bounded total first-event intensity: its original product half has rate g_S(v), and the even completion has bounded finite rate. Thus B_t(1)<=C. This direct finite-channel argument is sufficient; no classification of all its marks as large jumps is needed. BUI correctly retains this per-time rate hypothesis.

## 2. Three-region proof

For times m(t)<delta, absolute continuity and monotonicity give int B_t(1)dt<=delta. Endpoint weights are at most one, so the actual source-output contribution is at most a fixed multiple of delta, including bounded horizon multiplicity.

For times m(t)>=delta, the uniform beta moment gives a phase compact carrying at least delta/2 mass. On that compact and any fixed output compact, g, h, rho and the positive Gaussian have a positive common lower bound, uniformly for bounded tau. Hence the CURRENT output density is bounded below by c_(epsilon,R,delta)>0. The BIRTH output density is bounded above by C_epsilon B_t(1)<=C_epsilon. Its compact integral against any 0<=E<=1 is therefore at most C_(epsilon,R,delta)int pE.

The two source-output tail estimates use the exact original weights. A large F is paid by sup h(F). A large D=V-Y forces either large V, paid by sup g(V), or large independent Y, paid by its fixed tail. Integrating the genuine finite source mass gives a common tail modulus omega(R) tending to zero. No source density or high source moment is required for this part.

Combining the regions gives exactly
\[
 \int b_O E\le C\delta+\omega(R)+C_{\epsilon,R,\delta}\int pE.
\]
Taking the small-current-error limit first at fixed epsilon,R,delta, then letting R increase and delta decrease, proves the stated uniform absolute continuity. The argument covers every bounded measurable E, including native-dependent current-output conditional errors.

## 3. Posterior time-source consequence

For the immutable binary posterior the source quotient term is
(b_1-u b_O)/p. Since 0<=b_1<=b_O and 0<=u<=1, its numerator has absolute value at most b_O. Multiplying by pE and integrating reduces its error to the comparison just proved.

This is exactly the changed-prior term that PRC-T leaves separate. It does not identify the source posterior with the current posterior. For a bounded nonbinary target, only its source moment has the same domination; no conclusion about its other time-derivative contributions is implied.

Combined with PRC-T's finite-mark relative-Lp and full-tail L1 split, BUI gives qualitative vanishing of the binary posterior time-score paired with any bounded current-prior error whose integral vanishes, on the FULL first-source strip at fixed observation width. This statement controls the extra time-score term. A complete time-dependent weak product identity still needs its own justified approximation and endpoint/source bookkeeping, as the source explicitly states.

## 4. Scope

Monotone cumulative mass, bounded source rate, current small phase moments and fixed positive observation width are essential. This proof is not asserted for killed or recent normalized populations, impulsive births, vanishing-width uniform estimates, or arbitrary nonbinary time scores.

It does not provide an absolute transport-variation bound for barU, a favorable sign of the physical coefficient covariance, or the structural risk clock required by PRC-C. The original target remains unresolved.
