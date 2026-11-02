# Independent audit of the spatial predictor and full-row noisy risk

Date: 2 November 2026. Reviewer: `/root/physical_response`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: full source read and separate derivation
by a different worker of SPR1--4 and ORB1--5.
VERDICT: NO_GAP_FOUND in the explicit auxiliary scopes.

Frozen sources: `covariance_spatial_predictor_current.md`, Git blob
`f9e84092138cfd6075a62fc90b8aabc78c9c1ea6`, and
`covariance_full_row_observation_risk.md`, Git blob
`8ce5579356327f65352d91e95da7835688fe14a3`. These notes do not prove the target.

## SPR reconstruction

With the initial binary label retained, optional sampling gives
`E|M_t-I|^2<=eta`, and the martingale square identity gives
`E[M]_T=E|M_T-I|^2-E|M_0-I|^2<=eta`. Clipping only decreases the
literal jump-square increments and the pointwise distance from the label.
Thus the original full-floor receiving energy, including all small jumps,
has the asserted total bound.

For `|v|<=R`, every receiver in the fixed unit ball has row density at
least `lambda(R+1)^(-d-sigma)`. Jensen over that ball therefore produces
the factor `(1+R)^(d+sigma)` in SPR2.3 without needing a density of the
actual source law. Its integration and the velocity beta-moment tail give
`eta(1+R)^(d+sigma)+R^(-beta)`. Balancing the two terms gives the exact
power `eta^(beta/(d+sigma+beta))`. The `eta=0` assertion follows by
letting `R` increase after using the exact zero budget.

For the fixed-scale current comparison, expanding the quadratic BCI formula
leaves only the conditional error `r=E[F-G|O]`, its covariance with the
same original row, and their translated values. Two-sided moderation of
the convolution kernel gives `p(o)<=B p(o+ell)`, which pays
`int p(o)|r(o+ell)|do<=B E|F-G|`. The stated quantitative rate follows
by Cauchy--Schwarz in physical time. A general positive convolution without
this moderation gives only the separately qualified compactness argument.

The remaining label `q(t,X_t)` has zero instantaneous velocity increment,
but can still correlate with the hidden coefficient under a blurred phase
observation. The note correctly retains that covariance and does not call
this spatial predictor a martingale or assign a transport derivative to it.

## ORB reconstruction

The time-dependent linear map `(X,V)->(X-tV,V)` removes the continuous
kinetic transport exactly. Its jumps are `(-tw,w)`; symmetric truncation
keeps the compensating drift zero. This works without a finite first
velocity moment. The fixed Student observation has relative first and
second directional derivatives bounded at scale
`A_t=rv^(-1)+t rx^(-1)`.

Each positive tagged convolution inherits those relative bounds. Applying
them to `log(p1/p0)` and differentiating the logistic map gives both
posterior derivative estimates with the factor `b(1-b)`. Along a small
receiving segment, `log[b(1-b)]` has bounded directional derivative, so
the centered second difference is controlled by its UNSHIFTED risk factor.
The covariance is exactly `b(1-b)(k1-k0)`.

Pairing `w` and `-w` BEFORE estimating yields the displayed second
difference covariance term and the nonpositive square. The stable radial
integral of `min(1,A_t^2 |w|^2)` is a finite structural constant times
`A_t^sigma`. Thus the risk lower differential inequality and its Gronwall
bound have the correct sign. The uncolored and colored convolutions are
absolutely continuous in L1: the centered translation bound on the fixed
kernel is integrable against the FULL original row. The bounded gradient
of the quadratic perspective justifies its stated L1 chain rule. No
modified process is being substituted.

For ORB4, differentiating
`(a-l)(u-a)/[a(1-a)]` gives the asserted interior maximizer. Substitution
gives `[sqrt(u(1-l))-sqrt(l(1-u))]^2`. The explicit garbling map has
`0<=A<=1-B`, so its comparison applies to any conditional probabilities
between the extreme endpoints. At cap `2Lambda` the bound is at most one
half, as claimed.

## Most fragile interfaces retained

The full-row estimate is for a positive-width noisy observation. Its
critical `C/h` rate diverges on noise removal; this cannot be replaced by a
uniform raw-position overlap bound. SPR removes velocity-label encoding
quantitatively on the original law, but its remaining spatial predictor
has no paid live transport derivative. Both limitations are explicit and
material. Neither note deletes the stable floor, assumes row symmetry,
or promotes a fixed-scale observation statement to the exact Holder target.

