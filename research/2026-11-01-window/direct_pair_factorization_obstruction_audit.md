# Audit of the exact independent-pair amplitude obstruction

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact source: `carrier_packing_pair_factorization_obstruction.md`,
blob `d530764dbd2e651aa67a78ca91c7b0476cb8f0b0`.
Verdict: PASS. It is an exact-factorization statement, not pair polarity.

Two distinct prescribed jump times make PFO2's endpoint matrix
nonsingular. Finite small mark/time neighborhoods retain any desired
open phase target, and bounded-jump rows can split each prescribed
mark into finitely many admissible nonzero marks in its time band.
The fixed even retained channel is independent of the later epsilon
cutoff. STR's finite likelihood preserves the small-mark compensator;
its square-martingale maximal estimate pays both endpoint errors.
Subtracting the bad-small-noise probability from the fixed positive
macro-event probability is valid without independence. Absolute
continuity then transfers positivity back to the actual law. Thus the
full phase-support extension retains all STR qualifications.

At a deterministic time chosen by Fubini, diffuse compensators remove
fixed-time velocity jumps. Integrating the asserted summed row over
a finite annulus gives bounded own-history random rates. Independence
ensures their conditional expectations given both endpoints depend
only on their own endpoints. The four-copy cancellation is therefore
legitimate even for history-dependent rows.

Each marginal has full support, so their fourfold product does too.
On the open set where all four phase differences are nonzero, the
continuous left side of PFO5 must vanish everywhere if it vanishes
almost everywhere. Letting the first point tend to the second while
holding the other three differences away from zero forces one common
limit of A at the origin. HPH's two explicit angular approaches have
different limits, proving the claimed contradiction.

There is a useful stronger consequence of the same audited identity.
The forced origin limit extends bounded A continuously to the whole
plane. PFO5 then holds everywhere by continuity and implies that
A(x+h)-A(x) is independent of x. These continuous increments are
additive in h, so A is affine. Boundedness forces its linear part
to vanish. Hence any bounded nonconstant relative-state amplitude
of this exact separated-row form is excluded, not only the HPH
amplitude. This does not exclude approximate factorization or a
different pair-dependent row with a similar hitting effect.

The later exact source `d068656c6458e09543d3b566e372ff63aea1e495`
incorporates that constancy argument and adds PFO4. Both additions
also pass. The displayed substitution gives the additive identity
with the correct signs. For PFO4, integrate the absolute rectangular
defect over the four restricted full-support marginals. Each error
term is bounded by its full two-marginal L1 norm times two masses
at most one, giving exactly the factor four. The resulting gap is
strict for each fixed pair of laws, with the stated law-dependent
product of four positive masses. It supplies no uniform gap for
varying laws, shrinking tubes, or source-restricted ensembles.
