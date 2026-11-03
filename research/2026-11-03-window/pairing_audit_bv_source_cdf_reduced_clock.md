# Independent audit: BV source CDFs and the signed cumulative clock

Date: 2026-11-03. Reviewer: /root/intrinsic_pairing.

CANDIDATE_VERSION:
communication_bv_source_cdf_and_reduced_clock.md,
0947d39e9eff71721a0820704b5354a4c3b71f6d.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate-agent reconstruction. Read the complete BVC and its full LCF
source together with the prior LCF receipt, and checked the displayed
formulas against the actual source disintegration, linear reaction
balance and owned-chart use. This is mathematical scrutiny, not formal
verification.

SCOPE_CHECKED:
The scalar original law, actual bounded even source with bounded mark
density, positive-time original spatial concentration, and, for the
physical time modulus, velocity concentration. The population is LINEAR
age. The owned-chart conclusion concerns smooth compact tests in one
fixed velocity plateau, vanishing at the cemeteries, and already positive
normal linear-age cohorts. No nonlinear posterior entropy or sharp
birth-to-activation trace is inferred.

VERDICT: NO_GAP_FOUND in this scope.

## 1. Independence is used only in the lawful comparison

At a source lag \(u=t-s\), retain the actual source POSTfuture. Add an
ordinary comparison future from the same original PREhistory, independent
of its source mark \(w\) conditional on that history. Integrating over the
original PREhistory law makes the ordinary terminal marginal exactly the
ordinary law at \(t\). The source future itself is neither replaced nor
declared independent of \(w\).

The actual conditional upper-row increment estimates therefore give
\[
 E|V^{\rm src}-V^{\rm ord}-w|^p\le Cu^{p/\sigma},
 \qquad
 E|X^{\rm src}-X^{\rm ord}|^p\le C(u^p+u^{p+p/\sigma}).
\]
Because \(w\) is independent of the ORDINARY comparison future,
conditionally on the same past,
\[
 P(|V^{\rm ord}+w-r|\le\epsilon)\le2G_0\epsilon
\]
uniformly in the threshold. The threshold disagreement is consequently
bounded by
\(2G_0\epsilon+Cu^{p/\sigma}\epsilon^{-p}\).
The spatial disagreement is bounded by
\(Ca^\beta+C(u/a)^p\), using the original terminal spatial marginal.
No unproved concentration of the true source future is invoked.

The balances
\(\epsilon=u^{p/[\sigma(1+p)]}\) and
\(a=u^{p/(\beta+p)}\) give exactly
\[
 \kappa_{\rm BV}
 =\min\{\beta p/(\beta+p),\,p/[\sigma(1+p)]\}>0.
\]
The bounded smooth physical cutoff contributes \(O(u^p)\), which is
smaller since \(\kappa_{\rm BV}<p\). Large lags are bounded trivially.

## 2. BV extension and exponential averaging

The half-line estimate is uniform in both spatial and velocity
thresholds. A Stieltjes decomposition of a bounded BV velocity test
therefore costs only its sup norm and total variation, never its
Lipschitz constant. Averaging the true source cohorts with
\(\lambda h^{-1}e^{-u/h}\,du\) yields
\[
 \sup_{t,x}|A_{f,h}-B_f|
 \le C(\|f\|_\infty+\operatorname{TV}f)
       (h^{\kappa_{\rm BV}}+e^{-t_*/h}).
\]
The initial seed or missing lag is exactly the displayed exponential
error. This is a BV-dual/CDF estimate, not a phase total-variation
estimate.

For arbitrary BV representatives one may use their right-continuous
versions, or use both open and closed half-lines in the Stieltjes
decomposition. In the claimed terminal age populations, individual
velocity points are null because \(n_{h,t}\ll\mu_t\) and the original
velocity marginal is atomless. Thus the representative convention
does not change any displayed age-population pairing. The principal
owned-chart conclusion uses smooth tests, where no convention arises.

## 3. The reaction and the ordinary source remain distinct

The product rule for \(T_h f(V)\) includes the true POSTvalue at a
distinguished source. It produces
\[
 \partial_t\rho_{f,h}+\partial_xj_{f,h}
 =s^{\rm ordinary}_{f,h}
       +h^{-1}\{\lambda\zeta Q_\Gamma f\,\mu-\zeta f\,n_h\}.
\]
The ordinary term is the expectation of \((1+T_h)\) times the actual
history-dependent tested generator, together with the physical cutoff
terms. It need not be a state-projected row unchanged by the posterior
weight. Its cumulative absolute size is bounded using
\(E T_h(t)\le C\), the uniform tested upper-row estimate, and compactness
of the velocity test.

The cumulative reaction is exactly \(h^{-1}(B_f-A_{f,h})\).
Accordingly the signed cumulative source is
\[
 O_f(1)+O\bigl((\|f\|_\infty+\operatorname{TV}f)
             [h^{\kappa_{\rm BV}-1}+h^{-1}e^{-t_*/h}]\bigr).
\]
For a compact smoothed interval indicator of width \(\epsilon\),
the even-row second-difference estimate is
\(C\min(1,|w|^2/\epsilon^2)\); its stable integral is
\(C\epsilon^{-\sigma}\).
This gives BVC11--12 with precisely the stated separate smoothing
cost and with the genuine temporal boundary atoms retained.

OCC's compact entropy adjugate identity uses a bound for the
cumulative source \(G_f\). The improved clock is therefore lawful for
this EXTRA entropy stretch. It does not reduce the Jordan variation
of the phase source, the mass/momentum cemetery completion, or the
base chart's other clocks. BVC states this separation explicitly.

## 4. Uniform BV physical modulus and the supremum over tests

At two original times separated by \(\delta\), velocity half-line
disagreement is at most
\(Cb^\beta+C\delta^{p/\sigma}b^{-p}\).
The balanced exponent is
\(\beta p/[\sigma(\beta+p)]\).
Spatial threshold disagreement supplies
\(\beta p/(\beta+p)\).
Thus the stated
\[
 \kappa_0=\min\{\beta p/(\beta+p),
                   \beta p/[\sigma(\beta+p)]\}
\]
is correct. Convolution by \(\Gamma\) does not increase either sup
norm or BV variation. The physical modulus is uniform in the whole
indicated BV unit ball.

At fixed \(h\), actual finite-source-count domination gives narrow
continuity of the weighted law at deterministic times. Its spatial
and velocity marginals are atomless by domination by the ordinary
law. The continuous CDF representative is therefore compatible with
the fixed-\(h\) common observation and completed inverse chart.
For smooth compact tests the exact owned potential is the physical
CDF composed with that same inverse.

For every such test on a represented positive cohort arc \(\gamma\),
the SAME pointwise upper bound is
\[
 C\{h^{\kappa_{\rm BV}}+e^{-t_*/h}
       +[\operatorname{Var}t_\gamma+
          \operatorname{Var}x_\gamma]^{\kappa_0}\}.
\]
Its constants are independent of the test's steepness. Hence taking
the test supremum BEFORE integrating is legitimate. Cohort mass
\(O(1/h)\), integrated physical variation \(O(1)\), and concavity give
the claimed scaled bound
\(C(h^{\kappa_{\rm BV}}+h^{\kappa_0})+o(1)\).
No step-test chain rule, potential total-variation estimate, or
separate rebuilding of the chart for each test is needed.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The bounded mark density smooths \(V^{\rm ord}+w\) in an auxiliary
comparison with the unchanged ordinary future. It does not smooth
the true source future by an asserted coupling theorem. The signed
reaction cancellation then acts only AFTER spatial cumulative
integration, so it cannot be promoted to a reduction of source
Jordan mass.

SUPPORTING_VERSIONS:
- LCF, communication_linear_age_entropy_cdf_limit.md,
  1e10d09d9e695c89115054989bf6f36dfe4d8f75.
- Independent LCF audit, pairing_audit_linear_age_cdf_limit.md,
  895854487ef638fcec8a7cea6306f7f000ac4d80.
- OCC, entropy_owned_chart_compact_entropy_calculus.md,
  5697a2620905ca513212dd908f0ba104edf18ed5.
- OMB, communication_owned_cohort_physical_motion_budget.md,
  8ed9f0bf2ccd79ffd62e209a9a79692d24e679c2, and independent
  pairing_audit_owned_cohort_physical_motion.md,
  86cce8b6a8b014913fc1b838d90d17c73fb94eb2.

ISSUES:
No material gap found. The bound rules out obtaining an order-one
entire potential displacement merely by steepening a uniformly
bounded BV velocity test. It does not control the derivative/source
trace that an actual activation mechanism would require.
