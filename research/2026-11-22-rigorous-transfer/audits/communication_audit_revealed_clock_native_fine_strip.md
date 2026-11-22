# Audit of RCT35: the explicit revealed-clock native fine strip

Date: 22 November 2026. Reviewer: /root/original_communication.
Status: **NO_GAP_FOUND within the stated scope**.

Reviewed COMPLETE source:
contact_revealed_clock_explicit_native_fine_strip.md,
exact **adab0ce913a72fc3b691cb95b4c434e153e2360a**.
I also fetched and read the complete exact antecedents CFC35
**9b4d41fb047eb8281481c3d0de39505b6f4ad87a**, current RTO35
**b892602da21bb595d11a16dc13a3cc885e57455c**, and JLD35
**10ec603e4bd4e66118188500458521dd586da1cd**.

## 1. Positive exponential moments and the actual mixture

The capped scalar variance has the exact remaining-time scaling
V_tau=tau^(2/sigma) V_*. Every normalized Poisson jump is at most
the FIXED cap amplitude A and its first intensity moment is finite.
For theta>0, exp(theta z)-1<=theta exp(theta A)z on [0,A], so the
Poisson exponential formula gives every positive exponential moment.
The exponent is linear in the clock intensity, hence the bound is
uniform for c in [a/2,a]. No amplitude-dependent limit is hidden.

The free-coordinate jump matrix is bounded on the fixed calendar
strip. Therefore Gamma/tau^(2/sigma)<=C_S V_* I. Conditional Gaussian
integration gives the literal moment generating function in C3;
coordinate Chernoff and a union bound prove C4 with an exponent
linear in distance/tau^(1/sigma). This step concerns the covariance
MIXTURE itself and does not replace it by a deterministic Gaussian.

## 2. Low-height separation and the buffer

JLD's sourcewise decision estimate holds separately at every
covariance and for every positive prior. Its half-gray term remains
nonpositive after averaging. The actual low sets have uniform native
separation d_L>=c exp(-C H/R), with empty-set cases handled separately.
The ZBF fixed future buffer contributes the negative coefficient
R(1+ell)(1-exp(-B b/H)), which is bounded below by c_* R/H when
b is bounded above and below as stated and H is sufficiently large.
These facts give C7 without any classical derivative constant.

Writing J=H/R, it suffices that the mixture-tail exponent exceed
log(2 C_1 J/c_*). Combining d_L>=c exp(-C J) with the intrinsic
noise scale tau^(1/sigma) yields exactly the sufficient strip

    tau<=c exp(-C J)/(1+log J)^sigma.

The exponential constants can absorb the fixed sigma factor from
raising a distance bound to the power sigma. This proves C8--C9
uniformly over all probability priors. The deterministic covariance
denominator power sigma/2 is correctly NOT imported into this
mixture estimate.

## 3. Scope and conclusion

The uniform negative strip makes the same one-sided positive-part
multiplier vanish there. This is the all-prior input needed by RTO's
single-history bounded-continuous objective, including fixed finite
terminal measures. The actual completed-floor/capped-copy comparison
remains the exact antecedent RTO/NFR comparison; RCT does not create a
new excess-row estimate.

No target resolution, selected excess-current estimate, or relative
clock is claimed. In particular the logarithmic age length O(H/R)
is a property of this sufficient upper-bound strip, not an actual
debit lower bound. No repair requested.

The reviewer had independently sent the same mixture-tail scaling
to the root before reading the frozen source; that shared mechanism
is disclosed. The calculation above independently checks the exact
frozen proof and its constants/scopes.

This audit was preserved directly through the GitHub blob API during
the execution-environment outage. No local save or branch update is
claimed.
