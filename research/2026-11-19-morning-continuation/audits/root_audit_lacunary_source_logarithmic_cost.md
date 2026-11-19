# Root audit of the logarithmic selector-cost calibration

Date: 2026-11-19 UTC. Auditor: `/root`.

Source: `../notes/native_lacunary_source_logarithmic_cost_calibration.md`, frozen blob **`8d851f5713b2dc7271bb23568cb0eed809e72a0d`** (LSC32).

**NO GAP FOUND** in the stated one-field calibration. It fixes `0<sigma<kappa<1` and every structural selector parameter. It does not produce the complementary native sharp classical family or disprove the target.

I read the complete construction. The geometric split gives a uniform kappa-Hölder bound and, since kappa exceeds sigma, a uniform full stable second-difference integral. The reverse quadratic envelope is exact: the strictly concave supremum has a unique smooth maximizing point, and the map `y -> y-U_N'(y)/(2b_N)` is a global diffeomorphism. At a minimum of U_N that maximizing point is unchanged, so the original field and its envelope both have genuine zero birth height. Translating the maximizing variable preserves the same uniform Hölder modulus for the original field h_N. Its full source and curvature bounds are therefore independent of N.

The bandpass recovery uses separated dyadic frequencies correctly. The multiplier support around absolute frequency one selects exactly one cosine; its zero integral eliminates the constant. Weighted Cauchy--Schwarz gives the displayed rescaled kernel. Summing those kernels yields the critical `|w|^(-1-2kappa)` weight, by boundedness near zero and Schwartz decay at infinity. The elementary bound `cos^2(theta)+cos^2(2theta)>=7/16` makes the lower square-function estimate hold at every sending state, rather than only after Lebesgue averaging. The full outer part of that square function is uniformly bounded and may be subtracted.

For the exact FSR selector, the denominator is at most a structural constant times `|w|^(2kappa)` on the inner marks. Hence the lower square-function estimate becomes the critical square-Dini lower bound. Each finite N row is smooth in the state and tends to its midpoint at the mark origin at rate `O_N(|w|^(2-kappa))`; its full square-action localization is legitimate, with no N-uniform assertion. UGL supplies the actual source law and the stated original receiving/contact reserve. Because the Dini lower bound holds at every state, it also holds under that same law, irrespective of any possible singular occupation.

Finally `log b_N=(2-kappa)N log 2+O(1)`, so the lower bound is genuinely of logarithmic metric size. The example excludes removing this dependence from generic zero-birth/source/curvature data alone. It is position independent, so its cost relative to a spatially frozen copy is exactly zero; this also explains why it does not exclude a more suitable reference law or a complementary-field argument.
