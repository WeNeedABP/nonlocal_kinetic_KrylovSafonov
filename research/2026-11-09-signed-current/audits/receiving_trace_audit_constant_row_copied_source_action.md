# Audit of the constant-row complete copied source action

Date: 2026-11-09 UTC. Auditor: `/root/receiving_trace`.
Verdict: **NO_GAP_FOUND in the stated actual-source method obstruction**.
This is independent written scrutiny, not formal verification and not
a counterexample to the original mathematical target.

## Source and scope

Reviewed the complete source
`notes/constant_row_exponential_copied_source_action_test.md` (ECS),
blob `0973adf49a7494e575a9edabd10cfb2aeb611dbc`.
I checked the source/outflow signs against EAE,
`exponential_age_observed_entropy_and_birth_square.md`, blob
`fcf4498fe632050a10d1211475ba115b0be10b3e`, and the actual occupation
conventions against HSA v2, blob
`f217602b466765f49bdaad921292c9c1f033e22b`.
I authored EAE/EBT; this overlap is disclosed. ECS's common-row source
construction, chronology, derivative calculation, and refit limit
were reconstructed independently. No numerical experiment is a proof
dependency.

## 1. The first source and selected birth are actual

For the compact receiving density `r_c`,
`kappa(v)=kappa0(1+v^2)^(-(1+sigma)/2)` times
`r_c(v')|v'-v|^(1+sigma)` is uniformly bounded. Thus the displayed
fixed product channel lies below the constant original stable row
for a sufficiently small fixed `kappa0`. Marking does not change that
row or remove its small jumps or tails.

The spatial acceptance depends only on the prebirth position and
initial tag, and position is continuous at the reset. It preserves
the product receiving velocity law. Spatial translation of the
constant-row process carries the two tagged constructions into one
another, so both source-time fibers have the same positive mass on
the chosen short fixed source window. The posterior at birth is the
static sign bit exactly. Selection is known at the stopping birth;
the postbirth physical future remains the common constant-row law.

## 2. The uncopied risk and cap have the stated order

Starting at a retained birth, distance from the spatial sign interface
is bounded below and initial velocity is bounded. At age `u` below a
fixed threshold, crossing requires a velocity fluctuation of order
`1/u`. The stable maximal estimate therefore gives probability
`O(u^(1+sigma))`. Integration against an independent exponential age
gives `O(h^(1+sigma))`; larger ages and the actual terminal cap give
the two displayed exponential tails. The sign bit is a permitted
spatial decoder, so both spatial and full-phase Bayes risks satisfy
that upper bound. No fixed-horizon original native budget follows
from this short-age statement, and the source explicitly says so.

## 3. The copy chronology and positive derivative are correct

Undoing the forward shear on a constant-row `A` increment changes its
noise slopes into `[-u,0]`; it changes the reflected age-`tau` copy
slopes into `[-u-tau,-u]`. Their union is the genuine reflected copy
of age `tau+u`. This proves ECS11, including its spatial/velocity
correlation. The excess row `q0-A` contributes an independent common
noise, which cannot decrease Bayes risk.

For a revealed age `u`, retained physical time determines the birth
time `s=t-u`; the shear is a known invertible output map. Hiding that
age can only increase risk. Restricting to `u<T-b` retains every
birth in that age range, and the missing baseline risk is precisely
the exponential term in ECS15. Physical time has not been erased.

The reflected copy has independent increments in its copy age. Its
monotone risk is locally absolutely continuous at positive ages. The
symmetry `g_tau(x,v)=g_tau(-x-tau v,v)` maps the current age direction
`(-tau,1)` to the vertical direction, so the stated genuine-copy
relative score bounds justify local finiteness of the derivative.
Risk tends to zero at age zero for these separated compact birth
fibers, and is positive at every positive age. Hence a positive
ordinary derivative exists at some fixed `tau0>0`. The one-sided
exponential approximate identity then gives exactly the lower limit
in ECS17.

## 4. The killed prebirth generator has the correct receiving term

Killing an actual marked jump replaces its future receiving value by
zero. If `J phi=kappa(v) int r_c(v')phi(x,v')dv'`, the prebirth
generator is the original `G` minus `J`, not `G-kappa`. This agrees
with subtracting the marked jump generator and then adding the
killing rate.

For `F_o=kappa(v)psi_i(x)K_tau(o;x)`, direct application of that
generator gives the transport term `v kappa(v)` times the displayed
spatial derivatives, and the collision/killing term
`[L_q0 kappa-c_kappa kappa]psi_i K_tau`. The boundedness and
continuity asserted in ECS19 hold in the `L^1(do)` norm. The baseline
constant-row Feller semigroup and its bounded marked-killing
perturbation therefore justify the `C^1(L^1)` time derivative of the
copied birth densities. This also justifies the short-time positive
birth masses, rather than assuming a smooth density for an arbitrary
source law.

## 5. The negative birth-refit square really is smaller than h

At fixed positive copy age, the actual forward transition applied to
the copied test is strongly differentiable at zero in `L^1`. Its
transport bound uses compact birth velocities and, at subsequent
small ages, the finite first velocity moment available for
`sigma>1`. The stable part uses the integrable copied second velocity
derivatives and the full tail. The derivative is taken before any
false observed-generator closure.

The factor `z_h(t)=1-exp(-t/h)` removes only the truncated age mass,
so it leaves the arrival posterior unchanged. Its conditional mean
age is at most `h`, uniformly down to `t>0`. This gives the uniform
`O(h)` norm bound in ECS21 despite the initial-time layer. At each
fixed `t>0`, the corresponding normalized difference quotient has a
strong `L^1` limit.

For positive `q=q_0+q_1`, the elementary pointwise bound

`q |b_q-b_p|^2 <=2(|p_0-q_0|+|p_1-q_1|)`

is valid for finite masses. Strong `L^1` convergence of the density
difference quotient gives a uniformly integrable dominating family
after division by `h`. On an almost-everywhere convergent subsequence,
positivity of `q` makes the posterior difference `O(h)` pointwise,
so its squared quotient tends to zero. Uniform integrability and the
subsequence principle prove ECS22. The uniform time bound from
ECS21 then permits dominated convergence over the entire birth
window. Birth-time endpoints have no atoms, and `Q` vanishes after
the source window, so there is no omitted refit face. Thus `J_h=o(h)`.

Combining this with the positive copy-age derivative proves a positive
lower limit for the COMPLETE source action
`[R(P_h)-R(Q)-J_h]/h`. The negative square is present throughout.
The true terminal face is exponentially small divided by `h` and
is explicitly retained as an error.

## Retained limitation

The example has a small own birth/death risk and genuine random-age
source geometry. It does not make the original full-population native
near-bit field budget tend to zero on the fixed physical horizon.
It therefore blocks an inference from uncopied source information
alone to a negligible copied source action, including that action's
negative refit square. It does not block a combined signed estimate
using the stronger native compatibility, and it does not refute the
target regularity theorem.
