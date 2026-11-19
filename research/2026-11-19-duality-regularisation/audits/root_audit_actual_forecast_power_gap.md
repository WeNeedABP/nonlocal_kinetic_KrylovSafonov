# Audit: actual-law forecast power gap

Date: 2026-11-19. Auditor: `/root`.

Candidate: `../notes/challenge_actual_law_forecast_power_gap.md`, Git blob
`313608cd14c93c4b315d7c86b9baedff3897aed7`.

Verdict: **NO_GAP_FOUND for the stated actual-law observation estimate.**
The primary fixed-scale theorem allows q=2 and arbitrary finite initial
phase laws without moments. The optional moving-age conclusion uses its
explicitly smaller exponent. Neither conclusion is the target spatial
occupation estimate or Holder theorem.

## Checks reconstructed independently

- The original observation is a forecast pushforward followed by two
  independent Gaussians. J acts at fixed forecast position. Thus pure
  transport changes forecast c to c+t in BOTH densities. Integrating
  the compact weight by parts gives the exact transport deficit term.
  Its squared weight constant is 10. No missing original velocity
  factor appears in the averaged bound.

- The source-by-source collision input applies to the original jump
  `(X,V)->(X,V+w)`, whose observation shift is `(cw,w)`. Its constants
  are uniform on the compact forecast interval. The full tail is
  present. Dividing its averaged bound by the EXACT point maximum
  gives (A10); using `C0/F_delta>=1` only weakens its favorable term.

- At the threshold in (A4), `B_a z<=nu_a/4` and
  `sqrt(10z)<=nu_a/4`. The scalar derivative is therefore at least
  `nu_a/(2h)`. The first crossing argument proves both the initial
  linear increase and the prohibition on later downward reentry.
  A merely comparable point normalization would not suffice for
  the optional moving-age calculation, but the note retains the
  exact one.

- The killed-law identity removes the literal exit RECEIVER. Its
  preexit transport current is integrable because the original V is
  bounded there. After Gaussian observation, the entire centered
  original mark pair has L1 norm bounded by
  `C min(|w|^2/epsilon^2,1)`. Its stable integral is finite at all
  orders. This gives an L1 time evolution plus the explicitly finite
  exit source. On the cone `f<=r0 g`, both scalar perspective
  derivatives are bounded at fixed h, so the positive-segment
  chain rule is valid, including source atoms.

- The common original-source derivative is
  `W S_c^*[q r^(q-1)-(q-1)J r^q]`, with its minus sign. The
  logarithmic bound follows from the reciprocal-potential result on
  each forecast fiber. The normalized derivative (A17) includes the
  variation of the total mass. Adding the paid source variation
  makes all adverse source jumps nondecreasing, and the same scalar
  barrier proves (A20). No arbitrary finite source is declared small.

- The original-path maximal estimate uses the finite rate of large
  marks and the L2 bracket of the compensated smaller marks. Evenness
  removes the finite-annulus drift. This argument does not require a
  first moment of the unbounded marks. At fixed observation scale,
  the resulting logarithmic source constant is fixed, and the true
  exit contribution tends to zero as R tends to infinity. The
  killed law converges in TV to the SAME original law.

- Restriction to the initial event `|V_0|<=R0` is an immutable
  past-measurable cohort, so its original compensator is retained.
  The functional Fbar is convex and homogeneous, hence its point
  deficit is superadditive. This proves the final exhaustion step
  without conditioning on a future event or substituting another law.

- In the moving-age extension, the point Gaussian and its Bessel
  observation share the velocity heat flow. Their radial ratio
  decreases with radius, which yields the stated second-moment
  bound. The exact reaction W'/W cancels on normalization; only
  the O(a/h) point heat cost remains. The forecast motion has weight
  constant 5. The small-power choice is valid because sigma/2<1.
  Logarithmic exit charges are genuinely integrable here by the
  actual maximal estimate and Stieltjes integration by parts, not
  by finite source mass alone.

The independent moment-free conservative chain rule in
`../notes/duality_actual_history_forecast_chain_rule.md`, blob
`bb632972dbebb263347657c1781e4b8b36f2831e`, supplies another route to
the primary fixed-h identity. I read it as well: it keeps the original
jump measure, uses finite-jump free-frame laws, and passes their full
paired generators by a uniform fixed-scale bound. The killed proof
above remains useful because it displays the quantitative source loss.

## Limitation retained

A structural deficit from a point-prior maximum at each admissible
observation scale is not automatically a summable information budget,
a spatial density theorem, or a same-history overlap estimate for
opposite native fields. A further argument is required for any of
those conclusions. The unrestricted target remains open.
