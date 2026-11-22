# Independent audit of the same-prior Gaussian/headroom exponential moment

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.

Source:
`../notes/challenge_same_prior_joint_headroom_gaussian_exponential_moment.md`,
exact **c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1**.

Verdict: **NO_GAP_FOUND in the stated absolute-prior scope**.

I read the full source and independently checked the common-prior
Holder calculation. For a colored slot, writing the numerator as
(w_i K mu)^(1-p)(exp(c|xi|^2)K mu)^p gives exactly
a_i^(-p) B_c^p after division by a_i. The base slot gives
(B_c/P)^p. Thus multiplication by the actual R cancels both
colored denominators and leaves P^(1-3p)B_c^(3p).
The final Holder exponents are nonnegative precisely in the stated
three-slot range p<=1/3. The two-slot calculation gives the stated
p<=1/2 range. The initial FPC specialization p<=1/4 lies inside both.

The Gaussian completion has covariance Gamma/(1-2c) and mass
factor (1-2c)^(-n/2), with no missing determinant. This gives
C_c^(3p)M and C_c^(2p)M exactly. The argument uses positive
integrals only and is valid for atomic or singular source measures.

The exponential tail, factorial moment consequence, and Jensen
bound (E/p)log(A/E) all have the correct factors. In particular
JEM10 is an absolute-mass estimate with a genuine rare-output
logarithm; it does not imply a constant-times-E bound.

Finally, direct disintegration gives the colored source marginal
w_i phi_i mu/p, exactly as JEM11 states. No observer, source
carrier or conditioning is changed. These moment bounds supply
neither a differential current nor a quadratic output Fisher
lower bound; the source correctly retains those limitations.

