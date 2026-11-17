# Independent audit of natural superposition and marked resets

Date: 2026-11-17 UTC. Auditor: /root/audit_pressure.
Candidate: NRS27 v1,
`notes/root_natural_forward_superposition_and_marked_resets.md`,
Git blob `583ed9a90d7b500a2c45f8335e213ff59512fdad`.

**Verdict: NO_GAP_FOUND in the stated path representation, flagged-reset
construction, and Palm/receiving identities.** This is written
mathematical review of a theorem application and the displayed
construction, not formal verification or an independent proof of the
external superposition theorem. No no-segregation conclusion is obtained.

## 1. Primary theorem and exact forward input

I independently opened the primary Roeckner--Xie--Zhang paper,
[Superposition principle for non-local Fokker--Planck--Kolmogorov operators](https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf),
and read Definition 1.1, Definition 1.3, equations (1.18)--(1.19),
Theorem 1.5, and the accompanying weak-integrability discussion.
The theorem has the probability-valued narrow-continuity and weak-test
scope invoked here. Its nonsymmetric tail condition is the logarithm
of one plus jump size divided by one plus current-state size. No
nondegeneracy or jump density in every coordinate is required; the
velocity-only jumps and zero diffusion are permitted. The choice
ell=1/2 is within its stated truncation convention.

I also read the COMPLETE CWG27 v2 source,
`root_retained_time_color_graph_and_common_forward_limit.md`,
365eddd66c37b4ff1eb362b1ef2024ded4e13b89. Its compact-test temporal
bounds plus uniform tightness give narrowly continuous colored phase
curves of constant masses. Its final full-mark passage gives exactly
the common Borel even q forward equation required by NRS, and its
Borel graph is a dt-marginal statement. NRS does not replace that
statement with an unproved path limit or a common Markov selection.

## 2. Natural drift and full logarithmic tail

Symmetrizing the small-mark linear term under q(w)=q(-w) gives

    b_ell=(1/2)int_(|w|<=ell)
       w q(w)[g(v+w)-g(v-w)]/g(v) nu(dw).

Bounded logarithmic derivatives and bounded unit-shift ratios of the
Student ground make its integrand O(|w|^2), uniformly in v. This
proves the bounded small drift and second moment. The kinetic x drift
is v and therefore has the required linear growth.

For |v| large, the split at |w|=|v|/2 in NRS7 is valid. Inside it,
g(v+w)/g(v) is uniformly bounded; outside it,
|w|^(-D-sigma)/g(v) is uniformly bounded and the remaining integral
is bounded by int g(v')dv'. This proves a uniform full large-mark
rate, including jumps into bounded receiving velocities.

For the logarithmic condition, |z|>=|v| gives

    log(1+|w|/(1+|z|))<=log(2+|v+w|).

The outer split is thus paid by int g(v')log(2+|v'|)dv'<infinity.
The inner logarithm is bounded, and bounded v is handled by the same
integrable tail. These are the full NONSYMMETRIC growth bounds;
using the paper's separate symmetric shortcut for Q would have been
incorrect. The resulting uniform large-mark rate and local bounds
also directly verify Definition 1.1's weak-test integrability without
an initial phase moment assumption.

## 3. Finite channel, compensation, and Euclidean flag extension

The product bound g(v)g(v')|v'-v|^(D+sigma)<=C gives the structural
eta receiver subkernel exactly. Its residual is nonnegative.
With ell truncation, writing that finite reset UNCOMPENSATED changes
the residual ordinary drift by MINUS a_* m_ell(v), where m_ell is
the small incoming reset displacement. Direct expansion verifies

    (b_ell-a_*m_ell).grad + compensated_residual
          + uncompensated_reset
       = b_ell.grad + compensated_full

on every test independent of the flag. Thus NRS10 has the correct
sign and is indispensable.

The off-support destination kappa(u) is Borel and satisfies
|kappa(u)-u|>=1, keeping every flag reset outside ell. Its jump size
is at most C(1+|z|+|v'|), so the full nonsymmetric logarithmic
condition costs at most a constant plus an eta logarithmic moment.
The residual small-jump moment is smaller than the original one;
m_ell is bounded. This verifies the external theorem's hypotheses
on the enlarged Euclidean state space, not merely on the two-point
flag set.

For a compact smooth flagged test Phi, averaging Phi(x,v,+1) and
Phi(x,v,-1) is a compact smooth phase test. Averaging the flagged
operator against the fair flag gives the original full natural
operator on this averaged test, by the compensation identity above.
Therefore each normalized colored marginal tensor fair flag is a
genuine weak solution of the enlarged forward equation. Separate
superposition and mixing preserve the immutable color while giving
the same state-only physical q in both colors. Extending the entire
operator by zero beyond the final time and holding the marginal
constant is legitimate if an infinite time domain is desired.

## 4. Actual characteristics and graph at flagged times

The martingale problem on compact smooth tests identifies the local
semimartingale characteristics after localization. There is no x jump
or continuous x martingale part, so X is continuous with derivative V
in the time-integral sense. The prescribed marginals put U in the
closed set {-1,1} at every rational time; cadlag paths put it there
at every time. A flag flip therefore singles out precisely the finite
reset component with predictable mark compensator
a_* dt eta(v')dv'.

A simple counting process with this deterministic bounded intensity
has the claimed Poisson count and finite count moments. This does
not assert independence of the resulting phase trajectory from the
clock or its receivers. The receiving formula NRS4 follows by applying
the marked compensator to F(t,X_(t-),I,v'). Since X is continuous and
I immutable, this is a predictable mark test for every Borel F,
first for a determining class and then by monotone class.

The time graph follows by expectation and nonnegativity from NRS2.
Its defect is also an admissible predictable reset test, because it
depends only on t, continuous X, and I. Its expected reset sum is
a_* times the zero time-integrated defect. Hence the graph holds at
every flagged reset almost surely, even for this fixed merely Borel
theta. This uses no weak convergence of Borel path observables.

Finally, optional sampling after each enumerated reset preserves
bounded localized physical test martingales. Summing these identities
costs only the finite expected count. Disintegration against the
actual product receiving measure, with a countable determining test
family, gives the stated conditional future martingale laws and their
almost-everywhere future graph. It does not require strong Markov
uniqueness or a single transition selection for every possible birth.

## 5. Scope of the completed interface

NRS closes the specific gap between CWG's forward marginals and an
actual marked path realization. It legitimately makes the reset Palm
births and count-weighted descendant formulas available. It retains
neither a mixed-out original birth timestamp nor an unobserved prelimit
history beyond what the theorem states.

Finite likelihood changes must still be proved for the chosen action.
A shrinking-age descendant need not have a bounded ordinary density,
and neither fixed-positive-age path convergence nor a weak diffusion
limit transfers a fixed Borel spatial graph automatically. Excluding
the two positive colors remains a separate mathematical obligation.
