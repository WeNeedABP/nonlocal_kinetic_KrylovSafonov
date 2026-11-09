# Audit: the full-state posterior at stopping times

Date: 2026-11-09 UTC. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/ordinary_posterior_stopping_time_version.md`, Git blob `7490f296ef82a89051d6499fedfb818e1a974ef1`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent full written reconstruction. `/root/receiving_trace` authored the source. `/root` independently checked the stopping-time future-average limit and reconstructed the Bayes-conditioned reverse-supermartingale formula before Section 3 was finalized. This collaboration is disclosed; the review is not formal verification.

VERDICT: **NO_GAP_FOUND in the stated full-phase stopping-time and maximal-estimate scope.**

## Version statement

For fixed S<=T<L, strong Markov continuation gives b^epsilon(S,Z_S)=E[A_epsilon|F_S], where A_epsilon is the future average of the càdlàg posterior B. The identity uses the pathwise almost-everywhere time equality before shifting by S; it does not evaluate an arbitrary marginal version at S+a. Right continuity makes A_n to B_S almost surely. The explicit conditional-DCT proof with D_N=sup_(n>=N)|A_n-B_S| gives almost-sure convergence of conditional expectations, since D_N decreases to zero and is bounded. Thus one deterministic limsup state function works at each fixed stopping time. The null set is allowed to depend on S, as stated.

Compensation over countably many actual cutoff jumps identifies that state function with OPRT's receiving limit. The proof does not require an optional-section theorem or assert values at unencountered artificial states.

## Maximal estimate reconstructed

Under tag zero, for s<t,

    E_0[B_s | G_t]
      = [B_t-E(B_s^2 | G_t)]/(1-B_t)<=B_t.

The numerator follows by first conditioning I on G_s. The denominator vanishes only on a set of zero tag-zero probability. Conditional Jensen gives the inequality. Tag one gives the corresponding statement for 1-B. Each process is therefore a nonnegative supermartingale on the time-reversed finite grid under its respective conditional tag law.

The maximal inequality starts at the terminal physical time T. Multiplying the two conditional estimates by their tag probabilities gives r(T)/a for each tag, because E[(1-I)B_T]=E[I(1-B_T)]=E B_T(1-B_T)=r(T). The zero-mass tag convention is harmless. Exhausting a dense grid and using càdlàg paths gives P(sup|I-B|>=a)<=min(1,2r(T)/a).

Integrating the tail against 2a da, splitting at a=2r(T), gives 4r(T)-4r(T)^2<=4r(T). This is valid since r(T)<=1/4. Together with the version statement it proves the O(D) squared tag error at any fixed actual stopping time, without an age or mesh penalty.

## Scope limitations and revision relation

This is a consequence of the existing physical-risk budget under the common family. It does not improve that budget, transfer a spatial-only decoder to a singular crossing measure, or pay a sum weighted by an unbounded selected-event count. Two different crossing velocities may still have different full-phase traces over the same spatial point.

The final source differs from mathematical version 2 (`d444564019610c59260ca6061ac762069427bf51`) only in its corrected scope header and revision note. Versions 1 and 2 are preserved. The audited mathematical dependency is OPRT version 2, blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`, with root audit `f8ebd377492dce6dd5eddc03628be838bda30ab3`.
