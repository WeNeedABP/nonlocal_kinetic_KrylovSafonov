# Audit of intrinsic affine scores, Gaussian heat and the weighted pressure remainder

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Verdict: **NO_GAP_FOUND at the stated same-law fixed-observation scope.**

Target: ARS26 v2,
`notes/native_affine_regression_scores_and_weighted_pressure_remainder.md`,
exact blob `1d6a1b228045c2575974a15936762c43e79e1c7d`.
The complete v1 audit is preserved as blob
`fd3df665bbd1a286e4111877d3a2c36d3b1e3db5`, binding proof
`7833f74d641a99d24efd692172156f448bfe82c0`.

I read the complete frozen note. I independently derived the shared
score identity while writing RPT26; that overlap is disclosed.
The review below separately checks ARS's heat identity, weighted
remainder, moment premise, source and scoped snapshot calibration.

## 1. Intrinsic optimizer derivative

At each current output, differentiate E e=0 and E(eA)=0, with
A=V-vbar and e=U-u-b dot A. The conditional derivative of a fixed
latent quantity is its product with the centered observation score.
Derivatives of A vanish in the second normal equation because
E e=0, and the constant part of the derivative of e vanishes because
E A=0. Hence

    Sigma partial_j b=E[e A s_j],
    partial_j u-b dot partial_j vbar=E[e s_j].

The conditional random variables 1 and the coordinates of
Sigma^(-1/2)A form an orthonormal family. Thus partial_j F is
exactly the orthogonal projection of e s_j onto the affine velocity
span. Bessel's inequality proves ARS3 without an inverse covariance
loss in that intrinsic norm. The Student score then gives ARS4.

All quantities belong to the current actual posterior. No physical
coefficient derivative or replacement prior enters this calculation.

## 2. The full pressure remainder and moment restriction

The identity

    T=2 E[e(V-vbar) dot grad_y F]

equals the complete zero-ridge third-pressure current, since the
intercept term is annihilated by E[e(V-vbar)]=0. Cauchy--Schwarz
therefore gives ARS7 with exactly

    M_e=E[e^2|V-vbar|^2].

This quantity is not bounded by the scalar regression risk without
additional input. Because b is bounded at fixed positive observation
width and U is bounded, an actual fourth velocity moment makes
M_e finite. The exact signed pressure current itself needs only
the weaker third-moment regime already stated in ZAF. The note
keeps that distinction.

The stronger pointwise covariance floor is used to make the
zero-ridge coefficients legal. It is not used to replace a
conditional fourth moment by a second moment.

## 3. Gaussian heat factor, localization and sign

For Gaussian covariance 2a Id, every convolved moment has heat
generator Delta_y. With theta=M^(-1)c_U,

    partial_a int c_U^T M^(-1)c_U
       =int[2 theta^T Delta c_U-theta^T(Delta M)theta].

Integration by parts gives two derivative-of-M cross terms with
opposite signs. They cancel, leaving

    -2 int sum_j(partial_j theta)^T M(partial_j theta).

The integrated U^2 numerator is independent of a. Thus ARS8 has
the correct positive factor 2.

This identity is legal at fixed Student width. In particular,
relative first/second derivatives of the convolved kernel remain
bounded by the corresponding Student constants. The optimized
quadratic numerator is bounded by the unconditioned U^2 moment.
The score projection bounds the weighted coefficient derivative.
These facts justify spatial localization and removal of the
cutoff, even though the intercept may be unbounded at large output
means. There is no assumption that the full feature matrix has a
uniform Euclidean inverse independent of its mean.

Adding independent spatial observation noise preserves a covariance
lower floor by the ordinary conditional covariance-of-a-mixture
identity. This does not alter the physical law or U.

From |T|<=sqrt(2 M_e partial_a R), Young gives precisely
eta partial_a R+M_e/(2eta). The reverse collision inequality then
gives ARS10. Any moving physical noise path must retain its own
chain-rule term. The note makes no favorable-endpoint claim from
the sign of partial_a R.

## 4. Exact product edge

For a genuine independent eta receiver and an original spatial bit,
V is independent of (I,X,Y). Since eta is centered, b_I=0 and

    E_y[(I-E_y I)(V-vbar) tensor(V-vbar)]=0.

Thus the immutable product-edge pressure is zero, while the
weighted residual equals B_I tr(Sigma_eta). The result is exactly
at the stated birth edge. It is not a claim that an evolved parent
remains product or that a live U can be replaced by I without its
same-prior error estimate.

## 5. Four-atom snapshot calibration

For the stated p=L^(-p_0), the actual snapshot p_0 moment is
(1-p)+p L^(p_0)=2-p<=2. Both color means vanish; their variances
are one and L^2. The total covariance also has a uniform floor.

The affine correlation is zero, so b=0 and R=p(1-p). Direct
calculation gives

    M_e=(1-p)p^2+p(1-p)^2 L^2,
    M_e/R=p+(1-p)L^2 ->infinity.

The retained feature jump work vanishes because its integrand
(b dot w)^2 is identically zero. Hence those moment/covariance
inputs alone do not imply the proposed linear payment of M_e.

The calibration is only a snapshot. It has no fixed-gap native
birth/reward chronology, and with a constant output its pressure
transport is zero. ARS explicitly does not use it as a counterexample
to a direct T estimate. Fixed narrow symmetric smoothing of the
atoms preserves the uniform moment bound up to a constant and the
same divergence of the ratio.

## 6. Literal source

For a linear source (B-nu)/h at zero penalty, the current quadratic
envelope has reverse contribution

    [R_nu-R_B-E_B(F_nu-F_B)^2]/h.

This is exactly the own-value/refit identity at the declared
incoming prior. The optimized function under B is not silently
substituted for the current one. The actual true reset remains
inside the physical row, counted once. No sign of this old-parent
source is supplied by the score or heat identities.

## 7. Provenance and verdict

The generic affine Gaussian heat/Fisher identity and the pressure
Cauchy geometry were already written in HPG26 v2,
`3fb9425f337c5384ea615b9d7ca9849f0522181e`,
which I reread in full during this check. Version 2 accurately adds
that antecedent, including its Gaussian normalization, pressure-norm
transfer and product-edge scope. I verified exact byte equality after
reversing the version header, the new provenance paragraph and the
appended version history. No mathematical formula or hypothesis changed. The particular residual-score projection and
the explicit M_e calibration/interface are the present additions.

No material gap was found. The full law, observation, moment and
zero-ridge scope remain fixed; the weighted residual, source sign,
noise endpoint and native communication gates remain open.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
