# Audit of the terminal focal law for one concave envelope

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.
Candidate: `../notes/mollification_terminal_focal_single_law.md`,
precision revision 2, Git blob
`8d018e78ec1e1dc60097557ee1a3cf06bc04395b`.

Verdict: **NO_GAP_FOUND** in the stated one-envelope construction,
conditional on its explicit contact compactness, original source buffer,
and continuous/lower-semicontinuous annular cost hypotheses. The prior
version 0224cc3 was read in full, then its exact revision diff was checked.
The analytic input `mollification_concave_metric_payment.md`, blob
`d85d2f59f7b635d8ed00986321c704eb4a6d58da`, and the complete SCM32
uniform source lemma were also read and reconstructed where used.

Three precision changes were requested during review and are present
in this frozen version: time Lipschitz regularity only on buffered low
sublevels; good hitting levels formulated through generalized inverses
and jump endpoint exclusions; and an explicit annular continuity/lower-
semicontinuity premise for retained original-contact costs.

## 1. Terminal envelope and analytic payment

The upper terminal limit is obtained with a fixed finite contact velocity
and a=Y. A strict sub-plateau near-minimizing sequence has bounded contact
position and velocity by the declared compactness; Q tending to infinity
forces a−Y to zero, while cV tends to zero. This proves the matching
lower limit. The high-plateau alternative and the same compactness give
continuity and local uniform terminal convergence. The proof only needs
time Lipschitz bounds on strict buffered low sublevels, as revised.

For u=U+S(T−t), the deterministic source cancels before taking the
concave power. The gradient-ball reserve is an actual full-mark lower
bound. Its Young exponents give the displayed integrable critical
logarithmic schedule. Retaining ell times the row-free concavity
integral is legitimate because every widened row is at least ell.
After absorbing half the reserve, replacing the row by the minimizing
row for F can only improve the upper source inequality. This is done
before choosing an actual new law.

## 2. Uniform regularization and actual rows

On each interval ending before the focus, the transformed F is bounded,
spatially Lipschitz and semiconcave, with finite constants. SCM32's
uniform positive Jensen estimate therefore permits a spatial mollifier
chosen AFTER that terminal truncation. No time-varying mollifier derivative
is suppressed. Sampling stays in the original declared low-contact buffer.

The selector's lower/upper bounds are lambda/2 and Lambda+lambda/2,
and its sign error is at most the stated integrable multiple of
e min(|w|^kappa,1), with sigma<kappa<2. The positive fixed e makes
its annular coefficients continuous. F's terminal continuity gives
q_e(T,Y,w)=m for every fixed nonzero w despite divergent Q.

Finite-rate thinning followed by the same stable tightness and paired-
core limit constructs a law for this continuous row. The small quadratic
core bound prevents a hidden Brownian component in the limit. The kinetic
lift retains X'=V and the original-sized velocity marks. No uniqueness
claim or unchanged-law assertion for a different selector is needed.

## 3. Honest exits and literal endpoint convergence

For cadlag paths under J1 convergence, continuous scalar observations
have corresponding running maxima. Away from discontinuity levels of
their generalized inverses and exact jump endpoint levels, the exit
times and literal post-exit evaluations converge. A strict jump crossing
retains its overshoot; a continuous crossing has a continuous endpoint.
The exceptional levels are countable pathwise. Fubini permits deterministic
levels in each open source buffer, or independent continuous thresholds
specified at birth. Neither is future-survival conditioning.

Using these buffered levels, the bounded continuous F passes at the true
stopped endpoint, including at the terminal focus. The discount has a
finite continuous terminal value because its derivative is integrable.
This proves the endpoint passage without clipping an overshoot to the
stopping level or replacing the stopped time by T.

## 4. Original contacts and nonnegative costs

On preterminal compact strips the sampled contact controls lie in a
compact action set, and their closed contact graph survives weak limits.
The retained finite-annulus costs in revision 2 are explicitly continuous
or lower semicontinuous and nonnegative in the sender/contact/mark data.
Portmanteau/Fatou therefore passes them with their actual occupation and
past tests; increasing annuli then restores every original receiver.
Arbitrary Borel coefficient-weighted costs are correctly excluded from
this inference. The construction remains valid with R=0 if no such
contact-cost input is supplied.

At T the canonical identity Y=X+cV gives X_T=Y_T, since V_T is finite
cadlag and c(T)=0. The terminal height is consequently the stated
infimum of the ORIGINAL receiving field at X_T. The theorem concerns
one chosen envelope and its own selected row. No two-color common law,
single-time reserve trace, or alpha-uniform receiving compactness has
been inferred. Those limitations are material and are preserved.
