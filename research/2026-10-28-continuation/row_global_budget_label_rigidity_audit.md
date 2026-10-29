# Independent scoped audit of global-row label rigidity

Date: 2026-10-28. Reviewer: `/root/audit_row`, separate from the author.

## Audit record and verdict

**CANDIDATE_VERSION:**
`research/2026-10-28-continuation/row_global_budget_label_rigidity.md`,
Git blob `f18492da89be9258408d089995d243a0f6e579d7`.
The author confirmed this version was frozen during this review.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Independent written reconstruction
by a separate model agent. The reviewer read the complete candidate, the
complete EAD note, the complete CB2 argument, the exact target in
`launch_message.txt`, and the relevant LSP statement and application
interface. No numerical experiment or formal proof assistant was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The implication from EAD's stated
actual-law entropy theorem and the candidate's global deterministic-baseline
row budget to the impossibility of an immutable binary spatial label.
Conditional restarts, kinetic scaling, uniform integrability, positive-volume
accessibility, stopping and conditioning on the initial tag were checked.
CB2's support argument was reconstructed for arbitrary predictable controls.
EAD is an explicit imported analytic premise; its entire FRA/HFA/THF/source
chain has not been independently re-audited here. The sharp-family construction,
row-window compactness and class-preserving approximation are not certified
by this audit. In particular, this is not an audit proving the exact target.

**VERDICT: NO_GAP_FOUND**, in this stated scope, conditional on EAD.

No material gap was found in RGL1--RGL4. The theorem is an auxiliary exclusion
inside a proper coefficient class. The global row constraint is additional
to the target's ellipticity and increment evenness. This review therefore
does not change the unrestricted target's unresolved status.

## Dependency versions and exact hypotheses

The local bytes inspected have these Git blob hashes:

| File | Blob | Use |
| --- | --- | --- |
| `research/2026-10-28-window/entropy_approximation_square_dini.md` | `01b85bee9cf659fa60f1be7253d29aa7fa47751e` | EAD1, EAD5 and EAD6; complete note read |
| `conditional_holder_bridge.md` | `b6383aaee682dd19606001fc270842e183153203` | CB2 only; its complete likelihood and support proof |
| `limiting_spatial_label_partition_20261027a.md` | `53b1d4f0834eea384c37f89073fa6bfefc0299f6` | LSP1 and LSP5--LSP7 application interface |

The law must be conservative, have transport `X'=V`, have no continuous
velocity martingale part, and have zero symmetric-truncation velocity drift.
Its actual predictable jump multiplier must be even and lie in
`[lambda,Lambda]`. One deterministic even baseline `a(w)` in the same interval
must satisfy the global logarithmic row bound with one finite `D`, almost
everywhere in physical time and probability. A finite initial beta moment
with `0<beta<min(1,sigma)` is available. The binary variable is measurable at
the initial time in the filtration in which the characteristics are stated.

The word "initial" is essential: conditioning on an anticipative terminal
tag would generally alter the characteristics and is not covered. The
candidate explicitly uses the initial-filtration interpretation.

## Restart, state averaging and scaling

For `r_t(w)=k_t(w)-a(w)`, the critical EAD remainder energy on a physical
interval of length `H` satisfies

    E integral_0^H integral |r_t(w)|^2
        min(1,|w|^sigma)|w|^(-d-sigma) dw dt <= H D.

This is the pointwise comparison of the weighted measure with
`|w|^(-d)dw`, followed by Tonelli. The rank-one factor is `b=1`, `c=a`,
and its product norm is at most `Lambda`, uniformly over the baseline.

If EAD is written in state-dependent rather than predictable-control
notation, take the joint conditional expectation of `k_t(w)` given
`(t,Z_t)`. Construct it using any strictly positive finite reference measure
in the increment variable and then use annular exhaustion. It retains
evenness and ellipticity after symmetrization on negligible sets. Conditional
Jensen on each annulus gives the same global row bound. Its forward weak
equation is the actual law's equation, obtained directly from the original
smooth-test martingales. EAD's convolution/entropy proof uses this forward
equation, not uniqueness of a projected martingale problem. Thus this
averaging neither changes the occupation law nor asserts that its original
pathwise compensator has become Markovian.

At a deterministic restart time `s`, conditional Fubini preserves the row
bound under almost every conditional history. Disintegrating the smooth-test
martingale identities on rational times and a countable test core gives the
same predictable-characteristic identities for the future. Bounds on the
generator permit the usual extension from that core. This is a conditional
law of the given process, not a newly selected transition law. A canonical
path-and-control realization, or an equivalent standard-Borel encoding of
the controls, supplies the regular conditional kernels used here.

For the normalized process

    t = s + ell^sigma u,
    V_t = v0 + ell W_u,
    X_t = x0 + ell^sigma u v0 + ell^(1+sigma) Y_u,

the multiplier is `k_(s+ell^sigma u)(ell w)` and the deterministic baseline is
`a(ell w)`. The stable normalization is unchanged, and

    integral |k(ell w)-a(ell w)|^2 |w|^(-d)dw
      = integral |k(q)-a(q)|^2 |q|^(-d)dq <= D.

There is no loss depending on `ell`. For normalized starting states in a
fixed compact set, the initial beta moment is bounded uniformly. EAD
therefore gives one uniform bound `H_ent` for the integral of
`rho log_+rho` over a fixed normalized horizon. The usual level split yields,
for `0<q<1` and a phase-spacetime set `A` of volume at most `q`,

    integral_A rho <= sqrt(q) + 2 H_ent/log(1/q).

Extend this to a nondecreasing bounded modulus for larger `q`; set its value
at zero to zero. This proves exactly the occupation modulus RGL2 needs.
The estimate is for spacetime measure and gives no endpoint-density claim.
Stopped occupation is dominated by full occupation, so no entropy theorem
for a killed process is required.

Conditioning on an event measurable at time zero preserves every original
martingale identity. Each tag branch has finite initial moment, since its
probability is positive. After compact-state restart, the entropy constant
depends on the normalized compact set rather than on the tag probability.

## Most fragile step reconstructed: positive-volume accessibility

Let `E` have positive Lebesgue measure inside
`(t1,t2) x R^d`, with `0<t1<t2<T`. Restrict it to a bounded spatial region if
necessary. Choose a density point `(t0,x0)` for the anisotropic boxes

    C_ell = (t0-ell^sigma,t0+ell^sigma)
               x B_(ell^(1+sigma))(x0).

These are balls for a fixed anisotropic quasi-metric. Nested radii, doubling
volume and the fixed enlargement property for intersecting boxes give the
covering/maximal argument. Hence they differentiate Lebesgue measure.
In particular, with `Q=sigma+d(1+sigma)`,

    |C_ell \ E| / ell^Q -> 0.

The following explicit choices make the stopping argument precise. Put
`s=t0-ell^sigma/2`, start in

    |X_s-x0| < ell^(1+sigma)/4,   |V_s| < ell/4,

and set `H=theta ell^sigma`. Stop at exit from
`B_(ell^(1+sigma))(x0) x B_ell(0)`. Choose `theta<=1/2` sufficiently small,
depending only on the stable upper bound and dimension/order. Then the
whole time interval lies in `C_ell`.

Split jumps at `ell/4`. Their large-jump intensity over the interval is at
most `C theta`. The small compensated martingale has conditional expected
quadratic variation at most `C theta ell^2`. Doob's inequality implies

    P(sup |M| > ell/4 | past at s) <= C theta.

Evenness and zero symmetric drift give the decomposition with this small
martingale and the uncompensated large jumps; no annular drift is left over.
On the event of no large jump and small-martingale maximum at most `ell/4`,
velocity stays within `ell/2`. Spatial displacement is at most
`theta ell^(1+sigma)/2`; the initial spatial margin therefore keeps the
trajectory inside the stopped box. Reducing `theta` gives conditional
nonexit probability at least `3/4`.

Before exit, bad position-time occupation is contained in
`(C_ell \ E) x B_ell(0)`. Under the normalized phase-spacetime change of
variables, this set has volume at most

    c_d |C_ell \ E| / ell^Q.

The velocity-volume factor `ell^d` cancels the extra velocity Jacobian.
Consequently, for almost every conditional history starting in the small
box,

    E[integral_s^(s+H) 1_E(t,X_t)dt | history]
      >= E[(H wedge (tau-s)) | history]
           - E[integral_s^((s+H) wedge tau) 1_(E^c)(t,X_t)dt | history]
      >= (3/4) theta ell^sigma
           - ell^sigma Omega(c_d |C_ell \ E|/ell^Q).

The first inequality discards only nonnegative occupation after exit.
The error uses full-law uniform integrability to dominate stopped bad
occupation. It is not an assertion about a conditioned-on-nonexit law.
Choose `ell` small enough that the last error is at most
`theta ell^sigma/4`. The resulting conditional occupation is at least
`theta ell^sigma/2`, uniformly over the histories in that start box.

It remains to reach this open box at deterministic time `s>0`. CB2's
argument applies to an arbitrary predictable multiplier: change only the
finite jump component above a cutoff to a prescribed deterministic intensity
on finitely many separated time/mark windows. Ellipticity bounds the
likelihood ratios; the original bounded finite-activity rate supplies
exponential jump-count moments, making the likelihood a true mean-one
martingale. Under the new measure those window counts have the prescribed
Poisson law. Small jumps retain their compensator because they have no
common jump with the likelihood martingale; their maximal square estimate
is `C s cutoff^(2-sigma)`. Choosing the cutoff after the windows makes the
small error smaller than half the positive prescribed-window probability.
The likelihood is bounded above on the prescribed finite-jump event, so
the successful event has strictly positive probability under the original
law. This does not assume independence of the small-jump error and the
window event.

There is no controllability obstruction in whole space. A finite cruise
path connects any fixed compact set of initial phase states to the desired
open box over positive time, in a sufficiently large bounded ambient box.
One can use two consecutive cruise velocities `u+a e` and `u-a e`, followed
by the desired final velocity; choose `u` to fix displacement and a finite
choice of `a` to avoid vanishing jumps. Compactness gives finitely many
usable path windows. Restricting the initial law to a compact set of positive
probability and applying the support estimate gives
`P(Z_s in U_ell)>0`. Deterministic conditional restart then proves

    E integral_(t1)^(t2) 1_E(t,X_t)dt > 0.

All constants in the communication step may depend on `ell`, `s`, `E` and
the initial compact set. Only strict positivity is used. Uniformity at this
step is not silently being required as `ell` decreases.

## Tag contradiction and limits of the conclusion

On the `I=1` branch, EAD gives an absolutely continuous phase-spacetime
occupation. Its spatial projection remains absolutely continuous by Tonelli.
It is supported on `E={chi=1}` and has mass `t2-t1` on the chosen interior
time interval. Thus `E` has positive Lebesgue measure there. The `I=0`
branch satisfies the same hypotheses, including the same deterministic
baseline, and the accessibility result forces positive occupation of `E`.
This contradicts `I=chi(t,X_t)` almost everywhere in time and probability.

The branches need not have equal state-averaged coefficients. No common
Markov transition kernel, uniqueness theorem, ordinary-coordinate current
density or fixed-time positive density occurs in this argument. The
reflection for transport `X'=-V` preserves the class by reflecting position
(or velocity and the corresponding increment variable).

## Issues and required repairs

There is no material repair required for RGL1--RGL4 in the audited scope.
Two qualifications should be retained when this result is cited:

1. RGL3's phrase "any history" is interpreted as **almost every conditional
   history**, consistently with RGL2. Regular conditional laws are only
   specified up to null sets. The lower bound is uniform over all histories
   where the conditional characteristics and row bound hold; this is exactly
   enough for integrating it. A literal claim on arbitrary exceptional
   histories would need replacement by this wording.
2. The verdict imports EAD as the analytic premise explicitly advertised by
   the candidate. It is not an independent certification of the full entropy
   theorem or its external score estimate. Any later failure or weakening
   of EAD must propagate to this verdict's applicability.

RGL5 correctly leaves open the additional bridge from mere sliding
row-budget assumptions to a class-preserving sharp failure family. Existing
fixed-envelope results do not automatically supply that bridge for a
rowwise budget with no common deterministic envelope. This audit does not
certify any later companion construction of that bridge.
