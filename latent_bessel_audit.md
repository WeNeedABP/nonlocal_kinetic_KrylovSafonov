# Review of the actual-time latent Bessel variance budget

CANDIDATE_VERSION: complete LBI1–LBI4 in `latent_bessel_probe.md`, frozen
Git blob `c06eabce30f3f1024f16eddcfaf85e35089d923f`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Parent worker `/root/theorem_interface`
read the complete frozen candidate and reconstructed the formulas and
limiting arguments. The separate child `/root/theorem_interface/latent_bessel_probe`
wrote the proof. The parent assigned the latent-noise direction, discussed
the signed-weight mismatch and a two-atom diagnostic, and flagged the
negative exit-source issue before the candidate was frozen. The bounded-
label repair and the Gaussian collision estimate were developed by the
child. This is a separate-worker shared-discussion review, not a blinded
review, formal verification or external certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked the algebraic label identities, the
prior-uniform upper bound on the physical collision contribution, and the
actual-time signed compression inequality for un-killed global finite-
perturbation laws with `1<sigma<2`, fixed m,c>0, a bounded deterministic
start, and arbitrary measurable even radial/base coefficients in the stated
ellipticity interval. Constants are independent of microscopic cutoff and
radial complexity. Not checked or claimed: a bound on the unweighted GP4
flux, a stopped-law or arbitrary signed-source extension, any uniform
near-local limiting constant, or the target Holder estimate.

VERDICT: **NO_GAP_FOUND** in that exact scope.

## Reconstructed fragile calculations

The Bessel Fourier derivative gives
`eta j_m=-m partial_v(R_v j_m)`. Multiplying the original prior by a fixed
increment coefficient before convolution therefore gives both the mean
identity and the special covariance commutator LBI1.6. The sign in the
flux identity is correct: `pU=-m partial_vR_vp`, so integration by parts
turns the desired flux into `integral U_x[p-log(1+p)]`.

For the Pearson functional, the physical jump variation is
`2 eta delta_w U-delta_w(U^2)`, averaged over the original state, label and
Gaussian. It equals the decrement of the squared estimation loss. This
gives the covariance-minus-square formula and, more usefully, bounds its
large-jump positive part by the unshifted Bayes risk, at most m. The
coefficient is evaluated at the original state throughout; it is never
treated as independent of that state.

The Gaussian covariance determinant is `c^2 h^4/18`, so the vertical
inverse entry is exactly `3/(ch)`. The centered second-derivative Gaussian
score has second moment twice the square of that entry. A vertical shift
a has likelihood-ratio second moment `exp(3a^2/(ch))`; conditioning on the
observed state only decreases this moment. The displayed fourth moment
of the shifted posterior mean follows from Cauchy–Schwarz and the eighth
moment of the Bessel label. The fourth and eighth moments in the proof
are the correct gamma–Gaussian moments.

For `|w|<=sqrt(h)`, evenness permits a centered second difference. Move
that difference onto the Gaussian kernel before estimating, while keeping
the label and original-state coefficient fixed. Taylor's formula leaves
the Gaussian second-derivative score against a shifted squared loss.
Cauchy–Schwarz and the preceding likelihood bound give `C|w|^2/h`.
The small-jump stable integral and the large-jump Bayes-risk bound both
scale as `h^(-sigma/2)`. This is integrable in h precisely in the asserted
range sigma<2. The argument requires no kernel derivative or coefficient
factorization.

The full-label collision expression may have an infinite negative part,
so the proof correctly does not apply an unproved full-label chain rule.
For the capped label ell_L, the density equation retains its full eta
flux, while the label equation has flux `p E[eta ell_L|Z]`. Differentiating
`q_L^2/p` thus produces exactly
`-2 integral p Cov(eta,ell_L|Z) partial_x U_L`, rather than a variance of
ell_L alone. The common Gaussian physical commutator contributes the
stated negative M_h energy and positive vertical energy.

The auxiliary Pearson dissipation and the vertical Schur complement
`c/18` give the factor `18m` in LBI3.3. Integrating the bounded-label
physical identity, dropping only nonnegative terms, and using the initial
and terminal bounds `0<=R_L<=m` gives the claimed uniform upper budget.
At fixed auxiliary epsilon>0, Gaussian posterior-score formulas control
the derivative of the removed label in L2(p), while fourth moments control
the covariance difference in L2(p). Their product therefore converges in
L1 over the physical/auxiliary rectangle. This justifies passing the
signed compression term, not merely applying Fatou to an unsigned
quantity. Finite first phase moments for sigma>1 and bounded label tests
justify removing spatial cutoffs; no second moment of the stable process
was used.

The final limitations are essential. A lower bound for the conditional
variance would not by itself compare signed integrals containing U_x.
For killed laws, a negative source has the opposite Pearson sign and
contains `U^2-2eta U`; its positive part is not paid by the label variance.
The candidate explicitly leaves both interfaces unresolved, so this
review does not convert the weighted budget into a flux or occupation
estimate.
