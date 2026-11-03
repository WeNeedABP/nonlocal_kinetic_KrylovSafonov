# Independent audit of the power-Kato endpoint counterfamily

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND.** The complete frozen note
`communication_power_kato_endpoint_counterfamily.md`,
`fc477139c1088c15d8108c4c39cfd9f0a9dccafc` (PKE), was read and
its construction rederived. The result is an actual classical
counterfamily to the endpoint estimate under the additional
sublinear reference-Kato condition, in dimensions at least two.
It does not refute the authoritative positive-Hölder-exponent target.

## 1. Background, residual and angular response

For fixed `r>0`, both the regularized angular background and the
compact velocity bump in PKE5 are smooth on all phase space.
The bounds on `rho^sigma log(e/rho)` make their amplitudes uniform.
The radial cutoff preserves exact mean zero of the quadrupole
on every velocity sphere.

The stable scaling of the oscillatory bump is exact:
its velocity generator has amplitude `log(e/r)`, and its transport
term is `-(v1/r) log(e/r) phi(v/r) sin(x1/r^(1+sigma))`.
Thus the residual PKE9 has the stated signs and no missing power
of `r`.

To check the background residual, split marks at `rho/2` and
`4rho`. Local Taylor and intermediate amplitude bounds each give
`C log(e/rho)`. On the far range, the even identity

    delta_w^2 F_r(v)
      =2F_r(w)-2F_r(v)+[F_r(w+v)+F_r(w-v)-2F_r(w)]

is exact. The first term integrates to zero under the isotropic
stable row. The second gives the same single logarithm. The
bracket is bounded by `C |v|^2 |w|^(sigma-2) log(e/|w|)` until
a fixed radius; its radial integral is
`C rho^2 int_(4rho)^c s^(-3) log(e/s) ds <= C log(e/rho)`.
The radial cutoff contributes only a fixed bounded remainder.
This proves the uniform single-log residual without invoking a
fractional homogeneous-function formula.

Outside the oscillatory bump, its stable generator tail is
`C log(e/r) (|v|/r)^(-d-sigma)`. Writing `rho/r=q`, the identity
`log(e/r)=log(e/rho)+log q` bounds this by the same local
single logarithm. Away from a fixed core the residual is uniformly
bounded: small marks see uniform derivatives away from zero, and
all remaining marks see only the uniform amplitude.

For the annular signed quadrupole, coordinate exchange gives
exactly zero angular mean, and it is even under mark reversal.
The condition `rho^a>=8rho` ensures the whole annulus and its
two translated receivers remain inside the uncut background
region while lying outside the oscillatory bump. The leading
background response is positive and comparable below to

    int_(rho^a)^R0 log(e/s) ds/s
           >= c_a log(e/rho)^2-C_R0.

The regularization changes this by fixed comparison constants,
since all these marks exceed `8r`. The symmetric translated
remainder has absolute size at most
`C rho^[2(1-a)] log(e/rho)`, which is uniformly lower order.
Shrinking the one fixed core therefore proves strict positivity
and the squared-log denominator in PKE17.

The same annulus annihilates the oscillation EXACTLY: its two
receivers are outside the velocity support, while its diagonal
term multiplies the zero annular mean. This remains true where
the incoming point itself is outside the bump support. No
asymptotic orthogonality is used in the equation correction.

## 2. The corrected equation satisfies every required hypothesis

The multiplier `c_r=G_r/J_r` has size at most
`C_a/log(e/rho)`. One fixed sufficiently small core makes that
size at most the prescribed half-contrast. The resulting row
is Borel, increment-even and between the same strictly positive
ellipticity constants for every `r`. Its full stable floor is
retained at every mark. No source/receiver symmetry is assumed.

In the core the added generator response is exactly `c_r J_r=G_r`,
so the stationary kinetic equation has zero forcing there.
Outside, the row is exactly the additive reference and the forcing
is the already bounded residual. At the core boundary the stated
exterior branch gives equality as well. A discontinuity of the
coefficient or bounded forcing there is permitted by the exact
target. The function itself remains smooth, and its principal
value velocity integral is classical at every point.

For each fixed `r`, the perturbation is supported away from zero
in mark space. Thus the construction does not rely on an existence
theorem for an unspecified rough martingale problem. Its explicit
PDE identities alone establish the family on the authoritative
domain, with bounded values for every exterior velocity.

## 3. The Kato bound is genuinely uniform in every restart

The actual quadratic action obeys

    b_r(x,v) <= C_a rho_r(v)^(-a sigma)/log(e/rho_r(v))^2
               <= C_a |v|^(-a sigma) 1_(|v|<v0).

This is uniform in position and in the varying parameter `r`.
Since `d>=2`, `0<a<1`, and `sigma<2`, the exponent
`p=a sigma` is strictly below both `d` and `sigma`.
For any incoming velocity, the constant-reference stable density
bound and a split at radius `s^(1/sigma)` give

    sup_v E |v+L_s|^(-p) <= C_p s^(-p/sigma).

Integrating from zero to `u` proves the exact uniform-in-start
budget `B u^(1-a)`, with one common reference and one common `B`.
The position dependence of the correction never enters this
upper bound. Setting the discrepancy to zero outside the original
equation region only decreases it.

The absence of a uniform linear budget is also consistent with
the construction. At `x=v=0`, the angular background generator
vanishes and the strict bump maximum makes the oscillatory
residual a nonzero constant times `log(e/r)`. The annular response
there has both upper and lower squared-log bounds by its explicit
positive radial integral. Hence `b_r(0,0)` grows like
`r^(-a sigma)/log(e/r)^2`. For each fixed `r` this action is
continuous near the origin; stochastic continuity of its additive
reference makes the short-time occupation average converge to
that value. A common linear Kato constant would therefore have
to dominate these diverging values.

## 4. The endpoint quotient and the precise limitation

At fixed interior time and velocity zero, the two points
`x=0` and `x=pi r^(1+sigma)e1` are interior for small `r`.
Their value difference is exactly `2r^sigma log(e/r)` and their
Euclidean distance is `pi r^(1+sigma)`. The quotient at
`alpha_*=sigma/(1+sigma)` therefore diverges logarithmically,
while the structural tuple, data norms and reference-Kato budget
are all fixed.

For every strict subendpoint, this particular quotient instead
has the vanishing factor `r^[sigma-alpha(1+sigma)] log(e/r)`.
The construction is fully compatible with the audited KIB
subendpoint theorem, with the EHT endpoint for the stronger
linear-Kato class, and with the unresolved authoritative target.
The even angular quadrupole requires `d>=2`; no one-dimensional
counterfamily is supplied or inferred.
