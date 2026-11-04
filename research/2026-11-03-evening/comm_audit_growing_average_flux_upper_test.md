# Independent audit of the growing-average flux upper-bound test

Date: 2026-11-04. Auditor: `/root/communication2`.
Verdict: **NO_GAP_FOUND** in the statements and scopes below.

Audited source: `counter_growing_average_flux_upper_test.md` (GAF),
Git blob `3466fd6ec7bfd6b8edc0c3101dd79c8c32038a23`.
The source was read in full. The final version includes the original-core
forcing test at v=0 and the fixed-shape spatial mollifier clarification.
This receipt does not certify an upper bound closing the main target;
GAF explicitly does not prove that bound.

## AGF1. Population and differential premises remain separate

The sampled centered-flux estimate is an identity for the common
continuous sharp profile, its clip, and TSC's own actual Q population.
It does not require a Lebesgue weak equation for the MRP limit. The
subsequent moment equations are separately conditional on a classical
field satisfying the displayed kinetic equation with its true forcing
and exterior values. This separation is essential and is stated in GAF1.

For b in [0,1], evenness of the normalized velocity weight gives

    |integral v psi_R(v)b(v)dv|
       <= R integral psi_R(v)|b(v)-i|dv
       = R |m_R-i|,                           i=0,1.

Taking the minimum over the two bits proves GAF3 without any law
change. Applying the own-Q weighted receiver deficit from GCD/UCT
then proves C alpha R^(1+sigma). At
R=alpha^(-1/(1+2sigma)), this is C R^(-sigma). The actual spatial
indicator and current-velocity weight are retained throughout.

The raw/clip flux difference is at most R times the actual growing-ball
range error. Its value at this R is
O(R^(-2sigma)log(2+R))=o(R^(-sigma)); the factor R^alpha stays bounded.
Nothing here identifies Q's weighted spatial occupation with Lebesgue
dt dx. GAF correctly leaves that measure change unpaid.

## AGF2. Exact moments, full tail, and favorable adjoint calculation

I read WAI, `counter_weak_average_time_derivative_test.md`, in full,
including its corrected zero-extension convention for psi k. At finite
mark cutoff the adjoint expression is exactly

    psi(v-w)k(v-w,w)+psi(v+w)k(v+w,w)-2psi(v)k(v,w).

For arbitrary source-velocity dependence this is a difference of the
PRODUCT; no derivative or continuity of k is available. The classical
source-side paired increment and true tail make the original moment
integrals meaningful, but do not produce a coefficient-independent
Lebesgue L1 bound for that adjoint expression.

When k is independent of source velocity, the velocity adjoint is
legitimate. On |v|<=2R, the local/tail split at R and the fixed test
shape give |L psi_R(v)|<=C R^(-1-sigma). On |v|>2R the source test
vanishes and only receiving jumps landing in its compact support
remain, giving C |v|^(-1-sigma). Combining the regions yields GAF8.
For v psi_R, the derivative bounds and L1 size gain exactly one factor
R, giving the asserted first-moment analogue. This does not assume
homogeneity of the possibly time/mark-dependent row, only its bounds.

Pairing this bound with the full sharp range envelope is legitimate:
after v=Ry the factors involving |y|^alpha and log(2+|y|) are uniformly
integrable for alpha<=sigma/4. Thus the entire true exterior is paid,
and the braces in GAF's displayed action bound are bounded at fixed
polynomial radii in 1/alpha. The physical and reflected signs in the
two moment identities are consistent with WAI's convention.

## AGF3. Spatial smoothing and retained threshold information

The final GAF4 fixes phi_ell=ell^(-1)phi(./ell), with one smooth
normalized nonnegative compact shape. Consequently
||phi'_ell||_1=ell^(-1)||phi'||_1, which is the precise hypothesis
needed for the R/ell transport term. Support and positivity alone
would not have implied that derivative estimate; the clarification
removes that ambiguity.

Each complete [1/4,3/4] crossing costs at least 1/2 ordinary temporal
variation. The resulting upper bound applies to the spatially smoothed
average, and is O(R) at a fixed admissible ell. It is not an o(R)
bound for the faithful unsmoothed proxy.

I checked the exact spatial coefficient against STF5.1 in
`../../same_time_sharp_failure_profiles_20261027a.md`: the full sharp
profile has same-time seminorm one. Averaging at a common velocity
and then in velocity preserves the bound |x-y|^(alpha/(1+sigma)).
Therefore GAF11 and the exponential sufficient scale GAF12 follow.
The latter is expressly a requirement of this available upper bound,
not a necessary scale for the particular profile.

## AGF4. Full-amplitude calibration and its excluded scope

For s=tanh, even psi, and the constants stated in GAF5, parity gives
the three moment formulas exactly. In particular the s contribution
vanishes in F and S, whereas its contribution to J is
A kappa R m_s sin. The zeroth transport terms cancel because
c_R=kappa R m_s. A constant stable operator preserves oddness and
annihilates constants, so the averaged collision term is exactly zero.
Boundedness of s and s'' pays the full stable integral for every
0<sigma<2. These are actual full-tail identities.

The function F ranges from 1/10 to 9/10, with time frequency
N c_R, yielding at least cNR-C complete middle-band crossings on
each fixed nondegenerate time interval, uniformly in x. This is a
fixed-amplitude assertion, unlike the small-amplitude RVB calibration.

It is nevertheless not a bounded-forcing PDE family. At v=0 and a
phase with sin=0, |cos|=1, the collision vanishes and the actual
pointwise forcing is A N c_R. This test lies in the original target
velocity core for every growing R. Thus no exterior-only forcing
violation is being used to exclude the calibration from the target.

The first moment is also exact:

    partial_t J_R+partial_x S_R
       = A N R^2(mu_2-kappa^2 m_s^2)cos.

Cauchy--Schwarz gives m_s^2<=mu_2, so its coefficient is strictly
positive. Its collision term has scale R^(1-sigma) sin and vanishes
at the same test phases. A bounded pointwise forcing H would instead
have first moment at most RH. This identifies the precise information
discarded by the signed zeroth average; it does not close the general
moment hierarchy.

## AGF5. Supported outcome

The new positive assertion is the vanishing centered flux on the SAME
weighted actual Q population. The favorable source-independent row
calculation and the full-amplitude calibration have their stated
restricted meanings. Neither proves a Lebesgue flux bound, an o(R)
crossing bound for the same faithful proxy, or a counterexample to
the unrestricted regularity theorem.

Supporting inputs reread or previously independently audited here:
WAI `0f2c79bdc9c7b69d0d3a92c39ac95963a585e73e`;
GCD `2867182933f15fa13f006ba6c7fcb4619baad6a6`, audited in
`comm_audit_growing_receiver_crossing_debt.md`,
`3e31b22d8e410a41192b32f888bb5eca7fc7fc9c`;
UCT `1efa64a567829cba3b575c59c958dcdd58a5fbd6`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
