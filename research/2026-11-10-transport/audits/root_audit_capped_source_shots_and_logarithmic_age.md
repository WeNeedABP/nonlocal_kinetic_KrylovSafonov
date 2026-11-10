# Independent audit of capped shots and the logarithmic age comparison

Date: 2026-11-10 UTC. Auditor: /root.
Status: NO_GAP_FOUND in the stated source/age identity and conditional comparison.

Frozen source: notes/capped_source_shots_and_varying_age_logarithmic_comparison.md,
Git blob f1048b449acebe68e47b8510fde681998bf7b572. Read completely.
The exact common natural Doob law and CWF's independently audited fine-face
package are retained; no physical clock is changed by this construction.

## Reconstructed checks

1. For the ordinary/recent mixture, the projected source is (m-xi)/h.
   Its Brier first variation is S=[L_U(m)-r(xi)]/h. Nonnegativity of
   the first term gives the reverse-time upper bound -S<=r(xi)/h.
   Componentwise xi>=(1-h)m gives the different forward bound
   S<=r(xi)/(1-h). Neither bound requires replacing either posterior.

2. Capping the shots after K events caps only the population weight.
   The actual generator, all its resets and its physical trajectory
   are unchanged. The product formula includes the true receiving
   phase value at every retained shot and yields
   (partial_t-A*)Xi=m_{N<K} tensor eta-nu.
   Projection gives (m-xi)/h-m_{N>=K}. Hence the reversed source
   error is bounded by the full actual Poisson tail delta_K(T).
   The finite populations need not have constant mass. Homogeneous
   Brier risk is used throughout, with no hidden renormalization.

3. Differentiating the explicit shot weight gives SAC7 exactly.
   Its deterministic contribution lies between -1 and 0, and each
   positive shot is bounded by 1/(a e h). Since W>=1-h>=1/2,
   C_K=1+2K/(a e) proves |partial_h W|<=C_K W/h.
   The Brier envelope derivative is consequently bounded by
   C_K R/h for any common observation independent of h.
   On a positive h strip the stated bounded majorant justifies the
   variational differentiation; no physical coefficient is differentiated.

4. Along c=L-tau, the reverse physical source has the correct sign.
   An increasing h(tau) adds at most C_K h'/h times R. All remaining
   copy and common transport terms are kept in the unsigned quantity
   T_{L,h,K}; none is quietly paid by an ordinary colored flux.

5. For Z=log(eL/tau), h=h0 Z^{-p/C_K},
   C_K h'/h=p/(tau Z). Its integral from s to L is p log Z(s),
   so its comparison factor is exactly Z(s)^p. It is not integrable
   down to zero. The other clock has integral
   (L/h0) int_1^infinity z^{p/C_K}e^{1-z}dz <=C L/h0,
   uniformly in K because p/C_K<1.

6. Conditional on SAC14 and its explicitly logarithm-weighted error
   convergence, variation of constants gives SAC16 with constants
   uniform in K. The fine risk C/log(1/epsilon) is multiplied by only
   log(1/epsilon)^p, and vanishes for p<1. At each fixed K take the
   native limit first. Then the Poisson cap error tends to zero as
   K increases; its Duhamel integral int_0^L Z(s)^p ds is uniformly
   finite. The unchanged birth weight W(0)=1 preserves the coarse face.

## Material cautions correctly retained

The uncapped additive estimate E|partial_h W|<=2 does not itself close a
varying-age comparison: an additive h0 debit can be amplified by exp(C/h0).
SAC states this limitation explicitly.

A fixed source age already suffices if the remaining transport estimate
does not require h to vanish. Capping is therefore conditional machinery,
not a necessary additional complication to every current.

Most importantly, SAC14 is still unproved. The note does not bound the
remaining common spatial transport/copy current and does not establish
the original target. Its source formula is for spatial-only observations;
a velocity-dependent ballistic observation must keep its different
receiving phase source and cannot simply import SAC5.
