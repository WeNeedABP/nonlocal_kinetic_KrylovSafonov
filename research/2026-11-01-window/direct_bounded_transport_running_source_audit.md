# Audit of the full stable-center running-source countertest

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact source: `direct_bounded_transport_running_source_obstruction.md`,
blob `0adf4084e98eaf5a7707bcc49a8c3bfee3ae0616`.
Verdict: PASS in the stated enlarged bounded-transport model.

The cell-start rounding uses only available information and its two
errors are at most ell/2 in space and ell/(2Delta) in center velocity.
The latter is at most r/8 under the stated mesh condition. On a quiet
cell the control input before clipping therefore has magnitude at
most 3r/4. The error equation is exactly Y'=-u_ell(Y), and direct
integration from |Y_0|<=ell/2 gives the extinction time
4 sqrt(ell|Y_0|)/r<=2 sqrt(2)ell/r. It remains zero afterward.

Outside that event the clipped feedback remains adapted and bounded.
Its error field is continuous and nonincreasing in Y, measurable in
time, and integrably bounded on each cadlag center path. Caratheodory
existence and the one-sided monotonicity uniqueness argument apply.
Nonanticipative approximations, or uniqueness of the pathwise solution,
give adaptedness. Thus no future quiet-event selection is hidden in
the control construction.

The conditional stable maximal estimate bounds a noisy cell's
probability by C Delta r^(-sigma). Counting its entire duration and
every repair interval gives exactly BRS6. The choice ell=r Delta^2
also satisfies the mesh condition once Delta is small.

For the two shifted families, equal slopes cannot intersect, while
distinct mesh slopes give at most one intersection time per pair
within a cell. On the event sup|C|<=M, the rounded velocities and
position intercepts lie in finite mesh subsets because both controlled
paths have bounded speed integral. A sufficiently large fixed compact
spatial interval contains every resulting target segment. Removing
arbitrarily small open neighborhoods of the finite intersection times,
cell boundaries, and horizon endpoints leaves two disjoint compact
sets. Their positive distance permits exactly the claimed smooth
separator in [0,1]. Parameters may make the number of intersections
large, but they are finite before the separator is chosen; no uniform
derivative bound is asserted or needed.

The four terms in BRS7 account separately for removed times, the common
center-tail event, noisy cells, and repairs. They can be made as small
as desired in the stated order. The common-submeasure calculation then
proves failure of spatial spacetime occupation overlap, not just a
terminal-time effect.

Finally f=1-2A_0 is one globally smooth bounded function independent
of velocity. Its two receiving averages have exactly the displayed
constant sum, and both controlled running integrals are small. This
does close the running-source loophole left open in BTP, but only in
the relaxed model. The constructed transport is C+b, and f is not
claimed to solve the original equation with a uniformly small source.
Those qualifications prevent any misuse as an actual stable-row or
Holder counterexample.
