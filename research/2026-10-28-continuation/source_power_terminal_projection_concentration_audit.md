# Independent audit of terminal projection power concentration

Date: 2026-10-28. Auditor: /root/audit_new.
Verdict: **NO_GAP_FOUND** in the stated auxiliary theorem.

Audited source: `source_power_terminal_projection_concentration.md`,
Git blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
The complete FCR source was read, particularly its selected original
jump construction in FCR2, at Git blob
`775a04e4550b65c10e010bb23cd901c08bf592b7`.

1. FCR2 genuinely gives the uniform endpoint escape used here, not only
   a nonatom conclusion. At scale A=delta^(1/sigma), the selected jump
   points away from the past-measurable target. Its magnitude in that
   direction is at least (1-eta)A, and the retained residual displacement
   is at most A/4. Taking eta<1/8 gives distance at least5A/8. The
   suppression likelihood is bounded independently of delta. Under
   that change of law the selected marked channel retains its
   deterministic compensator, while conditional Doob controls the
   small residual. A union bound, not conditional independence from the
   residual, pays the positive probability. With delta=2^sigma r^sigma,
   the distance is at least5r/4, strictly outside the closed target ball.

2. The maximal tail bound is valid for every0<sigma<2. Split at a
   constant multiple of the target displacement; the larger jumps have
   bounded conditional probability C delta u^(-sigma), and the smaller
   compensated martingale has conditional bracket at most
   C delta u^(2-sigma). Evenness eliminates every intervening truncation
   drift. No first moment of the unsuppressed large jumps is required.

3. In the concentration recursion, the near event pays q times its
   original past probability. On the j-th annulus the conditional
   increment probability is at most D R^(-sigma)2^(-j sigma); multiplying
   by that annulus's past probability and bounding it by the enclosing
   ball gives exactly PTC3.1. There is no product of two unrelated
   unconditional bounds and no transition-density assumption.

4. The parameter selection works: choose R so F(0)<1, then a small
   0<beta<sigma with F(beta)<1. The annular series has ratio
   2^(beta-sigma)<1. If x=r/t^(1/sigma)<x0, then delta<t/2; every new
   ratio r'/(t-delta)^(1/sigma) is at least R x. It therefore belongs to
   a previously treated band, simultaneously for all physical times.
   The factor2^(beta/sigma) in F pays the only time-denominator change.
   This is a finite induction for each positive x, including all band
   endpoints by the displayed half-open convention.

5. The conditional versions use the same original characteristics
   after the base time, with uniform constants. The deterministic-clock
   focal transform has exact differential dY=g dot dV. Projection of
   the even d-dimensional row yields scalar bounds proportional to
   |g|^sigma, and symmetric truncation contributes zero drift. The
   affine vector g vanishes at most once, so its cumulative clock is
   strictly increasing and the inverse change introduces no exceptional
   clock mass. The arbitrary starting scalar value is allowed by PTC1.

6. For normalized (a,b) and terminal time in a compact subset of
   (0,T], the clock integral is a continuous positive function on a
   compact parameter set. Its positive minimum supplies the asserted
   uniformity. Layer-cake integration of the power small-ball bound
   gives finite q-energy for0<q<beta. None of these steps yields a
   density, exponent at least one, or fixed-time phase energy above one.

The theorem strengthens the actual-law information available at every
terminal time and is compatible with the audited singular marginal
examples. It does not resolve the general kinetic Holder estimate.
