# Root audit of RHC30 and TLS30

Date: 2026-11-18.
Sources:
- RHC30: 5542ec3c38c7dcca88b003870e9fe1609bdf55b1,
  notes/forecast_actual_height_range_compressed_native_current.md.
- TLS30: 88e922e890756f21553d2cdbfba50f5104cdb297,
  notes/communication_terminal_short_age_section_payment.md.

Verdict: NO_GAP_FOUND in both stated auxiliary results. Neither proves
general-population native coercivity.

## RHC: retain the actual receiving-height range

The deterministic global lower height bound gives the actual upper
constraint u=log(g_receiver/g_sender)<=U_sender. The scalar constrained
minimum is attained at u=-a if -a<=U and at u=U otherwise. Substitution
gives exactly a+psi(-(-U-a)_+). Pairing the two original orientations
and selecting the smaller dual log ratio yields the displayed odd
reserve. Averaging this inequality with HVP's true curvature-clock
inequality retains half the j_rho reserve and one quarter of the
range reserve, with the SAME full clock on the left.

The affine calibration reduces by transverse integration and scaling
to integral_U^infinity psi(-(s-U))s^(-1-sigma)ds. At bounded U it is
bounded above and below by positive constants for sigma in (1,2);
at U>=1 it is comparable to U^(1-sigma). The positive-infinite
tail for sigma<=1 is correctly scoped. No arbitrary actual dual is
declared affine.

The first-variation U-moment estimate is particularly useful and exact.
Since nu=g_*exp(-U)mu, conditional Holder gives
K*(nu exp(eta U))<=g_*^eta Q^(1-eta)P^eta.
Multiplying by the ACTUAL F/Q_i and applying Holder in the output
uses three nonnegative exponents summing to one, precisely when
eta<=omega_i. This proves the mass, tail and polynomial-U estimates
at the correct optimized weight. It does not bound a score-weighted
tail and is not relative to a possibly tiny overlap.

The signed phase-dependent qL term remains. The new positive reserve
cannot simply be announced to pay it or the Gaussian copy.

## TLS: remove the final short age section

For ages rf<r<R<2rf, the global active-decision range bounds the
oscillation of log C_i independently of the vanishing section mass.
Each Gaussian translate in C_i has physical-velocity log-Hessian
at least -C theta^(-1)rf^(-2/sigma)I. Positive output, seed and age
integration preserve this lower bound through log-sum-exp covariance.
Thus the negative paired log curvature is bounded by the minimum of
a quadratic mark bound and a constant logarithmic oscillation bound.

The COMPLETE stable radial integral of that minimum is
C theta^(-sigma/2)rf^(-1)L_A^(1-sigma/2).
HVP's exact native weight sums to the integrated geometric risk,
at most M rf^(1-gamma). The final physical-time strip has width
O(rf), giving the stated vanishing native debit for gamma<1.

The copy estimate uses the genuine age channel, not just a formal
noise dilation. Its free-flight drift, Gaussian covariance Q, and
fresh Poisson noise are one common Markov channel for the fixed
physical prior. Concavity and homogeneity give nonnegative Gaussian-Q
and fresh-Poisson productions. The matrix comparison Gamma'<=C Q
therefore bounds their relevant copy sum by C E'(r), whose age
integral is at most C M.

The already accumulated seed transport is different from fresh
Poisson production. TLS explicitly retains it and invokes the actual
RSD independent-noise flag bound C M zeta^p/r. On a section with
R/rf<2 it contributes only O(M zeta^p rf^(1-gamma)) after the outer
integration. No inverse-p noise moment is inserted.

All true box receipts are removed at the earlier fixed-alpha
classical limit under NGE. The final bound uses common finite
localizations and an integrable negative part, not an infinity-minus-
infinity subtraction. The main nontrivial age sections still need
their actual native comparison.
