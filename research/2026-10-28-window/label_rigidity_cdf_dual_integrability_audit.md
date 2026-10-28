# Independent audit of the dual-integrability CDF corollary

Date: 2026-10-28. Reviewer: `/root/mixed_current`.
CANDIDATE_VERSION: `label_rigidity_cdf_dual_integrability.md`, frozen
blob `1edbd417abeac611eade66e6152be06ff901b579`.

The reviewer independently reconstructed the complete frozen CBL proof
in `label_rigidity_cdf_binary_label_exclusion_audit.md`. This follow-up
reads the complete CDI candidate and checks each changed integrability
payment, rather than inferring the extension from its title.

VERDICT: **NO_GAP_FOUND** for CDI1--CDI2. This is a sufficient-condition
corollary, not an actual-law density theorem or unrestricted resolution.

For finite dual exponents p,q, the tagged CDF commutator is bounded on
each compact buffer by

    ||rho||_p ||j-j_epsilon||_q
       + ||j||_q ||rho-rho_epsilon||_p.

Both terms tend to zero. For p=infinity,q=1, the first term is paid by
the bounded rho and strong local L1 convergence of j_epsilon. The
second tends to zero by dominated convergence: spatial mollification
converges pointwise almost everywhere, rho_epsilon is bounded on a
slightly larger compact buffer, and |j| is integrable. A subsequence
argument also suffices for the integrated identity. This does not
require strong L-infinity approximation.

In the actual rank-path chain rule, restricting only for estimates to
the event sup|V|<=B introduces the additional error

    B int rho |rho-rho_epsilon|.

Since p>=2, local Lp supplies the necessary local L2 convergence and
product bound. The other path error is int rho |j-j_epsilon| and uses
the same duality as above. The candidate therefore retains every
integrability input of CBL; its subsequent absolutely continuous rank,
fixed tagged rank law, null-image, quantile and martingale steps need
no additional exponent change.

For CDI2, the velocity-weighted occupation is absolutely continuous
with respect to the mass occupation, so P_m is a legitimate density.
Conditional Holder gives |j|^m<=rho^(m-1) P_m. Raising this to q/m and
applying Holder with exponents m/(m-q) and m/q yields exactly

    int |j|^q <= (int rho^[q(m-1)/(m-q)])^[(m-q)/m]
                    (int P_m)^[q/m].

With q=p/(p-1), the condition q(m-1)/(m-q)<=p is equivalent to
m>=(p-1)/(p-2). This threshold is strictly larger than q, as required
by the Holder step. Thus any p>2 plus a sufficiently high finite
velocity moment supplies the dual current integrability. Bounded-jump
laws with compact initial data have these finite moments.

No endpoint claim for rho in L2 alone is inferred. The required finite
moment order diverges as p decreases to 2, and neither CDI nor CBL
establishes the stated spatial density hypothesis for a general stable
LSP failure law. No repair requested.
