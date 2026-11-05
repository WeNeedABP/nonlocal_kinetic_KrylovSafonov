# Audit of natural-scale power confinement

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/native_overlap_scaled_power_confinement.md`,
Git blob `8c288a2bf43636b34d5ffd4afcc9c84c2ac4a302`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete written reconstruction by the
root agent of the separate native-overlap worker's candidate. No formal
verification is claimed.

VERDICT: **NO_GAP_FOUND in the stated auxiliary barrier and confinement
result.** The residual logarithmic growth is correctly retained.

## Reconstructed estimates

Fix `0<beta<sigma<2` and `gamma=2alpha<=beta/2`. The exact product identity
for `L_gamma(rR)`, followed by
`L_gamma(R)<=2(R^(beta/2)-1)/beta`, proves the uniform domination of the
merged logarithmic barrier. The displayed choice of the new positive
coefficient follows directly from the previous positive deficit lower
bound. The original exterior is preserved, and the classical index is
still chosen after each fixed-alpha exterior radius.

At fixed time, the velocity-dependent term is
`r_t^(gamma-beta)R_t^beta`. LPB7 at the fixed exponent beta bounds its
full absolute stable curvature by

    C_beta r_t^(gamma-beta)R_t^(beta-sigma)
       =C_beta r_t^(gamma-sigma)R^(beta-sigma).

The completed-square dilation is the same uniformly bounded one as in
MTP. Since `beta<sigma` and `R>=1`, the last factor is at most one.
Every far mark is included and no coefficient derivative is used.

For transport, direct differentiation gives

    T(r_t^gamma R^beta)
      =r_t^gamma a_t[(gamma-beta)R^beta+beta R^(beta-2)]
         -beta r_t^(gamma-2)R^(beta-2)|y|^2/(1+t).

Because `gamma-beta<0`, `R>=1`, and `beta<2`, the bracket is at most
`gamma`. Adding the derivative of the scalar time term proves the
claimed globally decaying source. The source bound is an upper bound;
discarding favorable negative transport is legitimate in this estimate.

## Native interface and minimum locations

Smooth local barrier convergence, its positivity, fixed-strip coercivity,
and the unchanged native sharp modulus permit precisely the FLR passage
used for MTP. The resulting source is `C_beta/(2+t)`. Applying the already
audited GMT argument bounds each global minimum by `M_0+C_beta log(2+t)`.
The lower power barrier then yields the two stated natural-scale phase
bounds with factor `(1+log(2+t))^(1/beta)`.

The statement correctly keeps that factor. It does not promote this bound
to uniform compactness of the normalized minimum locations. The next
source-sensitive improvement can retain the negative `R^beta/(2+t)`
term in the transport identity and charge location to the minimum defect,
but that additional deduction requires its own proof.

## Limits of this audit

This audit covers the explicit barrier, its conditional native passage,
and the resulting minimum confinement. It does not re-prove the complete
original failure reduction, establish a spatial coverage theorem, or
approve a moving-horizon/native-index diagonal. Constants may depend on
the fixed beta; choosing `beta=sigma/2` makes that dependence structural.
