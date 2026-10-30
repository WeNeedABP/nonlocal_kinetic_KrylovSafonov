# Audit of the uniform-fibre kinetic lower bound

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

Source reviewed in full: `cutoff_kim_schleef_schwab_mechanism_check.md`,
Git blob `7b5b571b68bfe1ff4427c25b3b71a89350f4dab0`.

Verdict: **NO_GAP_FOUND in KSF2--KSF3**, with the exact extra uniform
velocity-fibre premise stated there. This audit independently reconstructs
the contact inequality and the restricted lower bound. It does not
independently verify the external paper attribution in KSF1, and does not
remove the spatial communication premise.

## UFA1. Normalization and the spatial infimum

After dividing both the field and the forcing parameter by the positive
quantity A, the definition gives

    integral_early inf_x integral u W_R = 1.

For every x, `(u-theta)_+ >= u-theta`; hence subtraction of the same
constant `theta integral W_R` commutes with the spatial infimum in the
required lower inequality. Integrating over the early interval loses at
most `theta C_W`, because its length is at most `R^sigma`. Conversely
`(u-theta)_+ <= u` gives the upper bound by one. Thus the two bounds on
the integrated forcing F are valid. The infimum is not interchanged
with either integration; no such interchange is needed.

Boundedness of u, compactness of the x torus, local classical continuity,
and the uniformly small weighted velocity tails imply continuity of F
at every interior time. The ODE formula therefore gives

    0 <= m <= c0 <= theta,
    m(t) >= (c0/2) exp(-K) on the late interval.

These inequalities use only the integrated forcing, not a pointwise
upper bound on F. Restoring the original amplitude multiplies m by A
and restores the original forcing penalty a; the asserted conclusion
`c A-a` has the correct normalization.

## UFA2. The even-kernel barrier, including a capped lower bound

At a velocity boundary point where eta vanishes, every receiving value
is nonnegative. Integrating the values in the interior ball gives a
positive multiple of `R^(-sigma)`. For the capped lower density
`lambda min(|w|^(-d-sigma), delta^(-d-sigma))` and R>delta, both entries
of this minimum are at least `(2R)^(-d-sigma)` whenever the receiving
point lies in B_R. The positive boundary estimate is therefore uniform
in the cutoff.

The third derivative estimate gives the displayed Lipschitz bound on
the centered second difference. Its integral is finite at zero since
sigma<2 and finite at infinity since sigma>0, and equals a constant
times `R^(-sigma-1)|v-v'|`. Taking the infimum over the same even-row
class preserves this Lipschitz bound. Consequently a fixed relative
boundary collar has positive extremal generator. On the remaining
compact inner ball eta has a fixed positive minimum, so one universal
K yields (KSF3.4). No regularity of the actual state-dependent row is
used.

## UFA3. Contact, transport, and endpoint details

At a first contact of u with phi from above, the time derivative of
`u-phi` is nonpositive, its x and v gradients vanish, and its jump
increments are nonnegative. Increment evenness converts the paired
operator into the receiving integral exactly, giving (KSF2.1) with the
stated direction of inequality.

Since phi is everywhere at most theta, the contact excess is at least
`(u-theta)_+` on the whole receiving fibre. For |v0|<R,
`|v'-v0| <= R+|v'|`; the lower kernel therefore supplies the weighted
fibre mass F at the actual x0. The same comparison of distances proves
the capped version when R>delta.

The test is independent of x, so its transport term vanishes exactly.
At a contact m must be positive, because otherwise phi is strictly
negative and u is nonnegative. The remaining contact inequality is
bounded above by `-kappa m R^(-sigma)<0`, proving the contradiction.
At the early/late junction a one-sided time derivative suffices; one
may equivalently approximate the switched forcing from below. Since
the displayed time interval is open at its left endpoint, comparison
can be started at interior times decreasing to that endpoint, or one
can use `m(t)->0` there together with the strict negative epsilon in
phi. Thus the proof does not require an unstated initial trace.

## UFA4. Exact scope

This proves the stated lower bound for a bounded, nonnegative,
classical periodic supersolution with positive integrated mass after
taking the infimum over x. It permits arbitrary measurable increment-
even state dependence and a stable upper bound, and its constants are
uniform for the capped lower bound at R>delta.

Positive full phase mass alone does not imply this fibre premise.
The contact calculation and the velocity barrier give no new argument
for that missing implication. Nothing in this audit establishes the
original unrestricted Holder estimate or excludes a readable spatial
tag.
