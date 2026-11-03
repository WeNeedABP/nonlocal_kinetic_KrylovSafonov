# Independent reconstruction of noisy decoding and reset-clock results

Date: 3 November 2026. Author: /root. Status: NO_GAP_FOUND in the
precise auxiliary statements below. This is mathematical scrutiny,
not formal verification or a resolution of the target.

## Sources read completely

- DOC, `pairing_direct_noisy_decoder_concentration.md`,
  `bc0ee47f17c8a6cfb4c1b51f3c102a50678db07f`.
- RTC, `alternative_reset_time_coarea_minorant.md`,
  `02c6a364cb7de2cd241869dbb33a5e6c15329d2e`.
- RCT, `communication_reset_clock_synchronization_calibration.md`,
  `486a170e7eb8e0252f20f7be450ac31178f346df`.

The inherited conditional PTC proof, actual-row maximal estimate,
and RSC completed reset construction were already read in this run.
The exact original-row hypotheses and pure-jump drift conventions
are retained throughout.

## DOC: the output-dependent direction is legitimate

After fixing the actual incoming history, fix a deterministic output
point y. The independent copy can be integrated out before applying
PTC. The resulting density of the decoder's success event is at most

    ||k||_infinity ell^(-d) C(r h^(-1/sigma))^beta_0.

At this stage e(y) and b(y) are deterministic parameters. No claim
about the original velocity row conditional on the observed output
is used. Uniformity over e,b follows from a countable dense set with
slightly enlarged radii. Integration over |y|<=L ell costs L^d;
the actual kinetic maximal estimate and the independent noise tail
pay the omitted outputs by C L^(-tau). Balancing these terms gives
kappa=beta_0 tau/(d+tau). This remains valid when the estimator also
knows the actual history at T-ell^(sigma/(1+sigma)). It does not
remain the same experiment if the separate noise is revealed.

The bounded-loss floor follows by taking a fixed small multiple of
the natural velocity scale. It has no moment assumption and cannot
be accounted for solely by very rare large velocities.

For a selected population 0<=A<=1, including copy-dependent A, an
output-measurable minimum-eigenvector and selected posterior mean
give exactly the selected scalar variance. The unselected success
probability bounds selected success mass, so half the selected mass
must lie outside r=c m^(1/kappa) ell^(1/(1+sigma)). This proves the
selected covariance lower bound and its inverse-moment consequence.
No ordinary conditional variance is used with a hidden future-
correlated direction. For unbounded A, Holder's inequality produces
the stated explicit Lp factor; it cannot be discarded for age weights.

The independent finite-tail completion in DOC6 is used only for
the velocity marginal PTC statement. Its no-added-jump event is
independent of the original velocity; the original position and
future are retained in the observation estimate. The extra factor
exp(q_* h) is paid by the stated time restriction.

DOC is simpler than the BGS route for this integrated conclusion.
NPE/WPC retain their own exponent and pointwise conclusion. Their
PTC exponent is after a matrix transformation, so no numerical
ordering is claimed without a common weakened exponent. All these
noise-scale lower bounds vanish as ell tends to zero; none excludes
an arbitrary exact-position Borel graph.

## RTC: the original source law and the coarea submeasure

Constant predictable source intensity makes
exp(lambda u) 1_{N_u=0} a consistent nonnegative density martingale.
This proves the prefix consistency of the no-source law Q_h and
the exact first-event disintegration. Independence of the physical
noise and source count is not required.

The original stable maximal estimate bounds cone-exit probability.
The Q_h likelihood is bounded by exp(lambda h), hence a structural
short interval has Q_h cone survival at least one half. On each
surviving path, X is absolutely continuous with derivative in
[a/2,2b]. The one-dimensional monotone area formula therefore gives
the claimed upper density and common lower interval, with the exact
factor lambda exp(-lambda h)/(4b). Full-horizon cone survival is
used only inside Q_h as a lower submeasure. It is never imposed on
the actual POSTreset future.

The retained cone condition is PREsource. A reset which itself
leaves the cone is included. Removing this generally noneven marked
source from the even full row leaves the finite compensating drift
displayed in RTC8. Declaring the residual even would be incorrect;
RTC does not do so. State-only future kernels are asserted only in
the stated Markov realization; the history-dependent version keeps
the true conditional future.

## RCT: the extra small factor comes from compensation

The two experiments use the same additive stable row and source
marking, with initial positions separated by c_* h. Their retained
clock laws and masses coincide by spatial translation, and their
erased position/POSTvelocity measures have a common part of order
lambda h by RTC. At the same physical time the two narrow bands
around x_i+t are disjoint.

The actual kinetic error bound is

    P(|integral_0^t L_s ds|>r_h)
       <= C t^(1+sigma) r_h^(-sigma),  r_h=c_*h/4.

Applying first-source compensation integrates this bound against
lambda dt and yields C lambda h^2. An ordinary O(h) bad-path bound
alone would not suffice. Since the good bands are disjoint, any
common full time-phase submeasure is bounded by the sum of their
outside-band masses. After normalization this is O(h), whereas the
erased overlap is bounded below uniformly.

The binary entropy bounds are then exact consequences of the two
Bayes errors: conditional clock information stays bounded below
even though the clock alone has the same law under both colors.
This rules out a scale-uniform lifting of RTC's erased minorant.
It does not exclude a smaller common component at one fixed h, and
it is not a normalized sharp-profile or Holder counterexample.

## Research consequence

The newly paid noisy-observation variance and erased-time overlap
are real original-law statements. The remaining interface is still
an estimate at exact position and common physical time, or an
original-profile current estimate paying the lost coordinate. No
such interface is inferred from these auxiliary results.
