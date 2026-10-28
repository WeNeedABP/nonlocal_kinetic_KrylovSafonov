# Independent audit of the vanishing additive-martingale replacement theorem

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Verdict: **NO_GAP_FOUND** in the stated additive, velocity-only theorem.

Frozen source: `counterexample_probe_additive_martingale_vanishing.md`,
blob `cacb2ac317b1981e7b9dbd3e80bd7b3be3ea2dd4`.
This is a fresh full reconstruction, including the primary-source
Littlewood--Paley interface. It supersedes the interpretation of AMB's
O(1) upper bound as the best available actual additive conclusion;
all AMB inequalities remain valid.

## AMVA1. Actual law and dyadic generator estimate

The actual coefficient is deterministic and additive. Splitting its
Levy measure into a full lambda-stable component and a nonnegative
remainder gives commuting convolution semigroups, with a probability
remainder. This factorization would not be valid for general state-
dependent kernels; the source does not use it in that setting.

On a fixed Fourier annulus the stable multiplier exp(-a s|xi|^sigma)
is smooth. After scaling, any fixed number of derivatives is bounded
by a polynomial in s2^(j sigma) times a decaying exponential. Fourier
integration by parts therefore gives the stated L1 kernel and L1 second-
derivative bounds; periodization preserves them. Applying the actual
even generator to that SMOOTH kernel uses

    ||delta_w Q||_1<=min(4||Q||_1,|w|^2||D^2Q||_1).

Its stable radial integral is C2^(j sigma), with the same exponential
decay. No derivative or Lp multiplier regularity of k is assumed.
Probability convolution contraction and Young's inequality prove the
dyadic Lp estimate for all 1<=p<=infinity.

For an adaptive scalar c_t, the pointwise bound by c_+ times the isotropic
term plus the actual term is taken BEFORE expectation. Actual Haar
stationarity then gives the correct L1 norm, and L1<=Lp on normalized
Haar is legitimate. Integrating each dyadic exponential supplies a
uniform constant, giving the sum of dyadic Lp norms.

## AMVA2. The mixed-norm direction and the primary square-function input

For 1<p<=2, Minkowski in ell^(2/p) gives

    (sum ||f_j||_p^2)^(1/2)
       <=||(sum |f_j|^2)^(1/2)||_p.

This is the correct direction. Low-pass convolution gives the L1 error
at most Cm and the L-infinity error at most CK2^(-alpha J); interpolation
therefore gives the stated Lp error with exponent alpha(1-1/p).
The scaled kernel moments are bounded uniformly for
0<alpha<=alpha_0<1, so no hidden inverse-alpha constant occurs here.

I independently opened Herbert Koch's primary lecture PDF,
https://www.math.uni-bonn.de/ag/ana/WiSe1415/V4B5_notes.pdf,
and inspected Theorem 7.5 on printed pages 113--114, Theorem 5.4 on
printed page 77, and the vector-valued Calderon--Zygmund interface in
Chapter 7. The source supports the upper square-function estimate used.
For the torus, periodized annular kernels have the stated ell2-valued
size and gradient bounds by the dyadic split at dist(x,0); bounded
Fourier overlap supplies their L2 bound. Thus the compact doubling-space
Calderon--Zygmund argument pays this precise torus use. No inverse
square-function assertion is needed.

The fixed low-pass index offset is harmless uniformly in alpha.
The low modes are bounded using the centered L1 and Holder oscillation
bounds. Combining the upper square function with the mixed-norm
inequality gives the claimed squared tail of dyadic Lp norms.

## AMVA3. The gain and its exact scope

Grouping ceil(1/alpha) bands, Cauchy gives alpha^(-1/2), while the tail
decays geometrically from packet to packet at the fixed rate
2^(-(1-1/p)). Hence

    replacement<=C_p alpha^(-1/2)m^(1/p)K^(1-1/p).

Taking p=4/3, m=O(alpha), K=O(1) gives O(alpha^(1/4)), which VANISHES.
This is a stronger actual-response conclusion than AMB's L2-only
certificate. No lower saturation of the actual response follows from
possible saturation of that weaker Besov certificate.

For a bounded initial density, the explicit D^(1/p) factor follows
from Holder and density preservation; the source correctly does not
convert a small actual color mass into a small Haar mass from an upper
density bound alone.

The fixed bounded-jump extension is paid: the missing lower-channel
tail is finite, its compound-Poisson convolution has an inverse signed
series of total variation at most exp(2qT), and convolution commutes.
The resulting finite-horizon constant can depend on the truncation radius.
No nonexistent full stable lower factor is silently assigned to the
truncated process.

All conclusions concern an additive deterministic velocity generator
and velocity-only periodic terminal fields. Arbitrary phase-dependent
sharp-profile laws lack the convolution commutations used here. The
unrestricted target and its two-tag replacement step remain unresolved.
