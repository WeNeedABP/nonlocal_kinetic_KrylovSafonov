# Independent audit of the separately factored partial carrier theorem

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_separate_factor_partial_carrier.md`.
Verdict: NO_GAP_FOUND for SPC1--4 with the stated separate factorization
of BOTH the given carrier indicator and the given graph representative.
The zero-speed premise is genuinely separate under SFG's broad hypotheses.

## Reconstruction

The countable partition proof of approximate continuity into a separable
metric space supplies deterministic Borel null sets T0 and N0 for the
time and space factors. Taking product factors when the carrier and graph
initially have different factorizations preserves separability and
continuity of the combined map.

The area formula applies pathwise because V is cadlag and hence bounded
on every compact time interval, so X is Lipschitz there. It gives
integral 1_(N0)(X_t)|V_t|dt=0. Replacing V by V_- changes only a countable
set of path times. Thus the predictable source
1_(N0)(X_t)1_(|V_(t-)|>c) has zero occupation. Annular compensation,
using the assumed deterministic finite local upper bound, excludes all
annular jumps from that source. The dt compensator similarly excludes
jumps at times in T0. A countable choice of rational c, annuli and compact
time intervals yields one probability-one event for the argument.

For any remaining jump with (tau,X_tau) in E,
|V_(tau-)|>c and |Delta V_tau|<c/2, both velocity limits have the same
nonzero sign. The cadlag left/right limits give a neighborhood on which
V has that sign with magnitude bounded above and below. The kinetic
identity makes X locally bi-Lipschitz across tau. Consequently spatial
approximate continuity transfers to B(X_t) on BOTH time sides, and
combines with the approximate continuity of A(t).

Continuity of the map Phi now supplies approximate continuity of
1_E(t,X_t) with value 1 and of b(t,X_t) with its stated value at the
jump. The carrier therefore has density one in both half neighborhoods.
Fubini applies SPC2 to give one pathwise null time set outside which
V=b on the carrier. Intersecting the density-one carrier and factor
sets forces V to have one approximate limit at tau. This contradicts
its unequal cadlag jump limits.

The source process 1_E(t,X_t)1_(|V_(t-)|>c) is predictable. Indeed a
continuous adapted X is predictable, the time coordinate is predictable,
and composition with the deterministic Borel function 1_E remains
predictable. No spatial openness of E is needed. Compensating the
excluded small-annular jumps and using the stable lower bound therefore
gives zero occupation of E at every positive speed threshold.
Monotone convergence in those thresholds proves SPC3.

## Exact boundary of the conclusion

The argument proves only that E occupation is concentrated at V=0
under SFG's assumptions. Its proof did not impose zero drift or absence
of a continuous velocity martingale, and neither may be inserted into
this step without an additional actual-law hypothesis.

At any fixed microscopic cutoff, a separately proved fixed-time density
statement pays the zero-speed occupation by Fubini. The note correctly
does not pass atomlessness through weak convergence. A structural
same-law no-atom occupation lemma would be sufficient for the limiting
target law.

Dropping factorization of the indicator would remove the density-one
carrier assertion at the jump. Approximate continuity of the graph
alone would then say nothing about how much of each half neighborhood
still satisfies the partial identity. Thus no general Borel carrier
claim follows from this proof.

