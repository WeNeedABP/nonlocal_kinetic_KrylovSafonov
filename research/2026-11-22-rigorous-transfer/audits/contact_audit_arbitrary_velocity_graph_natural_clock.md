# Audit of the new-position velocity-graph clock bound

Date: 22 November 2026. Auditor: `/root/contact_envelope`.
Identifier: **GRC35-contact-audit**.
Verdict: **NO_GAP_FOUND in the declared graph-return scope**.

Reviewed in full `../notes/challenge_arbitrary_velocity_graph_returns_require_natural_clock.md`,
exact Git blob **c56ef78f530b83fc46c6ff0e57475fa60139713b**.
The auditor authored the cited PFS power lemma and the related POR/SPC
clock notes; this audit independently reconstructs the new joint physical
rectangle and graph-return deduction, rather than claiming independence
from those antecedents.

## 1. The single-well potential

The chosen `p<sigma` close to sigma has `p+1>sigma`. PFS supplies the
nonnegative full-row action of the global one-sided p-power. Near each
edge of the zero interval, the other half of the absolute-value well
only adds nonnegative receiving terms relative to that one-sided power.
The negative change from flattening the tail is a fixed positive mark
distance away and has a uniformly integrable sub-sigma tail. Away from
both edges, ordinary bounded second derivatives and bounded outer values
give a uniform lower generator bound. Sources in the zero interval have
only nonnegative receiving increments.

Positive mollification can be applied after freezing the same arbitrary
even row. The p+1>sigma condition permits the distributional edge passage;
the inherited FGC argument retains all marks. Beginning with a zero
interval of halfwidth 2eta and convolving at radius eta/2 leaves the
required zero interval of halfwidth eta. At |z|>=4eta the surviving
distance to the unsmoothed edge is a fixed fraction of |z|, which gives
the claimed lower payoff. Stable rescaling by `R^sigma` makes the lower
generator bound independent of R and eta. G1 ensures eta/R is uniformly
small, so no incompatible large-zero-interval case enters the theorem.

## 2. Exact joint rectangle and Jacobian

The compensated small-mark martingale has second moment
`C h ell^(2-sigma)`, so the maximal L2 inequality gives G7 with
probability at least one half when `ell>=A h^(1/sigma)` and A is large.
The same inequality includes every stable order; it does not use a
second moment of the untruncated process. The large-mark rate times h
is bounded by a structural constant, preserving the exact-one-mark
subdensity uniformly.

For a fixed good small-mark path, the map is

    X=x+hv+int M+(h-s)w,
    V=v+M_h+w.

Its derivative determinant is -w, so its absolute Jacobian in the
actual `(X,V)` variables is |w|. For the stated rectangle, the inferred
mark lies in `[1.24ell,1.36ell]`. The ratio `(h-s)/h` lies between
`0.69/1.36` and `0.76/1.24`, hence strictly between 1/2 and 2/3.
Thus the inferred jump time lies strictly between h/3 and h/2, as
claimed. Dividing the mark intensity `c|w|^(-1-sigma)` by |w| yields
`c ell^(-2-sigma)`, with no omitted power of h. The rectangle area is
of order `h ell^2`, so its mass is of order `h ell^(-sigma)`.

## 3. The arbitrary Borel graph

For each fixed new X, the receiving vertical interval has length
0.10ell. Removing points within distance 0.02ell of the single value
b(X) removes length at most 0.04ell. A fixed positive fraction of the
vertical slice therefore has distance at least 0.02ell, independent
of any regularity or size of b(X). This distance exceeds 4eta under
G1. The point-well bound, including its outer plateau, then gives
`c R^(sigma-p) ell^p` on that fraction even if b(X) is very far away.
Multiplying by the joint rectangle density and area reconstructs G8.

The function b must be fixed before the corresponding physical noise,
but it may be evaluated at the actual NEW position. That distinction
is legitimate precisely because the proof uses a joint rectangle,
rather than a velocity marginal or a target selected after observing V.

## 4. Actual auxiliary law and the sole failure debit

During an auxiliary excursion, both X and the already specified value
b(X) are fixed. A translate of the smooth bounded point-well test has
the same full lower generator bound for every permitted predictable row.
Stopped Dynkin therefore gives `E G_start<=E G_end+C E duration`.
Finite expected duration and boundedness justify the terminal passage;
if the expected duration is infinite the desired lower bound is already
automatic. No regularity of the source dependence of the row is used.

A successful graph return has zero potential. A failed auxiliary
receiver retains at most `C R^sigma`; no receiving mark is dropped.
If the physical segment fails first, only its single virtual endpoint
payoff is charged by that same bound. These are disjoint ways for the
entire law to terminate. Summing over all live physical starts therefore
has ONE failure debit, rather than N. On completion every one of the
N starts is live, which gives G3 without conditioning the choice of
graph, row or reference increment on eventual completion.

An optional initial auxiliary excursion merely adds a nonnegative
duration to the left side. Failure there means no physical starts are
live and does not invalidate the lower bound.

## 5. Exact limitation

The soft-return term G11 is correctly retained under the actual return
measure. An h-weighted violation-count bound of size epsilon pays it
only by `C R^sigma epsilon/h`. A limiting graph-occupation conclusion,
without a compatible prelimit scale or endpoint estimate, does not
justify discarding that term. The candidate explicitly preserves this
distinction and does not import an unproved native graph-return premise.

The theorem is a substantive extension of the predictable forecast-grid
tests: the target graph may depend arbitrarily on the NEW X. It remains
a theorem about the declared finite graph-return experiments, with full
zero-drift stable auxiliary clocks. It is not a communication theorem
for all PRR/RNA laws or a resolution of the unrestricted target.
