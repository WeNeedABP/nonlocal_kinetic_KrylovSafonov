# Independent audit of the Gaussian-receiver spatial-moment budget

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Verdict: **NO_GAP_FOUND** in the frozen fresh-product-prior scope.

Frozen source:

- `gaussian_receiver_spatial_moment_budget_20261027a.md`, blob
  `f2350204d60c6df3a46f17701fecb688fd70f116` (GPM).

The entire GPM and full-phase Gaussian receiver (FPG) arguments were read.
The reviewer authored ISS's source-checked stable-copy derivative bounds
and had separately reconstructed the signed pairing used here. The fresh
product structure is an assumption, not an evolved-law conclusion.

## GMA1. Good/bad spatial mixture

After folding only the independent Gaussian velocity into the copy for
posterior estimates, all relative x, v, and mixed derivatives persist by
positive convolution. The unnormalized good/bad densities give

    m=(1-q_b)m_g+q_b m_b,
    int p q_b=epsilon.

The likelihood-score bound yields |grad q_b|<=C r^(-1)q_b(1-q_b), and the
bounded color gives |grad m_b|<=C r^(-1). The good compact component has
posterior oscillation C R/L and velocity gradient C(R/L)/r. Its conditional
color mean differs from the full mean by at most epsilon.

Expanding the mixture derivative, the three terms are
(1-q_b)grad m_g, q_b grad m_b, and (m_b-m_g)grad q_b. Their squared weighted
integrals are bounded respectively by C(R/L)^2/r^2, C epsilon/r^2, and
C epsilon/r^2. The same mixture expansion gives the information bound.
Thus GPM2.3 is valid without a spatial density and without compactness of
the bad component.

For delta=M_beta/L^beta small, R/L=delta^(1/(beta+2)) makes both the good
oscillation square and the Markov tail equal in order to
delta^(2/(beta+2)). The good mass is then positive. For delta outside that
small regime, universal bounded-color and relative-score estimates cover
the conclusion after a fixed constant adjustment. The zero-mass components
and the zero-moment case are handled consistently.

## GMA2. The original conditional copy remains in the current

The polynomial vertical-translation comparison applies to p by integrating
the pointwise comparison for the original k_h against the arbitrary prior.
Integrating the posterior gradient along a segment, transferring its
weight with that comparison, and integrating marks up to A r gives

    D_small<=C h^(-1) A^(M_c+2-sigma) e_h.

The ordinary absolute-current pairing correctly retains both D_small
and sqrt(I D_small), with I<=C/h and old residual bounded by one. This
gives exactly GPM3.2. On the large-mark complement the bounded perspective
variation is integrated directly against the stable tail; the polynomial
likelihood factor is not incorrectly extended into a divergent tail.

The same argument controls the absolute Gaussian-current channel budget
because the mark map is kept until its even pairing and the previously
verified common upper envelope is taken. The physical coefficient can
depend on the actual Gaussian V. Folding V into l_h is used solely for
posterior estimates, not to alter that conditional current.

Let K=M_c+2-sigma. For A=e_h^(-1/(K+2sigma)), the D term has exponent
2sigma/(K+2sigma), while both the square-root term and the tail have
exponent sigma/(K+2sigma). Since 0<e_h<=1, the former is smaller.
Thus gamma=sigma/(M_c+2+sigma) and
kappa=2gamma/(beta+2) are precisely the displayed exponents.

## GMA3. The Gaussian fine bound and full horizon integration

FPG's independent-Gaussian score proof does not use spatial compactness.
It therefore supplies B_abs(h)<=C tau^(-sigma/2) for this prior as well.
The coarse moment bound is C M_beta^kappa h^(-1-a), where
a=(1+sigma)beta kappa/sigma>0. Splitting their minimum at the equality
point gives

    C M_beta^(kappa/(1+a)) tau^(-sigma a/(2(1+a))).

Since sigma a=(1+sigma)beta kappa, this is exactly
[M_beta/tau^((1+sigma)beta/2)]^theta with
theta=kappa/(1+a). The dimensional scaling and every exponent agree.
Using the coarse power as an upper bound when its dimensionless moment
is large only weakens the estimate; it does not invalidate the all-regime
statement. All horizons, large stable marks, and spatial tails are paid.

## GMA4. Scope

A positive spatial moment now replaces compact spatial support in the
frozen full-phase fresh-Gaussian receiver experiment. The latent-label
version retains FPG's conditional-independence and common-state-kernel
requirements. The estimate supplies no persistence of the independent
Gaussian product under later physical evolution, and it does not remove
GRB's evolved current or its reset Bregman/reveal term. The source keeps
those remaining obligations explicit.
