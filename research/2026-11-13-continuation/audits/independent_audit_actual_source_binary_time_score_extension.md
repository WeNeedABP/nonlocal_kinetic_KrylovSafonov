# Independent audit addendum: actual-source extension of binary posterior time scores

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Audited source: PRC-T v2, notes/postsource_posterior_time_scores_and_uniform_integrability.md, exact Git blob 01d865c78150257734c8a7e86da6659aef12fd56.
New scope: Section 6 and its binding to BUI v1, bd07ccdd709b262bd5ed291d092da4fb573a9204.
Verdict: **NO_GAP_FOUND in the stated actual-first-source binary-posterior scope.**

The independent PRC-T v1 audit 84deab47d369936422ebb7f783aa0be5031f3807 remains frozen and applies to the unchanged physical finite-mark/L1-tail argument. I read the complete exact v2 source and complete BUI v1 source for this addendum.

## Source comparison and parameter order

BUI uses precisely the original conservative HBA/JBP first-source population. Its total mass is the absolutely continuous, nondecreasing cumulative birth mass. Therefore the birth mass deposited while the current mass is below delta is at most delta.

On the complementary times, the uniform upper phase moment puts at least delta/2 of current mass in a fixed parent compact. At fixed positive epsilon and bounded tau, the strictly positive actual observation kernel has a positive minimum on this parent compact and every chosen output compact. This gives the lower bound on the current output density. The actual first-product source rate is bounded: its original product half has rate proportional to the bounded Student ground, and the first-event selection only decreases that rate. The kernel upper bound then gives a uniform birth-output density upper bound.

Finally the actual endpoint weights suppress large F and V, and the independent receiver tail suppresses large Y. Since |D|>R implies |V|>R/2 or |Y|>R/2, the source-output tail estimate is correct without assuming a source phase density. These three regions give exactly BUI10 and hence PCT6.

The source quotient numerator satisfies |b_1-u b_O|<=b_O. Adding its error product to the already-audited physical PCT4 proves PCT7. The stated order, native error to zero with epsilon,R,K,delta fixed and only then R,K to infinity and delta to zero, is correct. This is qualitative and does not supply a uniform vanishing-epsilon rate.

## Local time legality

At fixed epsilon and bounded tau, the actual kernel and its first two physical velocity derivatives are uniformly bounded in parent phase and output. Paired small marks therefore have a uniformly bounded generator action by the finite second small-mark moment. The complete original large-mark tail has finite mass and the bounded kernel controls both endpoints. Consequently the output density's physical time derivative is bounded by C_epsilon times current mass. Bounded birth intensity gives the same absolute bound for its source derivative.

Thus the density versions are locally Lipschitz in time. On an output compact and the interval where cumulative mass is at least delta, BUI's positive denominator lower bound gives local time Lipschitz regularity for the quotient. Its output smoothness follows by differentiating the fixed-floor smooth observation kernel. Ordinary local time/output approximation is therefore legitimate on this localized region.

The small-cumulative-mass and output-tail regions still require PCT7/BUI10 when localization is removed. The source correctly retains these steps and makes no endpoint cancellation claim.

## Scope

The extension concerns the immutable binary posterior of this actual conservative bounded-rate first-source family. It is not asserted for arbitrary impulsive sources, dying recent populations, or a changing normalized prior. The full physical covariance remains unsigned. The source's separate caution about a time-dependent harmonic target is correct for what PRC-T itself proves.
