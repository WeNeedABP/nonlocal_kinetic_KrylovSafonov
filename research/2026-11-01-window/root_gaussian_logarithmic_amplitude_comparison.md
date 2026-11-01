# Gaussian logarithmic relative entropy has a uniform amplitude comparison

Date: 2026-11-01. Author: `/root`.
Status: elementary coupling proof; independent reconstruction requested.
This is a logarithmic statement. The saved relative-POWER amplitude
counterexample GAE remains valid. No kinetic current estimate follows
from the observation comparison alone.

## GLA1. Exact probability statement

Let mu and nu be arbitrary probability measures on R^k. Let positive
definite covariance matrices satisfy

    Sigma1 <= Sigma2 <= kappa Sigma1,   kappa>=1.

Write G_Sigma for centered Gaussian convolution of covariance Sigma,
and put D_i=KL(nu*G_Sigma_i || mu*G_Sigma_i). Then

    D_1 <= (1+4 kappa)D_2
                         +kappa k(1+2 log 2).          (GLA1)

There is no latent density, moment, support, ratio-cap or coefficient
assumption. If D_2 is infinite the assertion is vacuous. If it is
finite, the proof below also proves finiteness of D_1. Gaussian
covariances on a common fixed fiber can be treated by disintegration;
changing covariance ranges is not asserted.

## GLA2. Lift the coarse output to the old posterior

Let P be the joint law of (Y,Z) obtained by drawing Y from mu and
adding independent Sigma2 Gaussian noise to obtain Z. Let Q have
Z marginal nu*G_Sigma2 and, conditionally on Z, the SAME conditional
law of Y as P. Gaussian convolution is strictly positive, so this
posterior lift is well defined. The entropy chain rule gives

    KL(Q_(Y,Z)||P_(Y,Z))=D_2.

Under P, Sigma2^(-1/2)(Y-Z) is standard Gaussian. The entropy
variational inequality with one quarter of its squared norm yields

    E_Q |Y-Z|_(Sigma2^-1)^2 <=4 D_2+2k log 2.         (GLA2)

This is the same elementary Gaussian exponential-moment argument as
GRF, now applied to the whole vector. It is valid without any moment
of Y or Z separately.

Extend Q by drawing X conditionally on Z from the NEW latent posterior
associated with nu and Sigma2 noise, independently of Y given Z.
Then (X,Z) has exactly its ordinary latent/new-observation law, so

    Law(X)=nu,    E_Q |X-Z|_(Sigma2^-1)^2=k.

Let mu_tilde=Law_Q(Y). Data processing gives
KL(mu_tilde||mu)<=D_2. The covariance comparison and the square
inequality give the finite coupling cost

    E_Q |X-Y|_(Sigma1^-1)^2
          <=kappa[8D_2+2k+4k log 2].                 (GLA3)

Notice that this is a cost between the original new prior and a
TILTED old prior. Its tilt entropy is paid, rather than silently
claiming a coupling to the unchanged old prior.

## GLA3. Compare two fine Gaussian output experiments

Disintegrate the coupling Q_(Y,X) as mu_tilde(dy) Q(dx|y). Extend
Q(dx|y) arbitrarily outside its mu_tilde-almost-everywhere domain. Compare
the following joint experiments in variables (Y,X,U):

    New: Y~mu_tilde, X|Y~Q(.|Y), U|X,Y~N(X,Sigma1).
    Old: Y~mu,       X|Y~Q(.|Y), U|X,Y~N(Y,Sigma1).

The U marginals are respectively nu*G_Sigma1 and mu*G_Sigma1.
The conditional Gaussian relative entropy is
|X-Y|_(Sigma1^-1)^2/2. The entropy chain rule and data processing
therefore give

    D_1 <=KL(mu_tilde||mu)+(1/2)E_Q|X-Y|_(Sigma1^-1)^2.

Substitute GLA3 to obtain GLA1. All chain-rule terms are finite by
the proved estimates. The conditional kernel extension does not
alter the new experiment because mu_tilde is absolutely continuous
with respect to mu, and it does not alter the old U marginal.

## GLA4. Amplitude averaging and finite measures

For any fixed positive Sigma and theta in [1,2], apply GLA1 with
Sigma1=Sigma and Sigma2=theta Sigma. Thus

    D(Sigma)<=9 D(theta Sigma)+2k(1+2 log 2).

Integrating theta gives the same bound with the amplitude-averaged
coarse relative entropy on the right. In particular the logarithmic
fine-edge comparison has a uniform constant plus a dimension cost.
GAE's relative-power example does not refute this logarithmic claim.

For finite positive priors of masses M,N, apply the theorem to their
normalizations. The mass-corrected relative entropy

    E_Sigma=integral n_Sigma log(n_Sigma/m_Sigma)
                                       -N log(N/M)

equals N times that normalized KL. Consequently

    E_Sigma1 <=(1+4kappa)E_Sigma2
                              +kappa k(1+2log2)N.    (GLA4)

Any common preliminary observation may be absorbed into the priors.
If the preliminary observation itself changes with theta, this
argument does not compare the resulting different priors. For the
regularized psi perspective, apply GLA4 to the augmented numerator
m+n and denominator m. With P=M+N, its mass correction is

    A=P log(P/M)-N>=0,    F_psi=P D_augmented+A.

Since the multiplicative constant c=1+4kappa is at least one, the
correction appears as -(c-1)A and has the favorable sign. Thus

    F_psi(Sigma1)<=(1+4kappa)F_psi(Sigma2)
                       +kappa k(1+2log2)(M+N).        (GLA5)

This needs no lower bound on M beyond M>0 and no bound on N/M.
Averaging over a retained label is legitimate when the SAME label and
latent pair are used at each amplitude; the additive mass term is
then paid by the integrated masses.

## GLA5. Research consequence and limitation

The amplitude edge obstruction in GAE is specific to relative powers;
it cannot be cited as a counterexample to a logarithmic amplitude
comparison. GLA supplies that static comparison even for singular
priors. It does not provide the small prefactor, signed transport
estimate, or exact scale-difference telescope needed to close a
kinetic entropy rectangle. In particular it does not change GHC's
coefficient-one current balance or make a frozen arbitrary prior an
actual kinetic evolution.
