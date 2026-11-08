# Independent audit: actual center work and smooth endpoint derivatives

Date: 2026-11-08. Auditor: /root. Verdict: **NO_GAP_FOUND under the displayed smooth-minimizer, relative-derivative and common-stop hypotheses.**

Frozen source: `notes/center_work_controls_smooth_endpoint_derivatives.md` (CWD), Git blob `72185ef053777358f51a5028089e10adbf2359a1`.

The complete CWD source and the exact inherited NEL source (`2990772868628cd36ecafeaba00b213c478fd78c`) were read. This audit also uses the independently reviewed PAV source and retains NSE/NBG's actual-law and essential-source passage requirements.

## 1. Derivative estimate and Gaussian work factor

At each finite field the unique genuine smooth minimizer has `g_c>=0`. With a common offset-independent stop, differentiation with respect to the sampled offset gives `q'=g_x q+g_c`, and variation of constants gives `q>=0`. The relative bound `g_x<=kappa g_c` therefore implies

    1+kappa q <= exp(kappa int g_c),

and its stated zero-`kappa` limit. Freezing all offsets at one common random time introduces no parameter derivative of that time; separately stopped paths would not have this property.

The exact center potential has `Psi_c=g`, `Psi_cc=g_c`. Since the fresh center increment has variance `2h`, its Taylor Bregman term `g_c xi^2/2` has compensator `h g_c`. Thus the actual refined Bregman sum is `J=int g_c`, and the ledger work is `2bJ`, not `bJ` or `J/2`. At a fixed smooth field and compact localization the remainder is negligible; the argument does not identify a Hessian against a rough limiting occupation.

## 2. Exponential rate and passage

CWD's nonnegative envelope calculation has exactly NEL's drift and Gaussian Laplace structure after the favorable work is accumulated. Young's inequality yields the displayed linear positive drift. With `gamma=1/T` and `eta_0=1/(8bT)`, NEL's decay exponent is `gamma+4b eta_0=3/(2T)`, giving the stated terminal rate. The full final Gaussian increment, predictable alive convention, original receiving values, and fixed-field mesh refinement are required and retained.

For `p kappa<2b theta`, the positive exponential margin absorbs `J^p` in `(J exp(kappa J))^p`. Averaging the independent uniform offset proves CWD15. The concrete compatibility inequalities CWD13 and CWD16 have the correct constants. This estimate cannot be assigned to a smoothed false minimizing graph, and the source does not do so.

The uniform time-Lipschitz localization and the parameter `W^(1,p)` bound give tightness of the family in continuous functions of time and offset. Lower semicontinuity of the parameter Sobolev norm, integrated in time and probability, identifies absolutely continuous limiting maps for almost every time and residual outcome. This is enough for the stated occupation application, with its same-law range event still required.

## 3. Common height localization

For the full affine profile with the centered receiver triple, the polynomial source argument gives `|A_t|<=F_*`. Bounded outer envelope heights and centers bound outer winners, then `a` by stationarity, then `A` from the actual value of `h`. The union of the spatial ranges of the two continuous outer paths is an interval because both begin at the same point. Every intermediate ordered position lies in that visited interval. Transporting the bound on `A` from its visiting time to the current time costs at most `F_* T`. Testing with `v=0` then bounds every intermediate envelope as claimed. This uses the explicit uniform bounds on `Phi,Phi_v` on the relevant fixed compacts.

The common stop depends on fixed outer offsets and the common revealed noise, so it is available in the enlarged filtration independently of the subsequently sampled interior offset. The construction avoids an uncountable union bound and avoids the order loss from separate freezing.

## Disposition

CWD is a checked sufficient criterion linking actual exponential center work to endpoint absolute continuity when the missing spatial expansion obeys a compatible relative bound. It is not a theorem for arbitrary proximal shocks, arbitrary native mixed derivatives, or arbitrary range events. Those exact limitations remain part of the result.
