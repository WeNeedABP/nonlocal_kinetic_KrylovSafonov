# Root audit: geometric-clock genuine retries

Date: 18 November 2026. Reviewer: `/root`.

**CANDIDATE_VERSION:** GLR31 v1, `notes/communication_geometric_clock_lyapunov_retry.md`, blob `8de2b9001d96e8e82d6328403cdba1079d772ecd`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** separate-agent written reconstruction after reading the full candidate and the complete DRS30 source, blob `eeb1c8c3e478c25bdba8483f2faed0f543e1c34a`. This is ordinary mathematical scrutiny, not formal verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** the conditional stable maximal moment, normalized Foster estimate, scalar common-intercept offer, measurable own stopping/retention, equal-mass survivor recursion, and finite-horizon polynomial bound. No common-clock phase overlap, joint-filtration compensator, recursive synchronization, or unrestricted Holder conclusion is certified.

**VERDICT: NO_GAP_FOUND for the stated auxiliary actual-law theorem.**

## Fragile interfaces reconstructed

For r<min(1,sigma), integrate the actual conditional tail bound min(1,C h a^(-sigma)) to obtain the r moment C h^(r/sigma). In the common Galilean chart, the transition from t to 2t is triangular: velocity contracts by 2^(-1/sigma), and position contracts by 2^(-1-1/sigma) while receiving one multiple of the old normalized velocity. Subadditivity of the r power and a sufficiently large velocity weight c give E(Psi_(2t)|F_t)<=a Psi_t+C_0, with a<1. There is no first-moment assumption on the velocity.

I also reconstructed the scalar offer rather than relying on its name. For each quiet path and a receiving velocity c sufficiently above its velocity range, s -> X_s-(s-t)c is strictly decreasing and bi-Lipschitz. Its image contains a common interval of length comparable to ct, and the time pushforward density on that interval is at least 1/(2c). The original landing density dominates a constant times lambda c^(-1-sigma). Multiplying by the quiet mass and integrating over a c shell gives a common stopped-record submeasure of mass p_R u. First-point compensation is applied before restricting the positive sender integrand to the whole-stage quiet event. A real selected receipt would itself violate quietness, so that event cannot be interpreted as its conditional future; the source explicitly avoids that error.

Radon--Nikodym thinning is a function of the actual observed record and a fresh independent coin. Thus acceptance is measurable at the own first receipt. Only the unmatched paths are continued to the next deterministic boundary. Although the final joining of records need not be coadapted, no joint compensator is used. All subsequent moment bounds concern original marginal conditional continuations and positive restrictions of their endpoint laws.

At stage start, each compact survivor part has mass at least delta-S/R. Choosing an equal part and a common accepted mass p(delta-S/R)_+ gives delta' <= (1-p)delta+(p/R)S. Dropping accepted paths from a nonnegative endpoint moment gives S' <= aS+2C_0 delta. With C_1>=max(2C_0,1), R>=4C_1/(1-a), p<=1-a and eta=p/(2C_1), direct coefficient comparison proves

    delta' + eta S' <= (1-p/2)(delta+eta S).

R is fixed before the possibly very small p_R is chosen; eta may depend on that p. This order is noncircular and gives a strictly positive exponent, although no useful numerical lower bound on it is claimed.

The initial kinetic ball of radius epsilon has a uniformly bounded normalized r moment at t_0=epsilon^sigma. There are floor(log_2(ell/t_0)) full stages before ell. The accepted histories are disjoint across stages, and their common-label joinings sum without reusing stopped marginal mass. The displayed polynomial rate and weighted unmatched-moment estimate follow.

## Scope that must remain explicit

The common label is (X_T-TV_T,V_T), with two possibly different true times. Advancing the earlier record generally introduces noise of scale |T_1-T_0|^(1/sigma). The theorem gives no mechanism to make this smaller than the scale needed for a subsequent high-success shorter-lag application. Nor does a unit-separated sharp pair satisfy its small-initial-ball premise at a fixed small absolute lag.

The conditional modulus estimate follows by optional sampling only after a uniform material-time modulus is supplied independently. It is not an independent proof of that modulus. A later lag-moment addendum, if written, needs its own frozen review and is not included in this candidate hash.
