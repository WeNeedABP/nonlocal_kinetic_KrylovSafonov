# Root audit of the microscopic annular intervention ledger

Date: 3 November 2026. Reviewer: /root.
Source: defect_microscopic_annular_intervention_ledger.md,
2203faaeef08cc62984797dfc6ff19833465836d.
Verdict: NO_GAP_FOUND in MIL1--6, including its explicit unresolved
spatial-copy trace. I requested the microscopic-shear clarification
before this frozen version and checked that it is present.

The annular intensity is at most C R^(-2)delta^(-sigma). Over the slab
H R^2 the stated counting-measure likelihood is a true finite-intensity
exponential martingale. Its jump factors lambda/k are at most one, and
its continuous factor is bounded by exp(C H delta^(-sigma)). This gives
the R-independent density bound, conditional normalization at the slab
start, and unchanged initial label/phase distribution. Disjoint small
marks retain their original compensator under this finite-annulus change.

The new receiving measure is pointwise at most the old one at the SAME
retained history. Density domination therefore transfers the actual
fidelity and jump energy exactly as written. The continuous BV source
does not disappear. Its additional drift is the displayed finite
annular integral of (lambda-k)Delta c; Cauchy--Schwarz against the new
or old bounded-comparable annular measure, followed by the likelihood
bound, gives C sqrt(H delta^(-sigma)L_delta E_P^jump). This verifies
MIL7 without replacing it by a linear-alpha estimate.

Under Q the annular counting measure has a deterministic compensator
relative to the retained filtration. Its Poisson property and independent
future increments relative to the initial history follow from the
exponential formula for bounded mark tests. The smaller martingale can
depend on previous annular marks, and the proof never assumes otherwise.
Using the very same annular marks in the comparison path gives the exact
pathwise differences in MIL8. The smaller bracket is bounded by
C delta^(2-sigma); Doob over H R^2 and one deterministic integration give
the R^2 and R^6 mean-square estimates in MIL9.

For the full phase Gaussian with covariance D_R C D_R^T, the squared
whitened displacement has expectation at most C_H delta^(2-sigma).
The total variation distance of two translates is bounded by a constant
times the whitened displacement. Averaging their conditional kernels,
with the SAME immutable label, proves MIL11. This uses neither a profile
modulus nor independence of the smaller noise and annular marks. It
applies after adding the observation Gaussian. It does not compare the
unsmoothed rough-profile evaluations.

The allowed outgoing shear x+theta R^2 v is a uniformly bounded map
in D_R-scaled phase coordinates. A fixed physical shear would contain
a theta/R^2 matrix entry there and is correctly excluded. The corrected
source makes this restriction explicit.

LRV applies directly under Q because its lower row and actual receiving
energy have both been retained. Integrating LRV gives MIL12, with exact
X and a velocity copy. The new spatial blur has not been paid by that
argument. The source's static example does not assert positive-time
purity or a target counterexample. The note therefore supplies a valid
microscopic change-of-law experiment, and leaves precisely the genuinely
dynamical spatial-copy loss identified in its conclusion.
