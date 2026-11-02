# Independent audit of the interval trace, base criterion, and sector extension

Date: 2026-11-02. Auditor: `/root`. Written during the still-active window;
the fixed deadline remains 2026-11-02 16:37:06 UTC.

Status: NO_GAP_FOUND in the precise statements inspected below. None
resolves the unrestricted saved target. This audit records the actual
arguments checked, including the remaining obligations; it does not
promote an averaged trace to a receiving endpoint trace.

## IBA1. Frozen inputs

The following are Git blob SHA-1 identifiers of the complete versions
read and independently reconstructed by the auditor:

| Note | Blob |
| --- | --- |
| SIE, `rank_source_interval_entropy_trace.md` | `62bed3f9016c99bb7e6039e192c28b6a04026380` |
| BCR, `current_base_source_renormalization_criterion.md` | `9adf2e6c7203309204d76607863798231a1ff216` |
| SWA, `direct_square_sector_approximate_weight.md` | `edb18d5f04ee902432f5fded9b3efdc953dc1eeb` |
| NSW, `direct_no_bounded_sector_weight_calibration.md` | `6ceac0ea70a39cc7e29c201c2ac587d241d78b3d` |
| VWG, `direct_variable_weight_averaging_gain.md` | `4e7d581f6c81906dddca32342cf3fbfde8e8575f` |
| MCL, `current_multiplicative_log_age_current.md` | `618f7851edfb393d21af7fee77f0a1573d11531a` |
| PHS, `rank_proportional_hessian_source_criterion.md` | `2a8d541bbedbaf3a7ddcefcc3519be47a3614ec8` |

RWE/RWS/WRP, PPA/MEC/MCC, WSA/MCG, and the stated proper-class source
geometry have already been inspected in the preceding root audits.
This audit does not assert a new full reread of every older dependency.

## IBA2. SIE: the fixed-mass subtraction is legitimate

The aggregate pressure's projection on each fixed time interval has
density A(s,m)-A(t,m) with respect to dm. It therefore admits dm
disintegration, even though its time sections may be singular. The
same is true of the compact-entropy current dominated by that pressure.
Consequently C_eta(.,m) is BV for almost every m, and has an ordinary
finite derivative at dt dm almost every point. A bounded actual source
compensator samples precisely this ordinary pre-source measure. This
is different from sampling a future-defined exceptional derivative set.

At q>0 the pressure density vanishes. Subtracting the fixed-mass
derivative G_eta from the actual-path expansion
G_eta+eta(u)w/q, and using d_h/h -> w/q, gives the incoming entropy
trace. At q=0 the fixed-mass increment is O(h), whereas the purely
geometric source expansion has |d_h|/h -> infinity. Its quotient by
d_h therefore vanishes. The source endpoint expansion survives without
the crossing-count hypotheses used later in PSP/CSP.

The sign assertion is also justified: firm nonexpansiveness gives
Delta Y dot Delta G >= |Delta G|^2. In the critical case its leading
left side is h d_h w+o(h|d_h|). Since w is nonzero, d_h eventually has
its sign. Thus the quotient of cumulative entropies is the integral
against a probability measure on the oriented mass interval in both
cases. Countably many compact tests and compact cutoffs give tightness
and weak convergence to delta_u. No unproved moment convergence enters.

The theorem is an all-age statement about ordinary conditional kernels.
The graph may replace those kernels separately at each fixed age, or
after age integration. A simultaneous all-age graph identity, endpoint
compression estimate, quantitative rate, or receiving trace is absent.

## IBA3. BCR: the base source really is proportional to the old law

At an actual multiplicative birth, position does not jump and
Delta G=G_pre. Thus projecting the source onto (t,x) gives lambda mu
exactly. Normalizing both old and recent populations by exp(-lambda t)
yields the two displayed base continuity equations and the exact
reaction a_h(kappa_h M-N). This calculation uses neither a post-source
Markov kernel nor the ordinary graph. The latter only identifies the
two fluxes as uM and uN.

For the common spatial convolution the perspective entropy chain rule
gives H'=C-a_h D. The orientation of the reaction is correct:
D is the sum of the two Bregman divergences and dominates the centered
entropy H. The initial value is kappa-log(1+kappa), uniformly bounded;
the final entropy is nonnegative. Hence a signed C/h upper bound for
the integrated base current, at fixed h followed by arbitrarily fine
spatial observation, would bound the exact entropy uniformly in h.

WSA's carrier is a spacetime BASE set. Therefore its whole-source
zero-occupation conclusion and positive limiting source apply directly
after base projection. No velocity observation is needed for this
particular contradiction. Weak-L1 compactness relative to the one fixed
M would contradict N_h(E)->0 and N_h narrowly converging to lambda M.
This proves the asserted entropy divergence and the forced positive
divergence of h times the base current, in the stated order of limits.

The change of path law is also actual: exp(-lambda t)2^N is a positive
mean-one martingale. Under its finite-horizon equivalent law the chosen
channel has twice its original intensity and the same even mark law.
The normalized label's reset is (B+1/h)/2, and its drift is
lambda-(lambda+1/h)B. These facts do not make that label a function of
the current velocity or independent of it given position.

The Gaussian covariance formula and its observed-rank form follow
directly from differentiating the posterior. The pressure secant is
(B-B')/(V-V'); the cap on B does not remove its inverse velocity gap.
Moreover the nonlinear gradient multiplying that tagged pressure
remains unpaid. The existing positive weighted source-pressure bound
therefore cannot be inserted as the desired signed current bound.

## IBA4. SWA: the logarithmic argument pays the adjoint potential

Writing J=J_s+J_a and symmetrizing the bilinear form gives

    <L_J f,phi>
      =-1/2 integral J_s delta f delta phi
        +1/2 integral J_a delta f (phi+phi').

The row square-sector budget, also a column budget by symmetry of
J_a^2/J_s, bounds the second term by sqrt(2M) E_s(f)^(1/2)||phi||_2.
Young's inequality gives the stated Gårding estimate. This provides
the bounded form for both evolution orientations. It does not provide
an adjoint Linfinity contraction, and SWA does not use one.

For the logarithmic edge test, direct expansion gives the symmetric
part J_s[D_chi-(xi-eta)^2]/2. The antisymmetric part is bounded using
min(r xi,r^(-1)eta)<=sqrt(xi eta). Comparability gives
J_s-|J_a|>=kappa J_s, so Young absorbs its quadratic term and leaves
the square-sector budget. The inequality controlling
min(xi,eta)^2 log(b/a)^2 by 2D_chi+2(xi-eta)^2 is valid for both
orders of xi,eta and both signs of log(b/a).

Transport integration of the log test costs O(1+|log delta|).
After normalization, the velocity seminorm tends to zero and the
positivity indicator is velocity-independent. Crucially,
p/[(p+delta)log(1/delta)] tends to zero in localized H^s: its difference
is bounded by the corresponding log difference divided by the same
normalizing factor. Thus p b_delta'-b_delta -> -q strongly in the
actual space paired with g=L_J^*1. Pointwise convergence alone would
not justify this step when g is only H^{-s}.

The adjoint renormalization sign is correct. In the limit its two
zeroth-order terms cancel, leaving precisely the bounded killing
tail on a velocity buffer. To infer T_v q>=-Cq, one can test against
nonnegative velocity bumps, divide by their positive weighted mass,
and let their weighted barycenters approach v. Since q is independent
of velocity, the resulting distribution varies continuously with v.
No multiplication of a distributional test by the rough reciprocal
1/omega is required.

The assembly has the needed bounds in the correct orientations:
original 2-to-infinity smoothing, dual 1-to-2 density smoothing,
local energy and higher integrability, and strong local L2 compactness.
The global positive-age L2 bound pays boundary exhaustion in L1.
During varying-row passage the original even generator applied to a
smooth test pays the small band uniformly; one need not invent a
uniform small-band sector modulus. The sector bound is weakly closed
by the convex perspective a^2/s. The cutoff extension's extra
antisymmetry is O(min(|w|,1)) times the stable kernel and has finite
square-sector cost.

These checks support the Holder conclusion under its EXTRA quantitative
weight and square-sector assumptions, with constants depending on
b0,b1,M as well as the original parameters. They do not supply those
assumptions for the target. The inherited RWE/RWS/WRP actual-law,
overlap, and oscillation arguments are used with the explicit changes
recorded in SWA, rather than with a false invariant-measure assertion.

## IBA5. NSW: failure of all bounded square-sector weights

The increment coefficient sin(v_1/|w|) is even in w. For w=rho theta,
the unweighted mismatch is epsilon[sin(v_1/rho)-sin(v_1/rho+theta_1)].
Its squared annular mean tends to a strictly positive dimensional
constant for v_1 nonzero: radial integration by parts removes the
oscillating cosine, while the angular factor is 1-cos(theta_1).
This remains positive in dimension one.

At a Lebesgue point of any bounded positive omega, its squared
translation error has vanishing annular mean. The exact mismatch
decomposition in NSW3 therefore leaves a positive epsilon^2 omega^2
annular mean for all sufficiently small annuli. Stable weighting
then gives a lower bound c epsilon^2 r^(-sigma). Since even one such
annulus tends to infinity, the full sector integral is infinite.
Fubini proves the same assertion for bounded dynamic weights.

This is a method obstruction. The kernel is position-independent,
within an inherited positive proper-class result; it is not an
irregular classical solution or a counterexample to the exact target.

## IBA6. VWG and MCL: two useful analytic improvements with separate debts

For VWG, the weighted reconstruction's numerator has the required
averaging gain and velocity-convolution gain. Its denominator is
only bounded above and below. Dividing preserves Lq, which is all
the proof uses. Balancing the L2 approximation error delta^s with
the Lq bound delta^(-M) gives exactly
p_w=2+2s(q-2)/(2s+Mq)>2. The L2 estimate controls low distribution
levels and the weak-p_w estimate controls high levels, so strong
Lp follows for every 2<p<p_w. For compactness, the extra bound on
T omega_n is used for the denominator averages. It is not implied
by bounded weights. This remains an analytic lemma, without a proved
dynamic weighted evolution theorem.

For MCL, expanding the perspective entropy verifies its exact scalar
identity with A=a+c. The deficit Phi_A is convex, its first derivative
is bounded by log A, and its two curvature expressions are bounded.
Its full physical balance uses the actual past source k_h(l)S and
the actual positive death D_l. Both physical-time faces are bounded.
The terminal heat deficit has the favorable sign in the signed upper
comparison; the vertical loss has its existing fixed-observation
budget. Thus the improved O(1+1/[H ell]) future-addition comparison is
paid. Its subsequent TLH combination compares the fine TERMINAL-DOOB
current with a coarse physical current at the SAME observation.
The fine physical young-age current and the change of observation
needed for further iteration remain separate, unresolved terms.

## IBA7. PHS: aligned momentum is exact, but its geometric shortcut fails

The selected even mark is conditionally independent of the scalar
affine reset size. Its predictable B/V jump covariance is therefore
zero. Product Ito gives the same reaction for tagged momentum as for
tagged mass. After subtracting kappa times the old law and multiplying
by exp(a t), both reactions disappear. Twice differentiating the
integrated-position potential gives exactly the proportional Hessian
matrix displayed in PHS. This is a useful additional equation and
does not require an inverse-gap estimate.

The three-velocity Cantor example checks the proposed geometric
conclusion sharply. For almost every elapsed time its three shifted
singular measures are mutually singular by Tonelli, so the ordinary
law is a graph. The label V^2-1/2 and its product with V both have zero
conditional mean at the sole jump. Its signed potential is the
nonzero nonnegative centered second difference of U_C divided by
eight, while both potential Cauchy data at the splitting time vanish.
The nonatomic Cantor law makes U_C continuously differentiable, so
there is no hidden Hessian atom at that time. Both convex splittings
hold because the proportional density is bounded by one half.

Thus a common Hessian direction, nonatomic spatial laws, martingale
realization, convex splitting, and zero initial potential data do not
prove uniqueness. The example's velocity energy source is concentrated
at one deterministic time; it is not the actual continuous-rate diffuse
source in BCR. That distinction remains available for further work and
is not erased by this method countertest.
