# Independent audit of the calibrated accepted-event gain

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_hps_calibrated_mark_spatial_gain.md`, exact blob
`fe358dc3653ac776f9b06ab73887c88923e84485`.
Verdict: PASS for the all-dimensional positive Fourier power under
the stated calibration and subcritical spatial-write growth.

The normalized mark estimate CMS4 is valid even for arbitrary
mark-dependent variation measures: their mass bound permits
pointwise domination of the weight ratio, and |m||w|<=C_cal
provides the deterministic upper bound. After u=|eta|w,
the ratio |eta|/(Z+|eta|) is at most one. The resulting
logarithmic derivative is uniformly integrable precisely when
gamma_0<2-sigma. Near zero its radial bound is
r^(1-sigma-gamma_0) log(1/r), and at infinity r^(-2-sigma).
Rotation invariance removes the dependence on eta/|eta|.
Likewise the accepted velocity-write gamma moment is bounded
by Cq|eta|^gamma. No normalized row is needed at eta=0,
where the actual event intensity vanishes.

The free-flight contribution is paid correctly. Inside the
spatial ball centered at the initial frequency, |Xi| is between
R/2 and 3R/2. With Z=R^(1/(1+sigma)), the rescaled first
baseline-event time has a uniform Weibull tail, independently
of the incoming velocity frequency. Its endpoint weight ratio
is at most (1+2T)^gamma. Differentiation in gamma against the
uniform tail gives 1+C_flow gamma. A finite horizon only
deletes nonnegative contributions; there is no use of an
undefined continuation of the time-dependent coefficient.

Combining flight and mark factors gives the true complete-event
contraction kappa<1 for sufficiently small gamma>0 at every
contrast q<1. Importantly, the coefficient family and physical
time remain state variables of the same chain throughout.

The exit-event reward is included before discarding an exited
state. Its fractional spatial-write moment is bounded by
C Z^gamma W_Z of the preceding state. Summing that reward
through the Green series of interior transitions is therefore
legitimate. The fractional triangle inequality then gives

    P(exit)<=C R^(-gamma/a) Z^gamma
           =C R^[-gamma(1/a-1/(1+sigma))].

This allows cancellations and repetitions; it does not replace
the magnitude of a sum by a sum of magnitudes in an invalid
direction. Finally, survival without the exit keeps |Xi|>=R/2
and the previously audited no-reset bound supplies the other
term. Thus the whole compatible series, not each fixed order
separately, has the claimed spatial Fourier power.

The restrictions remain material. Calibration is needed for
the uniform normalized velocity moment. The condition
a<1+sigma is needed for the positive exponent in this argument.
An arbitrarily small positive Fourier exponent is not a density
or source-domination theorem. No phase-space absolute
continuity, conditional velocity regularity, or unrestricted
measurable-row Holder result follows from this audit.
