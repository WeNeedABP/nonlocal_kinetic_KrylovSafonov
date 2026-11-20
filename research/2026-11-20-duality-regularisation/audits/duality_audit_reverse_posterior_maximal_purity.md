# Independent audit: reverse-posterior maximal purity

Date: 20 November 2026. Reviewer: `/root/duality_bridge`.
Candidate: RPM34,
`notes/challenge_reverse_posterior_maximal_purity.md`,
exact blob **e2c24c08d7a5e996af1e269950dd0b558e1277e8**.
Verdict: **NO_GAP_FOUND for the actual raw posterior on the declared
common state-only Markov continuation.** No optional-version or
noisy-observer extension is certified.

The entire candidate was read. Its exact RPR source
**8b5104804d244ab94f9702aa14a9b06238b33dad** was independently
developed here; the cited GST, corrected UNW and TDP versions have
also been read in full.

## Reconstruction

1. Given Z_t, the future path of the frozen common Markov row is
   conditionally independent of the immutable entrance label. Thus
   E[I|sigma(Z_u:t<=u<=T)]=r_t(Z_t). The fact that the row was
   previously found through a deterministic marginal fixed point
   does not change this Markov statement after it is frozen.

2. On each deterministic finite time grid the future sigma-fields
   form an increasing filtration in the reverse order. Its centred
   martingale has squared terminal increment Q(T)-Q(t0), because
   E r_t^2=E I-Q(t). Doob's L2 constant 4 and the elementary
   two-square inequality give the stated bound
   8[Q(T)-Q(t0)]+2Q(T)<=10Q(T). The proof even permits a nonzero
   initial raw risk; no unsupported identification of I with an
   intermediate posterior is needed.

3. Independent uniform sample times legitimately produce the
   physical-time essential supremum. Conditional on any finite
   sampled grid, the same deterministic-grid bound applies.
   Conditional on the original path, independent uniform sampling
   recovers the essential supremum of its jointly measurable time
   function. Monotone convergence therefore proves P6 without
   assuming continuity or a stopping-time version of r_t(Z_t).

4. The function x(1-x) is concave and nonnegative on [0,1]. Applied
   to the reverse martingale it gives a nonnegative supermartingale.
   Its finite first-threshold stop and optional sampling give
   P(max ambiguity>=eta)<=Q(T)/eta. The same random-grid passage
   gives the stated essential-time ambiguity bound. The separate
   squared-fidelity bound is needed for near-complete colour flips
   and correctly retains its epsilon^(-2) price.

5. GST supplies only occupation fidelity, but raw Q is actually
   nondecreasing. Hence the shorter-horizon bound follows by
   integrating Q on the remaining resource interval. This justifies
   P10 on the same conservative state-only continuation after the
   real j-first exit passage. It imports no W square-work or
   pointwise height estimate.

6. The deletion estimate is applied only to a complete bounded
   physical-time current. Its pathwise envelope is C log(H/e) for
   the full positive-age quadratic current: the paired test Hessian
   bounds handle small marks and bounded tests handle large marks.
   A true residual tail instead has the stated kappa^(-sigma) factor.
   Multiplying by the bad-history probability is legitimate for
   this already defined path integral. It does not justify inserting
   that future event into a compensator, a separate source identity,
   or the actual feedback constraint.

At fixed kappa and fixed epsilon, Q(T1)=O(alpha) together with
alpha*m_alpha tending to zero makes the stated bad-history price
vanish. Any varying kappa, ambiguity threshold, or source allowance
must retain its displayed quantitative factors. The candidate
correctly excludes a generic noisy posterior and a continuation
with an unobserved history flag, and it does not assign values at
arbitrary stopping times from an essential-time statement alone.
