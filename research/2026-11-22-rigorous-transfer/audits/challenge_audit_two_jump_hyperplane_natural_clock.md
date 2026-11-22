# Audit of the two-jump affine-hyperplane clock test

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Reviewed source: `../notes/communication_two_jump_hyperplane_natural_clock.md`,
exact Git blob **8d2b9d744b4990f3892ec73b97abffb262d4055a** (THC35).

Verdict: **NO_GAP_FOUND in the stated auxiliary theorem and conditional
Poisson corollary.** The matched-scale native concentration premise
remains unproved and is not supplied by this audit.

The complete source was read. GRC35's point-well construction and
true-failure ledger were previously reconstructed by me and independently
audited by the contact agent. I authored that antecedent; the new
two-jump full-rank minorant and higher-dimensional hyperplane consequence
are the communication agent's work reviewed here.

## 1. Full physical rectangle

For fixed separated jump times s1,s2, the linear map of the two vector
marks has block matrix

    [(h-s1)I, (h-s2)I; I,I].

Its absolute determinant is |s2-s1|^d. The time windows ensure this is
between structural multiples of h^d. The two independent time integrals
contribute h^2, and the two mark densities contribute
ell^(-2d-2sigma), yielding TH5 exactly.

The numerical inverse check is valid. At the rectangle center,
`w1/ell=(1-2a2)/(a1-a2)` lies between about 0.966 and 1.035;
w2/ell is its complement to 2. An A perturbation of at most
2delta0 ell and a B perturbation of at most 2delta0 ell changes w1
by at most 4.18delta0 ell and w2 by at most 6.18delta0 ell.
With delta0=10^(-3), both norms remain in [0.9ell,1.1ell], uniformly
over the small-mark path event. Thus the whole advertised product
of X and V balls is covered for every pair of allowed times and
every allowed small path, not just a nonuniform subcone.

The small process has a finite truncated quadratic moment at all
orders sigma<2. Choosing A large gives the stated positive probability
of TH7 and the positive no-other-large-jump factor. The ordered time
windows remove any Poisson ordering ambiguity: the subdensity TH8 has
the correct product form with no additional factorial. Multiplication
by the phase-volume h^d ell^(2d) gives rectangle mass
c h^2 ell^(-2sigma).

## 2. Arbitrary Borel hyperplanes and the projected test

For each fixed new X and its arbitrary unit normal, one of the two
centers displaced by +/-r n/2 has distance at least r/2 from the affine
hyperplane. Its radius-r/8 ball lies inside the original V ball and
has distance at least 3r/8. This is a fixed positive fraction of the
V volume, uniformly in both the normal and the offset. TH1 ensures
the distance exceeds 4eta. The positive plateau of the point-well
potential covers hyperplanes located farther away, so no bounded-offset
premise is being assumed.

For a fixed normal, projection of an even full d-dimensional row gives
an even one-dimensional row comparable to |s|^(-1-sigma). Changing
w to -w also changes the perpendicular integration variable, proving
evenness. Using the paired integral avoids any spurious truncation
drift. The normal and offset become fixed known values at the auxiliary
start because X and calendar time are frozen there. Their Borel
dependence on the newly observed X does not invalidate Dynkin's test.

Integrating the full rectangle minorant over the separated V subsets
therefore yields the precise payoff
`c h^2 R^(sigma-p) ell^(p-2sigma)` in TH12. This is a two-jump credit;
the additional h/ell^sigma factor in the cycle sum is indispensable.

## 3. Actual excursions and soft returns

The smooth bounded test has a lower generator bound independent of
the graph geometry. The stopped submartingale argument gives TH13 at
an actual return or true exit. A successful hard return has test value
zero. A physical failure is charged only through the bounded virtual
endpoint of its one interrupted physical interval; an auxiliary failure
is charged through its actual receiving endpoint. These are disjoint
first-failure alternatives, so the debit is C R^sigma times the one
whole-experiment failure probability, not the number of intervals.

The live-start count dominates N on completion. This proves TH4 with
its exact scale factors. For soft returns, the potential is bounded by
C R^sigma and is zero on the allowed slab, so the literal unweighted
violation count gives TH14. No endpoint trace is inferred merely from
occupation weak convergence.

## 4. Operational Poisson version and its exact restriction

Under OPR or IPB, arbitrary deterministic Borel phase tests are paid at
actual residual returns by operational Campbell. Applying that identity
to the slab violation gives the factor E_plane/h in TH16. Exposing a
physical length in [h,2h] for the conditional rectangle calculation is
legitimate: the fixed fields n(t+s,x),b(t+s,x) then contain no future
velocity noise, while the actual policy still does not inspect a future
physical length. The physical reference interval is otherwise exact.

The selected-interval lower count follows from independent exponential
lengths before a deterministic calendar budget, without conditioning
their law on completion. The clipped final physical interval is omitted
from positive credit and retains its true terminal height in the source
ledger. The matched-duration BPC law is correctly NOT assigned the
auxiliary phase-return Campbell identity automatically.

At eta<=c0 h^(1/sigma), ell is a structural multiple of h^(1/sigma).
Substitution R=Q h^(1/sigma) gives exactly the Q^(sigma-p) credit,
Q^sigma E_plane debit and Q^sigma h failure debit in TH17. If E_plane
at this actual mesh width tends to zero, Q can grow sufficiently slowly
to make both debits vanish and the credit diverge. For a wider slab,
the extra h/ell^sigma can disappear, and the source explicitly retains
that obstruction. No repair was requested.
