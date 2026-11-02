# Independent audit of the exact pair-factorization obstruction

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Verdict: **NO_GAP_FOUND** in PFO1--3 of
`carrier_packing_pair_factorization_obstruction.md`, exact blob
`d530764dbd2e651aa67a78ca91c7b0476cb8f0b0`.
I also read the full STR1 input in
`direct_spatial_support_and_hps_tag_rigidity.md`.

## 1. Full phase support under actual feedback

The two prescribed times produce the terminal map

    (w1,w2) -> (w1+w2, (t-s1)w1+(t-s2)w2),

whose determinant is nonzero because s1!=s2. Thus arbitrary terminal
position and velocity errors can be corrected simultaneously.
For a bounded-jump law, splitting each desired mark into finitely
many small marks inside its time band preserves the approximation.
Time and mark neighborhoods can be chosen sufficiently small after
the finite number of marks is fixed. Zero prescribed marks need
not be forced.

The deterministic retained channel J can be chosen even, finite,
strictly positive on all required mark neighborhoods, supported
away from zero, and bounded by the common lower row. For epsilon
below that support, the likelihood

    exp(integral (K_s(|w|>epsilon)-J(all)) ds)
      product_(macro jumps) (dJ/dK_s)(Delta V_s)

is a bounded-above counting-process stochastic exponential on a
fixed time horizon. Its bound is deterministic for each epsilon,
so it is a true martingale, including conditionally on the initial
sigma field. It gives an absolutely continuous changed law; it
does not require an independent original macro process.

The compensator product formula changes only the macro row to J.
The small-mark compensator is unchanged because those jumps are
disjoint from the jumps of the likelihood. Both the resulting macro
and small-mark rows are even, so there is no compensation drift.
The macro point process under the changed law has deterministic
compensator J dt and the usual Poisson Laplace functional, also
conditionally on the initial sigma field. Its prescribed finite
event therefore has a fixed positive probability independent of
epsilon. The remaining small-jump martingale satisfies the actual
Doob L2 estimate `C t epsilon^(2-sigma)`, even when its coefficient
depends on the macro history. Subtracting this small-error
probability from the fixed macro probability is valid without any
independence assertion. It pays both terminal velocity and terminal
position errors. Absolute continuity transfers the resulting
positive probability to the original law.

This proves full phase support for the stated scalar actual class,
including history-dependent predictable rows. No endpoint density
or regularity of the feedback is used.

## 2. Independence, conditional rates, and rectangular cancellation

At a deterministic time for which the asserted exact relative-row
identity holds, integrating a fixed nonzero mark annulus produces
two bounded individual random rates. Independence of the two whole
paths means that their conditional means given the pair of current
endpoints are respectively functions of only the first and only
the second endpoint. Thus the claimed additive identity PFO4 is
valid even when each original row depends on its own entire past.
Fixed-time jumps have probability zero by the dt-diffuse compensator.

Taking two independent samples from each endpoint law gives the
four-term rectangular identity almost everywhere. Product full
support and continuity of A away from zero upgrade it to every
quadruple for which all four differences are nonzero. This step
requires no absolute continuity of either endpoint law: each open
rectangle has positive product probability, and the set where the
continuous rectangular expression is nonzero would be open.

Choose the other three differences away from zero and let the
remaining difference tend to zero. The rectangular identity then
forces one finite, direction-independent origin limit for A. The
HPH angular amplitude has limit one on the vertical axis and a
different value along a kinetic ray through an angle where a<1.
It is continuous at every nonzero phase point. This contradicts
the necessary rectangular identity exactly as claimed.

## 3. Scope and relation to the L2 projection note

PFO proves that the particular HPH amplitude cannot be the EXACT
summed full-history relative row of two independent actual laws.
It covers distinct individual kernels and singular full-support
endpoint laws. It does not prove that all such independent pairs
are phase-polar, nor does it exclude a different hitting row,
an approximate construction, or a source-restricted ensemble.

The complementary note
`lower_activity_independent_pair_feedback_scope.md` treats a
different identification: under an L2 one-particle phase density,
the current-state conditional relative amplitude is a ratio of
continuous correlations and has a unique origin limit. Its
Gaussian example also quantifies the hidden-center error. The
L2 assumption in that projection claim is explicit. Neither note
silently replaces a full-history compensator by a Markov projection.

## 4. PFO3--4 extensions

Also independently checked the extensions in source blob
`d068656c6458e09543d3b566e372ff63aea1e495`. Once the unique origin
limit extends A continuously, the rectangular substitution printed
in PFO3 gives `A(x+h)-A(x)=A(h)-A(0)`. Continuous additivity and
boundedness force A to be constant. This strengthening is valid.

For PFO4, continuity gives four open neighborhoods on which the
absolute rectangular defect is at least eta>0. Full support makes
all four marginal probabilities positive. Each of the four error
terms, integrated over this restricted product measure, is bounded
by the full L1 error because the two unused marginal masses are
at most one. Therefore the asserted lower bound
`eta p1 p2 p3 p4 / 4` is correct. It is explicitly dependent on
the fixed laws and neighborhoods; no uniform approximation or
shrinking-source conclusion follows. PFO3--4 pass in this scope.
