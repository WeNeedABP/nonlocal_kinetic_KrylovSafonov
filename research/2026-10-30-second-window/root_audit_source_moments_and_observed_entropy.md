# Independent reconstruction of the source, moment, and observed-entropy interface

Date: 2026-10-30. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the exact auxiliary scopes below.**
The unrestricted target and the unblurred spatial communication obligation
remain unresolved. This is a mathematical reconstruction, not formal verification.

## 1. Frozen candidates

All hashes below are Git blob hashes of the exact reviewed bytes.

| Candidate | Git blob |
|---|---|
| `geometry_global_moment_source_reduction.md` (GMS) | `d41265505a0bcdec5206aea5f387c41e621434f6` |
| `age_short_cohort_transport_debit.md` (SCD) | `aa7f2d2a449d5bf9c298f4a1835442566b33e936` |
| `age_logarithmic_transport_covariance.md` (LTC) | `a26f66ec6201ce493183f98a141e3d2cbd0ffc4a` |
| `flux_observed_collision_entropy_bound.md` (OCE) | `a1c2fbc3b90eaef4a61fb1c5f223ed35aa977a71` |
| `flux_observed_birth_entropy_bound.md` (OBE) | `74abc53bcae55c56fcac1a7f9207da13b59a3cae` |
| `flux_fresh_source_observation_tradeoff.md` (FOT) | `e1bb1823e81982f9862142bc4a035c2b41ee2dc1` |
| `age_finite_variance_observation_scale.md` (FVO) | `3780451498c00a6af464680692bd07602e429f40` |

The reviewer read the complete candidates and reconstructed the estimates
below. The inherited actual marking, RTE/RAD equations, RSE singular-source
argument and EPD production implication were inspected in their exact scope
earlier in this run; their limitations remain in force.

## 2. GMS: the same actual law, its receiver, and spatial exhaustion

The likelihood suppressing marks larger than a FIXED R is bounded by
`exp(C_R T)`. It is a mean-one counting-process exponential, also conditional
on the initial sigma field. Thus it preserves both initial colors and the
exact readable bit while changing the lower stable bound only outside R.
Conditioning first on one sufficiently large initial compact set retains
positive mass in both colors. No converse absolute continuity or original
full-tail second moment is asserted.

The remaining velocity is an L2 martingale with quadratic-variation rate
bounded by `C R^(2-sigma)`. Doob and integration of `X'=V` pay the displayed
global moments. For the compact even increment channel `q Gamma(w)dw`, the
product formula for `W=2^(-N)` gives the additional source of `mu=2-W` at
the RECEIVING velocity. Its source is exactly

    lambda=(q/2) E[W delta_X]dt,
    B_(t,x)=pi^W_(t,x)*Gamma,
    rho<=mu<=2rho,       lambda<=q m/2.

This is a compact increment receiver, not a Gaussian absolute velocity
reset. Positivity of W proves source/base equivalence. Conditional fresh
seed marking gives `1-product(1-p_u/2)>0` before every positive deterministic
time because the retained small-jump activity is infinite and Gamma is
positive at every interior mark. It proves the stated old-birth coverage,
without introducing a deterministic lower density ratio.

For any nonzero affine coefficient `(z0,zv)`, the square of
`z0+zv.(v+w)` has strictly positive integral on the open support of Gamma.
The receiving weighted moment matrix is therefore positive definite at
every admitted base point. Its smallest eigenvalue need not be uniformly
positive; restricting a positive source set to one of its positive
eigenvalue levels is sufficient for RSE. Right continuity at actual
selected births proves the receiving-moment limit. This argument does
not restrict a continuity equation to a singular component.

The compact receiver and martingale isometry give uniform global recent-
cohort second moments. Consequently the stated global spatial exhaustion
is justified at fixed positive age cutoffs, and in the weighted age
balance. The physical-time traces remain. This validates GMS's reduction
of EPD to the pure signed transport production at every `0<sigma<2`.
Absence of projected singular mass alone would still not exclude two
disjoint readable colors; GMS correctly keeps that distinction.

## 3. SCD and LTC: genuine covariance payments, with the gradient retained

For SCD the exact linear velocity test is admissible only for `sigma>1`.
Centering its terminal term by the initial position and using `E M_h=0`
retains a factor h. The stable maximal tail yields

    E[min(1,h S_h) S_h]<=C h^sigma,

by splitting at `S_h=1/h`; the low part uses `sigma<2`, and the high first
moment uses `sigma>1`. This proves the claimed short-time local second
moment. Gaussian birth integration then pays the NORMALIZED cohort second
moment uniformly in h, rather than by the coarse domination `C_h<=mu/h`.
The general posterior inequality follows from conditional Jensen,
Holder with exponent `p/(p-2)`, and the cap `r<=1/h`. It yields exactly the
exponent `h^(-2/p)` for `2<p<1+sigma`.

For LTC the bounded-jump exponential compensator is at most
`C a^2 exp(aR)R^(2-sigma)`. Exponential stopping and a slightly larger
exponent pay all fixed maximal exponential moments. They transfer to
`2-W` and to the actual compact increment birth cohorts. At any common
observation, conditional Jensen gives an exponential tail for the old
conditional ORIGINAL velocity mean. Integrating

    n{|b_m|>u}<=min(L,B_a exp(-au)/h)

against `2u du`, with split `u=log_+(B_a/(Lh))/a`, gives the displayed
quadratic logarithm including its linear and constant terms. This applies
even with Cauchy velocity observation, because the moment concerns the
latent original velocity, not the observation noise.

Both candidates bound the coefficient multiplying spatial relative Fisher
information. Their Young inequalities do not supply that Fisher term.
The factor inverse to the artificial spatial heat speed prevents their
joint small-age/blur bounds from being substituted for EPD's fixed-age
zero-blur limit. This is a substantive remaining premise.

## 4. OCE: the signed different-row collision remainder

Convolving the flux `k mu` and dividing by the observed density produces
an even bounded observed row for each population separately. Those rows
can differ. For the Shannon perspective, inserting the denominator row
in the numerator's collision term gives a nonpositive common-row term
and exactly

    integral n (L_qn-L_qm) log r.

The common-row sign follows from `y-1-log y>=0`; it does not require
source-receiver symmetry of the original row. Uniform relative first
and second derivatives of the positive observation density give a
centered log increment bounded by `C|w|^2/R^2` for small w. Its polynomial
shift comparison gives `C log(2+|w|/R)` for large w. Stable integration of
these two bounds is `C R^(-sigma)`. Thus the collision bound has no phase
entropy, cap, or logarithm-of-cap factor. Finite annular truncations and
the stated bounds justify passage to all marks.

The smooth truncated logarithm is essential at `sigma>=1`. The reviewed
version explicitly has `0<=psi(u)<=u_+`; its bounded first two derivatives
preserve the small-mark bound, and convexity preserves age damping.
The extension to upper-bounded nonnegative even rows, including GMS's
truncated rows, is valid. A positive lower bound is not used for this
one-sided collision estimate. No spatial transport term has been set to
zero.

## 5. OBE and FOT: source entropy versus source domination

OBE's lower bound on the logarithm of the old observed velocity density
uses Jensen BEFORE integrating in the source. The bounded BASE source
`lambda<=A0 M` then pays the old conditional logarithmic moment, while the
source density and moment bounds pay the receiver terms. The resulting
source-relative conditional KL bound is `C0+C1 log(1/R)` uniformly through
base smoothing. The entropy variational test `F=log_+r` has
`integral exp(F) a_R<=1+q`. Integrating its logarithm against lambda costs
at most `A0` times the recent mass. This validates the birth entropy
bound without an unproved phase source cap.

The denominator-source sign and the age damping follow from convexity.
At fixed velocity scale every collision/source cost has at most a
logarithmic age integral. If R is chosen as `h^(1/sigma)`, the displayed
source upper bound instead includes `log(1/h)/h`; the candidate does not
claim this is harmless.

For the exact conditional-velocity identity, subtracting base Shannon
entropy from phase Shannon entropy gives `N KL(b_R||a_R)`, with flux
`integral K log(r/q)-integral(r-q)J`. Direct subtraction of the two source
balances yields precisely OBE11. On the interior full source strip its
conditional birth term is the signed difference

    (lambda/h)[KL(kappa_R||a_R)-KL(kappa_R||b_R)].

Both terms are first defined at fixed positive common regularization on
compact base sets; any later limit must retain the combined expression.
The candidate explicitly forbids an infinity-minus-infinity operation.
This identity isolates a possible cancellation; it does not prove it.

FOT's mixture observation gives a phase source cap of order `1/epsilon`
and variance of order epsilon. Testing any proposed domination by
`|y-v0|^2` gives the exact lower bound
`(A-1)S>=E|G-v0|^2`. The centered observation kills the cross term. The
proof is valid directly for measures by nonnegative truncation. This
tradeoff is limited to that domination mechanism, not a no-go theorem
for signed source estimates.

## 6. FVO: one observation now supports the collision and covariance estimates

For `p_R(y)=2R^3/[pi(R^2+y^2)^2]`, differentiation of the Cauchy density
gives the Fourier transform `(1+R|xi|)exp(-R|xi|)`. The proposed scale
Levy density is pointwise nonnegative by its integral formula, and direct
Tonelli integration gives `integral w^2 k_R(w)dw=2R`. Integrating its
characteristic exponent from zero to R recovers that Fourier transform.
This proves the increasing-scale convolution order without assuming an
infinite-divisibility theorem. Products give the stated d-dimensional
kernel and variance `dR^2`.

The bounded log derivatives and polynomial shift ratios are sufficient
for the SAME OCE proof. The finite variance is sufficient for VOC on the
SAME retained observation. At `R(h)=h^(1/sigma)` one consequently has

    covariance debit <=d B h^(2/sigma-1),
    collision remainder <=C L/h,
    additional common-scale entropy derivative <=0.

The first coefficient tends to zero for every `sigma<2`. Its pairing
with an unbounded spatial logarithmic gradient remains unpaid. FVO's
separate independent audit by the flux worker provides a second check
of the positive scale generator and these compatibility statements.

## 7. Exact remaining obligation

The estimates above are compatible on one actual GMS source population.
They pay global moments, spatial infinity, the signed observed collision,
and the fixed-scale birth entropy. They do not yet pay the unblurred
spatial transport production, the vanishing-scale conditional source
cancellation, or a raw phase-to-base communication theorem. Genuine
phase-singular admissible laws in the inherited TIP/HPS construction
also prohibit interpreting these results as a uniform raw phase-density
theorem. Any proposed closure must retain this distinction and the
fixed-age order of limits in RSE/EPD.

## 8. Additional actual-source and isotropic observations checked

Three later candidates were read completely and independently reconstructed:

- QOC, `geometry_quantitative_old_birth_coverage.md`, Git blob
  `a23cec7076689b8e97e30870a7a6e25f7aac93d4`.
- ACS, `age_averaged_count_source.md`, Git blob
  `0b2e6af6bb6b48aff59eecd0c075a1d11099957c`.
- IMO, `flux_isotropic_observation_marked_channel.md`, Git blob
  `7ac0ff6cfa571f81fa0e723fe23ad60d96b605de`.

For QOC, a small conditional old-birth weight excludes every actual jump
in a corresponding annulus. The predictable stable lower intensity pays
the probability of that no-jump event by its exponential survival bound.
The resulting stretched-exponential inverse-density tail is valid without
independence of the original controls. Fresh marking seeds must not feed
back into those unmarked controls; the construction explicitly satisfies
this premise. Conditional Jensen transfers the inverse-exponential bound
to every admitted future unmarked observation. The entropy variational
inequality, followed by Jensen for the logarithm, gives the exact additive
`log(D+C)` entropy-transfer loss. The initial old age remains fixed and
positive. The source-base inverse moments follow separately from the
Poisson exponential moment and do not dominate the receiving PHASE source.
No gap was found in these scopes.

For ACS, the derivative of the averaged weight A has continuous part dt
and jump part `-A_-/2 dN`. Thus `t-A_t` has only nonnegative birth jumps.
Its product formula evaluates the test at the receiving velocity. The
stationary backward-gap representation pays `exp(theta qA)` uniformly in
q at deterministic times; it does not pay a q-uniform time maximum.
The matched receiver/observation convolution comparison then bounds the
source density by a posterior expectation of `qA/(2c)`. Conditional
Jensen proves the displayed exponential moment of that density. Young's
entropy inequality therefore pays its positive logarithmic birth test
uniformly. The lower source mass on a fixed positive-mass base set follows
from the elementary last-jump-age tail, with the stated positive-time
restriction. The exact raw recent-weight entropy is also reconstructed
independently in `root_averaged_source_exact_cohort_entropy.md`; that note
adds a path-space fixed-rate lower bound. ACS correctly keeps the latent
population/source derivative when the marking radius changes with age,
and the degeneration of its normal receiving moment. No gap was found.

For IMO, differentiating the radial Cauchy density gives the positive
tail-d+3 kernel and its Fourier transform. The radial scale generator is
pointwise nonnegative. Its second-moment calculation has the constant
`2dR`: the radial beta integral indeed satisfies
`c_d |S^(d-1)| I_d=d`. Integrating its exponent recovers the claimed
scale-convolution evolution. Maximizing `p_R(w)|w|^(d+sigma)` gives the
stated maximizing radius and constant, so the full-tail channel is
literally stable-dominated. A positive history weighting retains this
common additive channel because its unweighted row component is constant.
For GMS the compact replacement, rather than the full-tail channel, is
required. Both convolution bounds follow from the stated polynomial
shift comparisons. No gap was found in the all-dimensional extension.
