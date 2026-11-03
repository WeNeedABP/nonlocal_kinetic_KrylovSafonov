# Independent audit: quadratic and Kato variance bootstraps

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND in the exact additional coefficient classes
and inherited classical stopped-test scope.**

Read completely:

- VBA, `communication_variance_bootstrap_quadratic_holder.md`,
  `936cac40116b754cb58a40648755773ddd6a4080`.
- KVB, `communication_kato_variance_bootstrap_holder.md`,
  `71004e62d0250ecbdf085528bdcd3e519d48b8aa`.

QHT, QHD, KQH and KQD were all read completely for the preceding
independent receipt `alternative_audit_reference_kato_holder.md`,
`1e94da29200c19acc5a2df31545ef23ae7d57dbb`. Their exact additive
reference, full-row likelihood, occupation absolute continuity,
local derivative-tail and true-exit conventions are retained here.

## 1. Likelihood variance and the critical payoff fluctuation

The deterministic-clock bound E_R Z_h^2<=exp(CBh), together with
E_R Z_h=1, gives the actual variance E_R(Z_h-1)^2<=CBh on short
small-action intervals. KQH's random-clock formula likewise gives
E_R Z_h^2<=[1-C kappa(h)]^(-1/2), hence variance O(kappa(h)).
Neither statement is being inferred from Pinsker.

Subtracting the deterministic kinetic-center payoff is legal because
E_R(Z_h-1)=0. It removes the incoming ballistic displacement only
inside that centered expectation. The original stopped comparison
and all its exit payoffs remain the same.

At the QHD critical velocity exponent sigma/2, the squared velocity
increment is controlled by its TRUNCATED sigma moment. Integrating
the upper maximal tail gives h log(e/h), exactly as VBA6 states.
The spatial squared exponent sigma/(1+sigma) has a genuine finite
moment and integrated-noise cost h. The endpoint outside the larger
fixed interior contributes O(M^2h). This proves the displayed
payoff variance and the improved h sqrt(log(e/h)) approximation.

VBA's delta_1=1/4+(1/2)min(1,1/sigma) lies strictly between 1/2 and
min(1,1/sigma) for every 0<sigma<2. The resulting velocity exponent
lies strictly between sigma/2 and one. The original first-derivative
local dyadic proof extends to precisely this delta range: its two
needed conditions are delta sigma<p<sigma and delta<1/sigma.
The large-action scale is explicitly filled by the trivial bounded
payoff estimate, and B^delta_1 is absorbed by 1+B. No small-scale
interval depending on B is omitted.

## 2. Original-profile curvature reduction

The strict local velocity Holder estimate gives
|delta_z^2 f|<=C A |z|^beta at small marks, with 2beta>sigma.
Its squared stable-mark integral is finite. All larger marks use
the original bounded exterior velocity values, not a new smoothed
payoff or a global regularity assumption. Evenness and Cauchy--Schwarz
therefore pay the literal difference (L_k-L_a)f.

For uniform B this is bounded by C sqrt(B)(1+B)(M+H), hence by
C(1+B^(3/2))(M+H). For Kato data it is bounded by C A_str sqrt(b)
almost everywhere, retaining its actual reference occupation cost.
The original classical equation can thus be rewritten with the
same additive operator and this precisely stated forcing. The
essential-norm and null-base passages are paid by the already
constructed additive occupation density.

## 3. Higher local smoothing and the velocity Taylor time step

The weighted additive density estimates extend to each fixed kernel
derivative order: the small-mark factor is uniformly Schwartz and
the large-mark endpoint has moments p<sigma. The localization split
uses p>delta sigma, so the derivative tail is genuinely smaller than
the local h^delta error. Initial velocity second derivatives include
the h-weighted position translation and have exactly h^(-2/sigma)
scaling.

For 1<beta=delta sigma<2, the velocity-gradient dyadic series converges
uniformly. Splitting its differences at h comparable to r^sigma
uses the first- and second-velocity-derivative estimates and yields
the claimed C_v^(beta-1) gradient. This is a proved derivative bound,
not an assumed one.

A further fixed interior cutoff can therefore be extended globally
with the stated uniform separate spatial and velocity norms. For
time comparison, first move the noisy position at the SAME terminal
velocity; uniform spatial regularity pays that term without any
independence between position and velocity noises. Then apply the
velocity Taylor expansion at the deterministic kinetic center. When
beta>1, necessarily sigma>1, so the additive increment has an
integrable first moment and exact zero mean. The deterministic
linear Taylor term cancels in expectation; the remainder has the
finite beta moment beta<sigma. The final incoming ballistic position
shift is retained and determines the Euclidean time exponent.

This reconstructs every subendpoint alpha<sigma/(1+sigma) under
uniform B, with the stated C_alpha(1+B^(3/2))(M+H) bound. No endpoint
or integer velocity regularity is asserted in VBA.

## 4. Finite Kato bootstrap and exact final exponent

For a subcritical delta<1/2, both squared payoff exponents are below
the stable threshold, so their exact reference fluctuation is
O(A_delta^2 h^(2delta)); the exit O(h) term is smaller. Multiplying
by the likelihood standard deviation h^(theta/2) gives the new
approximation order delta+theta/2. The additional B^(delta'/theta)
term correctly pays the large-action scales.

The stated sequence begins at theta/2, advances by theta/4, and
stops just above 1/2 below its fixed cap. If it lands at 1/2, the
critical logarithmic moment permits the next strict improvement.
The cap is strictly below min(1,1/sigma), so all these bootstrap
steps use only subunit velocity exponents. The number of buffers
is finite and depends only on theta and structural data.

The polynomial B budget is ample: at each step the previous power
increases by at most one half and the new term has power at most
3/(4theta). With at most ceil(2/theta)+1 steps, the proposed
N_theta=ceil(3/theta)+4 bounds the entire iteration and final sqrt(B)
factor. Constants may depend on the fixed gaps in the bootstrap;
no theta=0 uniformity is claimed.

After the curvature reduction, Cauchy--Schwarz on probability times
the reference time interval gives

 E_R integral_0^h sqrt(b) <=sqrt(h E_R integral_0^h b)
                         <=sqrt(B) h^((1+theta)/2).

Own-exit restriction decreases this nonnegative cost. The actual
stopped additive formula then supplies the final approximation of
order delta_*=(1+theta)/2. It does not transfer an unbounded forcing
through a changed law.

For theta<1 this delta_* is strictly below one and gives the exact
position exponent alpha_*=(1+theta)sigma/[2(1+sigma)]. If the
velocity exponent equals one, the position dyadic sum remains
noncritical; weakening only the velocity exponent to any beta'
in (sigma/(1+sigma),1) gives a strictly better velocity-noise time
power than alpha_*. The exact full exponent is therefore retained.
For theta=1 the order-h approximation gives every stated subendpoint
by the preceding local smoothing lemma.

## 5. Supported scope

Both results concern proper coefficient classes. The final Kato
exponent is (1+theta)sigma/[2(1+sigma)] for theta<1, and every
subendpoint sigma/(1+sigma) for theta=1. The actual soft-cutoff
example inherits alpha=(2sigma-p)/[2(1+sigma)] with all its original
unbounded-action and infinite-L1 features unchanged. Uniform restart
Kato control is still an additional hypothesis; neither the variance
bootstrap nor the curvature estimate manufactures it from arbitrary
stable ellipticity or original sharp-profile budgets.
