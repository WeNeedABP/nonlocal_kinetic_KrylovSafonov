# Whole audit of the completed-current rigidity interface

Reviewer: `/root/backward_coupling`, 2026-10-25.

Source: `completed_current_rigidity_interface_20261025.md`, frozen Git blob
`4dbd7e759845b0249ad6e667d6fd61aacbfc5373`.

Verdict: **NO_GAP_FOUND for the auxiliary statements CCR1–CCR3 and the
conditional implication in CCR4**. The current product rule CCR4.1 is
explicitly unproved. This audit does not establish that rule, projected
absolute continuity, uniform integrability, or the Holder estimate.

## 1. Review scope and provenance

I read the complete source, the relevant MI proof, and reconstructed the
stochastic completion, moment potential, exact score balances, and
conditional contradiction. I share the project's earlier interaction and
posterior work; this is an independent calculation within that shared
context, not a blind or external certification.

The initial source `6303888bccf97be144f21b9311a586b48ce38fc3` cited MI,
whose written statement assumes bounded velocities. At my request the
author added the elementary finite-moment version actually needed here.
The reviewed version includes that scope clarification. No other repair
was required.

## 2. Omission of the killing jump and the actual martingale

The completion freezes the velocity at its pre-jump value. It is not the
ordinary stopped process including its overshoot. For the retained jump
integral, `1_{s<=tau_*}` is predictable: it is an adapted left-continuous
process. At the first large jump there is no retained small jump, so its
value at that one time does not change the integral. This uses disjoint
jump marks (or disjoint regions of the underlying Poisson proposal);
independence of the state-dependent accepted rates is not required.

Increment-evenness makes every symmetric retained compensator drift zero.
The square-integrable compensated small-jump construction therefore gives
exactly the pre-large-jump velocity, including for `sigma<=1` when the
omitted large-jump first moment may be infinite. Its stopped quadratic
variation rate is bounded by `C Lambda R_*^(2-sigma)`. The fourth-power
identity has drift `6 V^2 int w^2 nu + int w^4 nu`, because odd increment
terms vanish. Localization, the second-moment bound, and then monotone
limits give the asserted uniform second and fourth moments.

The completed position is continuous and agrees with the original position
up to the killing time. The completed probability law is the live sublaw
plus positive ballistic dead histories; the latter's mass is at most
`Q t` by the large-jump compensator. Conditional projection of the live
coefficient is legitimate and retains its evenness. The weak score equation
has a collision source only on live histories. At completion there is no
position or velocity jump, so there is no boundary source. Truncation and
the proved moments justify the unbounded test `phi(v)=v`, giving the exact
source-free momentum equation. The complete mixture is correctly not
asserted to retain lower ellipticity.

## 3. Convex physical potential and the singular marginal

Finite initial position moment and the uniform first velocity moment make
`U=E|X-x|` finite and locally Lipschitz. For a spatial smoothing of absolute
value, differentiate once along the continuous position path. Applying the
martingale identity to `V sign_epsilon(X-x)` introduces no velocity drift
and produces `V^2 sign_epsilon'(X-x)` from transport. The retained moment
bounds justify expectation, localization, and the distributional limit.
This gives exactly the displayed Hessian with signs `(q,-j;-j,m)`.
Its positivity is the conditional moment inequality, so joint convexity
follows without a killing correction.

The added finite-moment MI extension is valid. Spatially smoothed moments
have finite integrals of `m,|j|,q`; the interaction `I=int M j` is bounded
by `E|V|` because the completed mass is one. Its derivative is
`int(m q-j^2)`. The outer spatial cutoff errors are bounded by the finite
`q` moment and vanish. The nonnegative determinant integral is consequently
uniformly bounded. If `Vcond` is conditional variance, the same positive
convolution Cauchy--Schwarz calculation as MI gives
`[(sqrt(Vcond) m)*rho_delta]^2 <= m_delta q_delta-j_delta^2`.
Weak `L2` compactness and convergence in distributions (spatial smoothing
alone suffices) imply that `sqrt(Vcond) m` is absolutely continuous in
spacetime. Hence the conditional law is monokinetic on the singular part.
No graph regularity follows from this argument.

## 4. Exact bounded-score identities

At fixed positive spatial smoothing, write the score flux as `u m a+K`.
The source-free mass equation gives
`m(\partial_t+u\partial_x)a=g_phi-\partial_x K`.
Multiplication by `2a`, followed by the product rule in the smoothed
variables, yields CCR3.1 with the sign `+2K a_x`. Subtraction from the
`phi^2` equation gives CCR3.2 with `-2K a_x`.

The retained generator identity is
`L(phi^2)=2 phi Lphi+Gamma_phi`. Thus the source difference is exactly
CCR3.4. Cauchy--Schwarz with the spatially smoothed live sublaw, dominated
by the completed law, bounds the covariance term by
`2 ||Lphi||_infinity sqrt(m D)`. Bounded smooth scores with the stated
bounded retained generator make this finite. For a fixed entirely
monokinetic law, positive approximate-identity/Lusin approximation gives
local integrated `D->0`; bounded local mass and Cauchy--Schwarz then give
the claimed vanishing covariance error. This is not a uniform rate over
arbitrary laws.

For nondecreasing `phi`, `K` is nonnegative by the two-copy covariance
formula. Consequently the mixed term capable of cancelling positive
production has positive `a_x`. No bound on that positive variation is
supplied, and taking its absolute value would indeed restore the inverse
smoothing-scale loss.

## 5. Conditional current conclusion and remaining gap

If the entire completed projected measure is singular, the preceding MI
argument makes it monokinetic. The bounded score sources are absolutely
continuous with respect to it because the live law is a sublaw and the
retained generator is bounded. If the proposed current product rule held,
subtracting the `phi^2` source from twice `phi(u)` times the `phi` source
would leave the nonnegative live carré du champ equal to zero. At live
points `v=u(t,x)`; a bounded strictly increasing smooth score has strictly
positive squared increment on every nonempty retained annulus. Lower
ellipticity therefore contradicts any positive live mass.

The missing product rule is the substantive issue. The exact smoothed
identity allows a nonzero limit of `2K a_x` despite vanishing conditional
variance. This audit neither removes that defect nor silently discards an
absolutely continuous receiving component. The explicit dead-history mass
bound also does not give a pointwise posterior bound without the separate
maximal-ratio argument. All these limitations remain in the source.
