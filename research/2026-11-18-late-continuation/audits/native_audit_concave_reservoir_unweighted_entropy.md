# Independent audit of CRV31: concave reserves on an unweighted posterior

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/alternative_concave_native_reservoir_unweighted_entropy.md`,
CRV31 version 1, exact blob
`44ce4acb1f8b4b1e97250d5e389d5e649c4f1526`.

Verdict: **NO_GAP_FOUND at the auxiliary changed-functional scope.**
The integrated source-sensitive sign CRV11 is still open.

## 1. Concavity, the full compensator and actual receivers

NFC gives a globally nonnegative true stopped supermartingale F,
including its full fold and barrier curvature. A nonnegative
increasing concave psi with finite slope at zero preserves the
supermartingale property by conditional Jensen. Its linear upper
bound by psi'(0)F/alpha supplies the inherited fixed-stage
integrability and class-D passage.

The jump chain formula has the exact nonnegative concavity deficit
`D_psi(a,b)=psi(a)+psi'(a)(b-a)-psi(b)`. With the all-mark generator
convention, it appears as `int D_psi q nu`, with no extra paired
factor. The drift part is bounded below by
`c psi'(F/alpha) A_native/alpha`. Small marks are grouped through
the inherited actual-source Tanaka approximation; large marks have
at most linear F growth at the fixed sender, paid by `2alpha<sigma`.
Negative fold-corner contributions remain favorable under an
increasing concave composition. No Lebesgue-only source passage is
substituted for the actual occupation argument.

Keeping the true stopped receiver, then separating its live part,
gives exactly `dM_psi=-dN_psi-dR_psi`. All three terms are positive
in the asserted senses, and their complete mass is bounded by the
live base value. For bounded psi its actual receiver is bounded by
the true box-exit probability and vanishes in the original classical
limit. The note correctly makes no such assertion for an arbitrary
unbounded concave psi solely from a small exit probability.

## 2. Exact exponential deficit and its budget

For `psi(a)=1-exp(-theta a)`, write `s=exp[-theta(b-a)]`.
Then

    D_psi(a,b)=exp(-theta a)[s-1-log s].

Thus CRV6 retains the full original `h Phi(h'/h)` jump reserve
and the strict `theta h A_native/alpha` drift source. It is
integrated against the original unweighted source law. There is
no new h factor in the observed populations and therefore no
observer-feature receiving cross.

The true stopped deficit lies in [0,1]. Its base value is bounded
both by one and by theta times the original F/alpha expectation.
This gives `min(1,C_H theta)` for the complete expected source and
the paid coarse debit. Large theta may redistribute that source;
it does not produce arbitrarily large total source mass.

## 3. Changed entropy functional and limits

Subtracting epsilon M_psi from the unchanged PES/OES entropy gives
CRV9 by the two exact live identities. The positive potential
receipt has the asserted sign; for the bounded exponential it also
vanishes. The potential's live-mass part is included in this exact
receipt, so no hidden mass offset or sink is omitted.

The coarse loss is at most epsilon min(1,C_H theta), while the
fine augmented value is bounded above by the original fine entropy.
Nonnegativity of the augmented fine value is unnecessary. Thus
epsilon smaller than a fixed fraction of the coarse gap suffices
without requiring theta to be small. The complete source is still
at most epsilon times that same finite budget.

A different finite theta_n at each stage is legitimate: every
classical passage fixes it first, all entropy populations/tests are
unchanged, and the bounded-potential budget remains uniform. Theta
is constant within the physical and horizon derivatives of that
stage. No time-dependent-potential derivative is suppressed.

The linear choice psi(a)=a recovers NLA exactly. Adding several
potentials requires adding their coarse debits; the note states
this explicitly. The new reserve may be useful for a future
source-sensitive estimate, but no sign for the actual spatial
coefficient history follows from the chain formula itself.
