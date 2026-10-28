# Fresh audit of the finite-annulus binary current interface

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Source: `finite_annulus_binary_current_interface.md`, frozen Git blob
`285ea5ffaa043239b39d03eff8d15cad518e093a`.
Status: **NO_GAP_FOUND for the stated fixed-cutoff identity and limit.**
Provenance: I contributed the bounded-field and time-integrated-tightness
clarifications before this complete reconstruction.

For each latent F the receiving increment of `2F m-m^2` is exactly
`2(F-m(O)) delta m-(delta m)^2`. Conditioning at O, with the ORIGINAL
latent k inside the expectation, gives `2 Cov(F,k|O) delta m` and
`-E[k|O](delta m)^2`. The density is the unshifted p. No receiving
density change or coefficient averaging has been omitted.

For the limit write r=E[e|O]. Expanding this same identity gives terms
controlled by E|e| and by the single shifted quantity
`int p(o)|r(o+ell)|do`. Covariance errors satisfy the stated bound
`int p|Cov(e,k|O)|<=2 Lambda E|e|`. Uniform boundedness of F and I
controls the squared posterior error and all observation-tail terms.
This boundedness is essential to the proof and is explicit in BCI2.

The additive-convolution hypothesis uses an auxiliary noise independent
of the latent variables, equivalently the signed posterior numerator
is the convolution of the signed measure E[e delta_Z] with g_h.
Uniform tightness of the latent priors and noise laws gives uniform
tightness of observations. On a compact observation set and bounded
receiving shifts, a common latent compact set of mass at least one
half gives a positive lower bound for the shifted density, uniform
over the compact h interval. The numerator is at most
`sup_h||g_h||infinity E|e|`. This pays the compact contribution;
boundedness pays the remaining observation tail. Thus the conclusion
is uniform in h without any global density-ratio estimate.

When physical time is observed exactly, the bad-time split in the final
source correctly uses only integrated tightness: times with conditional
latent compact mass below one half have measure at most twice the
integrated mass outside that compact set. The same numerator bound is
then integrated over the good times. No uniform conditional lower bound
at every physical time is presumed.

The receiving annulus has finite Levy mass and bounded shifts, so the
displayed bounds integrate directly over w. They are not uniform as
the annulus reaches zero or as the minimum smoothing scale vanishes.
Finally, replacing F by I leaves the exact between-tag covariance
`Cov(I,k|O)`. Within-tag posterior bands vanish for a constant tag,
but this between-tag current need not vanish. The source correctly
does not infer a current estimate, an entropy-balance closure, or the
unrestricted regularity theorem from the finite-cutoff reduction.
