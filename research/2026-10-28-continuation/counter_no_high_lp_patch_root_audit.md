# Root audit of the high-Lp patch obstruction and its smooth start

Date: 2026-10-28. Reviewer: /root.
FROZEN_HLP_SOURCE_GIT_BLOB: 448a25a6f758a90e2b65e20e5d66d95ed338e542
FROZEN_HLS_SOURCE_GIT_BLOB: ef6e812718d24144ccf55dd2c7dd389838b408bc
VERDICT: NO_GAP_FOUND in the stated auxiliary actual-law conclusions.

The reviewer read both complete sources and reconstructed the Fourier,
path-law, focal-transfer, concentration and mixture arguments. This is
a mathematical review, not a formal verification. It uses the explicitly
proved stable-characteristic estimates, not a general density theorem.

For finite shell lists, a Levy baseline equal to lambda on active shells
and a elsewhere leaves a nonnegative finite-rate correction
e(1+cos(n_j y)). Thus interlacing really constructs a Feller process.
On the circle compactness yields an invariant measure. Reflection
symmetrization is legitimate. The Fourier generator identity has the
stated negative sign; shell disjointness gives |m(k)|<=e/a for every
nonzero k. At k=n_j the zero-frequency term is one and the other same-
shell term is bounded below by -e/a. The displayed geometric tail D_M
therefore supplies the uniform negative bias with the stated constants.

The generator tails are uniformly bounded on smooth tests by
C||phi''|| sum_(j>N) n_j^(sigma-2), which tends to zero. This both
identifies the actual real-increment path limit and ensures continuity
of the limiting test generator. Stable upper bounds give compact
containment, Aldous tightness and no fixed-time jumps. The uniform small-
jump second moment vanishes with its cutoff, excluding an extra Brownian
component; the odd compensated drifts vanish. The stationary circle
marginal passes at every fixed time. No unproved stationary uniqueness
or mixing property is needed.

The dissociation argument only uses coefficients in {-1,0,1}, exactly
those appearing when expanding one factor per frequency. M>=3 suffices.
The Chernoff calculation uses u=m/8, with exponent -m^2 N/64, and the
neighborhood enlargement is controlled by Lip(S_N)<=2n_N/N. Positive
mass on sets of exponentially small Lebesgue measure is thus proved,
not inferred merely from nondecaying Fourier coefficients.

In the focal lift the operational time derivative c(t)^sigma and the
change of mark y=c(t)w cancel in the Levy density. Evenness pays the
change of truncation. The terminal velocity extension follows from L2
convergence of bounded jumps and finitely many large jumps, including
sigma<=1. The independent initial V_0 remains an additive term in V;
therefore both off-focus density formulas have the stated coefficient
|t-T|. Their time singularity proves precisely global Lq for q<2.
The uniform beta-moment maximal estimate transfers focal concentration
to time slabs of length proportional to M^-N. Spacetime Holder gives
the exponent gamma(p-1)-log M, with no unjustified interchange of
the focusing and concentration limits.

The fixed-cell subsequence is selected by mass before p is introduced,
so one translated component works for all p above its threshold. The
countable mixture is an actual predictable stable law in the enlarged
filtration; predictable projection preserves evenness and both bounds.
Every rectangle contains a rational one, and positivity of its mixture
weight preserves infinite Lp energy. Uniformly bounded translations
preserve compact initial support. The argument does not assert that
the projected coefficient is Markov or that there are two immutable
spatial tags.

For HLS, the finite Haar-started Fourier ODE yields |b_k(u)|<=e/a by
variation of constants; the same signed forcing then yields the
displayed persistent negative bias at every positive operational time.
The compact smooth real Haar lift has constant periodization exactly.
The shifted-frequency concentration calculation changes prefactors,
not exponential rates. A countable sequence delta increasing to m
recovers the same strict p>p_* threshold. Restricting delta>=m/2 keeps
the moment cutoff and translation bounds uniform. The resulting initial
densities h(x-b+Tv)g(v) have common compact support and uniformly bounded
derivatives of every order, so their weighted sum is indeed smooth.

The scope restrictions are essential: this excludes an arbitrary-high-
Lp open-patch theorem even from smooth initial phase densities, but
does not exclude an L2 patch or a small fixed exponent above two. It
does not produce an original classical failure sequence or resolve the
saved Holder problem. Geometric shell spacing is also outside the
earlier fixed-superlacunary sparse-mask exclusion.
