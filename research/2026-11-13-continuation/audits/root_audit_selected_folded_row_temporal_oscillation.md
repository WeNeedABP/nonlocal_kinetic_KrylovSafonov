# Root audit: selected-row temporal oscillation diagnostic

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: SOV, `notes/selected_folded_row_oscillation_with_small_original_source.md`,
blob `4eaa97d5436f5d0e51a2960f9aecae2e14e30ee6`.
Verdict: **NO_GAP_FOUND in the stated one-bit temporal diagnostic.**
It is not a two-anchor native example or a target counterexample.

Read SOV in full against the exact GSM folded selector and its
all-mark approximation requirement. The original constant stable
row is admissible. The field is O(alpha^2), its time derivative
is O(alpha), and all transport and full small/large mark terms are
O(alpha^2). Its compact velocity cutoff makes the transport bound
global. The complementary field has opposite source, as claimed,
but does not create two colors for one common field.

On the fixed compact sender set, the centered cosine quotient lies
in [-1,-9/10]. At low and high times the selector arguments give
the stated gap. Subtracting two approximation errors lambda/8
still leaves at least (39/200)lambda, hence the smaller stated
lambda/8 gap. The field never meets the fold's gray band, so the
gray cutoff introduces no qualification to this comparison.

The compact actual-path event has uniformly positive probability:
split the full even row at the indicated velocity mark size,
exclude larger marks by their finite intensity, and apply the
maximal inequality to the remaining compensated martingale.
Conditioning on the initial compact velocity event gives the
stated lower probability, rather than subtracting a global error
from a potentially tiny initial mass. All marks are retained in
the actual law. A sufficiently short fixed horizon also controls
the spatial transport.

On this single event each adjacent high/low deterministic partition
point has a fixed L2-annulus row gap. There are order nH such
pairs, giving the total-variation lower bound. The coefficient's
fixed-index phase/time smoothness makes its annular row path cadlag;
no uniform derivative bound is invoked.

The snapshot process is independent of the entire physical path.
Its exact last-arrival density and the compact-event bound give
SOV15. The bounded primitive of the centered periodic indicator
has size O(1/n); integration by parts proves uniform convergence
of the exponential convolution. Averaging the other periodic
indicator gives the strictly positive limiting error in SOV16.
The assertion is for each fixed snapshot rate, with constants
allowed to depend on that rate.

For the optional natural-transform extension, shrinking the compact
annulus makes the Student ratio uniformly close to one, so the
temporal gap persists after its fixed residual subtraction.
The small odd part has the already established finite canonical
drift and the large-mark rate is finite. The same short-time compact
event argument is valid with that drift retained. The transformed
row is never declared even.

Finally the selector's monotonicity and cocoercivity inequality
follow exactly from monotonicity and the unit Lipschitz constant
of psi. Its right side compares curvatures at two states, and the
candidate correctly does not identify this with a paid one-sender
native functional after smoothing.

Thus small original source and small original-field work alone do
not furnish an absolute temporal row modulus or fixed-rate row
prediction theorem. The signed common-profile current, two colors
and two anchors remain outside this diagnostic.
