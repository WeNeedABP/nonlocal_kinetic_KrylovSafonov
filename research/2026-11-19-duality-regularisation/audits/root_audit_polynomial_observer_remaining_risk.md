# Audit: polynomial observations pay the actual innovation by remaining risk

Date: 2026-11-19 UTC. Auditor: `/root`.

Candidate: `../notes/challenge_polynomial_observer_remaining_risk_current.md`,
blob `7553bcb849a8ea7e2692c7c854558ac8c62280f9`.
Companion read completely:
`../notes/challenge_binary_remaining_risk_stein_current.md`,
blob `1d61449623eb0ddcda9c8e98b248b13a41f45d9d`.

Verdict: **NO_GAP_FOUND in the fixed-polynomial-observer theorem.**
The exact physical-scale and source restrictions in Q5 are essential.

## Posterior bound

For `K_ell(y)=c ell^(-D)(1+|y|^2/ell^2)^(-m/2)`, the elementary
inequality `1+|y|^2 <=2(1+|y-h|^2)(1+|h|^2)` gives the two
polynomial translation-ratio bounds in Q2. Its logarithmic gradient
is bounded by `m/ell`. All three bounds pass to convolution with an
arbitrary fixed Gaussian by integrating the same translated
inequalities; no inverse covariance or initial-phase moment enters.

Put `lambda=||L|| sqrt(v)/ell`. For lambda<=1, pair w and -w in
the numerator. Evenness of the actual component tilt is indispensable
here. The derivative bound and Gaussian exponential moments give
numerator norm at most `C K(o-z) v||L||/ell`. Restriction to
`|w|<=sqrt(v)` and the lower tilt bound give a denominator at least
`c K(o-z)`. Squaring gives `C v lambda^2`, comparable to
`v log(1+lambda^2)` on this range.

For lambda>=1, the same denominator is at least
`c K(o-z)(1+lambda)^(-m)`. The upper polynomial ratio bounds the
posterior tail by a Gaussian tail times `C(1+lambda)^(2m)`.
The polynomial factor in the Gaussian integration is absorbed by a
smaller fixed Gaussian exponent. Integrating the minimum of this
bound and one gives `C v[1+log(1+lambda)]`. This is bounded by
`C v log(1+lambda^2)` on lambda>=1. This proves the uniform Q1,
including arbitrary component centers and bounded history-dependent
even tilts. At L=0 the mean is exactly zero.

## Mixing and exact entropy signs

The bound on each component posterior mean is pointwise in the
observation. Convex averaging therefore keeps the same bound in
each bit class. The exact identity
`Kcur=p beta(1-beta)(m_1-m_0)` proves Q5, with linear R for the
Shannon denominator and R_2 for the unweighted square. There is no
conditional Gaussian assumption on the mixture and no inverse
minority mass.

In the fraction family, the fixed Student convolution is passive.
The Gaussian derivative is anti-heat, so the Shannon identity has
the POSITIVE Fisher term displayed in Q6. Young with one half of
that term gives Q7. The same calculation for beta(1-beta) gives the
stated Brier sign. In particular no entropy endpoint is declared
favorable without its actual sign.

For alpha in (0,1), integration by parts gives

    int_0^infinity q^(-1-alpha) log(1+tq)dq
           =pi t^alpha/[alpha sin(pi alpha)].

Integration of `s^(alpha-1)` on (0,1) supplies the extra 1/alpha
in Q8. The complete clock coefficient is finite and has order
`kappa^alpha`. This includes large marks and the final bridge
fraction, rather than imposing an unrecorded cutoff.

## Scope

The Student width is fixed during the displayed differentiation.
Choosing it as a varying function of physical lag introduces a
new derivative. Conditional-clock risks remain those of the same
actual history, bit and observation. The proof supplies neither
an immutable tag after arbitrary terminal reweighting nor the
positive physical face needed for the original theorem.
