# Independent audit of native current-color time compactness

Date: 2026-11-06. Auditor: `/root`.
Candidate: `../notes/native_overlap_temporal_color_compactness.md`.
Frozen Git blob: `82cfdb8c54295d043442d33ce23976a01fca9564`.
Verdict: **NO_GAP_FOUND in the stopped strong-L1 compactness theorem.**

The complete candidate, the complete STE source
`a1de247bcedcfc1a67087f94cacc7252ab3a76b2`, and its matching audit
`7076955408faf1a59d95f86772bee6f2cbd0d5cf` were read. The NUP
receiver decoder and actual scheme have an adjacent root audit.
This review does not prove that the current color retains its
initial value or that the limiting color is constant in time.

For two alive records with opposite binary colors, their two
decoder errors plus the decoder difference must be at least one.
Substituting the sharp `1+C alpha` temporal modulus leaves
`1-r^(alpha/p)` on the left, with exactly the two decoder errors
and an O(alpha) debit on the right. The record mass is bounded
by T; this pays both the multiplicative O(alpha) and the additive
compact approximation error. Integrating the two errors costs
at most twice the original actual-law decoder budget. No error
estimate has been transferred to an unrelated pair law.

The path action gives the exact integrated squared displacement
bound `B h^2` by Cauchy--Schwarz and Fubini. Taking r=sqrt(h)
costs at most `4B h` for the omitted records. A pair straddling
the single stopping time has total time length at most h;
post-stop frozen colors agree. These facts reconstruct NTC4
and its exact denominator. For every fixed h, its limiting
value is `2p/log(1/h)`, and the same upper bound is monotone
over smaller lags. Thus the order of supremum and limits in
NTC10 is justified.

Bounded binary functions with this expected small-translation
control have tight laws in L1. The block-average approximation
argument gives finite-dimensional compact approximants; summable
Markov errors give compact containment. Each finite initial part
of the sequence is handled separately. On a joint strong-L1
realization, distance to {0,1} tends to zero, so the limit is
binary almost everywhere. Since every retained velocity
occupation has the same dt marginal, L1 approximation of the
limiting color also passes the occupation's color coordinate.
This is stronger than a merely weak time-occupation limit.

For the actual NUP decoder, clipping and averaging over the
fixed absolute receiving ball preserve STE5's modulus. At a
common bounded receiver velocity the symmetric kinetic gauge
is at most a fixed multiple of `(|dt|+|dx|)^(1/(1+sigma))`;
raising that factor to alpha gives only O(alpha). The native
approximation error remains additive and is chosen o(alpha).
The original NUP receiving/energy ledger pays the actual
selected current-color error. At each fixed classical field,
mesh refinement makes decoder variation during flights o(alpha)
without requiring a uniform native derivative bound. The
original height and Brownian-center action bounds pay NTC1.
Thus every abstract criterion premise is verified in the
specified native, mesh and stopping order.

Adaptedness can be retained through past restrictions in L1 and
the original Brownian past-cylinder tests. The statement only
uses an almost-everywhere time version of the binary color.
A genuine color jump satisfies the logarithmic lag bound;
singular switching and initial-label retention remain open.
