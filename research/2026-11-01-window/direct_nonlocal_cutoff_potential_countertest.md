# An actual periodic countertest to a cutoff-varying raw potential telescope

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: exact actual-law periodic observation diagnostic. It concerns a
raw velocity coefficient potential. Fixed rational velocity convolution
removes this particular obstruction; it is not a counterexample to the
requested rational-observed spatial occupation estimate.

## NCT1. A balanced shell profile

Work in one velocity dimension, `0<sigma<2`, with the normalized Gaussian
mixture representation of the stable measure used in PMP. Write

    nu_<rho(u)=c integral_0^(rho^2)
                         Q^(-1-sigma/2) g_Q(u)dQ.

Its ratio to `nu(u)=|u|^(-1-sigma)` is strictly decreasing in `|u|>0`
for each finite `rho>0`: after the substitution `z=u^2/(2Q)`, it is
a normalized upper incomplete gamma integral with lower limit
`u^2/(2rho^2)` and shape `(1+sigma)/2`.

Choose two nonnegative smooth even bumps supported in disjoint inner and
outer subannuli of `1<|u|<2`. Subtract a positive multiple of the outer
bump from the inner one, then rescale, to obtain a smooth even `b` with
`|b|<=1` and

    integral (1-cos u)b(u)nu(du)=0,
    I(rho):=integral (1-cos u)b(u)nu_<rho(u)du>0.     (NCT1)

The second assertion follows from the strict ordering of the two ratio
averages. In particular `I(rho)` has a positive minimum on any fixed
compact interval `0<rho_0<=rho<=rho_1<infinity`.

## NCT2. One actual row with an invariant velocity projection

Let `eta_j=B^j`, where the integer `B` is sufficiently large that the
shells of `b(eta_j w)` are disjoint. Put

    k(v,w)=a0+epsilon sum_j b(eta_j w)cos(eta_j v),
    0<epsilon<a0.                                  (NCT2)

This is one autonomous increment-even stable-comparable row. On the
velocity torus of period `2pi`, its adjoint sends the uniform density
`u_0=1/(2pi)` to zero: the `j`th Fourier contribution is

    -epsilon u_0 cos(eta_j v) eta_j^sigma
                  integral (1-cos u)b(u)nu(du)=0.

This can be realized by the original real-velocity process, started with
`V_0` uniform on `[0,2pi]`, and then projected modulo `2pi`. For each
finite shell truncation, split off a translation-invariant lower row
and interlace its bounded remaining jump channel. Both parts preserve
the uniform velocity projection by the displayed balance. Uniform
characteristic bounds give tightness; the omitted smooth-test generator
tail is `O(sum_(j>N)eta_j^(sigma-2))`, so a limiting actual law has NCT2
and retains that uniform projected marginal at every time.

If desired, take an independent uniform `X_0 modulo 2pi`. Since the row
depends only on velocity, the entire velocity path is independent of
`X_0`. Hence `X_t modulo 2pi`, or `X_t-s V_t modulo 2pi` at a fixed time,
is uniform independently of the velocity path. This validates the
periodic actual-prior interpretation without imposing a fictitious
periodic representative on the physical transport velocity.

No such independence argument is asserted for an X-dependent row.
In particular, a formal invariant measure for a kinetic equation on
two tori need not lift to a real-velocity kinetic law because winding
can affect spatial transport.

## NCT3. The truncated flux oscillates although the full law is stationary

Periodize PMP's finite matrix kernel, which is scalar in dimension one.
Let `q_R` be its receiving flux for the uniform velocity prior, and let
`Z_R=z_sigma R^(2-sigma)` be the common scalar mass. Its exact identity
on periodic smooth tests is

    (1/2)partial_v^2 q_R=L_<R^* u_0.

The nonzero Fourier coefficients are therefore explicit:

    q_R/(Z_R u_0)=a_R+
       sum_j [2epsilon eta_j^(-2) I_j(R)/Z_R]cos(eta_j v),
    I_j(R)=eta_j^sigma I(eta_j R).                   (NCT3)

The mean `a_R` is irrelevant to heat loss. The kernel comparison in PMP
also bounds this entire normalized ratio above and below by fixed
positive constants. No higher Fourier harmonics are missing in NCT3:
the second derivative fixes every nonzero Fourier coefficient of `q_R`,
and the small-channel generator is linear in the original row.

For `R=rho/eta_j` with `rho in [rho_0,rho_1]`, the coefficient of
`cos(eta_j v)` in NCT3 is

    2epsilon I(rho)/(z_sigma rho^(2-sigma)),

which is bounded below by `c epsilon`, uniformly in `j`.
The large-Gaussian-variance complement has the opposite adjoint Fourier
forcing, because the full integral in NCT1 is zero. Thus full physical
stationarity is exact cancellation between the two channels.

## NCT4. The diagonal raw-potential loss has infinite logarithmic mass

For `1<gamma<2`, let `P_theta R^2` denote periodized Gaussian heat with
Fourier multiplier `exp(-theta R^2 eta^2)`, and define

    V_R(theta R^2)
      =integral_0^(2pi) |P_(theta R^2)q_R/Z_R|^2/u_0^(2-gamma) dv.

The denominator is unchanged by heat. Orthogonality of distinct integer
Fourier modes gives, for any fixed `0<theta_0<theta_1`,

    V_R(theta_0 R^2)-V_R(theta_1 R^2)
      >=c epsilon^2,       rho_0/eta_j<=R<=rho_1/eta_j. (NCT4)

Indeed the selected mode has a fixed positive squared coefficient and
heat loss factor
`exp(-2theta_0 rho^2)-exp(-2theta_1 rho^2)` on that compact rho interval.
Choose `B>rho_1/rho_0` to make the displayed scale bands disjoint. Then

    integral_0^(R_*) [V_R(theta_0 R^2)-V_R(theta_1 R^2)]dR/R
                                                   =infinity, (NCT5)

whereas the absolute entropy `integral u_0^gamma` is a fixed finite
constant. At every separately fixed `R`, the potential remains bounded
and heat-monotone. What fails is replacing the cutoff-varying diagonal
by a scale difference of one fixed potential.

The same observation can be placed in the stable-age kinetic Gaussian
geometry of NSP3: `R=delta h^(1/sigma)` and velocity Fourier modes see
variance proportional to `h^(2/sigma)`. On each selected band the heat
loss is still a fixed positive constant (possibly very small), and
`dh/h=sigma dR/R`. This is a diagnostic for the raw potential only.

## NCT5. Fixed rational observation removes this velocity-mode mechanism

The question requested by the parent keeps a fixed rational convolution
in CURRENT velocity on both numerator and denominator. In dimension one
its multiplier is `(1+R_obs |eta|)exp(-R_obs |eta|)`. Thus it damps the
selected `eta_j` coefficient exponentially and eliminates NCT4's fixed
lower bound.

There is also a direct uniform estimate. Before this fixed observation,
PMP bounds `q_R/(Z_R u_0)` in L-infinity uniformly in `R`. After rational
convolution its velocity derivative is bounded uniformly by the L1 norm
of the rational kernel derivative. Consequently its additional Gaussian
heat loss over amplitudes `theta_0 R^2` to `theta_1 R^2` is at most
`C R^2`, which is integrable against `dR/R` near zero.

Therefore NCT is an actual periodic observation countertest to a raw
cutoff-potential telescope, not an obstruction to the rational-observed
spatial route. It shows why the complement and cutoff variation cannot
be discarded without a matching argument. A spatial or oblique-mode
countertest that survives rational velocity blur would require additional
analysis, including the physical transport direction; none is claimed
here. Nor is a full real-space nonlinear potential inequality inferred
from periodization of this diagnostic.
