# Audit of bounded-remainder Fisher stability and clock payment

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND** within the stated retained-clock and common
observation scope. Source: `lower_activity_bounded_remainder_fisher_stability.md`,
blob `fc2807231e7b2dbb407b9d881d1fb3b74d4a2dce`, RFS1--6.

## RFA1. The signed Fisher difference is integrable

Write rho0=m+n, rho1=rho0+b and assume b<=K m. In any direction e,
the pointwise mixture identity is

    rho1 s1^2-rho0 s0^2
        =b sb^2-[rho0 b/(rho0+b)](s0-sb)^2.

The second term has integral at most
`2K J_e(m||rho0)+2J_e(b||m)`. Both are reverse or bounded-density
Gaussian Fisher quantities: the corresponding latent density caps are
one and K, respectively. GRF gives the claimed bound by
`C K(M+N)e^T Sigma^(-1)e`. It also bounds the integral of the absolute
pointwise difference, because that absolute value is at most the sum
of the two nonnegative terms above. Thus the unrestricted statement
does not subtract two infinite Fisher integrals. Polarization after
whitening by Sigma proves the bilinear estimate RFS6.

## RFA2. The kinetic trace factor and its sign

Let B(x,v)=(v,0), and let C=B Sigma+Sigma B^T. The Gaussian current
correction is `Q_G=-(1/2) C:J`, in agreement with the negative x-v
covariance of L_a=(-a theta,theta). Whiten the signed Fisher difference.
Its operator norm is bounded by C K(M+N), while

    ||Sigma^(-1/2) B Sigma^(1/2)||_HS^2
        =tr[Sigma_vv (Sigma^(-1))_xx].

Finite-dimensional trace-norm comparison proves RFS7. Adding a
nonnegative spatial-only covariance leaves Sigma_vv unchanged and
decreases the inverse as a quadratic form, so the estimate is uniform
in the spatial base blur. This uniformity relies on the positive
definite future Gram, and does not assert boundedness for a zero Gram.

## RFA3. Stable-clock determinant and threshold

In the isotropic case the inverse block gives exactly
`sqrt(d) S0/sqrt(S0 S2-S1^2)`. The identity

    S0 S2-S1^2=sum_(i<j)q_i q_j(a_i-a_j)^2

passes from finite sums by monotone exhaustion. Every atom is separated
by at least ell/4 from one of the first and last quarter bands. Summing
these pair contributions, with the harmless double-counting constant,
gives `c ell^2 S0 min(Q_L,Q_R)` as a lower bound.

For q<=Q0 ell^(1/alpha), the rescaled clock has a fixed upper cutoff.
Its positive moments follow from bounded-jump exponential moments;
its negative moments follow from the Laplace exponent's lower bound
of order lambda^alpha at large lambda. Cauchy--Schwarz therefore pays
the determinant ratio by C/ell. No independence between S0 and the
band minimum is asserted.

For fixed physical Q, split a band sum from its independent complement.
The large rescaled marks obey

    E sqrt(sum_(1<z<=L)z)
        <=C integral_1^L z^(-alpha-1/2) dz.

The integral is bounded, logarithmic, or of order L^(1/2-alpha),
according as alpha is greater than, equal to, or less than 1/2.
With L=Q ell^(-1/alpha), this gives respectively ell^(-1),
ell^(-1)(1+log(1/ell)), and ell^(-1/sigma). Thus RFS11's distinction
at sigma=1 is necessary for this proof and has not been suppressed.

The rank-one extension uses the stated DGI angular nondegeneracy.
Two separated time bands and finitely many spanning angular caps
provide a quantitative full-phase frame. Lower stable sums in those
cells give inverse-Gram moments. The rescaled upper cutoff supplies
positive moments, and the same independent large/small split proves
the fixed-cutoff thresholds. Degenerate angular laws are not covered.

## RFA4. Heat perturbations and the actual Doob scope

Holding the latent added population fixed during each heat interpolation,
de Bruijn and RFS1 bound the loss difference by

    C K(M+N) integral_0^q A/(1+u A) du
       =C K(M+N)log(1+q A).

The stable q integral is finite and proportional to A^alpha. In a
current or terminal clock direction, the rescaled Gram moment gives
`E A^alpha<=C/ell` (the observation temperature is absorbed consistently
in the added covariance and cancels the corresponding inverse factor).
The latent remainder may depend on the outer q label; it is not
differentiated in the inner heat interpolation.

For the actual terminal-Doob pair, the positive future-birth remainder
is bounded by `K_ell m`, with K_ell<=C min(ell/h,1). The old component
and attenuated current recent component are independent of the future
clock once the permitted past labels are fixed. This is exactly the
setting where the independent-prior GHC identity can be applied to
the base pair and RFS can pay both Gaussian-current and common-heat
perturbations. The result is RFS16 with error C K_ell/ell<=C/h,
after the stated mass averaging.

At each chosen lag the scale cutoff must remain fixed during the
physical-time differentiation and Campbell calculation. Differentiating
a family whose cutoff itself changes with the lag requires its boundary
term. The estimate controls the Gaussian correction only; it does not
bound the rational or full physical-current perturbation at zero
spatial blur. The bare changed-clock incoming prior is a separate term,
subsequently paid by PRV under its fresh-category hypotheses. None of
these estimates creates a second copy of the GHC heat cancellation.
