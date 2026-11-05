# Review of the short-window and countable-focus flux estimates

CANDIDATE_VERSION: complete FFC1–FFC5 in `focus_flux_concatenation.md`, frozen Git blob `7e6c6897b183a6686bd587a885dae37a1f96a197`.

DEPENDENCY_VERSION: CFS1–CFS5, `closed_focus_spatial_flux.md`, `2e1f2ea6efc9ef99e567250100841224fbdae53f`, separately reconstructed in `closed_focus_spatial_flux_audit.md`, `7675470bcd4d8eabfacb41251e68dd153862ba6e`.

PROVENANCE: `/root/theorem_interface` and the author independently obtained the short-window exponent, then discussed the packing condition, the single-process construction, and the time-reflection and Galilean formulas before the candidate was frozen. The reviewer subsequently read and reconstructed the complete frozen text. This is a separate-worker written review with discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** for the stated auxiliary flux and Fisher budgets, including countably many prescribed closed-focus pieces and their accumulation points, with `d=1`, `1<sigma<2`. The constant may depend on the displayed packing bound. No Hölder consequence or unrestricted-kernel theorem is included in this verdict.

## Window exponent

The directional contribution is bounded simultaneously by the window length times `h^(-3/2)` and by the two-center bound `C h^(-3/(2sigma+2))`. Equating the two gives `h_0=L^(2(sigma+1)/(3sigma))`. Integrating below and above that value gives the same exponent `(2sigma-1)/(3sigma)`. This exponent lies strictly between zero and one half in the stated range.

For the reciprocal-focus-distance term, a centered interval maximizes the integral of its symmetric decreasing envelope. Above `h=L`, the elementary bound is `L h^(-3/2)`. Below it, integration in the distance variable gives `C h^(-1/2)(1+log(L/h))`; the case in which the whole interval is within distance `h` is included by altering the fixed constant. Both auxiliary integrals are bounded by `C sqrt(L)`, which is at most `C L^gamma` for `L<=1`. This verifies FFC1.1. Conditional Jensen and phase-space Cauchy–Schwarz give the two corresponding absolute flux bounds with the factor `sqrt(m)`.

## One process across all pieces

The countable piecewise coefficient is Borel, increment-even, and globally within the same ellipticity interval after the stated null-set assignments. Crucially, there is one fixed physical velocity cutoff. The entire residual driver therefore has a uniformly bounded rate on bounded time intervals, independent of how many pieces occur. The usual independent-noise acceptance recursion constructs a single process; it does not take a limit of independently concatenated path laws at an accumulation time.

On each intersection with a test window, the deterministic left endpoint admits the actual current law as an arbitrary initial law for CFS/FFC1. Future noise is independent of that state, and the coefficient on that interval has exactly one prescribed closed phase. No restart of the physical state or static label is made. The same independent label remains independent of the original process at each physical time. The excluded deterministic time set is null for the jump intensity and drift integrals. Consequently Tonelli can sum the nonnegative Fisher and absolute-flux integrands, producing exactly the sum of intersection lengths to the power `gamma` in FFC2. This remains true for infinitely many pieces; finiteness is asserted only when that sum is finite.

## Packing and invariant class

For consecutive geometrically decreasing intervals, a test interval has at most two partial intersections. Their contributions are at most `2|I|^gamma`. The remaining complete intervals form a geometric tail beginning with a length at most `|I|`, so their contribution is at most `|I|^gamma/(1-rho^gamma)`. The same argument permits an infinite tail ending at the accumulation point. A bounded number of additional exterior pieces contributes at most that number times `|I|^gamma`. Equal-sized increasingly fine pieces instead give the explicitly displayed factor `N^(1-gamma)`, so the packing hypothesis is not vacuous or automatically true for arbitrary switching.

Under the reflected clock `r=t_0-t` and velocity/increment reflection, the new focus is exactly `t_0-T_j^*`; the phase and phase-increment arguments both become `(x+(T'_j-r)V,(T'_j-r)W)`. Interval lengths, the cutoff, and the packing constant are preserved. Under kinetic Galilean scaling, the phase offset is `x_0+(T_j^*-t_0)v_0`, the common phase/increment factor is `rho^(1+sigma)`, and the focus is `(T_j^*-t_0)/rho^sigma`. These can all be absorbed into a new Borel coefficient with the same bounds. The physical cutoff becomes `delta/rho`, while the packing sum and window length acquire the same factor `rho^(-sigma gamma)`. The candidate correctly restricts the unit-window conclusion to transformed intervals whose original lengths were permitted, in particular all local scales `rho<=1`.

The resulting class allows independently chosen focus parameters and coefficient fields on the pieces, but still requires a prescribed closed-phase representation and the quantitative packing condition. The review does not replace those conditions by arbitrary measurable dependence on position and velocity. It also does not transfer nonlinear flux bounds to killed laws or infer the original estimate without the separate entropy and comparison interfaces.
