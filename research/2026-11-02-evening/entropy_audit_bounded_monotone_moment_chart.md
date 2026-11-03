# Audit of the bounded-monotone-moment chart and full-row current

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source: `trace_bounded_monotone_moment_chart.md`, frozen blob
`0374640cb5ac478f3fd0e12196447fd1d4e34107` (BMC1--10).
Result: **NO_GAP_FOUND** in the stated scalar actual-law scope.

I read the complete source and reconstructed all determinant, entropy,
current, observation and compactness formulas. During development I
also supplied a separate threshold-straddling verification and asked
for the explicit local-mass and velocity-tightness qualifications.
Those co-derived checks are disclosed rather than presented as a
second independent origin of the construction.

## Actual cumulatives and direct inversion

The bounded arctangent product with a bounded spatial primitive pays
the nonnegative local v psi(v) occupation. Its expected drift and
quadratic variation are finite for the retained full row and actual
finite source channels. The inequality relating absolute v to
1+v psi(v) then pays local transport without a global first moment.

The ACTUAL fixed path law with X'=V implies local mass conservation
after that flux has been paid. Thus the zero local mass projection
of Q used in BMC5 is a consequence of the actual-law premise, not
an inference from constant global mass alone. Applying bounded
CDF tests gives both cumulative balances with their spatial
normalizations and no discarded flux-at-infinity constant.

I recomputed the determinant as

    (A0-G_psi)(1+rho)+P_psi+rho P_psi-j m_psi.

The final term is the nonnegative monotone pair covariance. The
two scalar inversions in BMC4 prove global smooth inversion directly:
at fixed y2 the remaining time derivative is
`a+(P_psi+COV)/(1+rho)`, and its range is all of R because the
bounded cumulative changes A0(t-s) by at most BM. The inverse
matrix entries are bounded by the determinant and
`|j|<=rho+(4/pi)P_psi`. No convexity of the chart was assumed.
Actual-slab continuity and uniform inverse Lipschitz bounds give
injectivity of the limiting forward chart there; exterior focusing
is not being promoted to an exterior continuous forward map.

## Entropy adjugates and bounded readout threshold

The two compact-entropy pair numerators have the stated symmetric
forms. Since a compact smooth eta is Lipschitz as a function of
arctan(v), each is bounded by a constant times the SAME monotone
covariance. The source terms divide by a(1+rho). This proves the
Lipschitz estimate without a velocity cutoff or a global moment.

For zeta=psi(v)-kappa(t-s), the convex-composition formula has drift
`(kappa-L_K psi)1_(zeta<a)` plus the nonnegative hinge Bregman term.
Its threshold integral is one half the squared readout jump. The
readout's boundedness and bounded derivatives give the full stable
integrability for every 0<sigma<2. The explicit moving-threshold
time derivative is therefore essential and is correctly retained.
The original phase process and every original large mark are kept.

## Observation, full normal current, and true source

Forming the shifted readout at the observed time is the correct
common-observation procedure. Disintegrating the commonly smoothed
marked flux over the commonly smoothed phase law retains an even
row with the same upper bound. It also retains streaming by the
same unsmoothed velocity. Threshold-integrated smooth tests prove
convergence of the resulting physical currents: local absolute-v
integrability pays the horizontal term, and the bounded second-
difference majorant pays the full vertical term. Source and true
time-face convergence use the same bounded-test convention.

For the horizontal chart current, a straddling pair spends at most
psi(v)-psi(w) units of threshold length between its two readouts.
This supplies the second factor needed to bound the apparently
linear velocity-gap term by COV. The both-below contribution already
has that product. The single moments divide harmlessly by J.
Together with the positive vertical estimate this gives a bounded
base variation for the ENTIRE current on compact threshold strips.

Finite actual sources, all physical/threshold cutoffs and genuine
time faces give the normal boundary. Uniform Lipschitz inverse
homotopies identify the physical pushback of the limiting whole
current. Uniform convergence of the Lipschitz compact-entropy
potentials then passes BOTH potential-current and potential-boundary
products, proving the whole-work identity without separating weak
pressure/source factors.

## Short-slab and velocity-limit qualifications

A0 of order c bounds both compact-entropy gradients and the
normalized-clock gradient uniformly. The stated interior linear
source domination pays the source and time-cutoff boundary terms;
the fixed chart and threshold terms are also retained. Fixed-h
marked identities are legal with finite velocities.

Across varying h, the revised note correctly requires uniform
tightness to identify the full base mass of a finite-velocity limit.
That is paid for the actual source families from tight launch laws,
the original upper-row maximal estimate and a bounded distinguished
mark. In the absence of that hypothesis, compactifying the bounded
readout keeps possible endpoint mass; compact physical entropies
extend continuously by zero there. The previous missing-tightness
interpretation is therefore not used.

This construction pays an all-orders, full-tail OWN chart and whole
current. It does not identify it with an older Minty chart, lift an
arbitrary born history positively, erase the signed cumulative
source work, or prove that a varying-h limit is monokinetic. These
remaining obligations are accurately retained in BMC10.
