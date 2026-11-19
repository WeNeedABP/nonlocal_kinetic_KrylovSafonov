# Independent audit of LHE32

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate: `notes/receiving_live_hinge_causal_endpoint_and_fine_floor.md`,
Git blob `043c043acf9133656bee73882514d2e01e59097a`.

Outcome: **NO_GAP_FOUND at the stated conditional scope.** The exact
live endpoint remains unpaid, and the candidate does not assert that
the hard-cap observer satisfies its inverse-power mark estimate.

I read the complete candidate and the complete frozen FGH30 and NPF31
sources. Their actual CPB/RHI native experiment, high moments, source
normalization, and receiving accounting are retained here. The same
causal endpoint algebra was independently derived in LBE32 before this
audit; no candidate conclusion was used to infer it.

## Exact current and endpoint

LHE3 is the correct full product current for the live power. Substituting
the ORIGINAL full-row drift of the linear hinge gives LHE4 with its
nonnegative power remainder. The causal commutator cancels the shape
derivative but leaves `-A^Q L_b K`. It does not cancel the receiver
variation of A. The scalar expression LHE11 and its exact minimizer are
correct; splitting the physical row into k-b and b leaves the stated
`b K'(A'^Q-A^Q)` term.

For LHE8 I checked the incoming change of variables explicitly. On a
finite symmetric annulus, the term with `Q_(a_y)(y-D_0w)` becomes
`Q_(a_(y+D_0w))(y)` after shifting y. Evenness of b replaces +w by -w.
Subtracting `Q_(a_y)(y)` gives exactly the nonnegative regret displayed
in the candidate, since a_y minimizes at y. This is valid for any
measurable active-decision selection. Monotone enlargement defines the
full nonnegative regret; finiteness cannot be silently assumed when
combining it with another signed integral, and the candidate retains
that qualification.

The first-order decision condition LHE9 has the correct signs and
omits only a common nonzero normalization. At constrained decision
endpoints it is correctly replaced by a one-sided condition. It does
not contain the missing receiving label or kernel derivative.

The local hard-cap warning is consistent with HLC32. At any fixed
spatial output section, contour shifting gives an upper exponential
tail with each fixed velocity exponent. Thus its velocity log slope
cannot stay bounded. The uniform second log derivative then transfers
a large slope along either fixed velocity segment, yielding one large
and one small opposite kernel ratio. The stated receiver pair has zero
paired raw curvature and no hinge-corner crossing. It is appropriately
identified as a local/sourcewise diagnostic, not a complete native
population or whole-strip counterexample.

## Time faces and p=1 parameters

Along h=T-t, multiplication by h^(-gamma) cancels the adverse
`-gamma Bcal/h` term with the derivative of the weight. The orientation
and both endpoints in LHE12 are correct. The same true stop and
receiving measure are retained when prospective horizons are averaged.

The p=1 extension of NPF is valid. The ordinary integrated Bayes risk
has first variation one in its minimized cost, so its source and
finite-removal estimates require neither an output reference nor
padding. High raw-overshoot moments still give the same alpha^(-omega)
factor; the actual source costs alpha^(1-omega), and the actual
opposite-receiver loss costs alpha^(1/2-omega). All middle/continuous
gray receivers retain literal zero loss. The true box is removed first
at fixed alpha and Q, with Q alpha<beta.

At the fine face, ordinary kinetic scaling and the declared central
noise ball give raw-value diameter less than 1-delta. The admissible
interval therefore has exactly zero cost on good inputs. Cauchy--Schwarz
prices bad original phase points, and independence prices the observer
noise tail. The hard-cap exponential moment is sufficient for the
displayed superpolynomial noise bound. The parameter order K small,
M large, then c small makes every weighted exponent strictly positive
for any FIXED proposed gamma.

These face estimates do not prove LHE6, do not bound LHE8, and do not
justify a gamma depending adversely on alpha. LHE13 is the genuine
remaining same-history reserve-minus-endpoint criterion. No full target
conclusion follows from the candidate alone.
