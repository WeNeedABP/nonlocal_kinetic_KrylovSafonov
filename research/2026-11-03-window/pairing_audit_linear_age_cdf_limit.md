# Independent audit: actual linear-age CDF limit and cohort oscillation

Date: 2026-11-03. Reviewer: /root/intrinsic_pairing.

CANDIDATE_VERSION:
communication_linear_age_entropy_cdf_limit.md,
1e10d09d9e695c89115054989bf6f36dfe4d8f75.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate-agent reconstruction of the actual source disintegration,
conditional moment comparison, discontinuous CDF test, physical
continuity, completed-chart representative and arc oscillation estimate.
Read the full candidate and the exact sources listed below. This is
independent mathematical scrutiny, not formal machine verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Scalar actual pure-jump kinetic law with the stated upper row,
bounded initial velocity, genuine finite bounded source, and buffered
fixed-time spatial concentration. The whole graph is needed only for
the final OIW/OMB positive-cohort application. The entropy is a fixed
smooth VELOCITY test of the LINEAR age population; no nonlinear
posterior-entropy comparison or source-Palm mean is inferred.

VERDICT: NO_GAP_FOUND.

## 1. The comparison preserves the genuine source future

For a deterministic terminal time \(t\), a source at \(s=t-u\) has
PREhistory marginal \(\lambda\,ds\) times the original history law
and mark law \(\Gamma\). After disintegration, sample its genuine
POSThistory future and an independent ordinary original future from
that same PREhistory. This auxiliary coupling does not replace the
actual first future or assume continuity in the starting phase.

The actual maximal inequality applies conditionally to both futures.
Writing the actual PREvelocity as \(v\) and source mark as \(w\), their
terminal velocities are \(v+w+\Delta V^{\rm src}\) and
\(v+\Delta V^{\rm ord}\). Their positions are respectively
\[
 X_s+u(v+w)+R^{\rm src},\qquad X_s+uv+R^{\rm ord}.
\]
The incoming velocity cancels in their difference. For
\(0<p<\min(1,\sigma)\), subadditivity and the conditional maximal
bound give exactly
\[
 E|V^{\rm src}-(V^{\rm ord}+w)|^p\le C u^{p/\sigma},
\quad
 E|X^{\rm src}-X^{\rm ord}|^p
 \le C(u^p E|w|^p+u^{p+p/\sigma}).
\]
The ordinary terminal marginal is the unchanged original \(\mu_t\),
and \(w\) is independent of that ordinary comparison future.
These are the needed facts for the comparison
\(f(V^{\rm ord}+w)\), not an off-support Markov forcing theorem.

## 2. The spatial CDF discontinuity is paid at the terminal law

For a cutoff radius \(r\), differing spatial indicators imply either
\(|X^{\rm ord}-x|\le r\) or
\(|X^{\rm src}-X^{\rm ord}|>r\).
The first probability is bounded by the original fixed-time
concentration \(Cr^\beta\), and the second by
\(C(u/r)^p\). The smooth factors cost
\(C_f(u^{p/\sigma}+u^p)\). Since the chosen exponent below is less
than \(p\), the extra \(u^p\) is harmless.

Balancing \(r^\beta\) and \((u/r)^p\) gives
\(r=u^{p/(\beta+p)}\) and
\[
 \kappa=\min\{p/\sigma,\ \beta p/(\beta+p)\}>0.
\]
This argument uses concentration at TERMINAL \(t\), so there is no
unrecorded positive-age premise on the source time \(s\).

The actual exponential source formula then gives
\[
 \lambda\int_0^t h^{-1}e^{-u/h}
            E_{\rm source,s}[F(t,Z_t)]\,du.
\]
Replacing each source cohort by the comparison costs \(C_f h^\kappa\).
The comparison does not depend on \(s\) and equals
\(E[\zeta(t,X_t)Q_\Gamma f(V_t)1_{\{X_t\le x\}}]\).
The missing total age mass is \(e^{-t/h}\). This proves the uniform
CDF estimate LCF8. The unweighted population contributes exactly
the other term \(f\) in \(\bar f=f+\lambda Q_\Gamma f\).

The optional deterministic equilibrium seed contributes an
exponentially small difference on the buffered interval and is
correctly kept separate. Long lags use bounded tests and an
exponential tail; no large-lag stable scaling is needed.

## 3. Physical modulus and exact chart value

For the comparison CDF, spatial increments use the same terminal
concentration. Over a time increment \(\delta\), bounded initial
velocity and the original maximal moment bound imply
\[
 E|V_{t+\delta}-V_t|^p\le C\delta^{p/\sigma},
 \qquad E|X_{t+\delta}-X_t|^p\le C\delta^p.
\]
The same indicator split proves the \(\kappa\)-Hölder time modulus.
The fixed smooth cutoff's time derivative and the bounded smooth
velocity convolution produce no \(h\)-dependent constant.

At fixed \(h\), the measure
\(E[(1+T_h(t))\delta_{Z_t}]\) is narrowly continuous at every
deterministic time: the original physical process and source count
have no deterministic-time jumps, while the bounded tested weights
are dominated by \(1+N_T/h\), which is integrable. Its spatial marginal
is atomless because it is absolutely continuous with respect to the
ordinary \(\mu_t^X\), whose atomlessness follows from the assumed
concentration.

Narrow time continuity plus atomless spatial marginals gives joint
continuity of each fixed-\(h\) entropy CDF. On compact buffered
physical sets it is uniformly continuous. Therefore synchronized
positive observations converge locally uniformly to this actual
representative. The inverse maps converge locally uniformly in the
owned chart, so
\[
 c_{\eta,h}=C_{f,h}\circ G_h
\]
holds on all retained fibers. This is an actual continuity argument;
it does not import a representative onto a singular source fiber
from ordinary almost-everywhere equality. Vanishing of \(\eta\) at
the cemeteries is used exactly as stated.

## 4. Entire arc oscillation, with the correct normalization

For a represented positive linear-age cohort arc, let
\(d_\gamma=\operatorname{Var}(t_\gamma)+
            \operatorname{Var}(x_\gamma)\).
The uniform CDF comparison and physical modulus give
\[
 \operatorname{osc}_{\gamma}c_{\eta,h}
 \le C_f(h^\kappa+e^{-t_*/h}+d_\gamma^\kappa).
\]
If \(m_h=\Pi_h(\text{arcs})\le C/h\) and
\(\int d_\gamma\,d\Pi_h\le C\), then concavity gives
\[
 h\int d_\gamma^\kappa\,d\Pi_h
 \le h m_h^{1-\kappa}
              \left(\int d_\gamma\,d\Pi_h\right)^\kappa
 \le C h^\kappa.
\]
The two uniform errors give the same or smaller bound. This is the
claimed entire-arc oscillation result, not a total-variation bound
for repeatedly oscillating potentials.

The stopping-at-first-exit construction uses continuous physical
projections of actual represented arcs. It preserves orientation,
has finite integrated length and endpoint mass, and retains its new
boundary. OMB pays the scaled mass of arcs reaching a separated
physical exit. No stochastic history was restricted.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The discontinuous indicator is controlled by the ORIGINAL terminal
spatial marginal of the ordinary comparison future, with a separate
coupling-error term. It is not tested against an unproved density of
the genuine source future. The fixed-\(h\) continuity argument then
justifies the exact physical value of the completed entropy
potential before any small-age limit.

SOURCE_AND_HYPOTHESIS_CHECKS:
- APT, pairing_posterior_age_total_pressure_decay.md,
  165ecd18b4a1dbc8e3698e4281919e4dd3ea7ebf, actual conditional
  sub-stable moments and concentration scope.
- FTC, current_small_mark_completion_concentration.md,
  d15b87dee21c3c77af26452736516fc0854db66d, read completely.
- OCC, entropy_owned_chart_compact_entropy_calculus.md,
  5697a2620905ca513212dd908f0ba104edf18ed5, exact synchronized
  potentials and cemetery convention.
- OIW, trace_owned_chart_inactive_entropy_work.md,
  bdd85471c4300dd2c8ba67adf9dfc1a0182111c6, physical projections.
- MBC, trace_marked_boundary_source_cohorts.md,
  0325d2704a3f9c2f89f6586777a972517c3617e2, linear-age births and
  genuine normal positive arc construction.
- OMB, communication_owned_cohort_physical_motion_budget.md,
  8ed9f0bf2ccd79ffd62e209a9a79692d24e679c2, independently audited in
  pairing_audit_owned_cohort_physical_motion.md,
  86cce8b6a8b014913fc1b838d90d17c73fb94eb2.

ISSUES:
No material gap found in the claimed scope. The comparison gives
no nonlinear age entropy bound, no total-variation phase smoothing,
and no fixed positive potential displacement from a velocity gap.
The candidate states those limitations explicitly.
