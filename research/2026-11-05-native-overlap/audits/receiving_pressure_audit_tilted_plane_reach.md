# Independent audit of the tilted-minimum plane reach statement

Date: 2026-11-05. Reviewer: `/root/receiving_pressure`.

CANDIDATE_VERSION:
`../notes/native_overlap_tilted_minimum_plane_reach.md`, Git blob
`c2c8f6fcfd2c1589c04d11c57516c2b1be2f6f77`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete written independent
reconstruction of the constrained minimum argument, full stable
integral, essential-source passage, and fixed parameter order.
No numerical or formal verification is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: one finite native phase on a prescribed
spatial plane at some time, assuming the stated actual receiving seed.
Neither a full receiving-fiber trace at the hitting time nor synchronized
two-color overlap is claimed or checked.

VERDICT: **NO_GAP_FOUND in this stated auxiliary scope.**

## 1. Confinement and the interior identities

Positivity makes every term of the constrained objective nonnegative
on `x dot e>=a`. Its sublevel below `H+1` is contained in a single
fixed native coercivity compact. Restricting the minimization there
first therefore makes its value locally Lipschitz for each finite
classical index, and agrees with the global constrained minimum
whenever the value is below the threshold.

At value at most `H`, the choice `b=16H/R^2` implies
`|v-c_j|<=R/4`. Together with `|c_j+Re|<=R/8`, it actually gives
`v dot e<=-5R/8`; the displayed weaker bound `-R/2` is valid.
At a spatially interior minimum, `grad_x h_j=-Ae`. The time-envelope
derivative identity holds at every minimizing phase whenever the
minimum is differentiable. Thus the transport term is
`m_j'-A v dot e`, with the sign used in TPR9.

## 2. Full original collision and essential source

Comparison with both same-fiber velocity translates gives
`delta_q^2 h_j>=-2b|q|^2`; positivity independently gives
`delta_q^2 h_j>=-2h_j(source)`. Increment evenness and the upper
ellipticity bound therefore give exactly

    L h_j>=-Lambda int min(b|q|^2,h_j(source))nu(dq).

Splitting the radial integral at `sqrt(h_j/b)` gives the coefficient
`|S^(d-1)|[1/(2-sigma)+1/sigma]` multiplying
`b^(sigma/2)h_j^(1-sigma/2)`. Both ends converge for `0<sigma<2`.
Replacing `h_j` by `H` and inserting `b=16H/R^2` leaves precisely
`C_1 H R^(-sigma)`; no extra power of `H` remains.

For an essential source cap, the candidate correctly passes only a
fixed-radius Pucci expression. The exterior lower bound at nearby
equation points is `-Lambda h_j(source)nu(|q|>Q)`. Choosing
`Q>=sqrt(H/b)` makes this the same admissible constant branch as
the full radial estimate outside `Q`. Continuity on the classical
source/finite-receiver compact passes that expression to the
interior minimizing source. No value of the measurable row at a
null contact set, derivative of a row, or continuity of a Borel
receiving exterior is used.

## 3. Parameter order and forced boundary contact

Choose `R` from TPR10 before acquiring its finite incoming receiver
bound `K`. Then choose `A` by TPR11. The terms in the interior
minimum inequality satisfy

    G+epsilon_j+C_1 K R^(-sigma)<=A R/8,
    C_1 A D R^(-sigma)<=A R/8.

The second bound follows from `R^(1+sigma)>=8C_1(D+1)` and does
not involve the size of the subsequently acquired `K`. Together
with the favorable transport term `-AR/2`, they give
`m_j'<=-AR/4` while the minimum is interior and below `H`.

The initial receiver margin gives `m_j(0)<=H-1`. Before the first
boundary minimum the strictly negative derivative prevents a first
crossing above `H`. If no boundary minimum occurred on the full
interval, integration and `A>=K` would give

    m_j(tau)<=H-AR tau/4
             <=A(D+1)-2A(D+1)<0,

contrary to positivity. The fixed-compact continuity argument also
makes the set of admissible boundary-contact times closed, so no
unattained first time is being inserted.

## 4. Limit and proper scope

The plane is closed, all source phases lie in the preselected
coercivity compact, and their heights are at most the SAME finite
`H`. Subsequence compactness and the already fixed joint epigraph
lower bound therefore give a finite limiting phase on the plane.
The receiving radius, `K`, `A`, `b`, and `H` were all fixed before
the native limit. Index-dependent initial times cause no issue
after translation, because the bounds hold on one common buffered
strip and their compact times can be extracted.

A constrained boundary contact is not automatically a full spacetime
lower contact. The candidate preserves this limitation, as well as
the unsynchronized hitting times of two colors. It excludes PWS's
persistent infinite wall in the actual native class, but does not
settle the receiving trace at an isolated crossing.

ISSUES: no material gap found in the frozen candidate.
