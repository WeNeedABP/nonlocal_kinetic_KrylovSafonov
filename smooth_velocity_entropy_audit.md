# Review of the fixed smooth velocity entropy interface

CANDIDATE_VERSION: `smooth_velocity_entropy.md`, frozen blob `3253de03ad11673a6fbecbe7ab49e7a863259454`, SVE1–SVE3.

REVIEW_MODE_AND_PROVENANCE: Root read the complete note and reconstructed the displayed derivatives, dual pairing and entropy rectangle on2026-10-24. The author was theorem_interface. Root independently discussed the same smooth-potential simplification before reading this note, and authored GP, so this is a shared-discussion written reconstruction, not a blinded review or formal verification.

VERDICT: NO_GAP_FOUND in SVE1–SVE3 within their explicit one-dimensional conditional scope. No mixed-flux estimate or target conclusion is included.

The explicit density j4 is the convolution of two probability Laplace densities. Differentiating on each half-line gives j4'=-v exp(-|v|)/4 and j4''=(|v|-1)exp(-|v|)/4, with the stated matching second derivative at zero. Both absolute derivatives are bounded by j4. Positive convolution transfers the inequalities to p, including for a singular initial phase-space measure. The logarithmic derivative bounds then follow from direct differentiation, and p_v^2/(1+p)<=p.

The centered two-dimensional Gaussian S_h is even under simultaneous sign reversal of(x,v), hence self-adjoint despite its nonzero cross covariance. J4 is also self-adjoint, and both commute with vertical derivatives. Therefore the collision pairing is the original L_k applied to Q_h=S_hJ4 log(1+p_h), integrated against mu. Its second vertical derivative is bounded by two; its supremum is bounded by log(1+C h^(-2)). The even second-difference formula makes the small-jump contribution integrable for every sigma<2. The large-jump finite rate gives an O(1+|log h|) bound for every sigma>0, and the stronger Lipschitz-tail estimate is valid exactly when sigma>1. No derivative or radial factorization of k enters.

The Gaussian commutator and Bessel commutator signs coincide with the previously reconstructed GP1 identities. The collision's constant entropy-derivative part vanishes by conservation of mass. Integration by parts gives the stated positive c vertical-Fisher error and positive signed mixed term. The former is bounded by mass here without a deBruijn limit. The source is controlled by the entropy functional's Lipschitz constant on the smoothed density range; the characteristic L1-BV chain rule includes the horizon atom and does not evaluate an unspecified density representative at a source atom.

Finally B_h<=M_h and partial_h H=-E_(B_h) give the auxiliary entropy difference H(p_epsilon)-H(p_1). The initial h-integrated entropy is finite from the Gaussian logarithmic bound, and the terminal entropy is nonnegative. These steps yield exactly SVE3.3 and do not estimate its last term.

The proof uses the stable upper bound and increment symmetry to bound collision entropy. In particular this calculation has not used the lower ellipticity bound to force spatial mixing. Any future flux absorption still has to supply that missing information from the actual dynamics. Bounded collision entropy after fixed velocity smoothing alone cannot be promoted to projected occupation.
