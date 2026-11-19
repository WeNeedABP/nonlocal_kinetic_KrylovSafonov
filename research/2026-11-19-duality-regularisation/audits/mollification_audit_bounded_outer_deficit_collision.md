# Audit of the bounded outer deficit and original collision

Date: 2026-11-19. Auditor: /root/kinetic_mollification.
Frozen candidate read in full:
../notes/root_bounded_outer_deficit_collision.md,
Git blob 6d2f815040fbba8a4739572c414d2f0b36c97bcc.

Verdict: NO_GAP_FOUND in O1--O22, the fixed-scale actual/adaptive chain
scope, and the stated honest-source extension. This does not certify
an unsmoothed boundary, a long-history gain, or the target theorem.

Complete supporting reads: DW 57e9e47ff52ad02ae0ad31d81cbf8d525e0978fd
and its audit effe4c64a1e547537b6a49a33dab396a96b3efe3; BE
2a6ee3a3b7b6122b53bd7e9b89723665b355f978 and its audit
1b08747261e650da5ef65f6cc2dbcc4ad2b67104; BF
a05f02b63c31b004a8515f623612d08cbdb1e325, independently reconstructed
in the companion audit 40a4fb2989c83cf22b8cdb01e24e4d86cdebd670;
and the density-reference proof cc6ab22c6c96a8f65c7b07a3d7188a8a9ca15f06.
The weighted collision argument is reconstructed below, not inferred
from a comparison of functional values.

## 1. Exact first variation and its positivity

Write zeta=1-beta. Differentiating E=G(rho)zeta(4-zeta) along a
positive measure direction gives

    dE=w[(1+eta)zeta(4-zeta)+2beta(1+beta)]d rho
                                   -2w(1+beta)d e/F.

Substituting the original scalar first variation u/F=1-d/F leaves

    w[zeta^2+eta zeta(4-zeta)+(2+2beta)d/F].

This is exactly O6. All its terms are nonnegative because the scalar
point-deficit d is nonnegative at every original velocity. The
coefficient without eta and d is zeta squared; no signed linear
deficit term was substituted for it.

Integrating against the same prior replaces d/F by zeta and gives
(1+eta)G zeta(4-zeta), verifying O7. The value comparisons O4 follow
from 3<=4-zeta<=4; E<=3R follows from zeta in [0,1]. These value
comparisons are used for constants, never to compare collision signs.

## 2. Weighted likelihood transfer and positive Gaussian work

The coefficient C_y=2+2beta lies between two and four. In all
source-integrated likelihood or widened Hermite upper bounds it may
therefore be replaced by four only AFTER the positive kernel/source
integral is written. BE's primitive inequality pays the remaining
weight w(rho) under arbitrary translations and probability Gaussian
widenings. No arbitrary frozen rare-output weight is used.

The fiberwise component Bregman identity multiplied by w C_y is at
most 4D_w. The q=2 Cauchy/likelihood argument and O4 then give the
R sqrt(E/R) transfer in O11, including source receiver derivatives
through order two. The point ratio is frozen at the actual sending
state during these derivatives. The output normal, C_y and the
density elasticity are not differentiated.

For Gaussian marks, L>=2R0 and |c|<=2h give conditional mark
covariance at least R0 squared epsilon squared/2. The scalar point
profile estimate applies for every conditional mean and every Borel
output normal. Increasing R0 makes the alpha contribution small
even after the upper factor C_y<=4. Meanwhile its positive A_C
contribution is at least 2R_wide. Widening the spatial Gaussian by
at most two gives the pointwise lower comparison 2^(-d/2)R, while
BE's density-weight inequality gives its upper comparison R.

First truncating the Gaussian marks and then choosing E/R small
pays both the uniformly bounded tail and the retained likelihood
error. Dropping the nonnegative receiving Qconv and beta_C terms,
and subtracting the exact sending bound (1+a)E, yields O14. The
even Gaussian converts this work to half the paired second difference
with the correct factor two.

## 3. The adverse part is paid before the variable row

O6's pointwise nonnegativity gives
(delta_w^2 e_mu)_-<=2e_mu(sender), hence O15 after source integration.
This estimate pays the exterior stable tail but is not incorrectly
integrated on the infinite small-mark mass.

At the frozen point prior, alpha_point(sender)=(F/W)A_C(sender),
whereas each receiver is at most (F/W)A_C(receiver). Therefore

    delta_w^2[A_C-(2W/F)alpha_point]>=-delta_w^2 A_C.

The adverse part involves the POSITIVE spatial Gaussian curvature.
Its absolute Hessian is bounded by a widened Gaussian times
C epsilon^(-2); source integration is paid by BE's density-weight
comparison. This verifies the small-core A_C step without discarding
a possibly unfavorable signed integral.

Qconv and beta_C are positive convolutions of source Gaussians. Their
full source precision is at most C epsilon^(-2), even for an output-
dependent Borel normal. The elementary paired Gaussian lower bound
therefore gives their claimed sending-value control. O16's Qconv
bound follows from zeta squared<=zeta and eta<=a. The beta_C bound
is valid; one can even use self-adjointness of J to obtain
(W/F) integral beta_C dmu=integral G C_y beta<=4R.
The coarser bound written in the candidate is sufficient.

The second-derivative transfer in O11 controls the remaining alpha
error on every intermediate small-mark point. This proves O17.
Integrating it on |w|<r epsilon and O15 on the complement proves
O18, with BOTH radial powers r^(2-sigma) and r^(-sigma) retained.

The stable Gaussian minorant and the lower original row bound pay
O14. All remaining negative parts are bounded by Lambda using O18.
Choosing r first and the deficit threshold x0 second gives O19.
This order is feasible for every fixed sigma<2; no numerical size
of the resulting structural constant is hidden in a later limit.

For O20 the first three terms of the displayed decomposition are
positive Gaussian convolutions and sum to
 e_mu+(2C0/F-1)A_C. Their integrated sending mass is bounded by
C(R+E). The negative A_C term is controlled by its positive curvature,
with the full exterior bound supplied by the same density comparison.
Thus the global adverse bound is established before inserting the
variable row. Combining it with O19 gives O8 with the stated affine
choice of B. No source--receiver exchange or tail deletion occurs.

## 4. Adaptive passage and aligned physical/auxiliary entropy

The density rho is independent of the chosen direction. Since
zeta(4-zeta) increases on [0,1], the pointwise maximal conditional
perspective gives the minimal E. The endpoint-active MINIMUM chain
rule consequently has the required lower sign. At a fixed scale,
all exact tests and their two original velocity derivatives are
uniformly bounded over normal fields. The additional coefficients
are continuous functions of rho and beta on positive-mass fibers;
the bounded Gaussian/scalar envelopes control tails. Thus the DW/AEC
positive-segment and same-original-history approximation argument
applies without asserting convexity of E or differentiating a normal.
Countable approximation has the decreasing-minimum direction.

At c=0 a velocity mark changes no current-position density, so
Collision(R)=0 and H=4R-E gives O21 directly. At nonzero c, applying
the independently checked ABSOLUTE density-reference bound before
multiplying by the actual row gives the C Lambda L^(-sigma) loss
in O22. The lower collision constant was uniform for L>=2R0, so
increasing L to retain half its baseline is legitimate.

This does align the original collision with BE's bounded entropy
and favorable auxiliary Hessian. The sign remains useful only near
H=4R; the large-deficit term is retained and no global monotonicity
is inferred.

## 5. Actual sources and remaining scope

The exact source tests are e_mu and 4DR-e_mu. The former is
nonnegative, but normalized ratios retain the reference derivative.
At the matching scalar scale both tests are structurally bounded.
For a true large-mark exit, O6 is at most a constant times the
Gaussian backward weight S_x^*w(rho). Its source-integrated value at
the actual receiving forecast is bounded by R through the translation
inequality. The radial exit rate therefore gives the stated relative
killing debit on the original law, including the literal overshoot.

The proof neither runs auxiliary heat backward nor removes its
positive observation width. It does not eliminate fresh-cohort birth
faces, infer an exact-position pressure floor, or supply a two-colour
common receiving component. Those remain separate obligations.
