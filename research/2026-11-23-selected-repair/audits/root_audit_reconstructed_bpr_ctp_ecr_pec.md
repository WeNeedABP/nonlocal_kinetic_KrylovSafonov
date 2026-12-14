# Independent review of reconstructed BPR, CTP, ECR and PEC

Date: 23 November 2026 UTC. Reviewer: /root.
Status: PASS within the explicitly stated fixed-native-stage scopes.

This is a fresh review of the complete reconstructed texts below, read in
full after the execution environment became unavailable. It does not
transfer an earlier exact-version audit to newly reconstructed bytes.
Original unpublished text hashes remain in the recovery manifest, and are
not represented as recovered originals.

## Exact reviewed versions

- BPR37-R: repair_buffered_own_output_posterior_row_comparison_rescue.md,
  041b00e5ee488db0b1b169e44e0d96a6cf3a37a8.
- CTP37-R: potential_rescue_price_weighted_contact_map.md,
  f34efa37ad174477c5aa6f02e7545e2893fe80c9.
- ECR37-R: potential_rescue_native_euler_cost_gap.md,
  ca00802957a147a43638bb60b9bf23f58e3e6a36.
- PEC37-R: potential_rescue_material_price_cost_and_noise.md,
  319c3d3d8b21f0cf336b89b42110ced91e93659f.

Paths are relative to ../notes/. Each note identifies the exact earlier
VSL, PBO, NPR, NPP or contact theorem it uses. Those published dependencies
were already read and checked during this run. All four reconstructed
results concern the ORIGINAL powered-cap law and original Euler joint.
They do not silently apply to the later optimized Moreau source.

## BPR: honest slack and the complete reference debit

The mixing coefficient epsilon/(margin+epsilon) makes the actual
capacity slack nonnegative, since the posterior row has slack at least
-epsilon and the reference at least margin. The proof retains the signed
material-price capacity term. Expanding the completed objective gives
the exact positive mixed-slack bracket in R7; no bound on the raw LP
multiplier is inserted.

I checked the complete lower bound for the reference current. The
Hopf--Lax limit is a supremum of bounded Gaussian bumps and has a
uniform lower Hessian bound on the fixed covariance band. Convolution
retains this lower curvature. The error has amplitude O(p log(1/p))
and physical second derivative O(log(1/p)), giving its stable-core
debit O(p^(1-sigma/2)log(1/p)). Full far marks have finite mass.

For the colored part, the local lower logarithmic Hessian bound is
C/(p u^2). Pairing BEFORE the negative part yields the integrable bound
C p^(1-sigma/2) C_i u^(-sigma). Its source integral is paid by
C_i=(pi_i/2)u^alpha, alpha>=sigma and int pi_i<=2M. At u=0 the
sending colored coefficient vanishes and its increment is nonnegative.
The native curvature in the completed objective has a finite fixed-stage
bound and is paid by the same total price. Thus the reference debit
times the mixing coefficient tends to zero. This is not a theorem
uniform over the later field stage or Moreau penalty parameter.

## CTP: exact contact phase and the surviving sender commutator

The Gaussian identity T4, the global obstacle and
1/epsilon=(2-p)/p give T7 with the exact center
F=z-(2-p)Sigma grad log v. I checked the sign by expanding Y-F:
the added (2-p)Sigma grad log v cancels the first Taylor term.

On a positive-feature compact, a fixed small exponential test and the
native C1 modulus give the claimed Chernoff estimate. The large contact
gap is paid by the price-weighted obstacle error, and the low-feature
set by int_(u<theta) pi<=2M theta^alpha. Limits are p first, theta
afterwards. This proves concentration at F, not at z, and no uniform
rate as theta tends to zero is claimed.

The row remains affine in the native source inequality, so approximate
feasibility transfers to F using fixed-field moduli and the full stable
paired-curvature modulus. T15--T16 retain the entire difference back to
z. The reconstruction correctly leaves that source commutator unpaid.
The contact output is not declared a physical trajectory.

## ECR: all outputs and the literal Gibbs cost

The minimizing source stays in the fixed compact support. The ball
radius c p u(z_y)/(1+|y|+Lip u) changes both logarithmic feature cost
and quadratic cost by O(p). Its actual PBO mass therefore gives R5,
including the global exp[-C(1+|y|^2)] factor. It does not require
a density or lower mass bound at unbounded centers.

I checked the exact same-prior Holder inequality for R6: apply it
to g exp(lambda p|xi|^2), multiply by R^(p-1), then apply Holder
in output. This yields the stated Gaussian moment with exponent p.
Compact colored-source support then gives an exponential output moment.

The nonnegative conditional entropy gives E_Q G<=-p log Z-I,
with the stated sign. Integrating the global partition bound against
the actual Euler output marginal proves O(p log(1/p)) for the FULL
cost. The conditional tail exp(-delta/p) combined with the exponential
output tail proves R10. Its transition at p log(1/p) gives every
fixed positive moment. Zero-feature sources are omitted honestly.

## PEC: exact price reweighting and its endpoint

The identity g u^(-2alpha)=g^(1-p), conditional Holder and the
original base posterior give int u^(-2alpha)dPi<=1 exactly.
For b<alpha the exponents
r=2alpha/(alpha+b), r'=2alpha/(alpha-b) are conjugate.
Applying Holder to the exact density
dLambda_b=2u^(-(alpha+b))dPi gives P5. ECR's moments and exponential
noise then transfer with exactly the reduced exponents stated in
P6--P8. At b=alpha only the mass bound follows; the concentration
claim correctly excludes that endpoint.

## Scope and open problem

These are valid fixed-stage interfaces on the original actual law.
Neither cost concentration nor output/contact feasibility supplies
source feasibility at the old sender. They do not bound the raw
selector multiplier, establish the sign of the remaining selected
rough-row current, enlarge a completed regularity sector, or settle
the unrestricted target.
