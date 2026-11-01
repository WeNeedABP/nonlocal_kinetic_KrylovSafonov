# Independent reconstruction of the mass-and-entropy Gaussian Fisher bound

Date: 2026-11-01. Reviewer: `/root/lower_activity`.
CANDIDATE_VERSION: `root_gaussian_relative_fisher.md`, GRF1--5 as read.
SOURCE_HASH: 6d6c95090cd7f337b8019e4211a3d5590203975f.
REVIEW_MODE: independent written reconstruction, not formal verification.
VERDICT: NO_GAP_FOUND in the stated auxiliary estimate.
SCOPE: positive definite Gaussian covariance, finite dominated measures,
the directional Fisher estimate and full stable-scale consequence.
No actual kinetic temporal frame or original Holder theorem is checked.

The old latent joint law P has Gaussian directional noise U of variance
A=e^T Sigma^(-1)e. Changing only its Y marginal to the normalized new
observed density gives Q with D(Q||P)=D. The variational entropy inequality
at U^2/(4A) yields

    E_Q U^2<=4A[D+(log 2)/2],

because the Gaussian exponential moment is sqrt(2). This does not require
a moment of the old latent state. Since Q preserves the OLD posterior
given Y, conditional Jensen gives the old-score energy under the NEW
observed marginal exactly in the direction required by GRF3. Using the
new Gaussian joint law separately gives the new-score bound N A.
The triangle inequality produces

    I_e<=N A[2+8D+4log2]<=8 N A(1+D).

This checks the fragile posterior change-of-measure step and the numerical
constant. Domination gives the normalized likelihood cap K M/N, hence
D<=log(KM/N); its argument is at least one.

Along the additional scalar heat, mass is conserved, normalized KL is
nonincreasing, and the inverse variance is
`A_q=A/(1+qA)<=A`. The relative de Bruijn identity therefore gives
`L_q<=4N A(1+D)q`; normalized entropy nonnegativity gives L_q<=ND.
Splitting the stable-scale integral at
`q*=D/[4A(1+D)]` yields exactly

    N[4A(1+D)]^alpha D^(1-alpha)/[alpha(1-alpha)].

For D=0 the normalized pair is identical and every loss vanishes, so
the zero convention is correct. Positive smooth approximation and the
displayed integrable Fisher bounds support the indicated integration by
parts and limiting steps. Extra common noise preserves the measure
domination and may indeed be absorbed into the latent measures.

The estimate replaces a ratio-cap coefficient by a numerator-mass times
entropy coefficient. With the future-clock Gram this still permits a
1/lag singularity. Its actual source/cohort time integration is explicitly
outside the proved scope and remains unresolved.
