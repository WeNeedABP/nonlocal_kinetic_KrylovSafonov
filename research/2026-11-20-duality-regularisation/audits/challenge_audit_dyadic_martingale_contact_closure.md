# Independent audit of DMC34's finite-tree contact mechanism

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/mollification_dyadic_martingale_contact_closure.md`,
exact Git blob **cfc4389ba53194cf308f75f9b524cd23f92099f4**.
Verdict: **NO_GAP_FOUND in the static identity, single-source
finite-classical realization and literal-source scope**.

I read the complete candidate. Its actual-law cautions agree with
the audited FHC and OHC source ledgers.

The diagnostic H=C+P−A sin is nonnegative and sublinear, with
every paired second difference nonnegative at zero but a nonzero
first derivative there. A finite convex minorant below a
sublinear upper bound cannot have a nonzero supporting affine
slope; hence its convex envelope is constant. Thus the example
correctly distinguishes midpoint contact at one source from
affine supporting contact. It is not a native target counterexample.

The dyadic chain visits v_n with probability 2^-n, and its plus
branch always lands at v+a. Conditional expectation gives the
exact factor 2^(-n-1) in D4. Sublinear growth kills the rare far
terminal term, yielding D5 with the NEGATIVE paired curvature
at the actual receiving nodes. The source-only defect cannot
replace those terms.

For the ideal finite chain, a relative-radius bump has stable
rate comparable to U delta^d |2^n a|^-sigma. Multiplying its
holding time by the visit probability gives D6; multiplying
again by the node's velocity displacement gives D7. These are
distinct clock and spatial costs. D7 is not a claim of a full
first moment for the stable baseline at sigma<=1.

At fixed N and field, narrow disjoint node neighbourhoods and
the deterministic timeout make the baseline perturbation small
in probability. The subcritical receiving moment controls
the true tail error and yields uniform integrability of the
terminal field. Large baseline exits must be stopped and
retained as stated; convergence in probability of a random
duration alone would not suffice. The construction is for one
starting source. It does not supply a common-row operation for
an arbitrary whole population.

Dynkin gives D8 with its displayed minus original-source
integral. At the fixed classical stage that integral tends to
zero during the paid short operation. The birth source has a
different identity: D9 retains the real positive B_tree, and
D11 has the matching positive Bregman curvature. In particular
a source multiplier of size 1/p cannot discard an O(p) birth.

Finally, the candidate correctly retains all three missing
application premises: receiving-node rather than root control,
the actual changing posterior during the operation, and actual
height/box stops. It proves no population-level substitution
and no full kinetic contact theorem.

