# Independent audit of dense-focal limit obligations

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** in DFL2--DFL5, in particular the new actual-law
vanishing-activity exclusion. DFL1's finite focal construction remains
the separately audited FRC input; this note does not duplicate its proof.

Frozen source: `counterexample_probe_dense_focal_limit_obligations.md`,
blob `64cc8875a2b0994a28e01074a135ac6f76abf731`.
The complete source was read, and DFL5 was independently reconstructed.

## DFA1. The generator error pays the entire active set

For a compact smooth phase test, evenness writes the velocity operator
as half the centered second difference. On |w|<=1 its absolute value is
at most ||D_v^2 phi||_infinity |w|^2; on |w|>1 it is at most
4||phi||_infinity. Both stable integrals are finite for 0<sigma<2.
The uniform coefficient difference is zero outside the active time set.
Thus the displayed generator bound is valid uniformly in the full phase
base, without any coefficient regularity or state-dependent constant.
Its time integral tends to zero when the deterministic active duration
does. For predictable random activity, the same conclusion follows from
its expected duration; no pointwise time-set convergence is needed.

## DFA2. Tightness and unique identification

Stable upper bounds give uniform stopping-time increment control and
compact containment after restricting the common initial distribution to
a large compact set. Initial moment assumptions are therefore unnecessary;
the stated tightness suffices. Position is the literal transport integral,
so its limit remains continuous with the correct transport.

The free generator on compact smooth tests is bounded and continuous in
phase. Almost-every-time convergence of cadlag paths, fixed deterministic
jump-time exclusion, and the uniform generator-error payment pass the
martingale identities to every subsequential limit. The limiting
constant-coefficient kinetic problem is uniquely identified by the
additive stable velocity characteristic function and its time integral.
Equivalently the compensated exponential martingales determine the
conditional characteristic functions and hence all finite-dimensional
laws. No Borel state coefficient has to be evaluated in this passage.
Thus all subsequences have the same free path-law limit.

When the fixed initial tag is independent of the common initial phase,
conditioning separately on either positive-probability tag retains the
same initial phase distribution and the same vanishing generator error.
Both conditional path laws converge to the identical free law, proving
independence of the limiting tag and the entire phase path. In the random
activity version the expected durations must vanish under EACH tag, as
the source explicitly requires. A nontrivial tag independent of every
X_t cannot be a deterministic current-position classifier on almost
every time slice.

## DFA3. Other closure obligations and exact limitation

The dense-null-carrier example correctly demonstrates that weak convergence
does not preserve the required carrier membership. Uniform inner compact
tightness would preserve it by Portmanteau; fixed continuous separators
with errors tending to zero would instead force total variation one for
the limiting pair. Neither follows from ambient moment tightness.

A common Borel coefficient at each finite stage does not automatically
give one common coefficient after tagged relaxed-control limits on
overlapping phase occupations. Likewise a dense countable set of singular
endpoint laws alone has no physical-time occupation content. These are
valid logical obligations, not new impossibility theorems.

DFL5 rules out only refinements whose total activity disappears at fixed
contrast. It does not rule out positive-duration dense refinement, nor
claim a classical counterexample from an actual-law overlap failure.
The frozen source preserves both limitations.
