# Root reconstruction of the directional Fourier estimate

Date: 2026-10-28. Reviewer: /root.
Verdict: NO_GAP_FOUND in GFD1--6. Core proof reviewed before the
observed 21:26:06 UTC clock check; independent-copy and localization
additions subsequently read in full, subject to
the separately audited actual-law PTC estimate. No density conclusion.

The cutoff test is bounded and has bounded first and second velocity
derivatives. Its apparently unbounded transport derivative cancels
exactly: (tau+xi.v)q_delta(v)=phi(v)(1-rho)/(i). Thus localization of
the actual semimartingale identity requires no first velocity moment.
For the jump martingale, boundedness and the bounded derivative give
finite quadratic jump integral on the finite time interval; the usual
localized identity passes with an integrable bounded drift.

For R=|xi| and delta<=1, the centered second-difference estimate split
at delta is precisely C R^-1 delta^(-1-sigma). Product derivatives of
phi produce only lower powers of delta and are absorbed. This estimate
is independent of the resonance center -tau/R, the direction xi/R,
and every actual base argument of the coefficient.

Projection of the actual velocity jump density along a deterministic
unit direction has one-dimensional stable bounds, by integration in
the orthogonal increment variables. Initial-event conditioning
preserves those predictable bounds. PTC therefore bounds the resonant
contribution by C_a delta^beta uniformly on the support of g. The
g' contribution is at most C R^-1 delta^-1 ||g'||_1. Optimization
delta=R^(-1/(1+sigma+beta)) gives the stated exponent without a hidden
time-frequency restriction.

Two independent copies have difference velocity with the sum of their
even stable compensators in the product filtration. Simultaneous jumps
are absent because each jump-time compensator is diffuse and the copies
are independent. Applying the same theorem gives the nonnegative
time-averaged squared-characteristic bound. A compact velocity weight
pays the additional v.grad(zeta) term for a compact spatial cutoff.
These additions require no new coefficient regularity or moments.

The proof controls one spacetime Fourier coefficient at a time. It
does not sum those coefficients in an Lp multiplier norm, and it does
not turn the global velocity-slab bound into one conditional on the
sampled position. Both distinctions in GFD6 are necessary.
