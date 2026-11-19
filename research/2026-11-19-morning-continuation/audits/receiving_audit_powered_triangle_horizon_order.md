# Independent audit of HAT32 version 1

Date: 2026-11-19 UTC. Auditor: /root/receiving.
Source: ../notes/root_powered_triangle_observer_paid_horizon_order.md
Frozen source blob: f2d483239ee24e3190f64f56c58f0141c39221b7.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope**.
This is an independent written review, not formal verification.

## 1. Construction and true age differentiation

I independently differentiated
b h^epsilon (1+u/h)^m 1_(-h,0)(u).
The derivative density on -h<u<0 is exactly
b h^(epsilon-1)(1+u/h)^(m-1)
[epsilon+(epsilon-m)u/h].
It is positive for the stated 0<epsilon<=m. There is no boundary
atom because the original weight vanishes at -h; the derivative
singularity there is integrable for every m>0.

The observer is a genuine symmetric stable probability law, retaining
all velocity marks. The slope mixture spans full phase space in Fourier
variables, giving the stated fixed-age smooth density. The change
u=h z produces velocity scale
rho_h=(b h^(1+epsilon))^(1/sigma)
and position scale h rho_h. The density scaling exponent in HAT6
and the factor b^(-2d/sigma) are correct.

The auxiliary identity holds distributionally for finite measure data.
The physical identities retain the ordinary actual-law testing,
localization and boundary qualifications described in TAF32; they
do not assert that an arbitrary rough unsmoothed law has a density.

## 2. Physical sign and positive payment

With T represented by partial_t-xi.grad_eta, the multiplier of its
commutator with the observer is
xi.grad_eta[-log Khat].
Integrating the slope derivative gives the positive C_h^b in HAT8
minus the physical vertical component b h^epsilon L_0.
This confirms the sign independently of a Gaussian covariance analogy.

The exact measure subtraction is

    C_h^b-A_h^b=((m-epsilon)/h) M_h^b.

All extra directions in A_h^b are therefore paid by the positive
physical common generator when b H^epsilon<=lambda/2.
At epsilon=m the own-amplitude remainder vanishes, but the vertical
common coefficient remains at least lambda/2. No negative oblique
copy has been hidden.

The physical original row is still evaluated at its sending state
in HAT11. The construction does not identify differently conditioned
color coefficients or alter the actual law.

## 3. Sharp amplitude/horizon equivalence

On the common slope range the ratio is exactly

    (R/r)^epsilon [(1+u/R)/(1+u/r)]^m.

Its essential infimum is (R/r)^epsilon, approached at u=0.
If kappa is below this threshold, the difference of full Levy
measures is positive, supplying an infinitely divisible convolution
factor. If kappa exceeds it, a nonempty interval of slopes close to
zero and a finite mark annulus witness a negative measure difference.

The necessity proof does not presuppose that an arbitrary convolution
factor is infinitely divisible. Its characteristic function must be
the nonvanishing quotient exp(-D), with real sigma-homogeneous D.
For every n its nth root is that same characteristic function at the
scaled frequency n^(-1/sigma) times the argument. Hence it is indeed
infinitely divisible. Uniqueness of the symmetric Levy representation
then forces positivity of the difference measure. The slope/mark map
is injective away from the zero mark, so the negative interval cannot
be disguised by a different parametrization.

This establishes the exact iff, including equality at the threshold.

## 4. Convex logarithmic telescope

At a fixed age, K_h^(kappa b) is K_h^b convolved with the independent
positive-amplitude remainder. Thus the first inequality
0<=V_b(h)-V_(kappa b)(h) follows from Jensen.
The sharp horizon ordering gives
V_(kappa b)(h)>=V_b(Lh) whenever L^epsilon>=kappa.

I checked the logarithmic integral by the substitution s=log h.
The difference is exactly the fine interval integral
over [log delta,log delta+log L] minus the coarse interval integral
over [log H,log H+log L]. The coarse term is nonnegative and is
subtracted. Monotonicity bounds the fine term by
(log L)V_b(delta). The identity remains valid when the intervals
overlap.

Only fixed priors and fixed features are involved. The coarse
observer at LH is used for Jensen and a favorable face; the physical
payment condition was asserted only on 0<h<=H. If a later argument
physically evolves a larger age or amplified observer, it must impose
the corresponding larger amplitude bound separately.

## 5. Costs and target scope

The factor 1/(b h^epsilon) in a directional coefficient-energy payment
is real and explicitly retained. The shifted physical feature q-bh^epsilon
is age dependent; the note correctly recommends using the original fixed
q feature for an auxiliary Jensen derivative and retaining any derivative
if the shifted feature itself is used.

HAT32 combines exact amplitude/horizon order with positive physical
payment of the auxiliary generator. It does not bound an infinite
physical-mark diagonal, supply a native signed covariance sign, or
remove the actual entrance/fine/terminal/exit currents. Those limitations
are stated and are compatible with the MEB32 and SDC32 calibrations.
