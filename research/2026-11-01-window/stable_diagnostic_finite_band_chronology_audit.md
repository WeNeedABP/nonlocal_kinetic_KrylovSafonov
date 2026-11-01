# Audit of the finite-band weak moving-label chain rule

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND** in FWC1--5 under the stated actual upper-q
semimartingale and fresh-category hypotheses. Source:
`stable_diagnostic_finite_band_weak_chronology.md`, blob
`8d94a2ad1f439542d9d2c9b6bf9a8a5163789f20`.

## FCA1. Conditional actual paths supply the required traces

With a finite retained band, the full time/q clock has finitely many
scheduled times. RSG preserves the compensators of the remaining
physical jumps after this enlargement. A bounded terminal payoff has
a bounded Doob martingale on that same filtration. Its product with
the smooth observation kernel has the actual predictable state drift
and the OPTIONAL jump covariance; the latter is not silently replaced
by a state-only endpoint function.

The displayed L1_y estimates follow from the first spatial kernel
derivative, second velocity kernel derivative, the actual V second
moment, and the square-martingale/mark-second-moment Cauchy--Schwarz
bound. Between scheduled atoms, the expected optional covariance
measure is absolutely continuous in time and y: a dt-null time set
has no remaining physical events, first on each finite annulus and
then by their countable union. The finite expected absolute measure
from FWC2 supplies a scalar Radon--Nikodym density on the product
space. Fubini then gives an integrable L1_y derivative for almost
every retained clock. This avoids an unsupported Banach-space
Radon--Nikodym assertion.

At scheduled atoms, cadlag physical paths and L1 translation
continuity give the actual pre/post traces. The impending Gaussian
factor is included in the pretrace and removed in the posttrace.
All these are traces of the SAME conditioned physical path. Full
clock points after the terminal can be integrated out by their
independence from the complete original/A history through that
terminal, as clarified in the inspected version.

## FCA2. Janossy integration retains deletion and survival exactly

For fixed future configuration, the independent Poisson past is
averaged BEFORE applying entropy. Weak differentiation of its
Janossy series gives the interior conditional-pair derivative, the
negative exponential term -lambda M0, and the posttrace boundary
integral of Mqplus. The weak Leibniz boundary follows by integrating
along each fixed full-clock curve; it differentiates neither the
inserted atom coordinate nor a counterfactual continuation kernel.

The outer future Janossy series contributes +lambda H(M0) and the
negative PREtrace entropy at a future point reaching current time.
Together they give exactly

    integral {DH(M0)[Mqplus-M0]-H(Mqminus)+H(M0)}nu(dq).

Its incoming Bregman form is FWC7. In particular the entropy loss
from forgetting the newly past label is present. The finite-band
number and bounded payoff/cap make all simplex boundary integrals
finite; the conditional derivative bounds justify the interior
Fubini passage. The bounded two perspective derivatives on the
cap cone justify the entropy chain rule after the past average.

The temporary STATIC velocity Gaussian contributes its own mixed
transport current. The corrected FWC4 retains P_delta alongside
P_R and invokes the fixed-positive-spatial-blur O(delta) estimate.
It is removed only in PBC's ordered passage. Omitting that term
would have changed the finite-parameter identity.

## FCA3. Terminal differentiation and the exact lag scope

The terminal weight variation is the actual finite-A source/flag
variation and recent exponential death. Its conditional projection
has the displayed bounded incoming rate. At a newly revealed B
terminal point the weight itself does not jump, and deterministic
selected-channel characteristics preserve the preterminal law. Its
only observation contribution is the tilted common Gaussian addition.
Thus the terminal weak identity has T_weight minus L_tilt, as stated.

At positive bases and finite selected intensity, the estimates make
both weak time derivatives locally L1 on the open (s,t) triangle.
The use of W1,1 absolute continuity on diagonal lines correctly yields
the fixed-lag identity for ALMOST EVERY lag, rather than on every
arbitrary prescribed line.

The good-lag construction is valid: first fix Q_j from the dyadic
strip scale a_j, then select ell_j in [a_j,2a_j] from the countable
intersection for finite bands and the chosen positive base-variance
sequences. Comparable scale keeps DGI/RFS constants uniform. This
does not differentiate a cutoff chosen as a function of a moving lag,
and it does not require an uncountable intersection of full-measure
sets.

Consequently FWC supplies the finite-band weak premise used in PBC.
The independently audited positive-blur passage then yields the
actual infinite-clock distributional critical balance on those lag
sequences. FCL identifies entropy values at their fixed-h diagonal.
No zero-spatial-blur physical-current convergence or coefficient
strictly below one has been proved by this chain-rule construction.
