# Independent audit of the finite-band weak chronology

Date: 2026-11-01. Auditor: `/root/lower_activity`.
Source: `stable_diagnostic_finite_band_weak_chronology.md`, blob
`8d94a2ad1f439542d9d2c9b6bf9a8a5163789f20`, complete FWC1--5.
Verdict: NO_GAP_FOUND under the explicit RSG compensation and moment
hypotheses stated in FWC1.

The bounded terminal Doob martingale is used with its genuine optional
jump covariance, rather than replacing a postweight by an incoming
coefficient. Conditional full-clock square energy and the preserved
remaining jump second moment give FWC2. To check the asserted time
absolute continuity of that optional covariance measure, a null set
in (s,C) is predictable after initial enlargement by C. The preserved
remaining compensator makes its |w|^2 jump sum zero, and the same
Cauchy--Schwarz estimate makes its optional covariance zero. Together
with the L1 observation densities this justifies the scalar product-
space Radon--Nikodym argument used in the source.

The Janossy calculation keeps the correct nonlinear order. Past labels
are first averaged to b_s^omega; only then is H evaluated. At s=r the
growing past domain uses the actual POST trace with the current point
removed from observation, while the shrinking future domain uses the
PRE trace with that point still observed. Their exponential no-event
derivatives give -DH(M0)M0 and +H(M0). Combining them gives exactly
FWC6, hence FWC7 by the perspective Bregman identity. No differentiation
of the conditional law in a forced point's time is needed.

The terminal boundary is different: a non-A point at the terminal time
does not change the terminal flag/recent weights or their earlier
source decisions. Causality leaves the incoming prior unchanged; only
its common tilted observation is added. This verifies FWC8's scope.

At the fixed positive bases the two weak partial derivatives are L1
on compact time subtriangles, so W1,1 and absolute continuity on almost
every (1,1) line give the asserted good-lag identity. The source does
not infer every preassigned diagonal from this statement. Choosing
each upper q cutoff before a lag in its dyadic strip, then intersecting
the countably many full-measure good-lag sets, preserves the required
scale comparability and avoids a derivative of the moving cutoff.

The temporary static velocity-Gaussian current is retained until its
separate positive-spatial-blur passage. FWC does not remove the final
spatial blur or assert strict contraction. Those limitations are
necessary and are stated correctly.
