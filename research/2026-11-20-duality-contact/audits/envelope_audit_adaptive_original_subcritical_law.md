# Independent audit of ASL35: adaptive labels on the given original law

20 November 2026. Auditor: `/root/envelope`.
Source read in full:
`../notes/original_adaptive_label_penalty_on_original_subcritical_law.md`,
exact blob `7136458b370f85662e77fcf0d62fdeb4aedbc09a`.

Verdict: **NO_GAP_FOUND in the stated 0<sigma<1 original-law theorem and
the separately stated all-order algebra.** No claim beyond that scope is
made by this audit.

## Exact composition and signs

The constrained phase/label cost is convex. Its scalar Moreau envelope
has derivative kappa(h-b), and the mean-label prox map is one-Lipschitz.
The receiving target change therefore has remainder at most
(eta_source-eta_receiver)e+kappa e^2/2. Since the fixed-target mean-label
change is d_l+S_l, eta_receiver-eta_source=kappa(d_l+S_l). Young gives

    remainder <=delta G_l+kappa d_l^2/2
                              +kappa[1+1/(2delta)]e^2,

using the genuine strong-convexity gap G_l>=kappa S_l^2/2. This retains
the actual receiver optimizer, not a selected candidate labelled as
optimal.

The conditional atom mark probabilities sum to one and turn the pulled
row into the original atom integrals under u=theta_l w. The original
center row divided by the pulled row is at most rho=Lambda/lambda_*.
With delta=1/(2rho), half the original gap remains. The atom birth
coefficient is exactly 1-[(3+rho)/2]kappa epsilon. The center source is
-eta(D+L_original)ell, so its birth allowance adds kappa epsilon B
to the kappa(1+rho)epsilon B from the target increment. This verifies
the displayed (2+rho)kappa epsilon and both kappa a terms in A14.

Only (L_original-L_pulled)K_frozen remains as an operator mismatch.
There is no hidden unmatched original-label generator.

## Original receiving tails and the subcritical price

The recession slope bounds the global frozen-target phase Lipschitz
constant independently of kappa and the bounded finite-stage amplitude.
Thus the small-mark absolute integral is finite precisely in the stated
sigma<1 use. For large marks the point-mass competitor bounds the
receiving frozen-target value by the ORIGINAL receiving F plus the
quadratic actual-center label increment.

At every pre-exit large jump the receiving F is at most M. A last exit
jump contributes its TRUE F_tau. Positive compensation and the stable
lower bound therefore give the stated CMT+Q_0 bound for the entire
receiving integral. The full center label energy pays the remaining
kappa epsilon Q_0. No incoming density or bounded post-exit value is
inserted.

The combined q penalty is finite by the full-tail cancellation already
proved in OAC/LSP. On the live sender H_kappa<=F<=M, its displayed
height-dependent price is bounded by P_M.

## Same-law calculus

For sigma<1 the small jumps have summable absolute variation on each
finite time interval. The finite number of large jumps has finite
realized total variation as well, without requiring a finite expected
large-jump first moment. Together with X'=epsilon_0 V this is an SBV
path with only the stated absolutely continuous drift and jumps.

A locally Lipschitz state function composed with this path is BV and
its variation is bounded by the absolutely continuous time variation
plus the path variation; hence it has no extra Cantor part. At almost
every time the actual short displacement agrees with the free-flow
one to o(h). Phase Lipschitz continuity makes the corresponding
composition error o(h).

The upper Dini source inequality is available at EVERY source by
testing a fixed active smooth competitor. This is the necessary
pointwise ingredient: a Lebesgue-a.e. phase derivative alone would
not have sufficed on the possibly singular original law. The actual
jump differences are absolutely summable at the finite stage;
compensation, localization, and monotone truncation of nonnegative
costs then give the asserted stopped inequality on the unchanged law.

## Label work and remaining scope

The actual adaptive jump splits into the original candidate increment,
the paid fixed-target reselection, and a target-change response bounded
by the actual center-label jump. Squaring this decomposition and using
the same original atom-marking lift gives A23. The pointwise label error
A5 and the original nonnegative F supermartingale give the terminal
and maximal estimates with the real source allowance Q_0.

The note correctly does not infer uniform phase regularity of the
composed beta(t,z)=b(t,z,ell(t,z)), collapse a barycentric kernel to an
original point, or extend the SBV proof to sigma>=1. A separately
priced joint phase Moreau construction and actual-occupation time
calculus are genuine additional work.
