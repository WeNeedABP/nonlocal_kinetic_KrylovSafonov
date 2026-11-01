# Audit of Gaussian logarithmic amplitude comparison

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND**. Source:
`root_gaussian_logarithmic_amplitude_comparison.md`, blob
`3962815a15a7b1a3b345b02273eb0acc0ad8e261`, GLA1--5.

For arbitrary probability priors mu,nu and
`Sigma1<=Sigma2<=kappa Sigma1`, put
`D2=KL(nu*G_Sigma2 || mu*G_Sigma2)`. If D2 is infinite the statement
is vacuous. Otherwise lift the new coarse output to the OLD posterior
of Y. The joint (Y,Z) likelihood ratio is precisely the coarse output
likelihood ratio, hence its entropy is D2. The exponential moment of
`|Y-Z|_(Sigma2^-1)^2/4` under the old joint law is `2^(k/2)`.
The entropy variational inequality therefore gives

    E|Y-Z|_(Sigma2^-1)^2<=4D2+2k log 2.

Conditionally on Z, independently draw X from the NEW latent posterior.
The resulting X marginal is nu and its noise X-Z has squared normalized
moment k. Thus

    E|X-Y|_(Sigma1^-1)^2
        <=kappa[8D2+2k+4k log 2].

The Y marginal mu_tilde has entropy at most D2 relative to mu. Importantly,
it need not equal mu. Disintegrate the coupling as
`mu_tilde(dy)Q(dx|y)`. Compare the joint law with fine output centered
at X against the joint reference with Y marginal mu, the SAME kernel
Q(dx|y), and fine output centered at Y. The conditional Gaussian
entropy is half the displayed squared coupling cost. The reference
output marginal is exactly mu*G_Sigma1 independently of the extension
of Q on mu_tilde-null points. Data processing gives

    D1<=(1+4kappa)D2+kappa k(1+2log2).

This also proves D1 finite and justifies all finite chain-rule terms.
No separate latent moments were used: only differences from the common
coarse observation have controlled moments. Gaussian strict positivity
and ordinary Euclidean regular conditional probabilities justify the
posterior and coupling disintegrations. Singular latent measures cause
no exception.

The finite-measure version follows by normalization, keeping its mass
correction exactly. For psi, use augmented numerator mu+nu of mass
P=M+N against mu of mass M. Then

    F_psi=P D_aug+A,
    A=P log(P/M)-N>=0.

Multiplying the probability estimate by P leaves the correction
`-(c-1)A<=0` when c=1+4kappa. Hence GLA5 follows with additive cost
`kappa k(1+2log2)(M+N)` and no ratio-cap assumption. The same latent
pair, label and any preliminary observation must remain fixed as the
Gaussian amplitude changes.

The proof does not compare an exact observation with a positive one,
does not give a kinetic state estimate, and does not contradict the
saved relative-power amplitude counterexample. Its restriction to
comparable positive covariances is material.
