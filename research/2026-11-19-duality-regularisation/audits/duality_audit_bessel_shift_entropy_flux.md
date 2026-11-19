# Independent audit: shift entropy and the observed-carrier matrix flux

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/challenge_bessel_shift_entropy_flux_coercivity.md`,
Git blob `17c91d6757853117d5e2172c1a5c98baca459756`.

Result: **NO_GAP_FOUND in the auxiliary shift estimate and the stated
matrix-flux bound.** The principal Bessel transport sector remains exactly
as displayed in the source; this audit does not claim its absorption.

## 1. Translation entropy of the Bessel kernel

The Gamma--Gaussian representation gives the three local forms in (S3).
For any positive shape parameter, its logarithmic singularities are
integrable against both `j_b` and `j_(b+c)`: near zero the relevant radial
factor is a positive power `r^(2e-1)` times logarithms, or a bounded
density times logarithms. At infinity the common exponential decay beats
the at-most-linear logarithmic growth. Thus both terms in (S4) are
individually finite, and Fubini in (S2) is legitimate.

The convolution identity `j_c*j_b=j_(b+c)` gives exactly (S4), with
the shown sign. Rescaling by `sqrt(m)` adds the same logarithmic constant
to both equal-mass terms, so their difference is independent of `m`.
No velocity moment of the original prior is used.

Retaining the latent original phase point and comparing only the Bessel
noise proves (S5) by the log-sum inequality. This remains a measure
statement if the spatial marginal is singular; the later Gaussian
smoothing supplies positive phase densities when needed.

## 2. Constant background and exact dissipation

For bounded integrable `z`, the product
`(1+z)log(1+z)` is integrable, since its ratio to `z` is bounded on the
bounded range of `z`. Therefore expansion of the generalized relative
entropy between `1+z` and a translate has no undefined cancellation of
infinite logarithmic integrals. The mass difference is integrable and
has integral zero. Averaging the expanded formula gives precisely (S7).

Adding the identical unit background decreases the generalized relative
entropy by the pointwise log-sum inequality. This proves (S8); symmetry
of the translation kernel gives the nonnegative quadratic-difference
form (S9).

On a compact positive auxiliary interval, Gaussian smoothing makes `z`
bounded with integrable derivatives of each fixed order. Its Fisher
information is finite by Gaussian-score Jensen. The logarithmic score
`grad log(1+z)` is in `L2`, and the background carrier is bounded above
by `1+||z||_infinity`. These facts justify differentiating the translated
relative entropies, integrating by parts with expanding cutoffs, and
integrating in the probability kernel uniformly in the translation.

The two-solution chain rule initially has the translated carrier. Changing
variables and using symmetry puts it in the unshifted form (S10), with
no extra factor of two. Jensen then gives (S11). Integrating the
nonnegative dissipation and using the uniform finite shift entropy proves
(S12), including its limit toward zero auxiliary time. The weights in
(S13) are exactly those of the positive matrix `B_p`.

## 3. Matrix-flux coercivity with the correct carrier

For the entropy `integral eta(z)`, the original-mass variational derivative
is the convolved logarithm, so (S14) is the legitimate physical flux.
Integrating once by parts gives

    -c_m integral [(1+z) A_h s_v+z div_v A_h].(s_v+E_v),

which is (S15). The first term is bounded above by the negative elliptic
Fisher form. The two cross terms involving `s_v` can each consume one
quarter of that form. The bounds
`z^2/(1+z)<=z` and `|div A_h|^2<=d|grad A_h|_F^2` give the stated
coefficient-gradient cost; the remaining coefficient/error product is
bounded by the sum of its squares. This proves (S16).

The error has the observed background carrier `1+z`, not the original
mass carrier. Its `h^(p-1)` integral is paid by (S12). The same weight
on the coefficient gradient is paid by the independent passive-label
identity. Thus (S17) follows with the displayed negative Fisher term.
The factor `h^(p-1)` is essential when `p>1`; the audit does not remove it.

For general actual laws the flux calculation still needs the smooth or
weak/truncated physical interpretation reserved in the underlying ledger.
The auxiliary bounds themselves hold for every finite nonnegative prior.

## 4. Transport sector retained

Self-adjointness of `P_m` gives

    integral grad_v P_m z .grad_x ell
       = integral (1+z)s_v .P_m s_x.

Splitting `P_m s_x=s_x+E_(1,x)` gives exactly (S19). The Gaussian
transport contribution is (S20), with its positive mixed sign and
negative spatial square. The fixed coefficient `b/m` in the principal
Bessel mixed term does not vanish with `h`; the x-shift dissipation
also has the larger auxiliary weight `h^(p+1)`.

Consequently the note has repaired a real variational-gradient/carrier
problem in the matrix flux, but has not paid the full physical transport
sector. Its final limitation is mathematically substantive and accurate.
