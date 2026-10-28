# Independent audit of sign thinning before clipping the sharp martingale

CANDIDATE_VERSION: `entropy_approximation_sharp_martingale_thinning.md`,
Git blob `cbf650921983414ad3e42c9a703d458b339f5169`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separately running
agent, read the complete candidate and the full inherited
`sharp_profile_relaxed_martingale_realization_20261027a.md` (MRP), especially
its actual martingale, pointwise range estimate, moment bounds, and continuous
finite-variation-source convention. All sign, integrability, and bracket
calculations below were reconstructed independently. This is not formal
verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: SMT1--3 and its MRP/NBM interface, including
rate-independent bounds for an alpha-dependent family of finite channels.
The inward-channel macroscopic current and unrestricted kinetic regularity
target remain open and are not certified here.

VERDICT: NO_GAP_FOUND within the stated actual-MRP scope.

## 1. Finite change of law and the unclipped drift

For each fixed alpha and finite channel, the CDT likelihood is strictly
positive, bounded above by its finite exponential rate bound, and has
conditional expectation one given the initial tagged state. Its compensator
change is $K\mapsto K-J$. The lower bound $K-J\ge\lambda_0\nu$ and the
upper bound $K-J\le\Lambda\nu$ are uniform even when the finite rate grows
with alpha.

The exact MRP field $M_t=u_\alpha(-t,Z_t)$ is a square-integrable martingale
under the original law. Its jump at an actual velocity jump is the exact
receiving increment of $u_\alpha$. The finite change of law therefore gives
drift $-L_Ju\,dt$. Any continuous martingale part has zero covariation with
the purely discontinuous likelihood; no assertion that $M$ is purely
discontinuous is needed.

There is a direct integrability check. The sharp same-time modulus gives
$|u(t,x,v+w)-u(t,x,v)|\le|w|^\alpha$. Hence, for each fixed admissible
annulus $E$,

$$ |L_Ju|\le\Lambda\int_E|w|^\alpha\,\nu(dw)<\infty. $$

The inner radius is positive and the stable tail is integrable since
$\alpha<\sigma$. This deterministic bound may depend badly on the annulus;
only existence of each finite martingale identity uses it. New-law growth
moments provide square integrability of the actual field itself.

With $s=1-2I$ and $Y=I+sM$, even pairing and the selected sign give

$$ dY=dN-dA,\qquad dA=sL_Ju,dt\ge0. $$

The initial absolute value obeys $E|Y_0|=E|M_0-I|\le D\alpha$.

## 2. The changed-law moments pay the source budget directly

Under the changed law the same stable upper bound and initial beta moment
remain valid. The MRP maximal-moment proof thus holds with constants
independent of the finite removal rate. Applied to the deterministic
pointwise overshoot estimate, it gives

$$
\sup_tE_Q\operatorname{dist}(Y_t,[0,1])\le C\alpha,
\qquad
\sup_tE_Q\operatorname{dist}(Y_t,[0,1])^2\le C\alpha^2.
$$

The fixed inequality $4\alpha_0<\beta$ leaves room to pay the logarithmic
factors by a uniform spare moment. Reflection at the tag-one branch
preserves the distance to $[0,1]$.

Taking expectation of the unclipped drift identity now gives exactly

$$ E_QA_T=EY_0-E_QY_T\le D\alpha+E_QY_T^-\le C\alpha. $$

This is the decisive rate-independent step. It uses pointwise profile
control and the new law's own stable moments; it does not transfer the old
clipped source estimate through an uncontrolled likelihood.

## 3. Both clipping compensators have the correct sign and size

For $Y^-$ use the left derivative $-1_{\{Y\le0\}}$, and for
$(Y-1)^+$ use $1_{\{Y>1\}}$. Their nonnegative predictable convexity
compensators then satisfy

$$
E_QC^-_T
=E_QY_T^- -EY_0^- -E_Q\int1_{\{Y_-\le0\}}dA
\le E_QY_T^-,
$$

$$
E_QC^+_T
=E_Q(Y_T-1)^+-E(Y_0-1)^+
                  +E_Q\int1_{\{Y_->1\}}dA
\le E_Q(Y_T-1)^++E_QA_T.
$$

Both are $O(\alpha)$. Localizing the square-integrable martingale and the
finite drift first justifies the Tanaka expectations; the moment bounds
remove that localization.

For $U=\operatorname{clip}_{[0,1]}Y=|b_\alpha-I|$, the resulting source is

$$ B^U=-\int1_{\{0<Y_-\le1\}}dA+C^- -C^+, $$

with expected total variation $O(\alpha)$. The compensated jump-correction
terms have continuous compensators because their actual jump compensator
has a $dt$ density. The continuous local-time terms and $A$ are also
continuous. Thus the source is exactly continuous predictable BV, as
required by MRP7/SFC, despite the possible continuous martingale part of
the original continuous profile.

Since $U\le Y+\operatorname{dist}(Y,[0,1])$ and $EY_t\le EY_0$, the
uniform $O(\alpha)$ near-binary defect follows. Multiplying by the initial
sign gives the identical source-variation bound for the unchanged field
$b_\alpha$.

## 4. Energy comes from the bounded clipped field

Applying the quadratic identity to $U(1-U)$ gives

$$
E_Q[N^U]_T
=EU_0(1-U_0)-E_QU_T(1-U_T)
                   +E_Q\int(1-2U_-)dB^U
\le EU_0+E_Q\operatorname{TV}(B^U)\le C\alpha.
$$

If square integrability of $N^U$ has not already been established, first
stop at increasing total-variation/local-martingale levels. Boundedness
of $U$ gives the same uniform bracket bound; Fatou then establishes the
integrable full bracket and square integrability. This avoids multiplying
the unbounded raw profile by $dA$.

The actual jump contribution is exactly
$\int\Gamma_{K-J}b_\alpha\,dt$, bounded by this full bracket. A possible
continuous martingale contribution is nonnegative and causes no loss.
The original-kernel energy also obeys the stated bound through
$\Gamma_Kb\le(\Lambda/\lambda_0)\Gamma_{K-J}b$.

## Audited consequence

The exact MRP sharp field can undergo arbitrarily fast **finite** outward-
sign thinnings with constants independent of their rate or annulus. Its
clipping, sharp modulus, initial tag, structural characteristics, moment
bound, near-binary defect, continuous BV source, and full energy all retain
the bounds required by NBM/SFC. This is a valid removal of CDT's prior
source-transfer premise for this actual sharp family. It does not remove
the surviving inward coefficient channel or prove its macroscopic current
vanishes.
