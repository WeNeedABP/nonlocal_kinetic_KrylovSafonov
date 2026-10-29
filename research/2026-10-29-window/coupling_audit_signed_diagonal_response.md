# Independent audit of the signed transform and full diagonal live cross term

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND in SAP and DJC at the stated original-law scope.**

## SDA1. Frozen sources and scope

The complete candidates were read and reconstructed:

- SAP, `binary_signed_transform_response.md`,
  `cf9cc2863eadc05919a00c5d3bc6c1eb14897f81`;
- DJC, `binary_full_diagonal_posterior_cross.md`,
  `bde5624368089bbfe6ccb7cc8af8fc031482a42b`.

The complete inherited inputs were also read:

- ISS, `../../stable_copy_interval_score_source_check_20261027a.md`,
  `b9622a2d549f9a27696336b54724d206522d3da1`;
- SFC, `../../standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`;
- NCA, `../../actual_near_constant_absolute_copy_budget_20261027a.md`,
  `9ad3e8ca6406686e03367ddf2c7b5ca5667bca45`;
- NBM, `../../near_binary_uniform_microscopic_copy_budget_20261027a.md`,
  `fb6d9edbeccc4dc30efbe578a274903e74ef5add`;
- MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  `24bf43568433987c8b6f000bae1ca60d227d8b25`.

PJV was independently reviewed in
`coupling_audit_parabolic_jump_variation.md`,
`7374a3bd3d4e16f3b864fcdff75822156afbab03`.
The present audit uses ISS's precisely stated additive stable-copy
heat-kernel input. It does not import a heat-kernel theorem for the
original arbitrary state-dependent row.

## SDA2. SAP: the exact product and deterministic bracket estimate

The sign of the exact receiving increment is predictable because U is
the retained continuous profile and the departure state is Z_(t-).
The compensated integral with integrand |a| sign(Delta U) exists in L2
under the deterministic squared-intensity bound, even when its first
absolute intensity is infinite. Its jumps are bounded by A, its
predictable bracket is at most L, and its continuous martingale part
vanishes.

MRP gives the literal jump Delta M=Delta U. The martingale product
identity therefore gives the nonnegative response exactly as
E[(M_T-I)N_T]. The initially measurable I contributes zero, and any
continuous part of M has zero covariation with this N. Compensator
Cauchy--Schwarz with the two L2 brackets pays absolute integrability
before the identity is used quantitatively.

The bounded-jump exponential estimate is valid with an adapted
integrand and compensator: localize its exponential supermartingale,
use the deterministic bracket bound, then use Fatou. No independence
from the tag, the row, or M is needed. If chi=|clip(M_T)-I| and
d=E chi, the density chi/d has entropy at most log(1/d). The resulting
entropy pairing gives

    E chi |N_T| <= C d[sqrt(L log(e/d))+A log(e/d)].

The overshoot has L2 norm O(alpha) and N has L2 norm at most sqrt(L).
This proves SAP1.3, including the cases with zero d, L, or A. The
optional fixed-budget Bennett optimization has exponent debit at most
log(2/d) at the chosen theta and is valid as stated.

For the parabolic weight, its squared stable intensity is C/(T-t).
The chosen terminal cut has logarithmic intensity O(log(e/alpha)/alpha).
SAP gives O(sqrt(alpha) log(e/alpha)) before the cut; PJV's retained
Holder modulus pays the full remaining layer by O(alpha). The readout
statement SAP5 is correctly left truncated when its deterministic
first-difference tail is insufficient at sigma>=1.

## SDA3. DJC: score translation and risk for every prior

ISS1 supplies relative first and second derivatives and a polynomial
phase-translation comparison for an additive kinetic stable kernel.
For the reflected slope interval in SFC, the shear's vertical derivative
has size h times the spatial derivative; both have scale h^(-1/sigma).
Thus the stated vertical translation exponent 2(d+sigma) and gradient
scale hold for q_h, and convolution preserves them for every prior.

The posterior derivative identity is an exact conditional covariance.
Conditional Cauchy--Schwarz with the pointwise score bound gives
integral p|grad_v m|^2<=C rho^(-2)R. For |w|<=rho, integration along
the segment and the local translation bound for p give the factor
R|w|^2/rho^2.

For an arbitrary larger w, change the observation variable from o to
o+w in

    integral mu(dz) q_h(o-z)|m(o+w)-F(z)|^2 do.

The comparison q_h(o'-w-z)<=C(1+|w|/rho)^M q_h(o'-z) bounds it by
that same factor times R. Both errors are compared to the SAME latent
F(z), so no independence or prior-density premise is inserted. The
bounded posterior gives the competing bound one. Radial integration
at R^(-1/M) consequently gives h^(-1)R^(sigma/M), including R=0.
This verifies DJC2.3--2.6 with the displayed kappa.

The global comparison estimator F(t,O_h) is available because MRP
realizes the exact profile itself. Its kinetic modulus and a uniformly
subcritical stable-copy moment give R(t,h)<=C h^(2alpha/sigma).
This is not a Holder assertion for the classical approximants or a
regularity assumption on the actual prior.

## SDA4. Random bracket, marking, and fourth moment

For the actual conditional readout energy B_t, the coarse pointwise
bound is C/(T-t), while its mean has the stronger power
C(T-t)^(-1+2alpha kappa/sigma). The inequality
E B_t^2<=C(T-t)^(-1) E B_t, followed by Minkowski, proves

    ||A_T||_2=||integral B_tdt||_2<=C/alpha.

In particular A_T is finite almost surely. The divergent deterministic
bound has not been integrated to the terminal point.

Independent marking of the countable physical jump measure by the
deterministic kernel q_(T-t)(g)dg preserves the original law and its
martingales. It can be constructed by independent mark variables on
finite-activity annuli and then their countable union. No independent
process indexed by every physical time, no Gaussian-clock observation,
and no future-path reweighting are used. The resulting predictable
integrand has absolute value at most one and squared compensator A_T.

For the localized N, the quartic jump formula bounds E N_T^4 by
C E[(sup|N|^2)A_T]+C E A_T; the cubic term is absorbed using
|G|<=1. Cauchy--Schwarz and Doob L4 give the displayed quadratic
inequality in sqrt(E N_T^4), hence the uniform fourth-moment bound.
Stopping N at levels and A at levels gives integrable formulas before
this estimate. Their bounds are uniform, so Fatou and L2 construction
of the compensated integral remove the stops. This proves
||N_T||_4<=C alpha^(-1/2).

The product with M again has no continuous covariation. The terminal
clipped deficit gives an L^(4/3) norm O(alpha^(3/4)); its overshoot
L2 norm O(alpha) is smaller. Thus the exact nonnegative product is
O(alpha^(1/4)). Clipping is 1-Lipschitz, so it dominates the asserted
absolute live-field cross term. This pays the entire terminal layer
for every stipulated sigma, not merely almost every auxiliary horizon.

## SDA5. Directed identity, BV source, and endpoints

The residual normalization is exactly SFC's k-A, with 0<A<=lambda/2.
SFC's kernel identity gives

    (partial_t-partial_h) E_F=T_res^F+2 C_K+2 S_(B^F),

and NCA4 confirms that C_K contains the FULL original k. The clipping
source in MRP7 is continuous predictable finite variation. At positive
h, the copied densities and posterior are continuous in physical time
and smooth in the observation coordinate. One may use the ordinary
continuous-BV perspective chain rule directly along h=T-t on a
truncated interval. Equivalently insert this smooth deterministic
time-dependent copy into the weak martingale equations. This avoids
assuming a density for B^F or taking an unjustified trace of a merely
two-dimensional distributional identity. Its source term is bounded
by E TV(B^F), because the posterior is between zero and one.

For each fixed alpha, the coefficient covariance part is bounded by
C h^(-1)sqrt(R). Evenness pairs its receiving increments into a
second difference; the relative first/second score estimates bound
that difference by C min(1,|w|^2 h^(-2/sigma)). The negative readout
part is bounded by C h^(-1)R^kappa. Both are integrable on the
terminal diagonal by the positive power in the global risk estimate.
Thus passage from positive h to the terminal corner has an actual
absolute-integrability bound, not just a formal signed cancellation.

The posterior-risk error tends to zero there. The bounded clipped
process has no deterministic jump and is continuous in L2 at T;
MRP's transport and jump characteristics provide that assertion.
The initial bit and live color differ by O(alpha) in L1 at both
endpoints. Conditional expectation is an L1 contraction and squaring
is Lipschitz on [0,1], so the endpoint difference equals the initial
bit's copy risk plus O(alpha), with the sign in DJC6.1.

For fixed compact initial supports and tag masses bounded below,
strict positivity of the fixed q_T indeed gives a uniform positive
initial bit risk: on one fixed observation ball both branch convolutions
have a positive lower bound, while their sum is bounded above by the
kernel supremum. Integrating p_0 p_1/(p_0+p_1) on that ball gives the
required c_T. No compactness of later actual priors is needed.

## SDA6. What the audit does not conclude

SAP and DJC pay original-law terms containing an actual field increment.
Their exact directed identity leaves an order-one macroscopic residual
coefficient current in the sharp two-anchor setup. That current contains
Cov(F,k|O); it need not be an actual color jump. The new estimates neither
bound it by the audited crossvariation nor transfer a source to a
different scalar generator. NBM's earlier microscopic rectangle result
retains its separate scope and priority. The unrestricted Holder target
and the communication estimate remain open after these valid advances.
