# Audit of the individually stopped binary crossing current

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `trace_individual_fidelity_stops_cross_current.md`,
Git blob `50b9c7253a045ece3cd546b139ff16a50aae7fbc`.
Result: **NO_GAP_FOUND** in FSG1--4, with its original-profile and BPT
premises retained.

## Clearance and count payment

The two stopping rules use the same deterministic original profile and
are applied individually. Before both stops, its exact gauge modulus and
the two fidelity inequalities imply

    |W|^8+|D|^(8/(1+sigma)) >= exp(-32K).

The displayed delta_x and delta_v therefore give the claimed phase
clearance for EVERY surviving opposite-label pair. In particular a
surviving meeting has `|W|>=exp(-4K)`. Multiplying the BPT q-power
crossing bound by `exp(4qK)` proves the finite expected count without
any exchange involving an unbounded count. It also proves pathwise
finiteness. Doob's fidelity loss and the ordinary stable velocity exit
bound concern genuine stops; no future-conditioned row has been used.

## Ordered-pair product and the fragile face

With `D=X_1-X_0`, an interior crossing changes the rightmost indicator
by `sgn(W)`. Its selected test increment is consequently

    sgn(W)[phi(V_1)-phi(V_0)]
      = integral_(min(V_0,V_1))^(max(V_0,V_1)) phi_v(v)dv.

The collision measure in FSG8 is therefore positive with the exact
coefficient shown. Every such crossing is before both individual stops,
so both endpoint velocities are bounded by R. Its mass is bounded by
`2R E N_(K,R)`.

At the common death, FSG9 uses the LEFT spatial ordering and the actual
POST-stop physical phases. This is correct: it excludes a crossing
occurring exactly at death while retaining any exit-causing velocity
jump in the original stopped Dynkin formula. Replacing the endpoint
velocity by a pre-jump value would be incorrect. Conversely, replacing
the left ordering by a fresh rightmost choice at death would add a
collision that the open-interval sum excluded. The revised source also
specifies the two initial conventions: an initially alive meeting uses
its right ordering trace, and an immediate stop sets `H_(kappa-)=H_0`,
so the zero-length identity has identical faces.

The current-state selection is predictable up to dt-null crossing times,
so the ordinary generators retain their original full even rows. Taking
bounded crossing-count stops and then increasing them is justified by
the finite expected count and the bounded test/generator assumptions.
The velocity-localized pre-stop transport is bounded; its genuine
post-stop endpoint is tested by a bounded function. Thus no additional
overshoot moment is required for FSG9.

## Fidelity transfer and scope

At each surviving crossing the difference between the original profile
increment and the binary increment is at most `2K alpha`. Summing it
costs exactly the finite-count factor in FSG10. Product-filtration
optional sampling pays the original profile at either individual exit
or their minimum, because the paths are independent and each original
martingale remains a martingale in that filtration.

The conclusion is a finite actual binary crossing current and an exact
rightmost-pair balance, not a sign theorem. It neither replaces EMD's
source-age weight by I nor controls different age weights on equal-label
pairs. The note correctly excludes using the unmodified old Hessian
after individual stopping; that operation would introduce alive/dead
and other fresh partners for which the opposite-color clearance gives
no estimate. No convex hinge or Minty normality claim has been inferred
from the stopped ordered-pair identity.

## Supplemental audit of FSG5

Reviewed extended source blob
`945d82144d96b02ee4b5684f609d5de56c9c48b5`.
Result: **NO_GAP_FOUND** in FSG5. The original FSG1--4 arguments and
the preceding receipt are unchanged.

BPT12 was reread in its exact conditional source-moment form. Before
either individual stop, both positions and velocities are bounded by
the fixed initial bounds, R and T. Applying BPT12 to (D-z,W) after
an arbitrary stopping time S therefore gives a uniform conditional
future q-weighted crossing bound. Every surviving visit to a level
|z|<=delta_x/2 has speed at least delta_v. Dropping the future survival
restriction only enlarges the positive original weighted crossing
sum. Dividing by delta_v^q proves FSG11, without inserting a future
event into an original compensator. Both crossing orientations are
handled by the reflected version of the same argument.

The batch argument is then valid at successive transverse-visit
stopping times: with m>2C+1, conditional Markov bounds the probability
of completing the next m visits by at most one half. The strong
Markov property is not needed; BPT's conditional estimate holds for
the actual predictable future row. Iteration gives the displayed
geometric tail and an exponential moment uniform in z and alpha.
Initial/final visits contribute at most two additional units.

For almost every level, the ordinary one-dimensional area formula
identifies the linear tube integral with the mollifier average of
the visit count. Exceptional levels at velocity jumps do not affect
that formula. Jensen's inequality applied to this probability
mollifier, followed by Tonelli and the uniform count moment, proves
FSG13. It is an exponential bound for the actual linear tube clock,
not for a future-conditioned replacement process.

The exact PTC source was fetched and read: the frozen blob is
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, and PTC5 proves spatial
nonatoms at EVERY deterministic positive time. Conditional on one
entire original path, its OWN stopping time and stopping position
are fixed. The independent partner therefore has zero probability
to equal that position at that positive time. A union over the two
possible individual deaths proves FSG14 and excludes a meeting at
their positive minimum. Deterministic terminal and buffered initial
times are handled by the same nonatom statement. This conditioning
would be unavailable for a pair-dependent pressure cap; the note
correctly preserves that distinction.

Finite transverse crossings and cadlag nonzero local crossing
velocity give the usual pathwise mollifier limit on the remaining
intervals. FSG13 supplies uniform integrability, so the continuous
marked linear-tube limit is also in L1. An initial meeting can retain
its outgoing half-weight for an even mollifier; the source records
this instead of silently discarding an initial atom. No arbitrary
Borel carrier trace or source-age entropy representative follows
from these clock and continuous-test statements.
