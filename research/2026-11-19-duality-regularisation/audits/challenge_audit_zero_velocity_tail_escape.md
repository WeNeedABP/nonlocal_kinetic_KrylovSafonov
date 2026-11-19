# Independent audit: zero-velocity-penalty tail escape

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/mollification_zero_velocity_penalty_and_tail_escape.md`,
frozen Git blob `e9c7ad1b73455a390e1e577287a97788fc3a06bc`.

Outcome: **NO_GAP_FOUND in the stated geometric scope.** The result
uses the actual limiting native field at one fixed physical time. It
does not assert a PDE counterexample, compactness of both contact
populations, a uniform approximation-stage contact bound, or any
propagation to a later time.

## Exact input checked

The complete candidate and complete ZBU32 source
`research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
blob `13364903477669cc33c67f721b252a011b191c57`, were read.
ZBU32 supplies the global coefficient-one same-time modulus in

`d0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/(1+sigma)))^(1/8)`,

the exact anchor values and unit separation, and the nonnegative
fields `alpha h0=U+B1-1+C_* alpha t` and
`alpha h1=B0-U+C_* alpha t` on `0<=t<=1`. Its barrier is positive,
majorizes `d0^alpha`, and equals it outside radius `1/2`. Thus the
candidate inherits precisely the claimed constants and time sign.

## Reconstruction

For the unpenalized envelope, replacing a true contact `(a,v)` by
`(a+cw,v+w)` while replacing the output `Y` by `Y+cw` preserves
both `a-cv` and the quadratic penalty. Using the two translated
competitors gives the stated full paired receiving inequality.
Keeping the original contact fixed gives output semiconcavity
`delta_(cw)^2 U<=2 Q c^2 |w|^2`. Neither calculation proves
attainment, and the candidate explicitly preserves that distinction.

The calibration `U(z)=1-d0(z-z1)^alpha` has the exact unit modulus
for `0<alpha<=1`, by the metric triangle inequality followed by
concavity. It has the required anchor values. Both nonnegative-field
claims follow from the barrier majorization and
`d0(z-z0)^alpha+d0(z-z1)^alpha>=1`. The first field vanishes
identically outside the barrier's inner modification. Taking
`a=Y` and `|v|` arbitrarily large therefore disproves individual
coercivity from these geometric hypotheses alone. The absence of a
PDE assertion is essential and is correctly stated.

For the genuine escape consequence, write `r_n=|v_n|`. Bounded
`a_n` and fixed finite `c` give `|x_n|=O(r_n)`. For every fixed
reference point,

`d0(z_n,z)^alpha = r_n^alpha [1+O(r_n^(-1))
                                      +O(r_n^(-8sigma/(1+sigma)))]`.

This is obtained by first factoring `r_n^8` from the eighth-power
gauge and then expanding the power `alpha/8`; both relative errors
tend to zero. Under the displayed strict ceilings for `alpha`,
both absolute errors tend to zero as well. The same expansion
holds at either fixed ballistic anchor, where the barrier eventually
equals the gauge power. This proves (Z5), without any boundedness
assumption on the original spatial contacts.

The inequality `h1(t,z_n)<=H` gives
`U(t,z_n)>=B0(t,z_n)+alpha(C_*t-H)`. Subtracting the global
unit modulus and passing to the escaping sequence proves (Z6)
for every fixed phase point. Interchanging the sign gives (Z7).
There is no time limit or interchange of approximation-stage and
escape limits in this argument.

Finally (Z6) gives
`alpha h0>=B1-1+alpha(2C_*t-H)`. At an opposite-color low point,
`B1<=1+alpha(H0+H-2C_*t)`. Since the barrier is positive,
a nonpositive right side indeed makes the low set empty. Otherwise
barrier majorization and `log(1+u)<=u`, together with `C_*t>=0`,
give the radius `exp(H0+H)`. The symmetric conclusion is identical.

## What this audit establishes

One escaping low-color sequence in a bounded forecast region forces
a global one-sided range bound at that time and a uniform compact
bound for the opposite color's low set. The escaping color can
still be unbounded. No original source inequality has been passed
through a contact at infinity, and the candidate correctly leaves
that additional obligation open.
