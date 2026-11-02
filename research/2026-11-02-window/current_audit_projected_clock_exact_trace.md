# Independent audit of exact projected-clock traces and physical jump identification

Date: 2026-11-02. Auditor: /root/signed_current.
Frozen sources read in full:

- PJP, `rank_projected_clock_postjump_trace.md`,
  `0a3203e99e7ad299e974b7c7f9655329772468cb`.
- JGI, `rank_projected_clock_jump_identification.md`,
  `1f377af301f47e885a6f62f6156351c2dd6d4069`.

Verdict: NO_GAP_FOUND in the stated fixed-h, selected-law, actual-source
scope, including PJP12 and the full JGI6 entrance-kernel split.

## PJA1. Forward freezing is the additional input needed for equality

The actual normalized tag has exact exponential evolution and bounded
jump amplitudes. Conditional at any actual stopping time, its increment
is bounded by the old tag times r/h plus the bounded-rate future count.
For a smooth compact phase test, either the conditional velocity/position
increment estimate or its forward martingale formula gives the stated
O_h(sqrt(r)) product increment. The rate bound and bracket bound are
conditional on the full true past; they do not replace a source future.

Sampling inverse levels of C_ell, including poststates for an atomic
comparison clock, permits this estimate to be integrated against that
adapted clock. Its uniform L2 terminal bound and the actual count/H6
moments give the uniform fixed-h right-average estimate. This is precisely
the extra estimate missing from ordinary weak convergence of Stieltjes
measures at jumps.

The future average of the ACTUAL tag times phase test is absolutely
continuous in time. It need not be a future PHASE functional for this
step: it is merely a valid random L2 test in the integration-by-parts
pairing with weakly converging clocks. Its time derivative has the
explicit bounded-count-over-delta domination. Weak L2 time/endpoint
convergence passes it to C, and the uniform right-freeze estimate then
removes delta. Thus PJP8 selects the actual postjump value exactly.

Only afterwards is h sent to zero. The actual finite source count and
E[N_A C_T]<infinity pay dominated convergence, giving equality rather
than the earlier Portmanteau inequality. Actual coin conditioning then
gives m0=p theta with the same orientation and normalization as EJC.
The countable Laplace--mark core identifies the entire limiting-clock
past kernel in PJP12. It does not identify that past kernel with the
accepted-source past bridge.

## PJA2. Bounded history labels identify each annular clock jump

For an arbitrary bounded F_tau-measurable annular-event label H, EOS
identifies the conditional future kernel given the postphase. The
exponentially weighted intrinsic future tail of C_ell is a valid test.
Summing events and using continuity of C_ell gives JGI3. The bound by
N_ann C_ell and their L2 norms pays truncation.

No posterior reverse formula for the arbitrary history label is used.
Its actual forward exponential tag still has bounded jump amplitudes
and bounded-rate count increments, so PJP's fixed-h passage applies
to it and to its eventwise phase-conditional mean. Sending h to zero
then pairs H with Delta C at each actual annular event.

Since C is cadlag adapted, Delta C_tau is measurable at that event.
The choice H=sign(Delta C-d(state)) is therefore allowed. Conditioning
the right side at the event state gives exactly the L1 distance from
d, forcing Delta C=d eventwise. Its characteristic is both d beta_ann
and theta beta_src, while beta_src=p beta_ann. PJP then identifies
d=m0. This argument concerns all physical annular events, including
rejected coins, and keeps their poststate convention.

## PJA3. All moments and the precise kernel decomposition

The truncated function Phi_L in JGI4 has linear growth, so its
expectation requires only the previously paid first moment. Continuous
Stieltjes substitution gives the future-tail integral exactly. Its
bounded integrand transfers to D_n through SCF. The inequality
min(x,L)^p<=Phi_L(x), followed by Holder, gives
E Phi_L(C_n(T))<=p^p E N_I^p without assuming an unproved p-th moment
of C_n. Monotone limits in L and the state cap, then weak lower
semicontinuity, prove the stated all-moment bound for C.

Subtracting its identified physical annular jumps leaves an increasing
clock. The source characteristic and the countable finite-band graph
compensation exclude its jumps at physical marks outside the source's
mark support. They do not exclude jumps while the phase is continuous.

For JGI9, weighting an all-annular event by its state function m0
does not change the earlier-history conditional law given its incoming
ordinary phase. The deterministic feedback row and the postphase mark
also depend only on that phase and current mark. The older age kernel
is consequently the ordinary incoming kernel. The current category
coin contributes p delta_(0,w0), not delta_(0,w0). Its component
characteristic is theta beta_src, so additivity of the sampled age
measures gives JGI10 with exactly those mixture coefficients.

The remaining clock has no atom at an actual A birth, hence its past
age kernel has no zero-age atom. This proves the coherent transform
identity g_h=theta a_pre+m0/h+(1-theta)b_h^rem. In particular theta=1
gives the EXACT annular scalar optimizer a_pre+p/h, for every h in
the coherent version. Nothing in these arguments proves that sector
empty, makes the remaining clock continuous, or gives the uniform
small-mark summability needed for entropy closure.
