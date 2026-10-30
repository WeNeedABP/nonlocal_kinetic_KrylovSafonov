# Independent audit of the exact positive matrix potential

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [PMP](clock_exact_positive_matrix_potential.md), Git blob
`acee395e411e60a62718f520ee30ed6fba4bf6bd`.
Result: **NO GAP FOUND in the exact operator, measure and divergence identities.**
The transport-on-original-measure limitation is essential and retained.

## APP1. Scalar normalization and positive matrix bounds

Tonelli in PMP1 gives
`int J_R=c int_0^(R^2)Q^-alpha dQ`, hence PMP2.
The covariance numerator is
`(c/2)int_0^(R^2)Q^(1-alpha)dQ`; division by Z_R yields exactly
`(1-alpha)R^2/[2(2-alpha)]`. The same Gaussian-moment calculation gives
all positive moments and the displayed scaling. Local integrability
follows from its finite total mass even when the value at zero diverges.

SDK's fixed structural ellipticity and the bounds on k directly give
PMP5 under the positive integral. The choice of the SDK construction is
fixed independently of R, so the unnormalized N_(k,R) is indeed Loewner
increasing with R. No corresponding monotonicity of its normalized
coefficient is implied.

## APP2. Exact frozen generator and actual forward law

At fixed Q the dilation density has endpoint `k(w)g_Q(w)/a_k(Q)` and
covariance coefficient `Q tau_(k,Q)`. Integrating its weak forward
identity from fraction zero to one gives the displayed fixed-Q formula.
Multiplication by `a_k(Q)cQ^(-1-alpha)` cancels the normalizer exactly.
The remaining Q factor is Q^-alpha, as in PMP4. Bounded Hessian and
`alpha<1` justify the small-Q Fubini argument.

The large-Q intensity is at most
`Lambda c int_(R^2)^infinity Q^(-1-alpha)dQ`, which is PMP6.
It is an even finite-rate channel, so the centered-truncation convention
creates no additional drift. Thus PMP7 is exact and retains the complete
original generator.

For a finite actual measure, integrate this identity with its actual
frozen history row. Positivity and PMP5 give a matrix Radon--Nikodym
coefficient relative to `g_R=Psi_R*_v mu`, with exactly the bounds in
PMP8. The weak transport term is still the one tested against mu.
Compact phase tests and the finite total flux Z_R require no original
velocity moment. The finite channel has total variation at most twice
its rate times the mass, as asserted.

## APP3. Infinite potential and its first divergence

Changing variables r=Q u in J_infinity gives
`(c/alpha)int_0^infinity r^-alpha g_r(w)dr`. Its large-r convergence
condition is `alpha+d/2>1`, equivalently d+sigma>2. Scaling gives the
Riesz exponent 2-d-sigma. The kernel is locally integrable at zero
because sigma<2, and it is bounded at infinity under the dimensional
condition. Consequently its convolution with a finite measure is locally
finite in receiving velocity, even though its total mass can be infinite.

For the first divergence before Q integration, SDK gives

    div_w[tau_(k,Q)(w/sqrt(Qu)) k(w/sqrt(u))g_(Qu)(w)]
          =-w k(w/sqrt(u))g_(Qu)(w)/(Q u).

Multiplying by cQ^-alpha and making r=Q u gives the u weight
u^(alpha-1). The complete Gaussian mixture then yields the first formula
of PMP12. The substitution r=u^-1/2 gives the factor two and the weight
r^(-1-sigma) in its second formula. These scale factors are correct.
For a constant k, half its second divergence away from zero is exactly
`k|w|^(-d-sigma)`, providing an additional normalization check.

The vector is odd. Subtracting the test value at zero makes its local
integral finite for sigma<2; this is the stated centered/PV convention
when absolute first-divergence integrability fails. The full operator
identity follows from finite-R passage on compact smooth tests, not from
differentiating the measurable k pointwise.

This supplies a positive matrix flux comparable to one scalar velocity
potential. It does not put the observed measure on the transport side,
and neither this audit nor PMP infers a local Brownian kinetic theorem
from that different equation.
