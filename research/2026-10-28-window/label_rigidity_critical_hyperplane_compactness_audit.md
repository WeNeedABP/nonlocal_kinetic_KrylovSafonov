# Reconstruction of the critical-hyperplane compactness and covariance steps

CANDIDATE_VERSION: CHX6–CHX7 in
`label_rigidity_critical_hyperplane.md`, blob
`bb58c0655d632c0699c0adfedfcb3b70d8d68abc`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent reconstruction by
`/root/mixed_current`, 28 October 2026, of a candidate written by
`/root/label_rigidity`. Root separately reviewed CHX1–CHX4. This is scoped
LLM scrutiny, not formal verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: The qualitative uniform tube modulus in
CHX6, including varying deterministic observation times, time-Borel
hyperplane fields, relaxed-control compactness, optional fixed Gaussian
resets, and the stopped conditional-covariance/PWI interface in CHX7.
CHX1–CHX4 are inputs to this review; their displayed statement and proof
were read. The external compensated-integrability theorem underlying
PWI was not re-proved or freshly re-audited; its exact saved quantitative
conclusion was checked against the application.

VERDICT: NO_GAP_FOUND in CHX6–CHX7 with their stated additional uniform
critical spatial field bound and compact-family hypotheses.

## 1. Varying terminal times do not require time regularity of the fields

Given a violating sequence, select t_j converging to t_* in [tau,T].
Only the functions x↦n_j(t_j,x),c_j(t_j,x) enter the events. Positive
tube probability supplies an x_j in B_B for which
`|c_j(t_j,x_j)|<=B+1`, because the corresponding sampled velocity has
norm at most B and the tube radius is at most one. The common spatial
Hölder bound then bounds each entire center field on B_(B+1).

Both fields extend uniquely from this open ball to its closure with the
same Hölder bound. Arzela–Ascoli therefore supplies a uniformly convergent
subsequence on that closure. Unit normals remain unit. The limit fields
may be treated as time-independent when CHX1 is invoked at t_*; no
convergence of n_j(t,x),c_j(t,x) for any other physical time is needed.

## 2. Actual-law compactness retains the stable characteristics

The full MRP4 argument was inspected, together with LSP4. Its control
space is the weak-star compact metrizable subset of L_infinity(m),
`m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw`, consisting of even multipliers
between lambda and Lambda. The measure m is finite and L1(m) is separable.
The relaxed controls have fixed time marginal dt and form a compact set.

For a compact smooth phase test phi, its normalized centered second
difference is continuous in the base phase point in L1(m): Taylor's
second-order bound pays zero and boundedness pays infinity. The resulting
controlled generator is jointly continuous in phase and weak-star control,
and bounded. Under a joint Skorokhod representation, state convergence
holds at almost every time. Compactness of each converging path's range
and of the control variable yields uniformity for the generator comparison.
The remaining relaxed-control integral passes weakly because the possible
time discontinuities are countable path jumps and its time marginal has
no atoms. Bounded tests of the joint past permit passage of the actual
martingale identities, without asserting uniqueness or a Markov selection.

The predictable barycenter of the relaxed control preserves the exact
even bounds. Its small-jump second moment below epsilon is at most
`C epsilon^(2-sigma)`, so no continuous velocity martingale covariance
can be created in the limit. Localized coordinate tests identify the
remaining jump characteristics and symmetric-truncation drift. The
integrated position is preserved: J1 convergence of velocities implies
uniform convergence of their time integrals because the represented
paths are uniformly bounded and converge almost everywhere in time.

Uniform initial moments and the stable upper bound give compact containment;
the same upper bound gives the stopping-time increment estimate required
by Aldous. Thus the compactness invoked by CHX6 has all of its hypotheses.

For one fixed Gaussian receiving-reset generator, its contribution is a
bounded continuous operator on compact smooth tests. Its fixed rate and
fixed receiving moments give the extra compact-containment and increment
estimates. The conclusion does not extend from bounded rate alone to
arbitrary uncontrolled receiving tails, which CHX6 explicitly excludes.

## 3. Evaluation at t_j and passage of the tube event

The limiting velocity has no jump at the deterministic time t_* because
its compensator has time marginal dt; fixed-rate Gaussian resets retain
this property. Position is continuous. Hence J1 convergence implies
`(X^j_(t_j),V^j_(t_j))->(X_(t_*),V_(t_*))` almost surely under the
representation, including t_*=T. This is stronger than merely having
evaluation convergence for each fixed j-independent time.

Uniform convergence of the spatial fields, compact endpoint restrictions,
and r_j→0 imply that the limsup of the violating tube events is contained
in the exact limiting hyperplane event. If each event has probability
at least a, that limsup has probability at least a. CHX1 applied to the
limiting actual law and time-independent limiting fields gives probability
zero, a contradiction. This proves a uniform qualitative modulus. It
does not give an explicit rate, and no such rate is asserted.

## 4. Stopping, conditional Chebyshev, and the determinant

The covariance in CHX7 is conditioned under the actual pre-exit occupation.
On E_kappa its chosen normal/center has conditional variance at most
`kappa^(1/d)`. The portion outside a tube of width r is at most
`r^(-2)kappa^(1/d)mu(E_kappa)<=T r^(-2)kappa^(1/d)`.

The portion inside that tube is bounded by integrating CHX6 for the
underlying conservative process: the alive indicator and E_kappa only
reduce the event, and the alive velocity/position bounds are precisely
the compact endpoint restrictions in CHX6. Thus its mass is at most
`T omega_*(r)`. This proves the stated determinant tail after taking
`r=kappa^(1/(4d))`.

PWI4a.2 converts the unweighted stopped covariance determinant to the
weighted moment determinant with the fixed factor
`exp(-(d+1)B^2)`. PWI1.3 and PWI5 then give uniform projected integrability
on the requested observation region. Their divergence bound belongs to
the entire stopped matrix measure and includes the true endpoint. No
spatial truncation of that matrix is made, so there is no missing boundary
divergence. A short initial strip has mass at most its duration, as claimed.

## Checked supporting versions

- MRP4: `sharp_profile_relaxed_martingale_realization_20261027a.md`,
  blob `24bf43568433987c8b6f000bae1ca60d227d8b25`.
- LSP4: `limiting_spatial_label_partition_20261027a.md`,
  blob `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`.
- PWI1, PWI4a, PWI5:
  `projected_weighted_compensated_integrability_20261027a.md`,
  blob `1d762b3b0f152ea96e8d4ef8a0125599f144223c`.
- PSH1–PSH3: `projected_singular_velocity_hyperplane_20261027a.md`,
  blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`.

ISSUES: None requiring repair within the stated scope. Uniform critical
regularity of the conditional eigenfields is an added hypothesis. An
arbitrary Borel eigenfield has no supplied compact spatial modulus, so
the argument does not resolve the unrestricted covariance or label problem.
