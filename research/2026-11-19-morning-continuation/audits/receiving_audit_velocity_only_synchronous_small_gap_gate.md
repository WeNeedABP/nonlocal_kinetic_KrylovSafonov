# Independent audit of VSG32

Date: 19 November 2026 UTC. Reviewer: `/root/receiving`.
Target: `notes/native_velocity_only_synchronous_small_gap_gate.md`,
frozen blob `d886512797f8cd866949ad27751d2138b5a099c5`.
Verdict: **NO_GAP_FOUND in the stated actual-law and conditional
small-spatial-gap scope**.

The complete source was read and Sections 2--7 reconstructed. The audit
uses the complete LRS32, VSL32 and CSF32 proofs previously read, written,
or independently audited in this continuation, not only their summaries.

The initial candidate `df9160456ff2a90b5fe201768223276c60914e55`
allowed arbitrary nonnegative R_i. This audit requested continuity and
local boundedness, needed for the retained-control passage. The current
source includes that repair. Native R_i=0 is unchanged. No unresolved
version gap remains in the audited source above.

## 1. Constant-row scalar source and inner cutoff

At a true minimum the envelope paired increment is at most the
original paired increment. The LRS scalar inequality applies with
q0=lambda/2 and retains all three positive costs with coefficient
lambda/8 after the paired one-half convention. The negative original
increment has both the lower-paraboloid and nonnegative-value bounds,
giving `2min(b|w|^2,U)`. Its exact radial integral has the K_b constant
and power U^(1-sigma/2) in VSG6.

The omitted original inner generator has adverse sign bounded by
VSG7 from that LOWER support. The error vanishes at fixed b and every
sigma<2. The source directional estimate uses the original winning
velocity before averaging; it never inserts an averaged velocity into
an original h_i derivative or curvature.

## 2. The synchronous pair is genuinely constructed

The product contact graph is locally compact. At each finite-cutoff
Euler step both separate branch inequalities hold, with their own
continuous bounded signed generator terms. Retaining both inequalities
on every subinterval is compatible with the CSF compactness, shift and
concatenation argument. A single selected pair flow can therefore be
interlaced with one common finite-rate mark measure.

Compensation cancels each signed generator separately. Both source
supermartingales live in the JOINT filtration. In the full-cutoff
passage, a smooth joint test sees exactly the diagonal mark (w,w), and
the deleted inner contribution is quadratic in w. The upper stable
moment and p<beta growth give endpoint uniform integrability, including
the true exit jump. Positive annular costs pass first, and the full
cost follows by monotone enlargement. A_h is continuous on the original
contact compact by local Hessian control plus its uniform subcritical
tail bound; the full envelope/gap costs are lower semicontinuous limits
of continuous annular costs. The repaired R_i hypothesis suffices for
its passage too.

Thus the construction is stronger than specifying two marginal laws
and informally equating their noises. The common q0 compensator before
the actual exit, followed by the stated fresh q0 continuation, gives
one full stable L_t in the enlarged filtration. Its exponential
martingales identify conditional characteristic functions; no uniqueness
of the winner transport is required.

The Bihari bound uses the complete nonnegative stopped budget, so
Jensen does not lose a literal exit height. Taking a supremum in time
does not assume that this budget itself is monotone. Its displayed
upper bound follows from `M<=birth+source+K_b t M^theta`.

## 3. Original positions and ordinary-time receiver work

The common integrated noise cancels exactly in X_1-X_0. The retained
true-contact bound gives VSG11 and Jensen gives its stated mean error
VSG12. The future-dependent restrictions in G_t are legitimate only
as restrictions of already proved nonnegative integrals; this is how
the source uses them. They do not create a conditional source law.

VSG14 follows from nonnegativity of the opposite receiver:
`h(u)<=2h(v)+|delta_(u-v)^2h(v)|`. The stable weight is bounded below
on |u-v|<=R+L, giving exactly the stated K_(R,L). Averaging over the
actual contact controls preserves original x and keeps the two
receiving fields at the SAME ordinary time and receiver velocity.
The lambda/8 reserve yields the factor 8/lambda in VSG16.

No exceptional-time trace is used. No contact-image density, spatial
occupation density, or terminal phase overlap has been assumed.

## 4. Native gate and order of limits

The complementary original fields and their exact sharp modulus give
VSG17 with the retained `2delta_j/alpha` and barrier lower constants.
With b=H=M=L=1, zero limiting births, and the structural source bound,
the complete budget is C T because 2/sigma>1. The stable excursion
loss is O(T), the height loss O(T), and the winner-error loss O(sqrt T).
Thus one fixed sufficiently small T has an ordinary good-time mass
at least T/2 after the prescribed classical limit.

On that event the original spatial distance is at most 4T and the
contact velocity radius at most three. The common-velocity cost has
a constant independent of T. Dividing VSG23 by T leaves a left side
growing like log(1/T) and a bounded right side, so its strict reversal
is possible with a structural fixed T.

The honest growing-domain exits are removed with the actual stable
beta moment and the winner-error moment. Subcritical endpoint growth
then pays overshoots. The order is fixed b and structural source,
fixed small T, classical j limit at fixed alpha, then alpha small.
The proof does not claim a uniform source for an unproved moving
metric or allow a birth deficit without its division by time.

## Scope retained

This proves the actual synchronous-law estimate and excludes the
stated exact-sharp native family when its original spatial anchors
are sufficiently close. It does not prove that every failure of the
unrestricted target admits that normalization. The source's final
normalization obligation is real and remains explicitly open.
