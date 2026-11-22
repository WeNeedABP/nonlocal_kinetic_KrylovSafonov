# Independent audit of the operational logarithmic classifier budget

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/communication_operational_logscale_classifier_budget.md`,
exact blob **`a09cff9284b5d4f404f2c8ed5c49ae3aba165d1c`**.
Verdict: **NO_GAP_FOUND in the stated finite-law and declared limit scope**.

This review reconstructs the new classifier deduction from TAR35 and
MAP29. I previously audited TAR35 and supplied the HSC/NHC/CHK law
interfaces; this is an independent verification of the new deduction,
not an assertion of independent origin for all its inputs.

## 1. Original receiving height and the actual classifier

OL2 implies `Theta_j<=alpha mean_U F_0+c_0 alpha` and
`1-Theta_j<=alpha mean_U F_1+c_0 alpha`. The right sides are
nonnegative. Clipping Theta_j to [0,1] therefore gives both own-error
bounds, including the cases Theta_j<0 and Theta_j>1. TAR's two actual
operational marginal inequalities then give OL6 with no normalization
of their masses and no removal of their paused-calendar atoms.

The common-velocity MAP estimate survives averaging and clipping.
For Euclidean base distance r<=1, TAR's time exponent 1/sigma is
strictly larger than kappa=1/(1+sigma), so the fixed-box bound
`D_R<=C_D r^kappa` is valid. Taking C_D>=1 and C_s>=0 gives OL7 with
`C_m=C_s+log C_D` and no exponent-dependent hidden constant.

## 2. Good levels and observations

For the stated alpha<=1/16, delta_j<=alpha and
1<=zeta<=1/alpha, the quantity
`s=2b alpha zeta+2delta_j` lies in [0,1/4]. Thus the logarithm in
Section 3 is legal, and `-log(1-s)<=2s` gives exactly the coefficients
`4b/kappa=1/4` and `4delta_j/(kappa alpha)<=4/kappa`.
The fixed separation `c_* exp(-zeta/4)` also covers r>1 after choosing
c_*<=1. Compactness and continuity make the good sets closed, and
distance-to-set comparison gives a Borel nearest-set classifier.

For an actual point in its own good set, observation error requires
noise displacement at least half that separation. With epsilon=e^-zeta,
Markov's inequality gives the exponent `3 beta zeta/4`. Empty-set
cases are covered by charging all points of the missing class to the
already displayed own-error outlier term. No source is evaluated at
the noisy observation.

## 3. Scale integration and the deterministic Gaussian scale

Tonelli and the elementary bound

    int_1^(1/alpha) 1_{e>b alpha zeta} d zeta <=e/(b alpha)

prove OL13. The exponential tail is integrable over that entire
interval, uniformly in alpha. Averaging over [L,2L] gives OL14.

For Gaussian noise, a larger noise amplitude is obtained from a
smaller one by independent Gaussian postprocessing. The optimal
unnormalized Bayes error cannot decrease under that operation: any
randomized postprocessed decision can be replaced by an optimal
deterministic decision for the more informative observation. Hence
the selected scale may indeed be replaced by the fixed finer scale
e^(-2L), without selecting a scale based on the individual source.

## 4. Scope retained

All estimates concern the literal pooled physical and paused
operational base measures. The constants retain their declared fixed
receiver/source radius dependence. The classical and finite-law
errors are removed at fixed alpha before the native limit. The note
does not infer positive overlap, an adjoint density, a projected
coefficient row, or a native-field substitution from this observation
budget. Those exclusions are mathematically necessary and are stated.

No source edit is requested.
