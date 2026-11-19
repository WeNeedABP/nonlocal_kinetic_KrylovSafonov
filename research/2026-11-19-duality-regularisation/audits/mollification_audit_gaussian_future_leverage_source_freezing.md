# Independent audit: source-only freezing with random Gaussian leverage

Date: 2026-11-19. Auditor: kinetic-mollification workstream.

Candidate reviewed in full:
`notes/duality_gaussian_future_leverage_source_freezing.md`,
blob `a48791003474bfaa7613c26a05aea724baad88e6`.

Complete supporting sources reopened:
`challenge_logarithmic_clock_weighted_feature_freezing.md`,
blob `7550048d9589a9076fed0208ce08f53d25b799b0`, and
`challenge_binary_remaining_risk_stein_current.md`,
blob `1d61449623eb0ddcda9c8e98b248b13a41f45d9d`.

## Verdict

**NO_GAP_FOUND** in the stated fixed-horizon, actual-history auxiliary
scope. In particular G12 is a valid summable feature replacement under
the pure Gaussian random-leverage carrier. It neither absorbs the
complete Gaussian copy nor proves a positive communication face.

## Reconstruction

1. **Uniform future Gramian inverse.** The two separated clock intervals
   in the first \(h\) units of every future window lie inside every
   \([t,t+r]\), \(h\leq r\leq2h\). Each contains an aligned clock-grid
   interval of length comparable to \(h\). For vectors \((\xi,\eta)\),
   the sum of the two minima of \(|-u\xi+\eta|^2\), with \(u\) restricted
   to the separated normalized intervals, is bounded below by a
   structural multiple of \(|\xi|^2+|\eta|^2\). Multiplication by the
   smaller clock mass proves the matrix lower bound. Stable small-ball
   Chernoff optimization and a union bound over \(O(2+T/h)\) grid
   intervals give G3, including the exponent \(a/(1-a)\).
   This proves the simultaneous estimate for all \(t,r\); no
   uncountable union bound is used.

2. **Tail truncation.** Integrating the stretched-exponential tail gives
   G4 after increasing the polylogarithmic threshold coefficient for
   the chosen finite moment order. Choosing the tail power large
   enough pays the later product with the \(L^2\) Poisson weight.
   The clock variable is not asserted independent of the source.

3. **Exact carrier domination.** Undoing \(M_r\) changes \(D_r\) to the
   vertical injection. The inverse Gramian estimate therefore gives
   \(C K_h/(c h^{1/a})\). The actual-covariance factor two is harmless
   here because G5 is explicitly an upper bound with a structural
   constant. The pointwise inequality
   \(\min(1,Kx)\leq K\min(1,x)\), \(K\geq1\), proves G7.
   Both zero and infinite mark tails remain in the measure.

4. **Mass and moments.** The strictly future Gramian excludes the
   inserted current mark. The Palm calculation can therefore
   integrate \(q\) at fixed future clock, yielding a constant times
   its leverage to power \(a\). One-point inverse moments give G8:
   \(C c^{-a}T/h\). For \(w_1(q)=\Psi(Cq/h^{1/a})\), both
   \(\int w_1\,d\nu\) and \(\int w_1^2\,d\nu\) are finite, by linear
   growth at zero and logarithmic growth at infinity. The Poisson
   first and second moment identities give G9.

5. **Chronology of the source.** Multiplying complete-clock conditional
   Jensen by the clock-measurable nonnegative current weight is legal.
   On the good clock event the weight is at most \(K_*\omega_c\).
   The event is then discarded before invoking the original honest
   optional source estimate. Thus no source inequality is conditioned
   on future clock information. On the bad event boundedness of the
   roots gives the pathwise bound \(C K_hW_1\); Cauchy--Schwarz and G4,
   G9 pay it without a source independence assumption. The actual
   pre/post root jump is separately paid by the reverse-capacity
   moment estimate L7 of the complete input, rather than replaced by
   an interpolation value.

6. **Exponents in G12.** Cauchy--Schwarz multiplies the square root of
   the mass \(C c^{-a}T/h\) by the square root of G11, then the lag
   interval contributes its length \(h\). The logarithmic exponent is
   exactly
   \[
       1+\frac1{2\gamma}
         =1+\frac{1-a}{2a},\qquad \gamma=\frac a{1-a}.
   \]
   Dropping the additional favorable \(c^{-a/2}\) in the drift-source
   part gives the displayed common bound. The small bad-event term
   is also bounded by the displayed \((2+T/h)^{-1}\) contribution.
   Both dyadic \(h\)-summability and increasing-\(c\)-summability
   follow from their geometric powers with finite logarithmic
   factors.

7. **Observation and risk-log transfer.** Common-channel contraction
   preserves the population \(L^1\) error. Brier and its \(E_2\)
   perspective have bounded first derivatives on the positive
   quadrant. The entropy modulus is integrable on the true weighted
   measure of mass \(C c^{-a}T\). If the two compared populations have
   slightly different total masses, the homogeneous version
   \(\Phi(R,M)=R\log(eM/R)\), \(0\leq R\leq M/4\), has
   \(\partial_M\Phi=R/M\leq1/4\); hence that mass difference is paid by
   the same \(L^1\) error. This makes explicit a harmless convention
   in the candidate's bounded-mass statement.

## Limits retained

The estimate uses the complete original source and reverse-capacity
premises L3--L7, including their honest marked-past filtration.
It is not a raw-clock \(dS\) transfer. Its generic bad-event term need
not vanish with the native source at one fixed lag, although it is
summable over fine lag bands. The stronger direct native-profile
transfer has additional hypotheses and is a separate result.
