# Audit: full-phase native history risk under the actual Gaussian clock weight

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

Candidate: `../notes/mollification_full_phase_actual_clock_history_risk.md`, blob `f6fc988984a0e66f1d371c4c5d73feb1272dadf9`.

Scope: H1–H21 under the candidate's explicit original-law hypotheses H4–H5 and declared original birth/time carrier. Result: **NO_GAP_FOUND in the stated upper-estimate scope**, with the factor-two convention clarified below. This does not establish a positive communication face or absorb the Gaussian copy.

## Sources actually read

The entire candidate was read. The complete BGR27 v2 source, blob `bd492bf2be595774ac9e6634a668012f8a67462c`, was reopened, including its original-cohort correction BGR25–26 and its signed-current limitations. The complete current source `challenge_binary_remaining_risk_stein_current.md`, blob `1d61449623eb0ddcda9c8e98b248b13a41f45d9d`, was also read. The full same-law clock/bridge sources SLC `0ac7846692123919dd33a0fde7ac3a9e86608b18` and SDR `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4` were read earlier in this same window.

H4–H5 retain the original clipped field, its sharp full-phase modulus on the original box, and its own original stopped-cohort fidelity. The argument does not import a spatial classifier from another law. The finite original birth/time weight is held fixed, or belongs to the declared honest incoming history; it is not an unannounced future-clock reweighting.

## Reconstructed calculation

1. **Full-phase Gramian.** Undoing `M_r` sends the current direction to the vertical coordinate and the future directions to `(-uI,I)`. The anisotropic scaling in H8 is correct because the clock index is `a=sigma/2`. Two separated future clock intervals give a uniform lower matrix bound by their smaller clock mass. Mellin's formula proves every inverse moment. The positive trace moment is finite below order a. Mixed inverse/positive moments used later follow by Hölder, with the exponent on the positive moment chosen sufficiently close to one.

2. **All-mark normalization.** The substitution `q=vartheta r^(2/sigma)w/L` produces exactly the factor `vartheta^(-a)r^(-1)L^a`. Direct integration gives

       int_0^infinity int_0^1
          w^(-1-a)min(1,ws) ds/s dw = 1/[a^2(1-a)].

   At large w the fraction integral is `1+log w`; at small w it is w. Hence every `w^(p/2)` moment with `p<sigma` is finite. The source row is still evaluated at its original q after the substitution. Only its structural bounds are used, so no radius-independent coefficient feature is manufactured.

3. **Noise moments on the same carrier.** Under the inverse shear there is no original-velocity translation error. The normalized current variance is `vartheta ws/L`, the remaining-current Gaussian variance is `vartheta^2 w(1-s)/L`, and the future covariance is `2vartheta widehatSigma`. Weighting by `L^a` pays the first two terms through the positive moment `L^(a-p/2)`, which is legitimate because `p<2a`. The future term uses a positive clock moment strictly below a and a finite inverse moment. The spatial component needs the smaller Gaussian exponent `p/(1+sigma)`. These facts give H15 for all amplitudes, with its displayed `(1+vartheta)^p` factor and no moment of the original position or velocity.

4. **Native classifier and layer cake.** The two original field level sets are separated by at least `exp(-4b_0 z)` on the declared range `alpha z<=c_f`. The intrinsic distance used there is a metric, so the nearest-set classifier is correct whenever the added noise is less than half that separation and the original point is in its own level set. The empty-set cases are covered by the original field error. The moment estimate gives the displayed exponentially decaying noise probability. Integrating the original error in z BEFORE applying H5 gives the constant-width budget H18. The amplitude noise contributes only `1+log(1+vartheta)`. The j-first removal of classical and box errors is retained.

5. **Risk logarithm and amplitude sum.** The function `x log(eM/x)` is concave and homogeneous as a perspective in (M,x). Its use with the exact finite normalized carrier does not normalize a rare colour. The total risk budget H18 and the total parameter mass of order Z give the additional factor `log(e+Z)` in H19. The single-bridge Young coefficient contributes `vartheta^(-1)`, producing H20. The increasing dyadic sum H21 is then an ordinary convergent geometric series with one logarithmic factor. No fraction-endpoint constant depending on the amplitude is hidden.

## Factor-two convention

The candidate defines a Gaussian with heat matrix C to have ACTUAL covariance `2C`. The cited current source defines its leverage using the actual covariance. Thus the literal source leverage is one half of the candidate's displayed heat-matrix inverse leverage. The candidate's `k_*` is therefore a valid factor-two upper carrier for that literal source, and H12–H13 are exact for the displayed upper carrier. All resulting upper estimates H15–H21 remain valid with structural constants; their mathematical conclusions do not depend on calling this upper carrier the literal exact one. This precision was sent to the author before freezing this audit.

## Limits

The estimate applies to the immutable original colour and its declared source-law classifier. It does not by itself replace coherent terminal square-root populations by that colour, alter the source law, prove a Gaussian-amplitude telescope for changing priors, or absorb the complete copy. The later source-only and delayed-profile transfer notes must retain their own assumptions. The increasing-amplitude copy diagnostic `5290ce9abd85b73f285e7d89ee61e7b30f3af515` is compatible with this result: an improved history debit alone does not remove an N-sized copy.
