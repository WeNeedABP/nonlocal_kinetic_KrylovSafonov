# Whole audit of the full-law quadratic pair budget

Date: 2026-10-25. Reviewer: `/root/signed_flux`.
Candidate: `full_law_quadratic_dispersion_20261025.md`, FQD1–FQD3.
Frozen source: `a4dfb1236e3784b4e6f1b57e54dead2ae9d3c750`.
Verdict: **NO_GAP_FOUND in the stated actual-process and stopped-law scope.**

The pair test Theta_delta(X-Y)(V-W) has transport derivative exactly
phi_delta(X-Y)(V-W)^2. Its velocity generator is zero: small-jump linear
terms cancel under the stipulated compensation, and the large first moment
is absolutely integrable for sigma>1. No second moment enters this step.

For q strictly between one and sigma, the centered Lyapunov split gives a
uniformly bounded generator of (1+|v|^2)^(q/2). Stopped Dynkin controls its
expectation at all bounded stops, including velocity-exit overshoots. That
higher-than-first moment makes the endpoint pair test uniformly integrable.
After any further spatial/test cutoff required for a smooth but not globally
bounded phi_delta, continuity on stopped compact regions justifies Dynkin.
The nonnegative transport integrals increase as the velocity localization is
removed, while the endpoint terms converge in expectation. This proves the
exact identity and the C(1+T) bound. Only |Theta_delta|<=1/2 is used, so the
constant is independent of the spatial profile shape.

Independent copies stopped at the first killing have product surviving law
at deterministic times. Thus the full-law estimate gives FQD3 with the same
stopping convention. It does not supply a full lower bound for a truncated
retained kernel or remove the separate boundary-loss source in weighted
center equations. The source correctly keeps those distinctions.

The reviewer had previously audited the concave odd-power pair identity and
its slab-inverse-moment closure. During this review the reviewer also derived
a separate convex odd-power extension giving moments above two; it is not
used to validate this simpler quadratic argument. No projected occupation
or target estimate is included in the verdict.
