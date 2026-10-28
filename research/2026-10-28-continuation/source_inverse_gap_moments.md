# Small inverse moments of actual velocity and spatial gaps

Date: 2026-10-28. Author: /root/l1_quantile.
Status: direct quantitative corollary of the twice-audited PTC theorem.
No coordinate-chain-rule or crossing-time AC conclusion is asserted.

Let beta be the structural PTC exponent, reduced so 0<beta<min(1,sigma).
Fix a base time s and a finite target C_t measurable with respect to
F_s for each deterministic t>s, with a jointly measurable version.
The target may vary arbitrarily with deterministic time. PTC's
conditional velocity estimate gives, for 0<q<beta,

    E[|V_t-C_t|^(-q) | F_s] <= C_q (t-s)^(-q/sigma).   (IGM1)

Indeed write the inverse moment as

    q integral_0^infinity r^(-q-1)
                    P(|V_t-C_t|<r | F_s) dr.

Split at r=(t-s)^(1/sigma), use the PTC power bound below that scale
and the probability bound one above it. The first integral is finite
because q<beta. Since q<sigma, time integration also gives

    E[integral_s^T |V_t-C_t|^(-q)dt | F_s]
        <= C_q (T-s)^(1-q/sigma).                    (IGM2)

Thus the inverse-gap time integral is finite almost surely. This is
a quantitative strengthening of MFC's zero critical-time statement.

For a finite past-known spatial target A_t, the exact focal-clock
position estimate instead gives

    E[|X_t-A_t|^(-q) | F_s]
        <= C_q (t-s)^(-(1+1/sigma)q),    0<q<beta.    (IGM3)

Its time integral from s is finite if, additionally,
q<sigma/(sigma+1). On strips bounded away from s, no additional
restriction beyond q<beta is needed.

An entire independent second actual path may be revealed at s without
changing the first law's compensator. Therefore these estimates also
apply to velocity and spatial gaps between two independent initially
tagged actual paths. Any subsequent bounded path weighting preserves
their unconditional upper bounds by domination. Arbitrary dependent
whole-path couplings do not inherit the same argument.

These bounds pay only a small positive inverse-power moment. They do
not give a uniform lower gap, Lipschitz flow coordinates, a bounded
compression ratio, or absolute continuity of a distinguished crossing
time. In particular they cannot be substituted for the unproved
weighted-pressureless or rank-coordinate chain rules.

Input: source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca; independent audits
e186a2682c2534d91c2c9efce5d7206a1a6d5408 and
42a7a25cae5f99aa48b277d21672b37f973daebf.
