# Independent audit of NAC28 native short-step information loss

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Status: **NO_GAP_FOUND in the stated short-time calibration.**

Audited source: `../notes/receiving_native_short_step_information_budget_test.md`,
NAC28 v2, blob `1b1a1746a39813d08532aafa169729289bdc69bb`.
Read completely. CCG28 v2 and its derivative computation were independently
audited in this run at `material_audit_common_bit_coarse_cauchy_current.md`,
blob `bdc521ce73b99c309472486912143957fb96be63`.

## 1. Fixed compact experiment and exact common row

CCG's k=1 identity gives a strictly negative velocity entropy current when
c-a epsilon_0>0. Truncating both fixed Cauchy priors to [-R,R] preserves
uniform two-sided density-ratio bounds. Since |L f_(1/2)|<=2 f_(1/2),
the smoothed densities and generator images converge in L1 and the
uniformly bounded binary first variations pass the current to one fixed
finite R with the same negative sign.

The translated broad spatial Cauchy factors have ratios tending to one
uniformly as their scale M increases. Thus their velocity current tends
to the one-dimensional current. The initial transport pairing is exactly
zero: its velocity flux is odd, whereas both densities and their binary
gradients are even in velocity. All factors in this pairing are integrable
because the initial velocity priors are now compact.

The excess full-stable current can then be restricted to one symmetric
finite annulus. The omitted paired L1 kernel contribution is bounded by
C(r_*+R_*^(-1)), with the BASE bounded binary gradient. Fixing the two
endpoints preserves a strictly negative complete initial current.
The row lambda+b(x)1_E is thereafter the ACTUAL common row, not an
unpriced approximation. It is a full lower Cauchy baseline plus one
nonnegative finite-activity channel, with phase-smooth plateau coefficient.

## 2. Actual short-time law and plateau estimate

The construction by an additive Cauchy process and a dominating finite
Poisson channel with acceptance b(X)/(A1-A0) gives the displayed common
row and keeps all receivers. Up to a plateau exit it coincides with the
appropriate translation-invariant reference under the same drivers.

With |V_0|<=R and hR<=1/8, plateau exit implies
sup_(s<=h)|L_s^(i)|>=c/h. Marks larger than c/(2h) have probability O(h^2).
The remaining symmetric compensated martingale has second moment O(1),
so Doob at threshold c/h gives another O(h^2). There is no truncation
drift. Hence the actual/reference terminal phase laws differ in TV by
O(h^2), while all actual trajectories after exit are retained.

## 3. Complete kinetic L1 expansion and nonlinear entropy

For the fixed product Cauchy observer, the paired difference between
translation directions (r,1) and (0,1) splits exactly into one spatial
second difference and two products of first differences. Their L1 norms
are bounded by

    C min(r^2 w^2,1)+C min(|rw|,1)min(|w|,1).

Integration against the full |w|^(-2) measure gives
C |r| log(e/|r|). The same bound holds for the bounded even reference
multipliers. All translation generators commute. Duhamel interpolation
between int_0^h L_r dr and h L_0 uses only probability convolutions,
so its error is O(h^2 log(e/h))=o(h).

The compact initial ballistic shift has its usual L1 first derivative.
The fixed Cauchy kernel is in the baseline L1 generator domain, and the
annular generator is bounded on L1. These facts prove the complete
reference expansion P_i^ref(h)=P_i^0+h G_i+o_L1(h), including transport.
The actual O(h^2) TV error preserves the same expansion.

The base posterior is uniformly interior: both spatial translated Cauchy
ratios and smoothed compact velocity-prior ratios have fixed bounds.
NAC11 is valid globally in Y relative to such a fixed interior X. Near
X it follows from bounded entropy gradients; away from X, its L1
separation controls both total masses and hence both entropies.
Pointwise differentiability plus this estimate and uniform integrability
of (P(h)-P^0)/h justify the integrated nonlinear entropy derivative.
Thus the actual complete observed entropy debit is at least c h.
This is stronger than a merely formal first-variation calculation.

## 4. The genuine native martingale budget

The terminal target g(X_h) equals the original bit on the event of staying
in the initial plateau. The same O(h^2) exit estimate gives both its L1
and squared error. The conditional expectation F_t=E[g(X_h)|F_t] is a
bounded martingale under the ACTUAL common Markov law. Its deterministic
Markov field is used without asserting new classical regularity.

Conditional Jensen yields the uniform-time L1 error. Orthogonal
projection gives

    E(F_h-F_0)^2<=E(F_h-I)^2,

so the optional and predictable bracket expectations are O(h^2).
Because I belongs to the initial sigma-field, F_t-I is also a martingale;
Doob's L2 bound proves the maximal error and the stated bit-change bound.
No independent future label, reset, killing, or altered row is introduced.

## 5. Scope

The fixed law and observer therefore have a native error budget at most
C h^2 and an entropy debit at least c h. A uniform short-step payment by
C_* epsilon^beta fails for beta>1/2. The example does not rule out a
square-root bound. It does not prove a small SAC absolute-curvature or
absolute-transport budget, and its terminal field depends on h. It cannot
be restarted and relabeled as one fixed macroscopic native solution.
Those qualifications are stated expressly and prevent a false target
counterexample or an overbroad obstruction to the remaining research.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
