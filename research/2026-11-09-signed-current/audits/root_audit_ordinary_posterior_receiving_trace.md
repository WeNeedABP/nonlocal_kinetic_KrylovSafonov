# Audit: ordinary physical posterior on actual receiving measures

Date: 2026-11-09 UTC. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/ordinary_posterior_cadlag_receiving_trace.md`, Git blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction. `/root/receiving_trace` authored the candidate; `/root` read the full frozen proof and reconstructed its filtration, stopping-time, compensation and limit arguments. The reviewer also read the exact target, HPI, FOS and CBRF inputs in their stated scopes. This is not formal verification or external expert certification.

VERDICT: **NO_GAP_FOUND in the stated auxiliary theorem.**

## Scope checked and not checked

Checked: for a common pointwise strong Markov family independent of the immutable tag conditional on the initial phase, with the stated stable upper jump-compensator bound, the ordinary physical posterior has a canonical future-averaged receiving extension. Its full actual jump energy is bounded by the physical Bayes-risk increase. The same construction pays the true source birth gap and the additional birth-to-ordinary-trace refit, including multiple disjoint channels and terminal limits of nonnegative integrals.

Not checked here: construction of the FPR/FSA Hunt family itself, the entire preceding native reduction, copied-observation transfer, uniform spatial communication, or the target Hölder estimate. The strong Markov/actual compensator assumptions are hypotheses of this theorem; their use in a new law requires a separate check. The native O(alpha) application uses the already stated FOS fidelity bound and the elementary least-squares comparison with its actual field.

## Most fragile step reconstructed: the receiving value at a random jump

The initially chosen posterior b(t,z) is only an ordinary-marginal almost-everywhere version. It cannot be evaluated at a receiving point by fiat. The candidate avoids that error as follows.

1. For deterministic t, common future conditional independence gives B_t=E[I | sigma(Z_s:s>=t)]. These are reverse conditional expectations. Their squared differences telescope exactly into r(t)-r(s).
2. The time direction in regularization is correct. Càdlàg phase paths imply sigma(Z_s:s>=t)=join_(s>t) sigma(Z_u:u>=s), after completion. Thus the reverse posterior is right continuous in L2 at deterministic times. The finite-grid martingale crossing inequality, applied after reversing grid order, supplies one-sided path limits. Taking physical right limits gives a càdlàg modification, adapted to the completed right-continuous forward filtration. It is not necessary to assert that an arbitrary original Borel version is already càdlàg.
3. Equality between this modification and b(t,Z_t) holds dt dP-almost everywhere. Consequently their time integrals agree pathwise on every translated interval [S,S+epsilon], including random S. This justifies the second equality in OPRT13; direct substitution of a deterministic-time null set at S+a would not.
4. Common strong Markov continuation identifies the future average b^epsilon(S,Z_S) with the conditional expectation of that time integral. Right continuity of B and conditional Jensen show convergence to B_S at every actual stopping time. Summing over jumps |Delta V|>delta is legitimate because their expected number is finite and the integrands are bounded.
5. Compensation then makes b^epsilon Cauchy on each finite receiving measure. A summably weighted finite mixture of those measures, together with ordinary occupation, produces one Borel trace. Extending b^epsilon by zero on its terminal layer makes this construction globally defined; each fixed prefix is unaffected for sufficiently small epsilon.
6. On incoming points, B_(t-)=b(t,Z_(t-)) dt dP-almost everywhere. Both sides are predictable. The bounded finite-cutoff jump rate allows predictable compensation to transfer this equality to actual incoming jump values. No ordinary-to-receiving absolute continuity is used.

These steps identify the compensated trace square with the sum of actual posterior jump squares. The identification is on the actual unchanged law, not an auxiliary receiving process.

## Energy and limits

For a càdlàg scalar function, any finite collection of jumps is captured by sufficiently fine deterministic partitions. The partition increments containing those jumps converge to the jumps, including the convention that a jump at a partition node belongs to its preceding interval. Nonnegativity, then the supremum over finite collections, yields the pathwise liminf bound for the total jump-square sum. Fatou and the exact deterministic-partition identity prove OPRT11 without assuming that B is a forward semimartingale or has only jump variation.

The cutoff |w|>delta can then be removed by monotone convergence. The argument does not require the pushforward of the infinite jump intensity to be sigma-finite as an unmarked receiving-state measure: the weighted finite-measure construction has the common null sets of all finite cutoffs. The terminal T up to L passage also uses nonnegative monotonicity and r(T)<=r(L), not an infinite-clock likelihood limit.

## Birth-refit identity reconstructed

Under the genuine birth joint measure mu_t(dz)G_t(z,dz'), the conditional expectation of the incoming ordinary posterior b(t,z), given z', is the new birth posterior beta_t(z'). Orthogonal projection therefore gives

    E_birth (b_in-b_trace,out)^2
      = E_birth (b_in-beta_out)^2
          + E_birth (beta_out-b_trace,out)^2.

The first square is exactly the increase of binary Bayes risk under G_t. Multiplication by its true channel rate and domination by the full actual jump measure proves OPRT22. This pays the receiving-refit term omitted by UBG's original conclusion. It does not identify beta with the trace or multiply either native-field baseline by an infinite source clock.

## Corrections and limitations retained

The author's first frozen version omitted a terminal-layer convention for b^epsilon. The reviewed revision adds it and clarifies that uniqueness is uniqueness of the constructed future-average limit, not uniqueness among all functions satisfying only the displayed energy inequality. Version 1 is preserved in `../versions/ordinary_posterior_cadlag_receiving_trace_v1.md`.

No remaining material issue was found in the reviewed auxiliary scope. A copied posterior conditions on a different observation; substituting it for b^tr would need a new argument. The full target remains unresolved.

## Exact supporting versions inspected

- HPI: `research/2026-11-08-endpoint-communication/notes/common_hunt_physical_information_and_source_clock_dissipation.md`, blob `4b634b0f797637932076ec6346b7230dd28641f6`.
- FOS: `research/2026-11-08-endpoint-communication/notes/fixed_common_hunt_input_for_student_ledger.md`, blob `e59fbe5b3beaa2ae2de2892eb043fef18a75efb7`.
- CBRF: `research/2026-11-08-endpoint-communication/notes/native_clipped_curvature_and_relative_birth_refit.md`, blob `6f50d7b5b3974bedba713b407994f87787f7adf0`.

The conditional-independence and least-squares facts needed for OPRT are re-proved in the reviewed source; FPR/FSA realization remains a separately imported premise.
